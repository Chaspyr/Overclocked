"""Things on the map that hide players: a flat sign, and a round dome. Players judge from them where they are hidden, so both are
measured on the exported file: the exact size, and that nobody can look through them anywhere.
"""
import math
import random
from dataclasses import dataclass

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import closest_point_on_tri

from . import palette
from .barrier import FOV, H, LINES, STEP, W, Barrier
from .check import face_colors
from .shapes import box as solid

EXACT = 0.02                    # studs, from the request
HAIR = 0.002                    # rounding in the exported file


def _mesh(objects):
    """Points, triangles and the color of each triangle of these objects together."""
    v, f, c = [], [], []
    for o in objects:
        base, names = len(v), face_colors(o.data)
        v += [o.matrix_basis @ p.co for p in o.data.vertices]
        for p, name in zip(o.data.polygons, names):
            for i in range(1, len(p.vertices) - 1):
                f.append((p.vertices[0] + base, p.vertices[i] + base, p.vertices[i + 1] + base))
                c.append(name)
    return v, f, c


def _box(points):
    return tuple(Vector([g(p[k] for p in points) for k in range(3)]) for g in (min, max))


def _gray(picture):
    return np.repeat((picture @ np.array([0.299, 0.587, 0.114])).round().astype(np.uint8)[..., None], 3, 2)


@dataclass
class Sign:
    """A flat sign that fills its whole rectangle, with one part (such as a cross) that players must hit.
    The part called "" is the sign, and the part called `target` goes through it and shows on both sides."""
    size: tuple = (14, 0.3, 12)
    below: float = 2
    relief: float = 0.05            # how far the surface may lie inside the front and the back
    target: str = "cross"
    target_at: tuple = (-5.7, 8.7)  # x and z of its middle
    target_size: float = 1.8
    out: float = 0.1                # how far it sticks out on each side
    calm: tuple = (3, 6)            # heights with only large surfaces
    large: tuple = ("Graphite", "Mustard")      # the colors that may be there, besides the border
    border: float = 0.4
    accent: str = "Banner"
    most: int = 1500
    person: str = "haze"            # who stands in front of it on the pictures
    beside: str = "barrier_wall"

    @property
    def asked(self):
        """The size in the request, which is without the part that sticks out."""
        return self.size

    def verify(self, objects, r):
        parts = {("target" if o.data.name.endswith(f"_{self.target}") else "sign"): o for o in objects}
        if set(parts) != {"target", "sign"} or len(objects) != 2:
            r.error(f"Sign: the meshes are {sorted(o.data.name for o in objects)}, there must be one sign and one {self.target}")
            return
        f = r.facts["game"] = {}
        w, d, h = self.size
        want = Vector((-w / 2, -d / 2, -self.below)), Vector((w / 2, d / 2, h - self.below))
        v, faces, colors = _mesh([parts["sign"]])
        low, high = _box(v)
        off = max(max(abs(a - b) for a, b in zip(low, want[0])), max(abs(a - b) for a, b in zip(high, want[1])))
        f["box"] = low, high
        if off > HAIR:
            r.error(f"Sign: it runs from {tuple(round(x, 3) for x in low)} to {tuple(round(x, 3) for x in high)}, it must be {tuple(want[0])} to {tuple(want[1])}")
        tv, tf, tc = _mesh([parts["target"]])
        a, b = _box(tv)
        f["target"] = (a + b) / 2, b - a
        wide = Vector((self.target_size, d + 2 * self.out, self.target_size))
        if ((a + b) / 2 - Vector((self.target_at[0], 0, self.target_at[1]))).length > EXACT or max(abs(x - y) for x, y in zip(b - a, wide)) > EXACT:
            r.error(f"Sign: the {self.target} has its middle at {tuple(round(x, 3) for x in (a + b) / 2)} and is {tuple(round(x, 3) for x in b - a)} large, "
                    f"it must be at x = {self.target_at[0]}, z = {self.target_at[1]} and {tuple(round(x, 3) for x in wide)}")
        f["triangles"] = len(faces), len(tf)
        if len(faces) + len(tf) > self.most:
            r.error(f"Sign: {len(faces) + len(tf)} triangles, the request allows {self.most} for both meshes")

        tree, y0 = BVHTree.FromPolygons(v, faces), d / 2 + 1
        both = BVHTree.FromPolygons(v + tv, faces + [tuple(i + len(v) for i in t) for t in tf])
        every = colors + tc
        # 1. the outline, of the sign alone
        xs = sorted({*(float(x) for x in np.arange(-w / 2 + 0.005, w / 2, STEP)), w / 2 - 0.005})
        zs = sorted({*(float(z) for z in np.arange(-self.below + 0.005, h - self.below, STEP)), h - self.below - 0.005})
        open_ = [(round(x, 2), round(z, 2)) for x in xs for z in zs if tree.ray_cast(Vector((x, -y0, z)), Vector((0, 1, 0)), 2 * y0)[0] is None]
        f["open"] = len(open_)
        if open_:
            r.error(f"Sign: {len(open_)} straight lines pass, so it doesn't fill the rectangle. First at x, z = {open_[:4]}")
        # 2. both sides: relief, and colors as you see them
        maps, busy, paint = [], {}, {}
        gx, gz = np.arange(-w / 2 + STEP, w / 2, 2 * STEP) + 1e-4, np.arange(-self.below + STEP, h - self.below, 2 * STEP) + 1e-4
        for side, way in (("front", 1), ("back", -1)):
            seen, deepest, under = [], 0.0, set()
            for z in gz:
                for x in gx:
                    at, along = Vector((x, -y0 * way, z)), Vector((0, way, 0))
                    p, _, _, far = tree.ray_cast(at, along, 2 * y0)
                    if p is not None:
                        deepest = max(deepest, far - 1)
                    _, _, face, _ = both.ray_cast(at, along, 2 * y0)
                    c = palette.base(every[face]) if face is not None else None
                    seen.append(c)
                    paint[side, c] = paint.get((side, c), 0) + (z > 0)
                    if z < 0:
                        under.add((every[face] if face is not None else None, round(far - 1, 3) if far else None))
                    elif self.calm[0] < z < self.calm[1] and c not in self.large and abs(x) < w / 2 - self.border - STEP:
                        busy.setdefault((side, c), (round(float(x), 2), round(float(z), 2)))
            maps.append(seen)
            f[side] = deepest
            if deepest > self.relief + HAIR:
                r.error(f"Sign, {side}: the relief goes {deepest:.3f} deep, at most {self.relief}")
            if len({c for c, _ in under}) > 1:
                r.error(f"Sign, {side}: more than one color under the floor: {sorted({str(c) for c, _ in under})}")
        for (side, c), at in busy.items():
            r.warn(f"Sign, {side}: {c} at x, z = {at}. Between {self.calm[0]} and {self.calm[1]} studs only large surfaces")
        f["differ"] = sum(p != q for p, q in zip(*maps)) / len(maps[0])
        if f["differ"] > 0.01:
            r.error(f"Sign: the back differs from the front in {f['differ']:.1%} of the places. It must be the same picture, with the same places in x")
        total = sum(n for (side, _), n in paint.items() if side == "front")
        f["paint"] = {c: n / total for (side, c), n in paint.items() if side == "front" and n}
        # 3. lines of sight, also right along the edges and beside the target
        rand, passed = random.Random(23), []
        tx, tz = self.target_at
        for i in range(LINES):
            x, z = rand.uniform(-w / 2, w / 2), rand.uniform(-self.below, h - self.below)
            if i % 4 == 0:
                x = math.copysign(w / 2 - rand.random() * 0.1, x)
            elif i % 4 == 1:
                z = h - self.below - rand.random() * 0.1
            elif i % 4 == 2:
                x, z = tx + rand.choice((-1, 1)) * self.target_size / 2 + rand.gauss(0, 0.05), tz + rand.uniform(-1, 1)
            across, up = (math.tan(math.radians(rand.uniform(-87, 87))) * d / 2 for _ in range(2))
            a, b = Vector((x - across, -d / 2, z - up)), Vector((x + across, d / 2, z + up))
            if all(abs(p.x) < w / 2 and -self.below < p.z < h - self.below for p in (a, b)):
                n = b - a
                if tree.ray_cast(a - n.normalized() * 0.01, n.normalized(), n.length + 0.02)[0] is None:
                    passed.append((round(x, 2), round(z, 2)))
        f["passed"] = len(passed)
        if passed:
            r.error(f"Sign: {len(passed)} lines of sight go through it. First through x, z = {passed[:4]}")

    def report(self, facts):
        f = facts.get("game")
        if not f or "passed" not in f:
            return []
        n = lambda v: ", ".join(f"{x:.3f}" for x in v)
        at, size = f["target"]
        return ["", "## The sign", "", "Measured on the exported file, opened again.", "", "| | Measured | Request |", "|---|---|---|",
                f"| The sign without the {self.target}, lowest and highest corner | {n(f['box'][0])} and {n(f['box'][1])} | {self.size[0]:g} × {self.size[1]:g} × {self.size[2]:g}, from z = {-self.below:g} |",
                f"| Middle of the {self.target}, in Blender | {n(at)} | x = {self.target_at[0]}, z = {self.target_at[1]} |",
                f"| Middle of the {self.target}, in Roblox | {-at.x + 0:.3f}, {at.z:.3f}, {at.y:.3f} | |",
                f"| Size of the {self.target} | {n(size)} | {self.target_size:g} × {self.size[1] + 2 * self.out:g} × {self.target_size:g} |",
                f"| Triangles of the sign and the {self.target} | {f['triangles'][0]} and {f['triangles'][1]} | together at most {self.most:,} |",
                f"| Straight lines that pass, one per {STEP} studs | {f['open']} | 0 |",
                f"| Lines of sight that pass, of {LINES:,}, up to 87 degrees | {f['passed']} | 0 |",
                f"| Deepest relief, front and back | {f['front']:.3f} and {f['back']:.3f} | at most {self.relief} |",
                f"| Places where the back has another color than the front | {f['differ']:.1%} | 0% |", "",
                "What you see of it above the floor: " + ", ".join(f"{c} {x:.0%}" for c, x in sorted(f["paint"].items(), key=lambda q: -q[1])) + "."]

    def pictures(self, s):
        help_, floor, out = Barrier(folds=()), s.floor.location.z, []
        s.floor.location.z = -0.012
        picture = lambda title, at, to, far, wide: (lambda q: (f"{title}, the pixels of a 1080p screen{f', {q[1]} times enlarged' if q[1] > 1 else ''}", q[0]))(help_._seen(s, at, to, far, wide))
        for far in (10, 40, 80):
            for side, way in (("FRONT", -1), ("BEHIND, as Banner sees it", 1)):
                out.append(picture(f"FROM {far} STUDS, {side}", (0, far * way, 4.5), (0, 0, 5), far, 24))
        out.append((f"GRAY ONLY, {out[4][0]}", _gray(out[4][1])))
        people = help_._person(s, self.person, (1.2, -2.5, 0))
        out.append((f"GRAY ONLY, {self.person.upper()} IN FRONT, FROM 40 STUDS", _gray(help_._seen(s, (-6, -42, 4.5), (0, 0, 5), 42, 24)[0])))
        for far in (12, 40):
            out.append(picture(f"{self.person.upper()} IN FRONT OF IT, FROM {far} STUDS", (-0.15 * far, -far - 2, 4.5), (0, 0, 5), far, 24))
        help_._drop(people)
        # next to the wall that does stop bullets
        if self.beside:
            old = set(bpy.data.objects)
            step = lambda k: tuple(f"_{k}_{i}{end}" for i in range(1, 5) for end in ("", "_Node"))
            for o, rest in s._bring(f"{self.beside}/{self.beside}.glb", (*step("damaged"), *step("broken"))):
                o.matrix_basis = Matrix.Translation((11.5, 0, 0)) @ rest
            for far in (30, 80):
                out.append(picture(f"NEXT TO {self.beside}, FROM {far} STUDS", (4, -far, 4.5), (4, 0, 5), far, 27))
            help_._drop(set(bpy.data.objects) - old)
        for color in ("Cream", "Sand"):
            back = help_._back(s, color, at=(0, 5, 0))
            out.append(picture(f"IN FRONT OF A {color.upper()} WALL, FROM 40 STUDS", (-10, -39, 4.5), (0, 0, 5), 40, 26))
            help_._drop([back])
        s.floor.location.z = floor
        return out, 2


@dataclass
class Dome:
    """Part of a hollow sphere around (0, 0, 0), open at the bottom. Nobody may look into it or out of it."""
    inner: float = 20               # nothing lies closer to the middle
    outer: float = 20.6             # and nothing further away
    bottom: float = -10             # z of the open bottom
    most: int = 4000
    calm: float = 8                 # up to this height no accent except seams, and no eyes
    outside: tuple = ("Wine", "Banner", "Cream")
    inside: tuple = ("Wine", "Banner")
    accent: str = "Banner"
    eye: str = "Cream"
    eyes: int = 3
    eye_wide: float = 6
    eye_high: tuple = (9, 15)       # z between which the eyes lie
    seam: float = 0.10              # share of each side below `calm` that seams in the accent may cover

    @property
    def below(self):
        return -self.bottom

    def verify(self, objects, r):
        v, faces, colors = _mesh(objects)
        f = r.facts["game"] = dict(triangles=len(faces))
        if len(objects) != 1:
            r.error(f"Dome: {len(objects)} meshes, it must be one")
        if len(faces) > self.most:
            r.error(f"Dome: {len(faces)} triangles, the request allows {self.most}")
        # 1. distances to the middle, on the surfaces: a flat panel comes closest somewhere inside it
        zero = Vector()
        near = min(((closest_point_on_tri(zero, *(v[i] for i in t))).length, k) for k, t in enumerate(faces))
        far = max((p.length, i) for i, p in enumerate(v))
        f["near"], f["far"], f["low"] = near[0], far[0], min(p.z for p in v)
        if near[0] < self.inner - HAIR:
            r.error(f"Dome: a panel comes to {near[0]:.3f} from the middle near {tuple(round(x, 1) for x in v[faces[near[1]][0]])}, at least {self.inner}")
        if far[0] > self.outer + HAIR:
            r.error(f"Dome: a corner lies {far[0]:.3f} from the middle near {tuple(round(x, 1) for x in v[far[1]])}, at most {self.outer}")
        if abs(f["low"] - self.bottom) > EXACT:
            r.error(f"Dome: the lowest point is z = {f['low']:.3f}, it must be {self.bottom}")
        # 2. from any place inside, in any direction, something must be in the way, except out of the open bottom
        tree, rand, passed = BVHTree.FromPolygons(v, faces), random.Random(23), []
        edges = [((v[t[i]] + v[t[(i + 1) % 3]]) / 2, v[t[i]]) for t in faces for i in range(3)]
        ball = lambda: Vector([rand.gauss(0, 1) for _ in range(3)]).normalized()
        tried = 0
        while tried < LINES:
            if tried % 2:                                       # past an edge or a corner between two panels, from close by as well
                mid, corner = rand.choice(edges)
                to = mid.lerp(corner, rand.random()) + ball() * abs(rand.gauss(0, 0.05))
                p = to.normalized() * self.inner * rand.uniform(0.6, 0.9999) + ball() * rand.choice((0, 1, 6, 15))
            else:
                to, p = ball() * self.inner, ball() * self.inner * rand.random() ** (1 / 3)
            if p.length > self.inner - 0.001 or p.z < self.bottom + 0.2 or (to - p).length < 0.01:
                continue
            d = (to - p).normalized()
            along = p.dot(d)
            leave = p + d * (-along + math.sqrt(along * along - p.length_squared + (self.outer + 0.01) ** 2))
            if leave.z < self.bottom + 0.01:                    # out of the bottom, or through its rim
                continue
            tried += 1
            if tree.ray_cast(p, d, 60)[0] is None:
                passed.append(tuple(round(x, 1) for x in leave))
        # along every edge on both sides of it, straight out and at an angle: the place where a narrow gap would be
        seams = {}
        for t in faces:
            for i in range(3):
                a, b = v[t[i]], v[t[(i + 1) % 3]]
                seams.setdefault(tuple(sorted(tuple(round(x, 3) for x in p) for p in (a, b))), (a, b))
        along_edges = 0
        for a, b in seams.values():
            if (b - a).length < 0.001:
                continue
            middle = (a + b) / 2
            side = (b - a).normalized().cross(middle.normalized())
            for k in range(1, 6):
                for off in (-0.04, -0.02, -0.008, 0.008, 0.02, 0.04):
                    to = a.lerp(b, k / 6) + side * off
                    for d in (to.normalized(), (to.normalized() + (b - a).normalized() * rand.uniform(-1.5, 1.5)).normalized()):
                        p = to - d * 3
                        leave = to + d * 3
                        if p.length > self.inner - 0.001 or leave.length < self.outer or min(p.z, leave.z) < self.bottom + 0.4:
                            continue
                        along_edges += 1
                        if tree.ray_cast(p, d, 6)[0] is None:
                            passed.append(tuple(round(x, 1) for x in to))
        f["passed"], f["lines"] = len(passed), LINES + along_edges
        if passed:
            r.error(f"Dome: {len(passed)} lines of sight go through it. First near {passed[:3]}")
        # 3. colors as you see them, over the whole sphere, from outside and from inside
        look = {"outside": {}, "inside": {}}
        low_part = {"outside": {}, "inside": {}}
        eye = []
        n = 60000
        for i in range(n):                                      # evenly spread over the sphere
            z = 1 - 2 * (i + 0.5) / n
            a = i * math.pi * (3 - math.sqrt(5))
            d = Vector((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z))
            if z * self.outer < self.bottom + 0.4:
                break
            for side, hit in (("outside", tree.ray_cast(d * 30, -d, 30)), ("inside", tree.ray_cast(zero, d, 30))):
                if hit[0] is None:
                    continue
                c = colors[hit[2]]
                look[side][c] = look[side].get(c, 0) + 1
                if hit[0].z < self.calm:
                    low_part[side][palette.base(c)] = low_part[side].get(palette.base(c), 0) + 1
                if palette.base(c) == self.eye:
                    (eye.append(hit[0].copy()) if side == "outside" else None)
        f["look"], f["bright"] = {}, {}
        for side, allowed in (("outside", self.outside), ("inside", self.inside)):
            total = sum(look[side].values())
            f["look"][side] = {c: k / total for c, k in look[side].items()}
            f["bright"][side] = sum(Barrier._bright(c) * k for c, k in look[side].items()) / total
            wrong = {palette.base(c) for c in look[side]} - set(allowed)
            if wrong:
                r.error(f"Dome, {side}: {', '.join(sorted(wrong))} may not be there")
            seam = low_part[side].get(self.accent, 0) / sum(low_part[side].values())
            f.setdefault("seam", {})[side] = seam
            if seam > self.seam:
                r.error(f"Dome, {side}: the accent covers {seam:.0%} below {self.calm} studs, only narrow seams may have it")
        if f["bright"]["inside"] >= f["bright"]["outside"]:
            r.error("Dome: the inside must be darker than the outside")
        # 4. the eyes
        groups = {}
        for p in eye:
            for k in range(self.eyes):                          # the first one looks to -Y
                middle = -math.pi / 2 + 2 * math.pi * k / self.eyes
                turn = (math.atan2(p.y, p.x) - middle + math.pi) % (2 * math.pi) - math.pi
                if abs(turn) < math.pi / self.eyes:
                    groups.setdefault(k, []).append((turn, p))
        f["eyes"] = []
        for k in range(self.eyes):
            g = groups.get(k, [])
            if not g:
                r.error(f"Dome: no eye at {360 * k // self.eyes} degrees from the front")
                continue
            left, right = min(g, key=lambda q: q[0]), max(g, key=lambda q: q[0])
            wide, z0, z1 = (left[1] - right[1]).length, min(p.z for _, p in g), max(p.z for _, p in g)
            f["eyes"].append((360 * k // self.eyes, wide, z0, z1, math.degrees(left[0] + right[0]) / 2))
            if wide < self.eye_wide - 0.2:
                r.error(f"Dome: the eye at {360 * k // self.eyes} degrees is {wide:.1f} wide, at least {self.eye_wide}")
            if z0 < self.eye_high[0] - EXACT or z1 > self.eye_high[1] + EXACT:
                r.error(f"Dome: the eye at {360 * k // self.eyes} degrees lies between z = {z0:.2f} and {z1:.2f}, it must be between {self.eye_high[0]} and {self.eye_high[1]}")
            if abs(left[0] + right[0]) / 2 > math.radians(2):
                r.error(f"Dome: the eyes are not at equal distances, the one at {360 * k // self.eyes} degrees is {math.degrees(left[0] + right[0]) / 2:.1f} degrees off")

    def report(self, facts):
        f = facts.get("game")
        if not f or "eyes" not in f:
            return []
        text = lambda q: ", ".join(f"{c} {x:.0%}" for c, x in sorted(q.items(), key=lambda k: -k[1]))
        return ["", "## The dome", "", "Measured on the exported file, opened again.", "", "| | Measured | Request |", "|---|---|---|",
                f"| Smallest distance to the middle, on the surfaces | {f['near']:.3f} | at least {self.inner} |",
                f"| Largest distance to the middle | {f['far']:.3f} | at most {self.outer} |",
                f"| Lowest point | {f['low']:.3f} | {self.bottom} |", f"| Triangles | {f['triangles']:,} | at most {self.most:,} |",
                f"| Lines of sight that pass, of {f['lines']:,}, most of them along an edge between panels | {f['passed']} | 0 |",
                *(f"| Eye at {a} degrees from the front | {w:.1f} wide, z = {z0:.2f} to {z1:.2f} | at least {self.eye_wide} wide, z = {self.eye_high[0]} to {self.eye_high[1]} |" for a, w, z0, z1, _ in f["eyes"]),
                f"| Accent below {self.calm} studs, outside and inside | {f['seam']['outside']:.1%} and {f['seam']['inside']:.1%} | only narrow seams |", "",
                f"- **Outside,** seen from all around: {text(f['look']['outside'])}. Average brightness {f['bright']['outside']:.0f} of 255.",
                f"- **Inside,** seen from the middle: {text(f['look']['inside'])}. Average brightness {f['bright']['inside']:.0f} of 255."]

    def pictures(self, s):
        help_, floor, out = Barrier(folds=()), s.floor.location.z, []
        s.floor.location.z = -0.012
        people = help_._person(s, "haze", (self.outer + 2.5, -6, 0)) + help_._person(s, "surge", (-7, -self.outer + 0.5, 0))
        for far in (40, 100):
            q, k = help_._seen(s, (0, -self.outer - far, 4.5), (0, 0, 9), far + 10, 52)
            title = f"FROM {far} STUDS, with two players, the pixels of a 1080p screen{f', {k} times enlarged' if k > 1 else ''}"
            out += [(title, q), (f"GRAY ONLY, {title}", _gray(q))]
        out.append(("FROM 40 STUDS, turned 60 degrees: between two eyes", help_._seen(s, (60.6 * math.sin(math.radians(60)), -60.6 * 0.5, 4.5), (0, 0, 9), 50, 52)[0]))
        out.append(("FROM 8 STUDS, close to its wall", s.eye((3, -self.outer - 8, 4.5), (0, -self.outer, 6), W, H, FOV)))
        help_._drop(people)
        # inside, the sun of the preview would leave everything in the shade of the dome. The game lights it evenly
        shade, s.sun.data.use_shadow = s.sun.data.use_shadow, False
        people = help_._person(s, "haze", (1.5, -15, 0)) + help_._person(s, "surge", (-3, -17.5, 0))
        inside = s.eye((0, 0, 4.5), (0, -15, 5), W, H, FOV)
        out += [("INSIDE, at eye height, players in front of its wall. No shadows", inside), ("GRAY ONLY, the same", _gray(inside))]
        out.append(("INSIDE, from the edge to the other side", s.eye((0, 17, 4.5), (0, -15, 7), W, H, FOV)))
        out.append(("INSIDE, looking up", s.eye((0, 3, 4.5), (0, -6, 20), W, H, FOV)))
        help_._drop(people)
        s.sun.data.use_shadow = shade
        out.append(("STRAIGHT FROM ABOVE", s.fit((0, 0, 1), W, H)))
        s.floor.location.z = floor
        s.floor.hide_render = True
        out.append(("FROM BELOW, into the open bottom", s.fit((0.35, -0.5, -1), W, H, ortho=False)))
        return out, 2
