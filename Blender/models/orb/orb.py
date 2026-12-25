"""orb: a floating processor core in an open cage, above a socket on the ground. Capturing it gives an Overclock point."""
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
from mathutils import Euler, Matrix, Vector
from mathutils.bvhtree import BVHTree
from oc import *
from oc import render
from oc.body import loft, place, sec
from oc.check import Piece, face_colors

HERE = Path(__file__).resolve()
MODELS = Path(os.environ.get("OC_TOOLS") or HERE.parents[2] / "tools").resolve().parent / "models"

LIGHT = "Cream"                                  # the light parts in the export. The game colors them GREEN
GREEN = "78FFAA"
CENTER = Vector((0, 0, 3))                       # of the core, the light and the cage
BARS = 4                                         # upright bars of the cage
FREE = 0.5                                       # least share of the best window that a player sees, wherever core and cage are in their turn
ROOM = 0.04                                      # least air between core and cage in every position
MOST = {"core": 500, "glow": 250, "cage": 600, "base": 350}
WANT = {"core": (0.8, 0.8, 0.8), "glow": (0.8, 0.8, 0.8), "cage": (1.5, 1.5, 1.5), "base": (1.7, 1.7, 0.2)}
W, H = 720, 480


# --- green light, only in the pictures ---------------------------------------------
_light_up = render.Studio._light_up


def light_up(self, on):
    """The light parts are green on the sheets. clean() calls this with on=False before the export."""
    _light_up(self, on)
    for o in self.visible:
        if o.name != "orb_glow":
            continue
        if on:
            self.plain = o.data.materials[0]
            mat = bpy.data.materials.new("oc_green")
            mat.use_nodes = True
            bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
            rgb = [(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in (int(GREEN[i:i + 2], 16) / 255 for i in (0, 2, 4))]
            bsdf.inputs["Base Color"].default_value = (*(x * 0.45 for x in rgb), 1)
            bsdf.inputs["Roughness"].default_value = 1
            bsdf.inputs["Emission Color"].default_value = (*rgb, 1)
            bsdf.inputs["Emission Strength"].default_value = 0.6
            o.data.materials[0] = mat
        else:
            o.data.materials[0] = self.plain
            bpy.data.materials.remove(bpy.data.materials["oc_green"])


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


class InGame:
    """The orb as it stands in the game, and the measurements that belong to it."""

    def verify(self, objects, r):
        mesh = {o.data.name.removeprefix("orb_"): o for o in objects}
        if set(mesh) != set(MOST):
            r.error(f"The export has the meshes {sorted(mesh)}")
            return
        part, rows = {k: shells(o) for k, o in mesh.items()}, []
        for k, o in mesh.items():
            pts = np.array([p for s in part[k] for p in s.v])
            size, count = pts.max(0) - pts.min(0), sum(len(p.vertices) - 2 for p in o.data.polygons)
            origin = Vector(o.matrix_basis.translation)
            off = np.abs((pts.max(0) + pts.min(0)) / 2 - np.array(origin))
            colors = sorted(set(map(str, face_colors(o.data))))
            rows.append((k, size, count, origin, len(part[k]), bodies(part[k]) if k != "glow" else 0, colors))
            if count > MOST[k]:
                r.error(f"orb_{k} has {count} triangles, the request allows {MOST[k]}")
            if (origin - (Vector() if k == "base" else CENTER)).length > 0.001:
                r.error(f"The origin of orb_{k} is at {tuple(origin)}")
            if (off[:2] > 0.03).any() or (off[2] > 0.03 and k != "base"):
                r.error(f"The origin of orb_{k} is {off.round(3)} from the middle of the mesh")
            if (np.abs(size - WANT[k]) > (0.03 if k == "cage" else 0.1)).any():
                r.error(f"orb_{k} is {size.round(2)} studs, the request says about {WANT[k]}")
            if k != "glow" and rows[-1][5] != 1:
                r.error(f"orb_{k} falls apart into {rows[-1][5]} loose bodies")
            if (k == "glow") != (colors == [LIGHT]):
                r.error(f"orb_{k} has the colors {colors}")
            same = {frozenset(tuple(round(x, 3) for x in p) for p in s.v) for s in part[k]}
            if len(same) != len(part[k]):
                r.error(f"orb_{k}: the same shape is there twice")
        if abs(min(p.z for s in part["base"] for p in s.v)) > 0.001:
            r.error("The bottom of the base is not at height 0")
        loose = [s for s in part["glow"] if not any(s.touches(c) for c in part["core"])]
        if loose:
            r.error(f"{len(loose)} light parts are not attached to the core")
        sides = {max(range(3), key=lambda i: abs(d[i])) * 2 + (max(d, key=abs) > 0) for d in (s.center - CENTER for s in part["glow"])}
        if len(sides) != 6:
            r.error(f"Only {len(sides)} of the six sides of the core have a light part")
        # the farthest point of a flat face is a corner, but the nearest one can lie anywhere on it
        far = {k: max((p - CENTER).length for s in part[k] for p in s.v) for k in ("core", "glow")}
        near = min(s.tree.find_nearest(CENTER)[3] for s in part["cage"])
        room = near - max(far.values())
        if room < ROOM or any(s.contains(CENTER) for s in part["cage"]):
            r.error(f"Only {room:.4f} studs between core and cage when they turn, at least {ROOM}")
        # how much of the light a player sees past the bars
        view = self.sight(part)
        for away, (least, at, middle) in view.items():
            print(f"oc> ORB from {away} studs the best window is at least {least:.0%} free (cage {at[0]}, core {at[1]}), {middle:.0%} on average")
            if least < FREE:
                r.error(f"From {away} studs only {least:.0%} of the best window is free, with the cage at {at[0]} and the core at {at[1]} degrees")
        # nothing green in the file itself
        data = (HERE.parent / "orb.glb").read_bytes()
        doc = json.loads(data[20:20 + struct.unpack("<I", data[12:16])[0]])
        mats = doc["materials"]
        plain = len(mats) == 1 and mats[0]["name"] == "orb_Palette" and not any(mats[0].get("emissiveFactor", [0])) and "emissiveTexture" not in mats[0] \
            and mats[0]["pbrMetallicRoughness"].get("baseColorFactor", [1, 1, 1, 1]) == [1, 1, 1, 1]
        if not plain:
            r.error(f"The export has more than the plain palette material: {mats}")
        r.facts["game"] = rows, far, near, room, view
        for k, size, count, origin, n, one, colors in rows:
            print(f"oc> ORB {k}: {' x '.join(f'{x:.3f}' for x in size)}, {count} triangles, origin {tuple(round(x, 3) for x in origin)}, {n} shapes, {colors}")
        print(f"oc> ORB core reaches {far['core']:.4f}, light {far['glow']:.4f}, cage from {near:.4f}, room {room:.4f}")
        print(f"oc> ORB materials in the file: {json.dumps(mats)}")

    def report(self, facts):
        if "game" not in facts:
            return []
        rows, far, near, room, view = facts["game"]
        return ["", "## Measured per mesh", "", "On the exported file, opened again.", "",
                "| Mesh | Size (studs) | Triangles | At most | Origin | Colors |", "|---|---|---|---|---|---|",
                *(f"| `orb_{k}` | {' × '.join(f'{x:.2f}' for x in s)} | {n} | {MOST[k]} | {', '.join(f'{x:g}' for x in o)} | {', '.join(c)} |" for k, s, n, o, _, _, c in rows), "",
                "Core, cage and base each hold together by themselves, and every light part is attached to the core.", "",
                "## Room to turn", "",
                f"From their shared center the core reaches {far['core']:.3f} and its light {far['glow']:.3f} studs. The nearest point of the cage, also on its faces and edges, "
                f"lies at {near:.3f}. That leaves **{room:.3f} studs** in every position, also tilted. At least {ROOM} is needed.", "",
                "## The light behind the bars", "",
                "Seen from the eye height of a player, with both upright, for every 5 degrees of the cage and of the core. The best window is the one with the largest free share.", "",
                "| From | Free share of the best window, worst position | On average |", "|---|---|---|",
                *(f"| {a} studs | {least:.0%}, cage at {at[0]} and core at {at[1]} degrees | {middle:.0%} |" for a, (least, at, middle) in view.items())]

    @staticmethod
    def sight(part):
        """For every turn of cage and core: the free share of the window that shows best, from the eye height of a player."""
        def tree(*names):
            v, f = [], []
            for s in (s for n in names for s in part[n]):
                f += [tuple(i + len(v) for i in g) for g in s.f]
                v += s.v
            return BVHTree.FromPolygons([p - CENTER for p in v], f)
        cage, core, out = tree("cage"), tree("core", "glow"), {}
        spots = [(k * 0.08, n * 0.08) for k in range(-2, 3) for n in range(-2, 3)]
        plates = [(n, [n * 0.41 + n.yzx * a + n.zxy * b for a, b in spots]) for n in (Vector(d) for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))]
        spin = lambda a: Matrix.Rotation(math.radians(a), 3, "Z")
        for away in (3, 8, 20):
            eye, found = Vector((0, -away, render.EYE - CENTER.z)), {}
            for b in range(0, 90, 5):
                near, windows = spin(-b) @ eye, []
                for n, points in plates:
                    if (near - n * 0.41).normalized().dot(n) > 0.3:      # turned towards the player
                        windows.append([spin(b) @ p for p in points if core.ray_cast(p, (near - p).normalized())[0] is None])
                for a in range(0, 360 // BARS, 5):
                    back = spin(-a)
                    found[a, b] = max(sum(cage.ray_cast(back @ p, (back @ (eye - p)).normalized())[0] is None for p in w) / len(spots) for w in windows)
            worst = min(found, key=found.get)
            out[away] = found[worst], worst, sum(found.values()) / len(found)
        return out

    # --- pictures ---
    def surge(self):
        old = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(MODELS / "surge" / "surge.glb"))
        bpy.context.view_layer.update()
        out = {}
        for o in set(bpy.data.objects) - old:
            if o.type == "MESH":
                out[o] = o.matrix_world.copy()
            else:
                o.hide_render = True
        for o in out:
            o.parent = None
        return out

    def pictures(self, s):
        old, out = set(bpy.data.objects), []
        find = {k: next(o for o in s.visible if o.name == f"orb_{k}") for k in MOST}
        rest = {k: o.matrix_basis.copy() for k, o in find.items()}
        floor = s.floor.location.copy()
        s.floor.location = (0, 0, -50)
        stone = s._helper("oc_stone", [box((600, 600, 0.1), color="Stone")], (0, 0, -0.06))
        surge = self.surge()

        def show(*parts, player=None):
            for k, o in find.items():
                o.hide_render = k not in parts
            for o, m in surge.items():
                o.hide_render = player is None
                o.matrix_basis = Matrix.Translation(player or (0, 0, 0)) @ m

        def turn(core=(0, 0, 0), cage=(0, 0, 0)):
            for k, t in (("core", core), ("glow", core), ("cage", cage)):
                find[k].matrix_basis = Matrix.Translation(CENTER) @ Euler([math.radians(a) for a in t]).to_matrix().to_4x4()

        def pixels(at, target, k):
            """The middle of a screen of 1080 pixels high, every pixel k times enlarged."""
            w, h = W // k, H // k
            big = s.eye(at, target, 1920, 1080)
            y, x = (1080 - h) // 2, (1920 - w) // 2
            return big[y:y + h, x:x + w].repeat(k, 0).repeat(k, 1)

        every, eye = tuple(MOST), render.EYE
        ball = lambda r: [CENTER + Vector(d) * r for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        close = lambda view, r: s.fit(view, W, H, ball(r), ortho=False, margin=1.0, fov=25)

        # 1. the core without its cage, and the cage without its core
        stone.hide_render = True
        show("core", "glow")
        for label, view in (("ONE SIDE", (0, -1, 0)), ("AN EDGE", (-1, -1, 0.05)), ("A CORNER", (-0.8, -1, 0.75)), ("FROM BELOW", (0.5, -1, -0.8))):
            out.append((f"CORE WITHOUT CAGE: {label}", close(view, 0.62)))
        show("cage")
        for label, view in (("FRONT", (0, -1, 0.1)), ("BACK", (0.3, 1, 0.3)), ("ANGLED", (0.7, -1, 0.6)), ("FROM ABOVE", (0, -0.02, 1))):
            out.append((f"CAGE WITHOUT CORE: {label}", close(view, 0.95)))

        # 2. turned against each other
        show("core", "glow", "cage")
        eye_level = lambda away, fov: s.eye((0, -away, eye), CENTER, W, H, fov)
        stone.hide_render = False
        for cage, core in ((0, 20), (15, 60), (30, 0), (45, 45), (60, 15), (75, 80)):
            turn((0, 0, core), (0, 0, cage))
            out.append((f"EYE HEIGHT, 5 STUDS: cage {cage}, core {core}", eye_level(5, 24)))
        for cage, core in ((0, 0), (0, 45)):
            turn((0, 0, core), (0, 0, cage))
            out.append((f"A BAR RIGHT IN FRONT: cage {cage}, core {core}", eye_level(5, 24)))
        stone.hide_render = True
        for label, core, cage in (("core tilted 35, cage 20", (35, 0, 20), (0, 0, 20)), ("core on its point, cage 35", (45, 35.26, 0), (0, 0, 35))):
            turn(core, cage)
            out.append((f"TURNED: {label}", close((-0.15, -1, 0.25), 0.95)))

        # 3. straight from above and from below
        turn((0, 0, 20), (0, 0, -25))
        out.append(("STRAIGHT FROM BELOW", close((0, -0.06, -1), 0.95)))
        out.append(("FROM BELOW", close((0.4, -1, -0.9), 0.95)))
        stone.hide_render = False
        show(*every)
        out.append(("STRAIGHT FROM ABOVE, 5 studs higher", s.eye(CENTER + Vector((0, -0.001, 5)), CENTER, W, H, 32)))
        out.append(("FROM A ROOF, 12 studs high", s.eye((-5, -7, 12), (0, 0, 2), W, H, 30)))

        # 4. as it stands in the game
        show(*every, player=(2.3, 0.3, 0))
        out.append(("IN THE GAME, FROM 8 STUDS, what a player sees", s.eye((0, -8, eye), (0.9, 0, 2.7), W, H)))
        out.append(("IN THE GAME, FROM 8 STUDS, enlarged", s.eye((-1, -8, eye), (0.9, 0, 2.6), W, H, 42)))
        show(*every)
        out.append(("AT 3 STUDS, about to press E", s.eye((-0.6, -3, eye), (0, 0, 2.6), W, H)))
        show(*every, player=(-2.3, -0.2, 0))
        out.append(("FROM THE OTHER SIDE, 8 studs", s.eye((1, 8, eye), (-0.9, 0, 2.6), W, H, 42)))

        # 5. the base alone, after a capture
        show("base")
        out.append(("BASE ALONE, FROM CLOSE BY", s.eye((-1.1, -1.7, 1.6), (0, 0, 0.05), W, H, 45)))
        out.append(("BASE ALONE, STRAIGHT FROM ABOVE", s.eye((0, -0.001, eye), (0, 0, 0.1), W, H, 28)))
        out.append(("BASE ALONE, 3 STUDS AWAY", s.eye((0, -3, eye), (0, 0, 0.1), W, H, 45)))
        out.append(("BASE ALONE, 5 STUDS AWAY", s.eye((-2, -4.6, eye), (0, 0, 0.1), W, H, 32)))
        show("base", player=(2.3, 0.3, 0))
        out.append(("BASE ALONE, FROM 15 STUDS, what a player sees", s.eye((0, -15, eye), (0.9, 0, 2.4), W, H)))
        out.append(("BASE ALONE, FROM 15 STUDS, enlarged", s.eye((0, -15, eye), (1, 0, 1.7), W, H, 22)))

        # 6. in front of the walls. Sand is the Quay, Sage is the Alley, Mist is the bluest wall of the map
        show(*every, player=(2.3, 0.3, 0))
        for c in ("Mist", "Sage", "Sand", "Cream"):
            wall = s._helper("oc_back", [box((400, 0.5, 12), base=(0, 0, 0), color=c)], (0, 5, 0))
            wall.hide_render = False
            for far, k in ((20, 3), (60, 8)):
                at, to = (0, -far, eye), (1.0, 0, 2.6)
                out.append((f"{c.upper()} WALL{' (the bluest there is)' if c == 'Mist' else ''}, FROM {far} STUDS, what a player sees", s.eye(at, to, W, H)))
                out.append((f"{c.upper()}, FROM {far} STUDS, the pixels of a 1080p screen, {k}x", pixels(at, to, k)))
            bpy.data.objects.remove(wall)

        for k, o in find.items():
            o.matrix_basis, o.hide_render = rest[k], False
        for o in set(bpy.data.objects) - old:
            bpy.data.objects.remove(o)
        s.floor.location = floor
        return out, 4


MODEL = Model(
    name="orb",
    kind="effect",
    size=(1.7, 1.7, 3.75),
    max_triangles=1700,
    colors=list(dict.fromkeys(("Ink", "Graphite", "Gunmetal", LIGHT.removesuffix(" Light")))),
    origin="bottom center",
    request="Blender/requests/016-orb.md",
    allow_floating=("core", "glow", "cage", "base"),     # they hang free from each other. InGame.verify measures that each holds together
    game=InGame(),
    closeups=[
        Closeup("core and cage", at=(0, 0, 3), size=1.7, view=(-0.4, -1, 0.3)),
        Closeup("core and cage from behind", at=(0, 0, 3), size=1.7, view=(0.7, 1, 0.5)),
        Closeup("the core through the cage", at=(0, 0, 3), size=1.0, view=(0.1, -1, 0.15)),
        Closeup("a clamp of the cage", at=(0, -0.46, 3.57), size=0.6, view=(0.6, -1, 0.5)),
        Closeup("the collar", at=(0, 0, 3.68), size=1.1, view=(0.4, -1, 0.9)),
        Closeup("base", at=(0, 0, 0.1), size=1.9, view=(-0.5, -1, 0.9)),
        Closeup("base from the side", at=(0, 0, 0.1), size=1.9, view=(0.6, -1, 0.25)),
        Closeup("a corner of the base", at=(-0.55, -0.55, 0.12), size=0.8, view=(-0.7, -1, 0.8)),
    ],
    notes=[
        f"**Color:** `orb_glow` has the palette color {LIGHT} in the file. On the sheets it is shown in `#{GREEN}`, as the main session colors it.",
        "**Turning:** `orb_core` and `orb_glow` always need the same position and turn. The cage may turn around the vertical axis as far as it likes.",
        "**Keep the cage upright.** Tilting it is safe, because nothing touches, but then its bars run slanted across the light, which looks like a prohibition sign. The core may tilt freely.",
    ],
    known_problems=[
        "The palette has no Blue, and the Quay has Sand walls. The sheet shows Sand for the Quay, Sage for the Alley, Cream, and Mist as the bluest wall of the map.",
    ],
    rounds=5,
)


def build(m):
    core, glow = m.part("core", origin=CENTER), m.part("glow", origin=CENTER)
    cage, base = m.part("cage", origin=CENTER), m.part("base")
    up = Matrix.Translation(CENTER)

    # 1. the core: a cube with cut edges, a sunk window on every side, and three pins on every edge
    half, cut = 0.385, 0.10                      # half the cube, the cut along its edges
    reach = 0.555                                # from the center to the end of a pin
    flat = lambda c, n: max(map(abs, n)) > 0.99
    body = box((2 * half,) * 3, color="Graphite", bevel=cut, edge="Ink")
    body.panel(flat, 0.038, 0.05, color="Ink", side="Ink")
    core.add(body.transform(up))
    for axis in "XYZ":                           # one bar through the whole core makes two pins
        for turn in (45, -45):
            for at in (-0.15, 0, 0.15):
                pin = box((2 * reach, 0.09, 0.07), at=(0, 0, at), color="Graphite").spin(turn, "Z")
                core.add(pin.spin({"X": 90, "Y": 90, "Z": 0}[axis], {"X": "Y", "Y": "X", "Z": "Z"}[axis]).transform(up))

    # 2. the light: one raised plate per window
    for side in ("front", "back", "left", "right", "top", "bottom"):
        plate = loft([sec(0.30, 0.226, 0.226, c=0.26), sec(0.408, 0.196, 0.196, c=0.26)], LIGHT)
        glow.add(plate.rotate(x=90).face(side).transform(up))

    # 3. the cage: upright bars that bend from the lower collar to the upper one, each with a clamp at both ends.
    # No clamp in the middle: that would sit right in front of a window, like the dot of a crosshair
    inner, thick, wide, chamfer = 0.640, 0.106, 0.12, 0.026        # from the center to the inside of a bar, and its own size
    start, bends = 26, 5                         # degrees from the axis to the end of a bar, and its straight pieces
    metal, edge = "Gunmetal", "Gunmetal Light"
    w, step = wide / 2, (180 - 2 * start) / bends
    k = 1 / math.cos(math.radians(step / 2))     # from the middle of a straight piece to its corner
    profile = [(inner * k, -w), ((inner + thick - chamfer) * k, -w), ((inner + thick) * k, -w + chamfer),
               ((inner + thick) * k, w - chamfer), ((inner + thick - chamfer) * k, w), (inner * k, w)]
    rings = []
    for i in range(bends + 1):
        a = math.radians(180 - start - step * i)
        rings.append([Vector((q, -d * math.sin(a), d * math.cos(a))) for d, q in profile])
    colors = (metal, edge, metal, edge, metal, metal)
    bar = loft(rings, lambda band, side: colors[side])
    clamp = box((0.18, 0.13, thick + 0.012), base=(0, 0, inner + 0.015), color=metal, taper=(0.86, 0.80)).paint(edge, "top")
    clamps = [clamp.copy().rotate(x=start + step / 2), clamp.copy().rotate(x=180 - start - step / 2)]
    cage.add(Group(bar, *clamps).radial(BARS).transform(up))
    collar = [(0.281, 0.645), (0.398, 0.645), (0.398, 0.717), (0.366, 0.75), (0.281, 0.75)]
    for flip in (False, True):
        ring = lathe(collar, 8, ring=True, colors=[metal, metal, edge, metal, metal])
        cage.add((ring.mirror("Z") if flip else ring).transform(up))

    # 4. the base: a socket with a deep, empty recess and a ring of contacts
    k = 0.26                                     # the cut corners
    ring = lambda z, r, k: sec(z, r, r, c=k / r)
    socket = loft([ring(0, 0.85, k), ring(0.105, 0.85, k), ring(0.145, 0.81, k - 0.016), ring(0.145, 0.635, 0.20), ring(0.056, 0.60, 0.20)],
                  [metal, edge, metal, "Graphite"])
    base.add(socket)
    for x in range(-2, 3):
        for y in range(-2, 3):
            if max(abs(x), abs(y)) == 2:
                base.add(box((0.10, 0.10, 0.07), base=(x * 0.21, y * 0.21, 0.02), color=edge))
    for i in range(4):                           # the clips that held it, popped open
        base.add(box((0.34, 0.20, 0.06), at=(0, -0.70, 0.155), color="Graphite", rot=(22, 0, 0)).rotate(z=90 * i))


if __name__ == "__main__":
    run(MODEL, build)
