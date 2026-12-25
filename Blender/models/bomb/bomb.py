"""bomb: an overcharged power pack. Capacitors crammed onto a low, striped case, with a warning light on top."""
import json
import math
import os
import struct
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from oc import *
from oc import palette, render
from oc.body import loft, sec
from oc.check import Piece, face_colors, world_points

HERE = Path(__file__).resolve()
MODELS = Path(os.environ.get("OC_TOOLS") or HERE.parents[2] / "tools").resolve().parent / "models"

LIGHT = "Cream Light"                            # bomb_glow in the export. The game makes it white and lets it blink
MOST = {"body": 1500, "glow": 300}
LOW, HIGH = 0.5, render.EYE                      # eyes close to the ground, and of a standing player
ORANGE = 0.40                                    # least share of orange, seen from above
W, H = 720, 480


# --- the light, white or dark, only in the pictures --------------------------------
def material(name, color, base, glow):
    rgb = [(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in (int(color[i:i + 2], 16) / 255 for i in (0, 2, 4))]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*(x * base for x in rgb), 1)
    bsdf.inputs["Roughness"].default_value = 1
    bsdf.inputs["Emission Color"].default_value = (*rgb, 1)
    bsdf.inputs["Emission Strength"].default_value = glow
    return mat


_light_up = render.Studio._light_up


def light_up(self, on):
    """The light is on, on every normal sheet. clean() calls this with on=False before the export."""
    _light_up(self, on)
    for o in self.visible:
        if o.name == "bomb_glow":
            if on:
                self.lamp, self.plain = o, o.data.materials[0]
                self.lit = {True: material("oc_on", "FFFFFF", 0.35, 0.72), False: material("oc_off", palette.HEX["Graphite"], 1, 0)}
                o.data.materials[0] = self.lit[True]
            else:
                o.data.materials[0] = self.plain
                for mat in self.lit.values():
                    bpy.data.materials.remove(mat)


render.Studio._light_up = light_up


# --- measurements on the exported file ---------------------------------------------
def shells(o):
    """The closed shapes of an exported mesh, whose corners are split along every edge."""
    index, own, points = {}, [], []
    for v in o.data.vertices:
        p = o.matrix_basis @ v.co
        k = tuple(round(x, 4) for x in p)
        if k not in index:
            index[k] = len(points)
            points.append(p)
        own.append(index[k])
    faces = [tuple(own[i] for i in f.vertices) for f in o.data.polygons]
    up = list(range(len(points)))

    def root(i):
        while up[i] != i:
            i = up[i]
        return i
    for f in faces:
        for i in f[1:]:
            up[root(i)] = root(f[0])
    groups = {}
    for f in faces:
        groups.setdefault(root(f[0]), []).append(f)
    return [Piece(o, g, points) for g in groups.values()]


def bodies(pieces):
    """How many loose bodies these shapes form together."""
    left, count = list(pieces), 0
    while left:
        count, todo = count + 1, [left.pop()]
        while todo:
            a = todo.pop()
            near = [b for b in left if a.touches(b)]
            left = [b for b in left if b not in near]
            todo += near
    return count


class Sight:
    """What a player sees of the bomb: which color every ray hits first."""

    def __init__(self, objects):
        v, f, self.names = [], [], []
        for o in objects:
            f += [tuple(i + len(v) for i in p.vertices) for p in o.data.polygons]
            v += world_points(o)
            self.names += ["light"] * len(o.data.polygons) if o.data.name == "bomb_glow" else face_colors(o.data)
        self.tree = BVHTree.FromPolygons(v, f)

    def shares(self, eye, middle=(0, 0, 0.5), reach=1.15, n=90):
        """The share of every color in the picture of the bomb, from one point."""
        eye, middle, count = Vector(eye), Vector(middle), {}
        view = (middle - eye).normalized()
        right = view.orthogonal().normalized()
        up = right.cross(view)
        for i in range(n):
            for k in range(n):
                p = middle + right * ((i + 0.5) / n * 2 - 1) * reach + up * ((k + 0.5) / n * 2 - 1) * reach
                hit = self.tree.ray_cast(eye, (p - eye).normalized())[2]
                if hit is not None:
                    count[self.names[hit]] = count.get(self.names[hit], 0) + 1
        total = sum(count.values())
        return {c: a / total for c, a in count.items()}


class InGame:
    """The bomb as it lies in the game, and the measurements that belong to it."""

    def verify(self, objects, r):
        mesh = {o.data.name.removeprefix("bomb_"): o for o in objects}
        if set(mesh) != set(MOST):
            r.error(f"The export has the meshes {sorted(mesh)}")
            return
        part, rows = {k: shells(o) for k, o in mesh.items()}, []
        for k, o in mesh.items():
            pts = np.array([p for s in part[k] for p in s.v])
            low, high, origin = pts.min(0), pts.max(0), Vector(o.matrix_basis.translation)
            count, colors = sum(len(p.vertices) - 2 for p in o.data.polygons), sorted(set(map(str, face_colors(o.data))))
            rows.append((k, high - low, low[2], high[2], count, origin, len(part[k]), colors))
            print(f"oc> BOMB {k}: {' x '.join(f'{x:.3f}' for x in high - low)}, from {low[2]:.3f} to {high[2]:.3f} high, {count} triangles, "
                  f"origin {tuple(round(x, 3) for x in origin)}, {len(part[k])} shapes, {colors}")
            if count > MOST[k]:
                r.error(f"bomb_{k} has {count} triangles, the request allows {MOST[k]}")
            if origin.length > 0.0005:
                r.error(f"The origin of bomb_{k} is at {tuple(origin)}")
            if (k == "glow") != (colors == [LIGHT]):
                r.error(f"bomb_{k} has the colors {colors}")
            if k == "body":
                if (np.abs(high - low - (1.8, 1.2, 0.9)) > (0.05, 0.06, 0.05)).any():
                    r.error(f"bomb_body is {(high - low).round(3)} studs, the request says about 1.8 x 1.2 x 0.9")
                if np.abs((high + low)[:2] / 2).max() > 0.02:
                    r.error(f"bomb_body has its middle at {((high + low) / 2).round(3)}, not above the origin")
        # the bottom: flat at height 0, and wide enough to stand on
        body = mesh["body"]
        pts = [body.matrix_basis @ v.co for v in body.data.vertices]
        flat = [p for p in body.data.polygons if all(abs(pts[i].z) < 0.0005 for i in p.vertices)]
        area = sum(p.area for p in flat)
        if min(p.z for p in pts) < -0.0005 or area < 1.0:
            r.error(f"The bottom of the body is not flat at height 0: {area:.2f} square studs")
        if abs(rows[[k for k, *_ in rows].index("glow")][3] - 1.1) > 0.03:
            r.error("The top of the light is not at about 1.1")
        if bodies(part["body"]) != 1:
            r.error(f"bomb_body falls apart into {bodies(part['body'])} loose bodies")
        loose = [s for s in part["glow"] if not any(s.touches(b) for b in part["body"])]
        if loose:
            r.error(f"{len(loose)} light parts are not attached to the body")
        for k in part:
            if len({frozenset(tuple(round(x, 3) for x in p) for p in s.v) for s in part[k]}) != len(part[k]):
                r.error(f"bomb_{k}: the same shape is there twice")
        # colors from above, and the light from every direction
        sight = Sight(objects)
        above = {"straight from above": sight.shares((0, 0, 200), n=160), "from the eyes of a player on top of it": sight.shares((0, 0, HIGH), n=160),
                 "beside it, looking down": sight.shares((-0.9, -1.3, HIGH), n=160)}
        for label, a in above.items():
            print(f"oc> BOMB {label}: " + ", ".join(f"{c} {x:.0%}" for c, x in sorted(a.items(), key=lambda i: -i[1])))
        if above["straight from above"]["Bomb"] < ORANGE:
            r.error(f"Seen from above only {above['straight from above']['Bomb']:.1%} is orange, it must be {ORANGE:.0%}")
        light = []
        for label, away, z in (("eye height, 3 studs", 3, HIGH), ("eye height, 20 studs", 20, HIGH), ("0.5 high, 3 studs", 3, LOW), ("0.5 high, 20 studs", 20, LOW)):
            seen = {a: sight.shares((away * math.sin(math.radians(a)), -away * math.cos(math.radians(a)), z), n=80).get("light", 0) for a in range(0, 360, 10)}
            worst = min(seen, key=seen.get)
            light.append((label, sum(x > 0 for x in seen.values()) / len(seen), seen[worst], worst, sum(seen.values()) / len(seen)))
            print(f"oc> BOMB light from {label}: visible from {light[-1][1]:.0%} of 36 directions, at least {seen[worst]:.1%} of the picture of the bomb (at {worst}), {light[-1][4]:.1%} on average")
            if seen[worst] < 0.01:
                r.error(f"From {label} at {worst} degrees the light is only {seen[worst]:.1%} of the picture of the bomb")
        # nothing that glows in the file itself
        data = (HERE.parent / "bomb.glb").read_bytes()
        mats = json.loads(data[20:20 + struct.unpack("<I", data[12:16])[0]])["materials"]
        plain = len(mats) == 1 and mats[0]["name"] == "bomb_Palette" and not any(mats[0].get("emissiveFactor", [0])) and "emissiveTexture" not in mats[0] \
            and mats[0]["pbrMetallicRoughness"].get("baseColorFactor", [1, 1, 1, 1]) == [1, 1, 1, 1]
        if not plain:
            r.error(f"The export has more than the plain palette material: {mats}")
        print(f"oc> BOMB flat bottom {area:.2f} square studs, materials in the file: {json.dumps(mats)}")
        r.facts["game"] = rows, area, above, light

    def report(self, facts):
        if "game" not in facts:
            return []
        rows, area, above, light = facts["game"]
        colors = ("Bomb", "Ink", "Graphite", "Gunmetal", "Gunmetal Light", "light")
        return ["", "## Measured per mesh", "", "On the exported file, opened again.", "",
                "| Mesh | Size (studs) | Height | Triangles | At most | Origin | Colors |", "|---|---|---|---|---|---|---|",
                *(f"| `bomb_{k}` | {' × '.join(f'{x:.2f}' for x in s)} | {a:.2f} to {b:.2f} | {n} | {MOST[k]} | {', '.join(f'{x:g}' for x in o)} | {', '.join(c)} |"
                  for k, s, a, b, n, o, _, c in rows), "",
                f"The body is one connected whole, and every light part is attached to it. Its bottom is flat at height 0, over {area:.2f} square studs.", "",
                "## Colors in sight", "", "The share of each color in the picture of the bomb. \"Light\" is `bomb_glow`.", "",
                "| | " + " | ".join(c.capitalize() if c == "light" else c for c in colors) + " |", "|---|" + "---|" * len(colors),
                *(f"| {label.capitalize()} | " + " | ".join(f"{a.get(c, 0):.0%}" for c in colors) + " |" for label, a in above.items()), "",
                "## The light from all around", "", "Every 10 degrees around the bomb. 0 is the front, and 90 the side with the handle.", "",
                "| From | Directions with light in sight | Least share of the picture of the bomb | On average |", "|---|---|---|---|",
                *(f"| {label} | {share:.0%} | {least:.1%}, at {at} degrees | {mean:.1%} |" for label, share, least, at, mean in light)]

    # --- pictures ---
    @staticmethod
    def load(path):
        old = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(MODELS / path))
        bpy.context.view_layer.update()
        out = {}
        for o in set(bpy.data.objects) - old:
            if o.type == "MESH":
                out[o] = o.matrix_world.copy()
            o.hide_render = True
        for o in out:
            o.parent = None
        return out

    def pictures(self, s):
        old, out = set(bpy.data.objects), []
        home = s.floor.location.copy()
        s.floor.location = (0, 0, -50)
        floors = {c: s._helper(f"oc_floor_{c}", [box((600, 600, 0.1), color=c)], (0, 0, -0.052)) for c in ("Stone", "Sand", "Mist", "Graphite")}
        surge = self.load("surge/surge.glb")

        def ground(color):
            for c, o in floors.items():
                o.hide_render = c != color

        def show(group, at=None, turn=0):
            for o, m in group.items():
                o.hide_render = at is None
                o.matrix_basis = Matrix.Translation(at or (0, 0, 0)) @ Matrix.Rotation(math.radians(turn), 4, "Z") @ m

        def light(on):
            s.lamp.data.materials[0] = s.lit[on]

        def pixels(at, target, k):
            """The middle of a screen of 1080 pixels high, every pixel k times enlarged."""
            w, h = W // k, H // k
            big = s.eye(at, target, 1920, 1080)
            y, x = (1080 - h) // 2, (1920 - w) // 2
            return big[y:y + h, x:x + w].repeat(k, 0).repeat(k, 1)

        def gray(picture):
            """Only the brightness."""
            x = picture / 255
            x = np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4) @ np.array((0.2126, 0.7152, 0.0722))
            x = np.where(x <= 0.0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - 0.055)
            return (x[..., None].repeat(3, 2) * 255).round().clip(0, 255).astype(np.uint8)

        state = {True: "ON", False: "OFF"}
        around = lambda angle, away, z: (away * math.sin(math.radians(angle)), -away * math.cos(math.radians(angle)), z)
        middle = Vector((0, 0, 0.5))

        # 1. beside a player, from a standing player's eyes
        ground("Stone")
        for on in (True, False):
            light(on)
            for far in (3, 6, 20, 60):
                show(surge, (1.9, 0.9, 0) if far > 3 else (1.7, 0.9, 0), -20)
                aim = (0.6, 0, 0.9) if far == 3 else (0.7, 0, 1.6) if far == 6 else (0.8, 0, 2)
                out.append((f"LIGHT {state[on]}, FROM {far} STUDS, what a player sees", s.eye(around(-25, far, HIGH), aim, W, H)))
        for on in (True, False):
            light(on)
            for far, k in ((20, 4), (60, 10)):
                out.append((f"LIGHT {state[on]}, FROM {far} STUDS, the pixels of a 1080p screen, {k}x", pixels(around(-25, far, HIGH), (0.6, 0, 1.0), k)))
        show(surge)

        # 2. from above
        for on in (True, False):
            light(on)
            out.append((f"LIGHT {state[on]}, STRAIGHT FROM ABOVE", s.eye((0, -0.001, HIGH), (0, 0, 0.4), W, H, 30)))
            out.append((f"LIGHT {state[on]}, STANDING BESIDE IT, LOOKING DOWN", s.eye((-0.9, -1.3, HIGH), (0, 0, 0.4), W, H, 38)))

        # 3. from the ground
        light(True)
        for label, a in (("FRONT", 0), ("HANDLE SIDE", 90), ("BACK", 180), ("SIDE WITHOUT HANDLE", 270), ("ANGLED 45", 45), ("ANGLED 135", 135), ("ANGLED 225", 225), ("ANGLED 315", 315)):
            out.append((f"0.5 HIGH, 3 STUDS: {label}", s.eye(around(a, 3, LOW), middle, W, H, 32)))

        # 4. brightness only, on light and dark floors
        for c in floors:
            ground(c)
            for on in (True, False):
                light(on)
                for far, k in ((20, 6), (60, 15)):
                    out.append((f"GRAY, {c.upper()} FLOOR, LIGHT {state[on]}, FROM {far} STUDS, {k}x", gray(pixels(around(-35, far, HIGH), middle, k))))
        light(True)
        for c in floors:
            ground(c)
            out.append((f"IN COLOR, {c.upper()} FLOOR, FROM 20 STUDS, 6x", pixels(around(-35, 20, HIGH), middle, 6)))

        # 5. next to what it may not look like
        ground("Stone")
        others = [(self.load("orb/orb.glb"), 1.95, -2.16), (self.load("strobe_canister/strobe_canister.glb"), 3.35, None), (self.load("vapor_canister/vapor_canister.glb"), 4.3, None)]
        points = [p for o in s.visible for p in world_points(o)]
        for group, x, z in others:
            if z is None:                        # their origin is in the hand
                z = -min((m @ v.co).z for o, m in group.items() for v in o.data.vertices)
            show({o: m for o, m in group.items() if "base" not in o.name}, (x, 0, z))
            points += [o.matrix_basis @ v.co for o in group if "base" not in o.name for v in o.data.vertices]
        for o in {o for group, _, _ in others for o in group if "glow" in o.name.lower()}:
            o.data.materials.clear()
            o.data.materials.append(s.lit[True])
        for label, view in (("FROM THE FRONT", (0, -1, 0.12)), ("FROM ABOVE", (0, -0.75, 1))):
            out.append((f"BOMB, ORB, STROBE AND VAPOR, same scale, {label}", s.fit(view, W, H, points, margin=1.05)))
        layer = bpy.context.view_layer
        ground(None)
        layer.material_override = s.black
        for label, view in (("FROM THE FRONT", (0, -1, 0.001)), ("ANGLED", (-0.5, -1, 0.5))):
            out.append((f"OUTLINES, same scale, {label}", s.fit(view, W, H, points, margin=1.05, background=(255, 255, 255))))
        layer.material_override = None

        for o in set(bpy.data.objects) - old:
            bpy.data.objects.remove(o)
        s.floor.location = home
        return out, 4


CX = -0.155                                      # the middle of the case. The handle takes the rest of the width

MODEL = Model(
    name="bomb",
    kind="effect",
    size=(1.8, 1.2, 1.1),
    max_triangles=1800,
    colors=["Ink", "Graphite", "Gunmetal", "Cream"],
    allow_reserved=("Bomb",),                    # the request: this is the gameplay object itself
    origin="bottom center",
    request="Blender/requests/017-bomb.md",
    game=InGame(),
    closeups=[
        Closeup("capacitors and light", at=(CX, 0, 0.8), size=1.2, view=(-0.6, -1, 0.7)),
        Closeup("capacitors and light from behind", at=(CX, 0, 0.8), size=1.2, view=(0.5, 1, 0.6)),
        Closeup("the first cable", at=(CX - 0.45, -0.05, 0.62), size=0.75, view=(-0.8, -1, 0.7)),
        Closeup("the second cable", at=(CX + 0.45, 0.05, 0.62), size=0.75, view=(0.8, 1, 0.7)),
        Closeup("handle", at=(0.68, 0, 0.35), size=0.95, view=(1, -0.7, 0.8)),
        Closeup("a light window in a stripe", at=(CX - 0.1, -0.6, 0.28), size=0.9, view=(-0.35, -1, 0.35)),
    ],
    notes=[
        f"**Color:** `bomb_glow` has the palette color {LIGHT} in the file. On the sheets it is white and glowing when on, and Graphite when off.",
        f"**The light** has its middle at ({CX}, 0) in Blender, so above the middle of the case and not above the origin: the handle takes up the rest of the width.",
        "**The handle** is on the +X side. The middle of its bar is at (0.813, 0, 0.385), it is 0.17 thick, and there are about 0.17 studs for fingers between bar and case.",
    ],
    known_problems=[
        "On a floor as dark as Graphite, with the light off and without color, the capacitors, the light and the handle fade into the floor from 60 studs. The case with its stripes stays clear.",
    ],
    rounds=5,
)


def build(m):
    body, glow = m.part("body"), m.part("glow")
    ring = lambda z, w, d, k: sec(z, w, d, x=CX, c=k / min(w, d))

    # 1. the case: a low tub with cut corners, a step, and a deck with a wide bevel
    half, deep, cut = 0.72, 0.575, 0.21
    rows = [(0.04, 0.03), (0.08, 0), (0.33, 0), (0.365, 0.045), (0.41, 0.045), (0.50, 0.14)]     # height, and how far inside the outer wall
    case = lambda out, up, start: loft([ring(z + (up if i > 2 else 0) if i else start, half - a + out, deep - a + out, cut - a * 0.3) for i, (z, a) in enumerate(rows)], "Bomb")
    body.add(loft([ring(0, 0.655, 0.51, 0.18), ring(0.07, 0.655, 0.51, 0.18)], "Graphite"))
    # a sunk service panel on each long side, beside the stripe. No dark slots: next to the light they look like a grille, or like digits
    w, h, k = 0.145, 0.078, 0.035
    hatch = prism([(-w + k, -h), (w - k, -h), (w, -h + k), (w, h - k), (w - k, h), (-w + k, h), (-w, h - k), (-w, -h + k)], 0.08, "Y", at=(-0.33, -deep, 0.205), color="Bomb")
    body.add(case(0, 0, 0.04).cut(Group(hatch, hatch.copy().rotate(z=180)).move(CX)))
    # two wide diagonal stripes, that together cross all four sides
    wide, off, proud = 0.22, 0.30, 0.025
    for way in (1, -1):
        slab = box((wide, 4, 3), at=(CX + off * way, -off * way, 0.5), color="Ink", rot=(0, 0, -45))
        body.add(case(proud, proud, 0.02).paint("Ink")._boolean(slab, "INTERSECT"))

    # 2. the capacitors, packed around the light: a square foot, a sleeve with a groove, and a mark down one side
    top, r = 0.50, 0.165
    def capacitor(x, y, high, bulge=0.0, lean=(0, 0), mark=0):
        p = [(r - 0.03, 0.02), (r - 0.03, 0.09), (r, 0.115), (r, high - 0.045), (r - 0.045, high)]
        c = ["Ink", "Gunmetal", "Gunmetal", "Gunmetal Light"]
        if bulge:
            p, c = p + [(r - 0.10, high + bulge)], c + ["Gunmetal"]
        can = lathe(p, 10, colors=c).paint("Gunmetal", lambda at, n: n.z > 0.99)
        strip = box((0.085, 0.05, high - 0.15), at=(0, -r * 0.951, 0.105 + (high - 0.15) / 2), color="Graphite")
        foot = loft([sec(-0.05, 0.150, 0.150, c=0.3), sec(0.06, 0.150, 0.150, c=0.3)], "Ink")
        return Group(foot, Group(can, strip.rotate(z=mark)).rotate(x=lean[0], y=lean[1])).move(CX + x, y, top)
    px, py = 0.24, 0.185
    body.add(capacitor(-px, -py, 0.37, mark=0))
    body.add(capacitor(px, -py, 0.335, bulge=0.035, mark=36))
    body.add(capacitor(px, py, 0.37, mark=108))
    body.add(capacitor(-px, py, 0.36, lean=(-6, -7), mark=-108))

    # 3. the light, and its socket
    body.add(lathe([(0.12, 0.45), (0.12, 0.76), (0.245, 0.84), (0.265, 0.865), (0.265, 0.91), (0.22, 0.91)], 8, at=(CX, 0, 0),
                   colors=["Ink", "Ink", "Ink", "Graphite", "Gunmetal Light"]).paint("Ink", lambda _, n: n.z > 0.99))
    glow.add(lathe([(0.20, 0.87), (0.215, 0.93), (0.215, 0.99), (0.17, 1.06), (0.09, 1.10)], 8, color=LIGHT, at=(CX, 0, 0)))
    # upright windows: wide ones look like the headlights of a car
    for side, x, y in (("front", 0, -deep), ("back", 0, deep), ("left", -half, -0.13), ("right", half, 0.13)):
        window = loft([sec(-0.04, 0.065, 0.10, c=0.45), sec(proud + 0.002, 0.065, 0.10, c=0.45), sec(proud + 0.02, 0.048, 0.083, c=0.45)], LIGHT)
        glow.add(window.rotate(x=90).face(side).move(CX + x, y, 0.20))

    # 4. two fat cables, that bend from the capacitors back into the case. They follow the stripes, so the orange stays open
    for way in (1, -1):
        start, end = Vector((CX - px * way, py * way, 0)), Vector((CX - 0.555 * way, 0.045 * way, 0))
        a, b, c = (start.lerp(end, far) + Vector((0, 0, z)) for far, z in ((0.33, 0.74), (0.97, 0.85), (1, 0.44)))
        body.add(pipe([a.lerp(b, t).lerp(b.lerp(c, t), t) for t in (i / 5 for i in range(6))], 0.058, "Graphite", 6))
        out = (b - a).normalized()
        body.add(cylinder(0.084, 0.10, at=a + out * 0.055, color="Graphite", sides=8, axis=tuple(out)))
        body.add(cylinder(0.096, 0.16, at=(c.x, c.y, 0.515), color="Gunmetal", sides=8, bevel=0.022, edge="Gunmetal Light"))
    # 5. the handle: a thick bar between two brackets
    grip, y = 0.813, 0.26
    for way in (1, -1):
        body.add(prism([(0.52, 0.17), (0.52, 0.43), (0.62, 0.455), (0.80, 0.455), (0.80, 0.31), (0.66, 0.24)], 0.11, "Y", at=(0, y * way, 0), color="Gunmetal", bevel=0.022, edge="Gunmetal Light"))
    body.add(cylinder(0.092, 0.66, at=(grip, 0, 0.385), color="Graphite", sides=8, axis="Y", bevel=0.025))


if __name__ == "__main__":
    run(MODEL, build)
