"""harbor_ground_nets: the floor of Nets and its street in Sand, and the floor of Steps in Cream. Large flat stones of different sizes."""
import os
import sys
from dataclasses import dataclass
from functools import partial
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from mathutils import Vector
from oc import *
from oc.recolor import MODELS, recolored

# The same settings as harbor_ground_sand, so the yard goes on where the promenade of the Quay ends. The cream one is used as it is.
SAND = recolored("harbor_ground", SEAM="Clay Dark", DEEP=0.07)
CREAM = recolored("harbor_ground_cream")

FLOOR = dict(out=0, top=0.1, exact=("left", "right", "front", "back", "top"))
SUN = Vector((-0.4056, 0.4056, 0.8192))         # southeast, 55 degrees high, as in the game: +Y is south and -X is east


# --- the examples stand where they stand in the map: X = -x and Y = z of the plan ---
@dataclass
class Look(Show):
    fov: float = 70


def put(name, x, z, turn=0):
    return name, (-x, z, 0), turn


def walls(name, color, rects, height=16):
    """Plain blocks from the plan, only for the pictures."""
    return name, [box((x1 - x0, z1 - z0, height), base=(-(x0 + x1) / 2, (z0 + z1) / 2, 0), color=color) for x0, z0, x1, z1 in rects]


AROUND = [walls("show_nets", "Sand", [(-98, 41, -60, 42), (-60, 42, -59, 64), (-60, 74, -59, 84), (-94, 84, -72, 85), (-95, 53, -94, 84), (-98, 52, -94, 53),
                                      (-59, 63, -16, 64), (-59, 74, -16, 75)]),
          walls("show_steps", "Cream", [(-17, 47, -16, 64), (-17, 74, -16, 88), (-16, 47, 2, 48), (1, 24, 2, 47), (14, 24, 15, 48), (-4, 60, 14, 61), (-4, 61, -3, 88)]),
          walls("show_spools", "Cream Light", [(-84, 56, -76, 64)], 8)]


class Shown(Kit):
    """The kit together with the finished floor pieces that lie next to it, plain walls, and the sun of the game. Nothing of this is exported."""

    def examples(self, s):
        home, aim, eye, shows = s.visible, s._aim, s.eye, self.show
        before = set(bpy.data.objects)
        for name in ("harbor_ground", "harbor_ground_sand", "harbor_ground_cream"):
            bpy.ops.import_scene.gltf(filepath=str(MODELS / name / f"{name}.glb"))
        extra = [o for o in set(bpy.data.objects) - before if o.type == "MESH"]
        for o in extra:
            o.data.materials[0] = home[0].data.materials[0]     # the same palette
        extra += [s._helper(f"oc_{name}", shells, (0, 0, 0)) for name, shells in AROUND]

        def sunny(view):
            view = aim(view)
            s.sun.rotation_euler = SUN.to_track_quat("Z", "Y").to_euler()
            return view

        s._aim, s.visible, out = sunny, [*home, *extra], []
        for one in shows:
            self.show, s.eye = [one], partial(eye, fov=getattr(one, "fov", 70))
            out += super().examples(s)[0]
        s._aim, s.visible, self.show = aim, home, shows
        del s.eye
        for o in set(bpy.data.objects) - before:
            bpy.data.objects.remove(o)
        return out, 2


# Rows from north to south, from west to east. A small letter: as built. Capital: turned by 180 degrees
YARD = ("abA", "AaA", "BAa", "aAa")
YARD_FLOOR = [*(put(f"yard_{k.lower()}", -87 + 10 * i, 48.75 + 9.5 * j, 0 if k.islower() else 180) for j, row in enumerate(YARD) for i, k in enumerate(row)),
              *(put("border_10", -87 + 10 * i, z, turn) for i in range(3) for z, turn in ((43, 180), (83, 0))),
              *(put("border_19", x, 53.5 + 19 * k, turn) for k in (0, 1) for x, turn in ((-93, -90), (-61, 90))),
              *(put("border_corner", x, z) for x in (-93, -61) for z in (43, 83)), put("gate_4", -96, 47, -90)]
QUAY = [put("deck_b", -105, 45.375, 180), put("deck_a", -105, 36.125), put("border_18", -99, 40.75, 90), put("border_10", -105, 51), put("border_corner", -99, 51)]
STREET = [*(put("yard_a", -55.25 + 9.5 * k, 69, turn) for k, turn in enumerate((-90, 90, -90, 90))), put("gate_4", -20, 69, 90), put("border_10", -17, 69, 90)]
LONG = [put("steps_turn", -10, 58), put("steps_a", -10, 73), put("steps_a", -10, 83, 180)]
BEND = [put("steps_6", -1, 54, 90), put("steps_turn", 8, 50, 180), put("steps_a", 8, 35), put("steps_6", 8, 27)]
SQUARE = [put("street_16", 8, 19.5)]
WALLS = [put(name, 0, 0) for name in ("show_nets", "show_steps")]
SPOOLS = [put("show_spools", 0, 0)]
ALL = [*YARD_FLOOR, *QUAY, *STREET, *LONG, *BEND, *SQUARE]

MODEL = Model(
    name="harbor_ground_nets",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Sand", "Clay", "Cream", "Stone"],
    request="Blender/models/nets_area/pieces.md",
    kit=Shown([
        Item("yard_a", (-5, -4.75, -0.5, 5, 4.75, 0), 1000, **FLOOR),
        Item("yard_b", (-5, -4.75, -0.5, 5, 4.75, 0), 1500, **FLOOR),
        Item("border_19", (-9.5, -1, -0.5, 9.5, 1, 0), 1000, **FLOOR),
        Item("gate_4", (-5, -2, -0.5, 5, 2, 0), 1000, **FLOOR),
        Item("steps_a", (-6, -5, -0.5, 6, 5, 0), 1000, **FLOOR),
        Item("steps_turn", (-6, -10, -0.5, 6, 10, 0), 1000, **FLOOR),
        Item("steps_6", (-6, -3, -0.5, 6, 3, 0), 1000, **FLOOR),
    ], show=[
        Look("the yard of 3 x 4 from above (south is up, east is left)", YARD_FLOOR, view=(0, -0.25, 1), player=(70, 58, 0)),
        Look("the yard and the gate to the promenade of the Quay", [*YARD_FLOOR, *QUAY], view=(0.6, 1, 1), player=(94, 47, 0)),
        Look("from the Ferry into the yard", [*ALL, *WALLS, *SPOOLS], eye=((66, 83, 4.5), (84, 50, 1)), player=(74, 60, 0)),
        Look("the yard from the northeast corner", [*ALL, *WALLS, *SPOOLS], eye=((62, 44, 4.5), (86, 74, 0.5)), player=(74, 67, 0)),
        Look("down at the slab with the lines", [*ALL, *WALLS, *SPOOLS], eye=((74, 60, 4.5), (77, 47, 0)), player=(80, 45, 0)),
        Look("through the gate to the yard", [*ALL, *WALLS, *SPOOLS], eye=((105, 46, 4.5), (90, 48, 0.5)), player=(90, 45, 0)),
        Look("the street from above", [*STREET, *LONG], view=(0, 1, 1.6), player=(38, 68, 0)),
        Look("along the street to Steps", [*ALL, *WALLS, *SPOOLS], eye=((64, 69, 4.5), (20, 69, 1.5)), player=(33, 67, 0)),
        Look("the whole of Steps from above (south is up, east is left)", [*LONG, *BEND, *SQUARE, *STREET[-2:]], view=(0, -0.05, 1), player=(-7, 44, 0)),
        Look("the whole of Steps from an angle", [*LONG, *BEND, *SQUARE, *STREET[-2:]], view=(0.6, 1, 1), player=(10, 55, 0)),
        Look("from the Ferry into Steps", [*ALL, *WALLS], eye=((10, 87, 4.5), (10, 48, 1.5)), player=(12, 56, 0)),
        Look("the same from 40 studs through the scope: is it flat?", [*ALL, *WALLS], eye=((10, 91, 4.5), (10, 51, 1.5)), player=(12, 51, 0), fov=20),
        Look("from the bend to the square", [*ALL, *WALLS], eye=((-8, 59, 4.5), (-8, 20, 1.5)), player=(-10, 30, 0)),
        Look("from the long part into the bend", [*ALL, *WALLS], eye=((13, 58, 4.5), (-10, 50, 0.5)), player=(-6, 50, 0)),
        Look("from Laundry through the bend, 30 studs", [*ALL, *WALLS], eye=((-14, 54, 4.5), (16, 53, 1.2)), player=(12, 51, 0)),
        Look("the same, narrow view: does anything look like a curb?", [*ALL, *WALLS], eye=((-14, 54, 4.5), (16, 53, 1.2)), player=(12, 51, 0), fov=30),
    ]),
    closeups=[
        Closeup("yard_a: where three slabs meet", piece="yard_a", at=(0, 0, 0), size=6, view=(-0.5, -1, 1)),
        Closeup("yard_b: lines and pads", piece="yard_b", at=(-0.5, -0.5, 0), size=9, view=(-0.3, -1, 1.3)),
        Closeup("border_19: the middle stone", piece="border_19", at=(0, 0, 0), size=5, view=(-0.4, -1, 1)),
        Closeup("gate_4: the step in the seam", piece="gate_4", at=(-0.5, 0, 0), size=5, view=(-0.4, -1, 1)),
        Closeup("steps_a: seams and border", piece="steps_a", at=(-3, 1, 0), size=7, view=(-0.5, -1, 1)),
        Closeup("steps_turn: where the border goes around the outer corner", piece="steps_turn", at=(-4.5, 1, 0), size=6, view=(-0.8, -1, 1.2)),
        Closeup("steps_turn: the whole corner", piece="steps_turn", at=(0, 0, 0), size=22, view=(-0.4, -0.8, 1.6)),
    ],
    known_problems=[],
    notes=["Best order of the yard, rows from north to south and from west to east (a, b: as built, A, B: turned by 180 degrees): abA, AaA, BAa, aAa, "
           "as in nets_area.py. Compared with three other orders. Both yard_b then lie clear of the openings and of the cable spools.",
           "Street from west to east: yard_a facing east, west, east, west, then gate_4 and border_10 facing west.",
           "Steps as in nets_area.py: steps_turn, steps_a, steps_a turned in the long part, steps_6 across, and steps_turn turned, steps_a, steps_6 to the square. "
           "In two places the joint of steps_6 would meet another: turned by 180 degrees behind the +Y side of steps_a, and right behind a second steps_6.",
           "The border of steps_turn at -X starts at y = 1 and not at 2: the stud before the outer corner of the wall connects it with the border of steps_6.",
           "All pieces may be turned by 180 degrees. border_19 looks the same when turned. gate_4 has its joint along the path, so it never looks like a sill."],
    rounds=4,
)


def build(m):
    rect = SAND.rect
    # Where a seam ends at the side of a piece, it lies at least 0.8 away from where the seams of its neighbors end, also when one of them is
    # turned by 180 degrees. So no joint meets another and no seam runs on. The one exception, for steps_6, is in the notes.

    # --- NETS. The yard, 10 x 9.5 ---
    X, Y = 5, 4.75
    slab = lambda points: SAND.paver(points, SAND.STREET, cut=0.14)

    a = m.part("yard_a")
    a.add(SAND.bed(2 * X, 2 * Y))
    left, right, top, bend = -1.9, -1.0, 2.7, -2.2    # the ends of the seams, and where the long one takes its small step of 45 degrees
    step = [(-X, left), (bend, left), (bend + right - left, right)]
    a.add(slab([(-X, -Y), (X, -Y), (X, right), *step[::-1]]),
          slab([*step, (top, right), (top, Y), (-X, Y)]), slab(rect(top, right, X, Y)))

    # --- one large plate with a few lines, and a narrow slab beside it ---
    b = m.part("yard_b")
    b.add(SAND.bed(2 * X, 2 * Y))
    left, right, bend = 2.7, 3.5, 1.4
    step = [(-X, left), (bend, left), (bend + right - left, right), (X, right)]
    plate = slab([(-X, -Y), (X, -Y), *step[::-1]])
    for points in ([(-3.2, 2.9), (-3.2, 0.9), (-1.9, -0.4), (-1.9, -2.6)],
                   [(-2.3, 2.9), (-2.3, 1.27), (-1.0, -0.03), (-1.0, -1.5)],
                   [(-1.4, 2.9), (-1.4, 1.64), (-0.1, 0.34), (-0.1, -0.4)],
                   [(3.6, -4.9), (3.6, -2.6), (2.6, -1.6)]):
        hollow, plug = SAND.pad(points[-1])
        plate.cut(SAND.line(points)).cut(hollow)
        b.add(plug)
    b.add(plate, slab([*step, (X, Y), (-X, Y)]))

    # --- along the walls: border_18 of harbor_ground_sand, a little longer ---
    p = m.part("border_19")
    p.add(SAND.bed(19, 2))
    diamond = lambda r: [(r, 0), (0, r), (-r, 0), (0, -r)]
    for x0, x1 in ((-9.5, -1), (1, 9.5)):
        p.add(SAND.paver(rect(x0, -1, x1, 1), SAND.BORDER, cut=0.12))
    stone = SAND.paver(rect(-1, -1, 1, 1), SAND.BORDER, cut=0.12)
    stone.cut(prism(diamond(0.55), 0.4, axis="Z", at=(0, 0, 0.2 - 0.045), color=SAND.BORDER))
    p.add(stone, prism(diamond(0.4), 0.25, axis="Z", at=(0, 0, -0.125), color="Stone"))

    # --- in the passage and at the end of the street: the joint runs along the path, so it doesn't look like a sill ---
    g = m.part("gate_4")
    g.add(SAND.bed(10, 4))
    front, back = -1.3, -0.4
    step = [(front, -2), (front, -0.5), (back, -0.5 + back - front), (back, 2)]
    g.add(slab([(-5, -2), *step, (-5, 2)]), slab([(5, -2), (5, 2), *step[::-1]]))

    # --- STEPS, 12 wide with a border along both walls. Every seam across the path stops halfway, so nothing looks like a stair ---
    wall = 6 - CREAM.WIDE
    slab = lambda points: CREAM.paver(points, CREAM.STREET)

    def sides(part, half, joints):
        for x0, y in ((-6, joints[0]), (wall, joints[1])):
            for y0, y1 in ((-half, y), (y, half)):
                part.add(CREAM.paver(rect(x0, y0, x0 + CREAM.WIDE, y1), CREAM.BORDER, cut=0.12))

    # a long seam along the path that takes a small step of 45 degrees, and on each side of it a short seam across, at different places
    a = m.part("steps_a")
    a.add(CREAM.bed(12, 10))
    x, x2, bend, low, high = 1.7, 2.6, 1.9, -1.7, 0.5
    a.add(slab(rect(-wall, -5, x, low)), slab([(-wall, low), (x, low), (x, bend), (x2, bend + x2 - x), (x2, 5), (-wall, 5)]),
          slab(rect(x, -5, wall, high)), slab([(x, high), (wall, high), (wall, 5), (x2, 5), (x2, bend + x2 - x), (x, bend)]))
    sides(a, 5, (-0.9, 1.6))

    # --- the corner of the bend. Players turn here, so no seam runs across the whole path, seen from either way. At -X, up to y = 1, steps_6 joins it ---
    t = m.part("steps_turn")
    t.add(CREAM.bed(12, 20))
    x, x2, low, high, out = -1.4, 2.0, -4.0, -1.6, 1      # out: where the border begins that goes around the outer corner of the wall
    chamfer = [(x2, high - 1), (x2 + 1, high)]
    t.add(slab(rect(-6, -9, x2, low)), slab([(x2, -9), (wall, -9), (wall, high), *chamfer[::-1]]),
          slab([(-6, low), (x, low), (x, 4.6), (-wall, 4.6), (-wall, out), (-6, out)]), slab(rect(-wall, 4.6, x, 10)),
          slab([(x, low), (x2, low), *chamfer, (wall, high), (wall, 1.4), (x, 1.4)]), slab(rect(x, 1.4, wall, 7.6)), slab(rect(x, 7.6, wall, 10)))
    for stone in ((-6, -10, 0.4, -9), (0.4, -10, wall, -9), (wall, -10, 6, -2.8), (wall, -2.8, 6, 4.1), (wall, 4.1, 6, 10), (-6, out, -wall, 5.8), (-6, 5.8, -wall, 10)):
        t.add(CREAM.paver(rect(*stone), CREAM.BORDER, cut=0.12))

    c = m.part("steps_6")
    c.add(CREAM.bed(12, 6))
    x, y = -2.6, 0.7
    c.add(slab(rect(-wall, -3, x, 3)), slab(rect(x, -3, wall, y)), slab(rect(x, y, wall, 3)))
    sides(c, 3, (0.9, -0.6))


run(MODEL, build)
