"""ferry_plug: a giant USB plug that is a little ferry, docked on a roof. The metal end is the bow, the cable leaves at the stern."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from mathutils import Matrix, Vector

from oc import *
from oc.kit import Item, Kit, Show

ROOF = 16                                        # it stands on a roof this high
STANDS = [("", (0, 0, ROOF), 0)]
MIDDLE = (28, 75.55)                             # the place of the origin in the plan
# The buildings of the plan around it: x0, z0, x1, z1. What they hide in the pictures is hidden in the game too
PLAN = ((-4, 60, 14, 88), (14, 58, 56, 88), (28, 88, 56, 92), (68, 84, 130, 112), (28, 104, 68, 112), (96, -7, 130, 84), (14, 24, 84, 44), (14, 44, 56, 48),
        (32, 1, 66, 24), (66, 4, 84, 24), (-60, 74, -16, 88), (-60, 88, -28, 92), (-32, 24, 2, 48), (-60, 24, -16, 64), (-72, 104, -28, 112))

# Where players stand, seen from the origin, from pieces.md. The last one is not in its table: the west side of the same street
EYES = (("the start of the attackers", (11, 22)), ("Ferry, near the water", (18, 30)), ("Ferry, southeast", (3, 34)), ("Ferry, southwest", (48, 32)),
        ("Laundry, southeast of the yard", (-66, 4)), ("Laundry, east of the yard", (-66, -14)), ("Laundry, middle of the yard", (-56, -6)),
        ("Steps, near the square", (20, -49)), ("the square, southern part", (20, -58)), ("Steps, west side of the street", (24, -50)))


class Landmark(Kit):
    """A kit that shows its piece on the roofs of the plan, and its black outline from the eyes of players."""

    def examples(self, s):
        home = s.visible[0]
        rest, floor = home.matrix_basis.copy(), s.floor.location.z
        home.matrix_basis = Matrix.Translation((0, 0, ROOF))
        s.floor.location.z = -0.012
        parts = []
        for x0, z0, x1, z1 in PLAN:
            at, size = (MIDDLE[0] - (x0 + x1) / 2, (z0 + z1) / 2 - MIDDLE[1]), (x1 - x0, z1 - z0)
            parts += [box((*size, ROOF - 4), base=(*at, 0), color="Mist"), box((*size, 4), base=(*at, ROOF - 4), color="Cream")]
        town = s._helper("oc_town", parts, (0, 0, 0))
        plain, paint, gray = home.data.materials[0], town.data.materials[0], s._flat("oc_gray", (0.72, 0.72, 0.72))
        out = []

        def look(eye, aim, fov, w=900, h=700, sky=(191, 224, 242)):
            eye, aim = Vector(eye), Vector(aim)
            s._aim(eye - aim)
            s.sun.rotation_euler = Vector((-0.8, 0.75, 1.15)).to_track_quat("Z", "Y").to_euler()      # southeast, as in the game
            s.cam.location = eye
            s.cam.data.type, s.cam.data.sensor_fit, s.cam.data.angle = "PERSP", "VERTICAL", math.radians(fov)
            return s._render(w, h, sky)

        town.hide_render = False
        for one in self.show:
            s.floor.hide_render = False
            s.show_dummy(one.player)
            s.dummy.location.z = 0
            out.append((one.label.upper(), look(*one.eye, 70)))
        s.show_dummy()
        for label, p in EYES:
            eye, aim = Vector((*p, 4.5)), Vector((0, 1, ROOF + 9))
            fov = 2 * math.degrees(math.atan(9.6 / (aim - eye).length))
            s.floor.hide_render, town.hide_render = False, False
            out.append((f"from {label}, zoomed in".upper(), look(eye, aim, fov)))
            s.floor.hide_render = True
            home.data.materials[0], town.data.materials[0] = s.black, gray
            out.append((f"from {label}, black, as the roofs show it".upper(), look(eye, aim, fov, sky=(255, 255, 255))))
            town.hide_render = True
            out.append((f"from {label}, black, whole".upper(), look(eye, aim, fov, sky=(255, 255, 255))))
            home.data.materials[0], town.data.materials[0] = plain, paint
        bpy.data.objects.remove(town)
        home.matrix_basis, s.floor.location.z = rest, floor
        return out, 3


MODEL = Model(
    name="ferry_plug",
    kind="landmark",
    size=None,
    max_triangles=0,
    colors=["Mist", "Graphite", "Gunmetal", "Cream", "Teal", "Ink"],
    request="Blender/requests/014-ferry-post-office.md",
    origin="custom",
    kit=Landmark([Item("", (-10.3, -6.95, 0, 10.3, 6.95, 16), 7000, out=0)], together=True, show=[
        Show("a player's view from the start of the attackers", STANDS, player=(14, 17, 0), eye=((11, 22, 4.5), (2, 5, 22))),
        Show("a player's view from Ferry, near the water", STANDS, player=(15, 18, 0), eye=((18, 30, 4.5), (0, 0, 17))),
        Show("a player's view from Laundry", STANDS, player=(-46, -1, 0), eye=((-66, 4, 4.5), (0, 0, 15))),
    ]),
    closeups=[
        Closeup("the bow from below, as from the start", at=(6, 3.5, 11.5), size=11, piece="", view=(0.4, 1, -0.95)),
        Closeup("the mouth of the plug", at=(8, 3.2, 11.5), size=9, piece="", view=(1, 0.75, 0.05)),
        Closeup("the ship from the south", at=(-1, 2.5, 12.5), size=11, piece="", view=(-0.25, 1, 0.25)),
        Closeup("wheelhouse, funnel and deck", at=(-0.5, 2, 14.2), size=10, piece="", view=(0.7, 0.9, 0.7)),
        Closeup("sleeve and cable", at=(-7, 2.5, 11.5), size=9, piece="", view=(-1, 0.5, 0.2)),
        Closeup("the port, from the northwest", at=(1, 0, 5), size=16, piece="", view=(0.6, -1, 0.3)),
    ],
    known_problems=[
        "From Steps near the square (20, -49) and the southern square (20, -58) the building in between leaves only the last part of the metal end. In color the two square holes in its underside show from Steps, in black it is only a square block. A few studs further west in the same street (24, -50) the metal end and the thick part both show, and it is clearly a plug.",
        "From Laundry the ship points away. In black there is a wide body with a funnel and a cable that arches out of it, but no metal end. Turned by 24 to 30 degrees a corner of it shows there, but then the attackers lose most of the thick part and the cable, so the start won.",
        "From the start of the attackers one of the two square holes in the underside shows, the other lies behind the roof edge.",
    ],
    notes=[
        "The bow points to (0.99, 0.14), so 8 degrees toward the start of the attackers. The two square holes are in the top and in the underside of the metal end, because players look up at it.",
        "The pictures use the buildings of Docs/maps/boardwalk.json, 16 high, without the ridges that stand on them.",
    ],
    rounds=4,
)


def smooth(points, steps=3):
    """A rounder line through the same points."""
    p = [Vector(q) for q in points]
    p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(steps):
            t = i / steps
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return out + [p[-2]]


def build(m):
    # --- measurements. The ship is built along X with its bow to +X, and turned and moved at the end ---
    turn, place = 8, (0.4, 2.3, 0)
    mid = 11.5                                   # height of the middle of the plug
    long, wide, high = 8.4, 7.2, 4.5             # the thick part
    out, metal_w, metal_h, wall = 5.4, 4.7, 2.3, 0.24    # the metal end: how far it sticks out, and the thickness of its sheet
    sleeve = 2.4
    deck, keel = mid + high / 2, mid - high / 2
    bow, stern = long / 2, -long / 2

    ship = []

    # --- 1. the metal end: a flat box of thick sheet metal, open at the front, with two square holes ---
    metal = box((out + 0.5, metal_w, metal_h), (bow + out / 2 - 0.25, 0, mid), "Mist", 0.12, "Mist Light")
    metal.panel("right", wall, 2.6, "Ink", "Mist Dark")
    hx, hole = bow + out * 0.52, 1.25
    for y in (-1, 1):
        for z in (-1, 1):
            metal.cut(box((hole, hole, 0.36), (hx, y * 0.95, mid + z * metal_h / 2), "Ink"))
    ship.append(metal)
    ship.append(box((2.4, metal_w - 2 * wall - 0.5, 0.62), (bow + out - 1.55, 0, mid + 0.36), "Cream Light", 0.06))      # the tongue with its contacts
    for i in range(4):
        ship.append(box((1.5, 0.42, 0.1), (bow + out - 1.35, (i - 1.5) * 0.85, mid + 0.03), "Gunmetal"))

    # --- 2. the thick part ---
    k, w, h = 0.62, wide / 2, high / 2
    hull = prism([(-w + k, -h), (w - k, -h), (w, -h + k), (w, h - k), (w - k, h), (-w + k, h), (-w, h - k), (-w, -h + k)], long, "X", (0, 0, mid), "Graphite", 0.16, "Gunmetal")
    ship.append(hull)
    ship.append(box((0.4, metal_w + 0.9, metal_h + 0.9), (bow + 0.1, 0, mid), "Gunmetal", 0.12, "Gunmetal Light"))
    for y in (-1, 1):
        for i in range(4):                       # round windows
            x = -2.85 + 1.9 * i
            ship.append(lathe([(0.66, -0.1), (0.66, 0.14), (0.56, 0.22), (0.44, 0.22), (0.44, 0.06)], 12, colors=["Cream Light", "Cream", "Cream Light", "Cream Dark"], axis="back" if y > 0 else "front",
                              at=(x, y * w, mid + 0.35)))
            ship.append(cylinder(0.5, 0.16, (x, y * (w + 0.02), mid + 0.35), "Ink", 12, axis="Y"))
        ship.append(box((long - 0.5, 0.3, 0.36), (0, y * (w + 0.02), mid - 1.05), "Teal", 0.07, "Teal Light"))           # the rubbing strake

    # --- 3. the deck: a wheelhouse from side to side, a railing in front of it and behind it, and a funnel ---
    ry, r0, r1, rail = w - k - 0.18, stern + 0.5, bow - 0.35, deck + 0.88
    h0, h1, hw, roof = -2.3, 0.3, 2.86, deck + 1.22                              # the wheelhouse: from stern to bow, half its width, and its height
    ship.append(box((h1 - h0, 2 * hw, 1.3), ((h0 + h1) / 2, 0, deck + 0.58), "Cream Light", 0.12))
    ship.append(box((h1 - h0 + 0.06, 2 * hw - 0.9, 0.58), ((h0 + h1) / 2, 0, deck + 0.72), "Ink"))
    for x in (-0.57, 0.57):
        ship.append(box((0.8, 2 * hw + 0.06, 0.58), ((h0 + h1) / 2 + x, 0, deck + 0.72), "Ink"))
    ship.append(box((h1 - h0 + 0.6, 2 * hw + 0.44, 0.32), base=((h0 + h1) / 2, 0, roof - 0.05), color="Teal", bevel=0.09, edge="Teal Light"))
    for y in (-1, 1):
        for a, b, n in ((h1 - 0.1, r1, 3), (r0, h0 + 0.1, 1)):                   # n: posts besides the wheelhouse
            ship.append(box((b - a + 0.17, 0.34, 0.34), ((a + b) / 2 + (0.08 if n == 3 else -0.08), y * ry, rail), "Cream Light", 0.06))
            for i in range(n):
                ship.append(box((0.34, 0.34, 0.95), base=((b - (b - a) * i / 3) if n == 3 else a, y * ry, deck - 0.05), color="Cream Light"))
    for x in (r0, r1):
        ship.append(box((0.3, 2 * ry, 0.3), (x, 0, rail), "Cream Light"))
    ship.append(box((1.5, 2.2, 0.3), base=(2.2, 0, deck - 0.05), color="Gunmetal", bevel=0.08, edge="Gunmetal Light"))               # a hatch
    ship.append(lathe([(0.72, deck - 0.05), (0.72, deck + 1.1), (0.72, deck + 1.42), (0.82, deck + 1.49), (0.82, 15.74), (0.55, 15.74), (0.55, 15.5)], 10,
                      colors=["Teal", "Cream Light", "Cream Light", "Gunmetal", "Gunmetal Light", "Ink"], at=(-3.0, 0, 0)))
    # --- 4. the sleeve and the cable ---
    profile = [(1.75, 0.0)]
    for i in range(3):
        r, z = 1.72 - 0.24 * i, 0.12 + sleeve / 3 * i
        profile += [(r, z), (r, z + 0.48), (r - 0.42, z + 0.58), (r - 0.42, z + sleeve / 3)]
    ship.append(lathe([(r, z - 0.12) for r, z in profile[1:]], 12, axis="left", at=(stern + 0.05, 0, mid), colors=["Gunmetal", "Gunmetal Light", "Graphite", "Graphite"] * 2 + ["Gunmetal", "Gunmetal Light", "Graphite"]))
    e = stern - sleeve
    line = [(e + 0.5, 0, mid), (e - 0.4, 0, mid + 0.1), (e - 1.3, 0.6, mid + 0.6), (e - 1.9, 2.0, mid + 1.15), (e - 2.1, 3.65, mid + 1.05), (e - 2.1, 4.8, mid - 0.3), (e - 2.1, 5.2, mid - 2.6),
            (e - 2.0, 5.1, 5.0), (e - 1.7, 4.7, 2.2), (e - 0.6, 4.1, 1.1), (e + 1.4, 3.4, 1.0), (stern + 0.4, 3.0, 1.0)]
    ship.append(pipe(smooth(line, 2), 0.58, "Gunmetal", 10))

    # --- 5. the port: a square basin, with two heavy saddles of stacked blocks that hold the ship up ---
    basin = box((long + 0.7, wide + 0.9, 2.3), base=(0, 0, 0), color="Cream Light", bevel=0.18, edge="Cream")
    ship.append(basin.panel("top", 0.8, 0.9, "Mist Dark", "Cream Dark"))
    ship.append(box((2.8, wide - 1.2, 5.4), base=(0, 0, 1.3), color="Teal Dark", bevel=0.14, edge="Teal"))
    for x in (-1, 1):
        ship.append(box((2.5, wide + 0.2, 3.2), base=(x * 2.4, 0, 1.3), color="Cream Light", bevel=0.18, edge="Cream"))
        ship.append(box((2.2, wide - 0.1, keel - 4.3), base=(x * 2.4, 0, 4.4), color="Cream Light", bevel=0.14, edge="Cream"))
        for y in (-1, 1):
            ship.append(box((2.5, 0.7, 2.0), base=(x * 2.4, y * (w + 0.12), keel - 1.0), color="Teal", bevel=0.12, edge="Teal Light"))
            for q in (-0.75, 0.75):
                ship.append(bolt((x * 2.4 + q, y * (w + 0.47), keel - 0.35), "back" if y > 0 else "front", 0.22, 0.09, "Gunmetal", "Gunmetal Light"))
            ship.append(lathe([(0.42, 2.2), (0.34, 2.9), (0.55, 3.05), (0.55, 3.35), (0.4, 3.5)], 8, colors=["Gunmetal", "Gunmetal", "Gunmetal", "Gunmetal Light"],
                              at=(x * (long / 2 - 0.12), y * (w - 0.05), 0)))                       # a bollard on every corner
    m.part().add(*[s.spin(turn).move(*place) for s in ship])


run(MODEL, build)
