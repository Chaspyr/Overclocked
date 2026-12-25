"""harbor_ground_laundry: the floor of Laundry and the Alley. Large flat Stone slabs between borders of Sage Dark."""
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

COOL = recolored("harbor_ground_cool", BORDER="Sage Dark")          # the floor of the Cold Hall, that begins where the Alley ends

FLOOR = dict(out=0, top=0.1, exact=("left", "right", "front", "back", "top"))
SUN = Vector((-0.4056, 0.4056, 0.8192))         # southeast, 55 degrees high, as in the game: +Y is south and -X is east


# --- the examples stand where they stand in the map: X = -x and Y = z of the plan ---
@dataclass
class Look(Show):
    fov: float = 70


def put(name, x, z, turn=0):
    return name, (-x, z, 0), turn


def own(name, x, z, turn=0):
    return put(f"laundry_{name}", x, z, turn)   # the whole name, because the neighbors have a border_corner and a yard_a too


def eye(x, z, to_x, to_z, to_h=1.5, h=4.5):
    return (-x, z, h), (-to_x, to_z, to_h)


def walls(name, color, rects, height=16, low=-0.5):
    """Plain blocks from the plan, only for the pictures."""
    return name, [box((x1 - x0, z1 - z0, height - low), base=(-(x0 + x1) / 2, (z0 + z1) / 2, low), color=color) for x0, z0, x1, z1 in rects]


AROUND = [walls("show_sage", "Sage", [(15, 47, 55, 48), (15, 58, 55, 59), (55, 43, 56, 48), (55, 58, 56, 85), (56, 43, 84, 44), (96, -8, 97, 85), (68, 84, 96, 85),
                                      (83, 5, 84, 43), (66, 4, 84, 5), (65, -35, 66, 5), (78, -8, 96, -7), (78, -35, 79, -8)]),
          walls("show_steps", "Cream", [(14, 38, 15, 48), (14, 58, 15, 61), (1, 38, 2, 47)]),
          walls("show_hall", "Teal", [(78, -36, 112, -35), (63, -36, 66, -35), (63, -60, 64, -36)]),
          walls("show_machines", "Cream Light", [(70, 60, 80, 66)], 8), walls("show_cart", "Mist Light", [(84, 19, 88, 25)], 4), walls("show_ferry", "Stone Dark", [(56, 84, 68, 104)], 0)]


class Shown(Kit):
    """The kit together with the finished floor pieces that lie next to it, plain walls, and the sun of the game. Nothing of this is exported."""

    def examples(self, s):
        home, aim, look, shows = s.visible, s._aim, s.eye, self.show
        before = set(bpy.data.objects)
        for name in ("harbor_ground_cool", "harbor_ground_nets"):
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
            self.show, s.eye = [one], partial(look, fov=getattr(one, "fov", 70))
            out += super().examples(s)[0]
        s._aim, s.visible, self.show = aim, home, shows
        del s.eye
        for o in set(bpy.data.objects) - before:
            bpy.data.objects.remove(o)
        return out, 2


# Rows from north to south, from west to east. A small letter: as built. Capital: turned by 180 degrees
IN_MAP = ("aAa", "Aba", "aAB", "AaA")           # laundry_area.py
YARD = ("aAa", "AbA", "aAB", "AaA")


def yard(order):
    return [*(own(f"yard_{k.lower()}", 64 + 12 * i, 50.5 + 9 * j, 0 if k.islower() else 180) for j, row in enumerate(order) for i, k in enumerate(row)),
            *(own("border_18", 67 + 18 * k, z, turn) for k in (0, 1) for z, turn in ((45, 180), (83, 0))),
            *(own("border_18", x, 55 + 18 * k, turn) for k in (0, 1) for x, turn in ((57, -90), (95, 90))),
            *(own("border_corner", x, z) for x in (57, 95) for z in (45, 83))]


YARD_FLOOR = yard(YARD)
STREET = [own("gate", 16.25, 53), own("gate", 53.75, 53, 180), *(put("cool_tile_a", 24 + 11 * k, 53, 180 if k == 1 else 0) for k in range(3))]
SOUTH = [*(own("alley_10", 90, 9 + 10 * k, 180 if k % 2 else 0) for k in range(4)), own("alley_turn", 90, -1.5)]
NORTH = [own("alley_6", 81, -1.5), own("alley_turn", 72, -1.5, 180), own("alley_10", 72, -12, 180), own("alley_10", 72, -22), own("alley_9", 72, -31.5)]
ALLEY = [*SOUTH, *NORTH]
STEPS = [put("nets_steps_turn", 8, 50, 180)]
HALL = [put("cool_border_11", 71.5, -37), put("cool_border_11", 82.5, -37), put("cool_border_corner", 65, -37), put("cool_border_10", 65, -43, -90),
        put("cool_tile_a", 71.5, -43), put("cool_tile_a", 82.5, -43, 180)]
FLOORS = [*YARD_FLOOR, *STREET, *ALLEY, *STEPS, *HALL]
ALL = [*FLOORS, *(put(name, 0, 0) for name in ("show_sage", "show_steps", "show_hall", "show_machines", "show_cart", "show_ferry"))]
NORTH_UP = (0, 0.12, 1)

MODEL = Model(
    name="harbor_ground_laundry",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Stone", "Sage"],
    request="Blender/requests/013-laundry-alley.md",
    kit=Shown([
        Item("yard_a", (-6, -4.5, -0.5, 6, 4.5, 0), 1000, **FLOOR),
        Item("yard_b", (-6, -4.5, -0.5, 6, 4.5, 0), 1500, **FLOOR),
        Item("border_18", (-9, -1, -0.5, 9, 1, 0), 1000, **FLOOR),
        Item("border_corner", (-1, -1, -0.5, 1, 1, 0), 500, **FLOOR),
        Item("gate", (-2.25, -5, -0.5, 2.25, 5, 0), 1000, **FLOOR),
        Item("alley_10", (-6, -5, -0.5, 6, 5, 0), 1000, **FLOOR),
        Item("alley_9", (-6, -4.5, -0.5, 6, 4.5, 0), 1000, **FLOOR),
        Item("alley_turn", (-6, -5.5, -0.5, 6, 5.5, 0), 1000, **FLOOR),
        Item("alley_6", (-3, -5.5, -0.5, 3, 5.5, 0), 1000, **FLOOR),
    ], show=[
        Look("the yard of 3 x 4 from above, best order (north is up)", YARD_FLOOR, view=NORTH_UP, player=(-66, 70, 0)),
        Look("the yard from above, the order of laundry_area.py", yard(IN_MAP), view=NORTH_UP, player=(-66, 70, 0)),
        Look("the yard from the barrier of the Ferry", ALL, eye=eye(60, 88, 80, 56, 0.5), player=(-66, 66, 0)),
        Look("the yard from the southeast corner", ALL, eye=eye(94, 82, 66, 54, 0.5), player=(-83, 62, 0)),
        Look("down at the slab with the lines", ALL, eye=eye(93, 79, 86, 69, 0), player=(-83, 72, 0)),
        Look("the opening to the Alley, in the sun and in the shade", ALL, eye=eye(79, 57, 88, 45, 0), player=(-90, 46, 0)),
        Look("the street with two gates and three cool tiles from above (north is up)", [*STEPS, *STREET, *YARD_FLOOR], view=NORTH_UP, player=(-35, 53, 0)),
        Look("from Steps into the street", ALL, eye=eye(6, 53.5, 40, 53, 1), player=(-30, 51, 0)),
        Look("the street, looking east into the yard", ALL, eye=eye(30, 54, 62, 53, 0.5), player=(-54, 51, 0)),
        Look("through the west gate to Steps", ALL, eye=eye(27, 52, 14, 54, 0), player=(-14, 55, 0)),
        Look("the whole Alley from above (north is up)", [*ALLEY, *HALL], view=NORTH_UP, player=(-90, 12, 0)),
        Look("the whole Alley from the southwest", [*ALLEY, *HALL], view=(0.7, 1, 1.2), player=(-90, 12, 0)),
        Look("from the yard into the Alley", ALL, eye=eye(88, 56, 90, 20, 1), player=(-92, 30, 0)),
        Look("the southern Alley, close by", ALL, eye=eye(90, 38, 90, 24, 0), player=(-91, 27, 0)),
        Look("the same from 40 studs through the scope: is it flat?", ALL, eye=eye(90, 44, 90, 4, 1.5), player=(-91, 4, 0), fov=20),
        Look("the first corner, coming from the south", ALL, eye=eye(91, 13, 87, -3, 0), player=(-85, -2, 0)),
        Look("the first corner, looking west", ALL, eye=eye(94, 0, 68, -2, 0.5), player=(-76, -3, 0)),
        Look("the second corner, looking north", ALL, eye=eye(71, 2, 72, -36, 1), player=(-74, -14, 0)),
        Look("the second corner, looking back east", ALL, eye=eye(68, 0, 94, -2, 0.5), player=(-84, -3, 0)),
        Look("from the Alley to B1 and the floor of the Cold Hall", ALL, eye=eye(72, -22, 72, -38, 0), player=(-74, -35, 0)),
        Look("from the Cold Hall through B1", ALL, eye=eye(70, -45, 72.5, -10, 1), player=(-73, -20, 0)),
        Look("the same, narrow view: does anything look like a stair?", ALL, eye=eye(70, -45, 72.5, -8, 1.5), player=(-73, -8, 0), fov=25),
    ]),
    closeups=[
        Closeup("yard_a: where three slabs meet", piece="yard_a", at=(1, -1, 0), size=6, view=(-0.5, -1, 1)),
        Closeup("yard_b: lines and pads", piece="yard_b", at=(-1, -0.5, 0), size=9, view=(-0.3, -1, 1.3)),
        Closeup("border_18: the middle stone", piece="border_18", at=(0, 0, 0), size=5, view=(-0.4, -1, 1)),
        Closeup("gate", piece="gate", at=(0, 0, 0), size=9, view=(-0.8, -1, 1.3)),
        Closeup("alley_10: seams and border", piece="alley_10", at=(-3, 0, 0), size=8, view=(-0.5, -1, 1)),
        Closeup("alley_turn: where the border goes around the outer corner", piece="alley_turn", at=(4.5, 4, 0), size=5, view=(0.8, 1, 1.2)),
        Closeup("alley_turn: the whole corner", piece="alley_turn", at=(0, 0, 0), size=16, view=(-0.4, -0.8, 1.6)),
        Closeup("alley_6", piece="alley_6", at=(0, 0, 0), size=12, view=(-0.8, -0.8, 1.6)),
    ],
    known_problems=["In the sun the floor is as bright as the Sage walls, not a step darker, because the high sun lights a floor more than a wall. In the shade it is "
                    "darker. Stone Dark slabs would solve it, but then the floor no longer matches harbor_ground_cool in the street and at B1."],
    notes=["Best order of the yard, rows from north to south and from west to east (a, b: as built, A, B: turned by 180 degrees): aAa, AbA, aAB, AaA. "
           "It differs from laundry_area.py in one tile: the east one of the second row is turned. Otherwise its seam runs on into the tile north of it, 18 studs long.",
           "Street and Alley as in laundry_area.py. The seams of alley_10 only stay apart when every other one is turned.",
           "Measured in the pictures, brightness of 255: floor 120 and walls 134 in the shade, floor 164 and walls 161 in the sun."],
    rounds=3,
)


def build(m):
    rect = COOL.rect
    slab = lambda x0, y0, x1, y1: COOL.paver(rect(x0, y0, x1, y1), COOL.SLAB)
    edge = lambda x0, y0, x1, y1: COOL.paver(rect(x0, y0, x1, y1), COOL.BORDER, cut=0.12)
    # Where a seam ends at the side of a piece, it lies at least 0.8 away from where the seams of its neighbors end, as they lie in the map.
    # So no line runs on through several pieces. All slabs are rectangles: nothing has the six sides of an ice plate.

    # --- the yard: three slabs of different sizes ---
    a = m.part("yard_a")
    a.add(COOL.bed(12, 9), slab(-6, -4.5, 1, -1.2), slab(-6, -1.2, 1, 4.5), slab(1, -4.5, 6, 4.5))

    # --- one large plate with two lines ---
    b = m.part("yard_b")
    side, top = 3.1, 2.1
    b.add(COOL.bed(12, 9))
    plate = slab(-6, -4.5, side, top)
    for points in ([(-2.4, top + 0.2), (-2.4, 0.2), (-1.4, -0.8), (-1.4, -2.4)],
                   [(-1.4, top + 0.2), (-1.4, 0.61), (-0.4, -0.39), (-0.4, -1.4)]):
        hollow, plug = COOL.pad(points[-1])
        plate.cut(COOL.line(points)).cut(hollow)
        b.add(plug)
    b.add(plate, slab(-6, top, side, 4.5), slab(side, -4.5, 6, 0.5), slab(side, 0.5, 6, 4.5))

    # --- along the walls of the yard. The stone in the middle is that of border_corner. No gutter: it would look like a drain ---
    p = m.part("border_18")
    p.add(COOL.bed(18, 2), edge(-9, -1, -1, 1), edge(1, -1, 9, 1))
    diamond = lambda r: [(r, 0), (0, r), (-r, 0), (0, -r)]
    stone = edge(-1, -1, 1, 1)
    stone.cut(prism(diamond(0.55), 0.4, axis="Z", at=(0, 0, 0.2 - COOL.DEEP + 0.01), color=COOL.SEAM))
    p.add(stone, prism(diamond(0.4), 0.25, axis="Z", at=(0, 0, -0.125), color="Stone"))
    COOL.build(m, ("border_corner",))

    # --- both ends of the street. The long joint runs along the path, so it doesn't look like a sill ---
    g = m.part("gate")
    g.add(COOL.bed(4.5, 10), slab(-2.25, -5, 2.25, 1.6), slab(-2.25, 1.6, 2.25, 5))

    # --- the Alley: a border of 1 along both walls. Every seam across the path stops at the one along it ---
    def alley(name, half, along, across, joints):
        """across: (the side of the long seam, where) for every short one. joints: where the borders at -X and +X have theirs, or None."""
        part = m.part(name)
        part.add(COOL.bed(12, 2 * half))
        for x0, x1, way in ((-5, along, -1), (along, 5, 1)):
            stops = [-half, *(y for w, y in across if w == way), half]
            for y0, y1 in zip(stops, stops[1:]):
                part.add(slab(x0, y0, x1, y1))
        for x0, y in ((-6, joints[0]), (5, joints[1])):
            stops = [-half, half] if y is None else [-half, y, half]
            for y0, y1 in zip(stops, stops[1:]):
                part.add(edge(x0, y0, x0 + 1, y1))

    alley("alley_10", 5, 1.5, [(-1, -1.8)], (1.6, None))
    alley("alley_9", 4.5, -2.0, [(1, 0.9)], (-1.4, None))

    # --- a corner. No seam runs across the whole path, seen from either way ---
    t = m.part("alley_turn")
    low, high, left, right = -0.6, 1.7, -1.2, 2.2
    t.add(COOL.bed(12, 11), slab(-5, -4.5, right, low), slab(right, -4.5, 6, high), slab(-5, low, left, 5.5), slab(left, low, right, high),
          COOL.paver([(left, high), (6, high), (6, 4.5), (5, 4.5), (5, 5.5), (left, 5.5)], COOL.SLAB),
          edge(-6, -5.5, 0.6, -4.5), edge(0.6, -5.5, 6, -4.5), edge(-6, -4.5, -5, 1.4), edge(-6, 1.4, -5, 5.5), edge(5, 4.5, 6, 5.5))

    # --- short, so it has no seam across the path at all. With one, three lines would follow each other like steps ---
    c = m.part("alley_6")
    along = 0.6
    c.add(COOL.bed(6, 11), slab(-3, along, 3, 4.5), slab(-3, -4.5, 3, along),
          edge(-3, -5.5, 3, -4.5), edge(-3, 4.5, 3, 5.5))


run(MODEL, build)
