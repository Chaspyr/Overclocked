"""Things on the ground of the map: something that stands there and can be shot, and a long cable laid from loose pieces.
Both are measured on the exported file, and shown on the floors of the map from the eyes of a player.
"""
import math
import random
from dataclasses import dataclass

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from .barrier import H, W, Barrier
from .shapes import box as solid

HAIR = 0.002                    # rounding in the exported file
EYE = 4.5
FLOORS = (("Sand Dark", "SAND"), ("Cream Dark", "CREAM"), ("Clay Dark", "TERRACOTTA"))      # floors are a step darker than walls


def _points(o):
    return [o.matrix_basis @ v.co for v in o.data.vertices]


def _faces(o):
    return [tuple(p.vertices) for p in o.data.polygons]


def _count(o):
    return sum(len(p.vertices) - 2 for p in o.data.polygons)


def _box(points):
    return tuple(Vector([g(p[k] for p in points) for k in range(3)]) for g in (min, max))


def _gray(picture):
    return np.repeat((picture @ np.array([0.299, 0.587, 0.114])).round().astype(np.uint8)[..., None], 3, 2)


class _Ground:
    """with _Ground(s, color): the floor of the preview has a color of the map."""

    def __init__(self, s, color):
        self.s, self.color = s, color

    def __enter__(self):
        s = self.s
        self.floor = s._helper("oc_ground", [solid((600, 600, 0.1), color=self.color)], (0, 0, -0.05))
        self.floor.hide_render = False
        self.old, s.floor.location.z = s.floor.location.z, -50

    def __exit__(self, *_):
        bpy.data.objects.remove(self.floor)
        self.s.floor.location.z = self.old


def _copy(s, o, matrix, name="oc_laid"):
    c = bpy.data.objects.new(name, o.data)
    s.scene.collection.objects.link(c)
    c.matrix_basis = matrix
    return c


def _seen(s, title, at, to, far, wide):
    """A picture with the pixels of a 1080p screen, enlarged when it is far away."""
    q, k = Barrier(folds=())._seen(s, at, to, far, wide)
    return f"{title}, the pixels of a 1080p screen{f', {k} times enlarged' if k > 1 else ''}", q


@dataclass
class Standing:
    """Something that stands on the ground and can be shot. (0, 0, 0) is the middle of its bottom.
    box: what bullets hit. Nothing may stick out of it, and whoever aims at its middle must see the thing there, not a gap."""
    box: tuple = (1.6, 1.6, 2.6)
    most: int = 1500
    middle: float = 0.35            # radius around the middle of the box that must be filled, seen from every side
    fill: float = 0.55              # share of the largest width and height that should be filled
    person: str = "branch"
    beside: tuple = ("harbor_details/harbor_details.glb", "harbor_details_plant_box")   # a file, and the mesh in it to compare with
    beside_high: float = 8.6        # where that one hangs on the map

    def verify(self, objects, r):
        if len(objects) != 1:
            r.error(f"Standing: {len(objects)} meshes, it must be one")
        points, faces = [], []
        for o in objects:
            base = len(points)
            points += _points(o)
            faces += [tuple(i + base for i in f) for f in _faces(o)]
        low, high = _box(points)
        half = Vector((self.box[0] / 2, self.box[1] / 2, 0))
        past = max(max(-half[k] - low[k], high[k] - half[k]) for k in (0, 1))
        past = max(past, -low.z, high.z - self.box[2])
        f = r.facts["game"] = dict(low=low, high=high, count=sum(map(_count, objects)))
        if past > HAIR:
            r.error(f"Standing: it sticks {past:.3f} out of the box of {' x '.join(f'{x:g}' for x in self.box)}, from {tuple(round(x, 3) for x in low)} to {tuple(round(x, 3) for x in high)}")
        if abs(low.z) > HAIR:
            r.error(f"Standing: its lowest point is z = {low.z:.3f}, it must be 0")
        if f["count"] > self.most:
            r.error(f"Standing: {f['count']} triangles, the request allows {self.most}")
        tree, center = BVHTree.FromPolygons(points, faces), Vector((0, 0, self.box[2] / 2))
        rows, gaps = [], []
        size = high - low
        for slope in (0, 25, 60):                                # level, from the eyes of a player close by, and from a roof
            for k in range(16):
                a, t = 2 * math.pi * k / 16, math.radians(slope)
                view = Vector((math.cos(a) * math.cos(t), math.sin(a) * math.cos(t), math.sin(t)))
                across = Vector((-math.sin(a), math.cos(a), 0))
                up = view.cross(across)
                hits = lambda q: tree.ray_cast(q + view * 20, -view, 40)[0] is not None
                spots = [(i * 0.05, j * 0.05) for i in range(-8, 9) for j in range(-8, 9) if math.hypot(i, j) * 0.05 <= self.middle]
                open_ = [q for q in spots if not hits(center + across * q[0] + up * q[1])]
                gaps += [(slope, k * 22.5, len(open_) / len(spots))]
                if slope == 0:
                    wide = max(size.x, size.y)
                    xs, zs = np.arange(-wide / 2 + 0.025, wide / 2, 0.05), np.arange(low.z + 0.025, high.z, 0.05)
                    rows.append(sum(hits(across * float(x) + Vector((0, 0, float(z)))) for x in xs for z in zs) / (len(xs) * len(zs)))
        worst = max(gaps, key=lambda g: g[2])
        f["gap"], f["fill"] = worst, (min(rows), sum(rows) / len(rows))
        if worst[2] > 0:
            r.error(f"Standing: {worst[2]:.0%} of the middle is a gap, seen from {worst[1]:g} degrees around and {worst[0]} degrees above. Around (0, 0, {center.z:g}) everything within {self.middle} must be filled")
        if min(rows) < self.fill:
            r.warn(f"Standing: from one side only {min(rows):.0%} of its width and height is filled, aim for {self.fill:.0%}")

    def report(self, facts):
        f = facts.get("game")
        if not f or "gap" not in f:
            return []
        n = lambda v: ", ".join(f"{x:.3f}" for x in v)
        return ["", "## On the map", "", "Measured on the exported file, opened again.", "", "| | Measured | Request |", "|---|---|---|",
                f"| Lowest and highest corner | {n(f['low'])} and {n(f['high'])} | inside {' × '.join(f'{x:g}' for x in self.box)}, standing on 0 |",
                f"| Triangles | {f['count']:,} | at most {self.most:,} |",
                f"| Gaps within {self.middle} of the middle, from 48 directions | {f['gap'][2]:.0%} | 0% |",
                f"| Its width and height that is filled, from the side: least and average | {f['fill'][0]:.0%} and {f['fill'][1]:.0%} | |"]

    def pictures(self, s):
        help_, out = Barrier(folds=()), []
        own = list(s.visible)
        for color, name in FLOORS:
            with _Ground(s, color):
                for far in (10, 40):
                    out.append(_seen(s, f"ON {name}, FROM {far} STUDS", (far * 0.3, -far * 0.954, EYE), (0, 0, 1.6), far, 9 if far > 20 else 20))
        with _Ground(s, "Sand Dark"):
            for turn in (90, 180, 270):
                a = math.radians(turn - 73)
                out.append(_seen(s, f"FROM 40 STUDS, turned {turn} degrees", (40 * math.cos(a), 40 * math.sin(a), EYE), (0, 0, 1.6), 40, 9))
            around = [Vector((x, y, z)) for x in (-1.6, 1.6) for y in (-0.8, 0.8) for z in (0, 2.6)]
            out.append(("STRAIGHT FROM ABOVE", s.fit((0, 0, 1), W, H, around)))
            out.append(("FROM A ROOF, 16 studs up", _seen(s, "", (6, -14, 16), (0, 0, 1.2), 21, 12)[1]))
            people = help_._person(s, self.person, (-2.4, 0.4, 0))
            for far in (10, 40):
                picture = _seen(s, f"NEXT TO {self.person.upper()}, FROM {far} STUDS", (far * 0.2, -far * 0.98, EYE), (-1, 0, 2.6), far, 14 if far > 20 else 20)
                out += [picture] if far == 10 else [picture, (f"GRAY ONLY, {picture[0]}", _gray(picture[1]))]
            help_._drop(people)
            # next to a plant that is only decoration: on the ground to compare the shapes, and on its wall as on the map
            old = set(bpy.data.objects)
            for o, rest in s._bring(self.beside[0]):
                o.hide_render = o.data.name.split(".")[0] != self.beside[1]
                if not o.hide_render:
                    points = [rest @ v.co for v in o.data.vertices]
                    low, high = _box(points)
                    other, home = o, Matrix.Translation((-(low.x + high.x) / 2, -high.y, -low.z)) @ rest
            wall = help_._back(s, "Sand", at=(0, 1.55, 0))
            other.matrix_basis = Matrix.Translation((-3.2, 0.5, 0)) @ home
            out.append(_seen(s, f"NEXT TO {self.beside[1]} ON THE GROUND, FROM 10 STUDS", (0.5, -10, EYE), (-1.4, 0, 1.4), 10, 20))
            other.matrix_basis = Matrix.Translation((-3.2, 1.3, self.beside_high)) @ home
            for far in (10, 40):
                out.append(_seen(s, f"WITH {self.beside[1]} WHERE IT HANGS ON THE MAP, FROM {far} STUDS", (0.5, -far, EYE), (-1.4, 0, 5.1), far, 29))
            help_._drop([wall])
            help_._drop([o for o in set(bpy.data.objects) - old])
        for o in own:
            o.hide_render = False
        return out, 2


@dataclass
class LaidCable:
    """One long cable from straight pieces with round ends, and a plug at its outer end. The parts are called piece_a, piece_b and plug.
    The length runs along Y, the prongs of the plug point to -Y, and the origin of each part is the center of its box."""
    piece: tuple = (0.26, 1.4, 0.16)
    piece_b: tuple = (0.30, 1.4, 0.24)      # the largest size of the piece with something on it
    plug: tuple = (0.42, 0.8, 0.26)
    most: tuple = (("piece_a", 60), ("piece_b", 110), ("plug", 200))
    bends: tuple = (20, 50, 90)
    stretch: float = 0.07           # the game makes each piece up to this much longer or shorter
    notch: float = 0.012            # how far the outside of a bend may lie inside the full round: the facets
    # how the game lays it, from BranchView.luau
    pieces: int = 52
    turns: float = 4.3
    radius: float = 5
    inward: float = 0.15
    every_b: int = 6                # one in so many is a piece_b on the pictures
    plug_in: float = 0.10           # how far the round end of the cable goes into the plug on the pictures

    def _find(self, objects, part):
        return next((o for o in objects if o.data.name.split(".")[0].endswith(f"_{part}")), None)

    def verify(self, objects, r):
        parts = {name: self._find(objects, name) for name, _ in self.most}
        if len(objects) != 3 or None in parts.values():
            r.error(f"Cable: the meshes are {sorted(o.data.name for o in objects)}, they must be piece_a, piece_b and plug")
            return
        f = r.facts["game"] = dict(rows=[], bends=[])
        text = lambda v: " × ".join(f"{x:.3f}" for x in v)
        mesh = {}
        for (name, most), want, slack in zip(self.most, (self.piece, self.piece_b, self.plug), (HAIR, None, 0.03)):
            o = parts[name]
            points = [v.co.copy() for v in o.data.vertices]      # seen from its own origin
            turned = o.matrix_basis.to_3x3()
            points = [turned @ p for p in points]
            low, high = _box(points)
            size, count = high - low, _count(o)
            mesh[name] = points, _faces(o), low, high
            f["rows"].append((f"`{name}`, size", text(size), ("at most " if slack is None else "") + text(want)))
            f["rows"].append((f"`{name}`, triangles", str(count), f"at most {most}"))
            if count > most:
                r.error(f"Cable: {name} has {count} triangles, the request allows {most}")
            if (low + high).length / 2 > HAIR:
                r.error(f"Cable: the origin of {name} is not in the center of its bounding box")
            if slack is None:
                if size.x > want[0] + HAIR or size.z > want[2] + HAIR or abs(size.y - want[1]) > HAIR:
                    r.error(f"Cable: {name} is {text(size)}, it must be {want[1]} long and at most {want[0]} wide and {want[2]} high")
            elif any(abs(a - b) > slack for a, b in zip(size, want)):
                r.error(f"Cable: {name} is {text(size)}, it must be {text(want)}")
            if any((points[k[1]] - points[k[0]]).cross(points[k[2]] - points[k[0]]).normalized().z < -0.99 and max(points[i].z for i in k) > low.z + HAIR for k in mesh[name][1]):
                r.warn(f"Cable: {name} has a level face that looks down above its bottom")
        # both pieces are the same cable: the same width at every height, measured close to their ends and in the middle of a
        wide, half, reach = self.piece[0] / 2, self.piece[1] / 2, self.piece[1] / 2 - self.piece[0] / 2
        trees = {k: BVHTree.FromPolygons([p - Vector((0, 0, low.z)) for p in points], faces) for k, (points, faces, low, _) in mesh.items()}    # standing on 0
        heights = [self.piece[2] * k for k in (0.08, 0.3, 0.55, 0.8)]

        def side(name, y, z, way):
            hit = trees[name].ray_cast(Vector((way * 2, y, z)), Vector((-way, 0, 0)), 2)
            return abs(hit[0].x) if hit[0] is not None else 0.0
        full = {z: side("piece_a", 0.013, z, 1) for z in heights}
        for name in ("piece_a", "piece_b"):
            off = max(abs(side(name, way_y * (reach - 0.02), z, way) - full[z]) for way_y in (1, -1) for way in (1, -1) for z in heights)
            f["rows"].append((f"`{name}`, difference of its cross-section at the ends with the middle of piece_a", f"{off:.4f}", "0"))
            if off > 0.004:
                r.error(f"Cable: the cross-section of {name} at its ends differs {off:.3f} from piece_a, so a joint shows a step")
        for a, b, c in (("top", "piece_a", "piece_b"),):
            tops = [trees[n].ray_cast(Vector((0.004, y, 2)), Vector((0, 0, -1)), 3)[0].z for n in (b, c) for y in (reach, -reach)]
            if max(tops) - min(tops) > 0.004:
                r.error(f"Cable: the {a} of the pieces at their ends is not equally high: {[round(t, 3) for t in tops]}")
        # the bends: seen from the middle they turn around, the outside must be round at every height
        worst = {}
        for one in ("piece_a", "piece_b"):
            for two in ("piece_a", "piece_b"):
                for k in (1, 1 - self.stretch, 1 + self.stretch):
                    long = self.piece[1] * k
                    # piece one ends in the joint coming from +Y, piece two starts there. The game puts their middles at half their length minus half the width
                    first = Matrix.Translation((0, long / 2 - wide, 0)) @ Matrix.Diagonal((1, k, 1, 1))
                    for bend in self.bends:
                        for way in (1, -1):
                            turn = Matrix.Rotation(math.radians(bend * way), 4, "Z")
                            second = turn @ Matrix.Translation((0, -(long / 2 - wide), 0)) @ Matrix.Diagonal((1, k, 1, 1))
                            v, t = [], []
                            for name, m in ((one, first), (two, second)):
                                points, faces, low, _ = mesh[name]
                                base = len(v)
                                v += [m @ (p - Vector((0, 0, low.z))) for p in points]
                                t += [tuple(i + base for i in q) for q in faces]
                            tree = BVHTree.FromPolygons(v, t)
                            for i in range(0, 25):              # the outside of the bend, from the side of one piece to that of the other
                                a = math.radians(bend * way * i / 24) + (math.pi if way > 0 else 0)
                                d = Vector((math.cos(a), math.sin(a), 0))
                                for z in heights:
                                    hit = tree.ray_cast(d * 1.0 + Vector((0, 0, z)), -d, 1.0)
                                    lies = full[z] - (hit[0].xy.length if hit[0] is not None else 0)
                                    key = (bend, k == 1)
                                    old = worst.get(key, (0, 0))
                                    worst[key] = max(old[0], lies), min(old[1], lies)
        for bend in self.bends:
            (deep, out_), (deep2, out2) = worst[bend, True], worst[bend, False]
            f["bends"].append((bend, deep, -out_, deep2, -out2))
            if deep > self.notch:
                r.error(f"Cable: in a bend of {bend} degrees the outside lies {deep:.3f} inside the full round, at most {self.notch}. That is a gap or a corner")
            if -out_ > self.notch:
                r.error(f"Cable: in a bend of {bend} degrees something sticks {-out_:.3f} out")
            if deep2 > self.notch + self.piece[0] / 2 * self.stretch + HAIR:
                r.error(f"Cable: in a bend of {bend} degrees with pieces {self.stretch:.0%} longer or shorter, the outside lies {deep2:.3f} inside the full round")
        scale = [((q - p).length + self.piece[0]) / self.piece[1] for p, q in zip(self.line(), self.line()[1:])]
        f["scale"] = min(scale), max(scale)
        f["up"] = {n: (high.z - low.z) / 2 for n, (_, _, low, high) in mesh.items()}

    def report(self, facts):
        f = facts.get("game")
        if not f or "scale" not in f:
            return []
        return ["", "## The cable", "", "Measured on the exported file, opened again. Sizes are X × Y × Z.", "", "| | Measured | Request |", "|---|---|---|",
                *(f"| {a} | {b} | {c} |" for a, b, c in f["rows"]), "",
                f"Two pieces that turn around the middle of their round ends, {self.piece[0] / 2:g} from the end. All four pairs of the pieces, to both sides, at four heights:", "",
                "| Bend | Outside lies inside the full round | Sticks out | The same with pieces 7% longer or shorter | Sticks out |", "|---|---|---|---|---|",
                *(f"| {b}° | {d:.4f} | {max(o, 0):.4f} | {d2:.4f} | {max(o2, 0):.4f} |" for b, d, o, d2, o2 in f["bends"]), "",
                f"- A piece reaches the middle of both its joints when its length is the distance between the two points plus **{self.piece[0]:g}**, the full width. "
                f"The {self.pieces} pieces are then {f['scale'][0]:.3f} to {f['scale'][1]:.3f} times as long as the mesh.",
                "- Height of the origin above the ground: " + ", ".join(f"`{n}` {z:.3f}" for n, z in f["up"].items()) + "."]

    # --- as the game lays it ---
    def line(self):
        """The points of the cable from the middle to the outer end, in Blender's directions."""
        out = []
        for i in range(self.pieces + 1):
            part = math.sqrt((i + 1) / (self.pieces + 1))
            angle = part * self.turns * 2 * math.pi
            r = (self.radius - self.inward) * part * (0.92 + 0.08 * math.sin(angle * 2.7))
            out.append(Vector((-math.cos(angle) * r, math.sin(angle) * r, 0)))
        return out

    def _lay(self, s):
        own = {n: self._find(s.visible, n) for n, _ in self.most}
        up = {n: (max(v.co.z for v in o.data.vertices) - min(v.co.z for v in o.data.vertices)) / 2 for n, o in own.items()}
        line, new = self.line(), []
        toward = lambda d: Matrix.Rotation(math.atan2(d.y, d.x) + math.pi / 2, 4, "Z")        # -Y points along d
        for i, (a, b) in enumerate(zip(line, line[1:])):
            name = "piece_b" if i % self.every_b == self.every_b // 2 else "piece_a"
            d = b - a
            k = (d.length + self.piece[0]) / self.piece[1]
            new.append(_copy(s, own[name], Matrix.Translation((a + b) / 2 + Vector((0, 0, up[name]))) @ toward(d) @ Matrix.Diagonal((1, k, 1, 1))))
        d = (line[-1] - line[-2]).normalized()
        new.append(_copy(s, own["plug"], Matrix.Translation(line[-1] + d * (self.piece[0] / 2 - self.plug_in + self.plug[1] / 2) + Vector((0, 0, up["plug"]))) @ toward(d)))
        return new

    def pictures(self, s):
        help_, out = Barrier(folds=()), []
        own = {n: self._find(s.visible, n) for n, _ in self.most}
        up = lambda n: (max(v.co.z for v in own[n].data.vertices) - min(v.co.z for v in own[n].data.vertices)) / 2
        for o in s.visible:
            o.hide_render = True
        # 1. the bends, from above and angled
        with _Ground(s, "Sand Dark"):
            new = []
            reach = self.piece[1] / 2 - self.piece[0] / 2
            spots = [(bend, two) for two in ("piece_a", "piece_b") for bend in self.bends]
            for i, (bend, two) in enumerate(spots):
                at = Vector((i * 1.75 - (len(spots) - 1) * 0.875, 0, 0))
                new.append(_copy(s, own["piece_a"], Matrix.Translation(at + Vector((0, reach, up("piece_a"))))))
                new.append(_copy(s, own[two], Matrix.Translation(at) @ Matrix.Rotation(math.radians(bend), 4, "Z") @ Matrix.Translation((0, -reach, up(two)))))
            around = [Vector((x, y, 0)) for x in (-5.2, 6.3) for y in (-1.3, 1.3)]
            title = "BENDS OF " + ", ".join(map(str, self.bends)) + " DEGREES: twice piece_a, then piece_a with piece_b"
            out.append((f"{title}, FROM ABOVE", s.fit((0, 0, 1), W, H, around, margin=1.0)))
            out.append((title, s.fit((0.2, -1, 0.9), W, H, around, ortho=False, margin=1.0)))
            help_._drop(new)
        # 2. the whole cable
        new = self._lay(s)
        r = self.radius + 0.3
        ring = [Vector((r * math.cos(t), r * math.sin(t), 0)) for t in (i * math.pi / 12 for i in range(24))]
        for color, name in FLOORS:
            with _Ground(s, color):
                for far in (5, 15):
                    title, q = _seen(s, f"LAID ON {name}, {far} STUDS FROM ITS NEAREST EDGE", (0, -self.radius - far, EYE), (0, -1 if far < 10 else 0, 0), far + 3, 11)
                    out += [(title, q)]
                    if far == 15:
                        out.append((f"GRAY ONLY, {title}", _gray(q)))
                out.append((f"LAID ON {name}, STRAIGHT FROM ABOVE", s.fit((0, 0, 1), W, H, ring, margin=1.02)))
        with _Ground(s, "Cream Dark"):
            plug = new[-1].matrix_basis.translation
            near = [plug + Vector(d) for d in ((1.5, 0, 0), (-1.5, 0, 0), (0, 1.5, 0), (0, -1.5, 0))]
            out.append(("THE PLUG AT ITS END", s.fit((-0.5, 1, 0.8), W, H, near, ortho=False)))
            people = help_._person(s, "haze", (0.8, 0.5, 0.16))
            out.append(("SOMEONE WHO WAS CAUGHT", s.eye((3, -11, EYE), (0, 0, 1.6), W, H, 50)))
            help_._drop(people)
        help_._drop(new)
        for o in s.visible:
            o.hide_render = False
        return out, 2


def turn_free(objects, part, hub, step=15):
    """How far a part that turns around the upright line through its origin stays away from all the others, all the way around.
    hub: the radius around that line in which its shaft goes into them. Returns [(degrees, smallest distance; below zero: how deep it cuts in)]."""
    from .inhand import away, shells, skin
    own = next(o for o in objects if o.data.name.split(".")[0].endswith(f"_{part}"))
    spot = own.matrix_world.translation
    line = Matrix.Translation(spot)
    flat = lambda group: ([o.matrix_world @ v.co for o in group for v in o.data.vertices],
                          [tuple(i + base for i in p.vertices) for o, base in zip(group, np.cumsum([0] + [len(o.data.vertices) for o in group])) for p in o.data.polygons])
    rest = shells(*flat([o for o in objects if o is not own]))
    turning = shells(*flat([own]))
    far = lambda p: math.hypot(p.x - spot.x, p.y - spot.y) > hub
    mine = [p for v, f, _ in turning for p in skin(v, f, 0.02) if far(p)]
    reach = max(math.hypot(p.x - spot.x, p.y - spot.y) for p in mine)
    low = min(p.z for p in mine) - 0.05
    theirs = [p for v, f, _ in rest for p in skin(v, f, 0.02) if far(p) and p.z > low and math.hypot(p.x - spot.x, p.y - spot.y) < reach + 0.05]
    out = []
    for a in range(0, 360, step):
        m = line @ Matrix.Rotation(math.radians(a), 4, "Z") @ line.inverted()
        back = m.inverted()
        out.append((a, min([away(rest, m @ p) for p in mine] + [away(turning, back @ p) for p in theirs])))
    return out
