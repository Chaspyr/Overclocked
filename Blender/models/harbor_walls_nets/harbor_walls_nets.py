"""harbor_walls_nets: four small pieces of the harbor walls, for the places in Nets and Steps where the existing ones don't fit."""
import os
import sys
from dataclasses import dataclass
from functools import partial
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from oc import *
from oc.recolor import MODELS, recolored

CREAM = recolored("harbor_walls_cream").BASE            # the walls of Steps
SAND = recolored("harbor_walls", WALL="Sand")           # the walls of Nets, as harbor_walls_sand
CLAY = recolored("harbor_walls")                        # the roof edges of Nets
POST = CREAM.POST

FACE_FIT = recolored("harbor_walls_cream").FACE_FIT
CORNER_FIT = dict(out=0, dents=("front", "left"), dent=0.24, below=15.9, exact=("left", "right", "back"))
MOST = 2500
SKIN, SUNK, LONG, CHANGE, TOP = 0.015, 0.05, 2, 1, 15.98    # face_corner: how far the skin lies in front of the plain wall and how far its hidden back goes into it, its length, where the color changes, height


# --- pictures ---
@dataclass
class Look(Show):
    fov: float = 70


PLAIN = {                                               # the plain walls that stay. Their fronts are the plane the thin pieces lie on
    "show_quay": [box((3, 1, 16), base=(0, 0.5, 0), color="Sand")],
    "show_laundry": [box((3, 1, 16), base=(0, 0.5, 0), color="Sage")],
    "show_ferry": [box((14, 2, 16), base=(-7, 1, 0), color="Mist"), box((13, 8, 16), base=(-7.5, 5.99, 0), color="Mist")],
}


class Shown(Kit):
    """The kit together with the finished walls and the plain walls of the neighbors. Nothing of this is exported."""

    def examples(self, s):
        home, eye, shows = s.visible, s.eye, self.show
        before = set(bpy.data.objects)
        for name in ("harbor_walls", "harbor_walls_sand", "harbor_walls_cream"):
            bpy.ops.import_scene.gltf(filepath=str(MODELS / name / f"{name}.glb"))
        extra = [o for o in set(bpy.data.objects) - before if o.type == "MESH"]
        for o in extra:
            o.data.materials[0] = home[0].data.materials[0]     # the same palette
        extra += [s._helper(f"oc_{name}", shells, (0, 0, 0)) for name, shells in PLAIN.items()]
        s.visible, out = [*home, *extra], []
        for one in shows:
            self.show, s.eye = [one], partial(eye, fov=getattr(one, "fov", 70))
            out += super().examples(s)[0]
        s.visible, self.show = home, shows
        del s.eye
        for o in set(bpy.data.objects) - before:
            bpy.data.objects.remove(o)
        return out, 2


def wall(color, roof, w, x):
    return [(f"{color}_wall_{w}", (x, 0.5, 0), 0), (f"{roof}_roof_{w}", (x, 0.5, 12), 0)]


# the front of every wall is y = 0. walls_roof_8 is the Clay one, nets_roof_4 the one of this kit
QUAY = [("sand_end", (-10.5, 0.5, 0), 0), *wall("sand", "walls", 8, -6), ("sand_end", (-1.5, 0.5, 0), 0),
        ("face_3", (0.5, 0, 0), 0), ("show_quay", (0.5, 0, 0), 0), ("sand_upright", (2.5, 0.5, 0), 0)]
LAUNDRY = [("cream_end", (-9.5, 0.5, 0), 0), *wall("cream", "cream", 8, -5), ("face_end", (-0.5, 0, 0), 0), ("cream_face_upright", (0.5, 0, 0), 0),
           ("show_laundry", (0.5, 0, 0), 0)]
BOTH = [("cream_end", (-9.5, 0.5, 0), 0), *wall("cream", "cream", 8, -5), ("face_end", (-0.5, 0, 0), 0), ("show_laundry", (0.5, 0, 0), 0)]
ROOFS = [("cream_end", (-6.5, 0.5, 0), 0), ("cream_wall_4", (-4, 0.5, 0), 0), ("nets_roof_4", (-4, 0.5, 12), 0), *wall("cream", "cream", 8, 2),
         ("cream_wall_4", (8, 0.5, 0), 0), ("nets_roof_4", (8, 0.5, 12), 0), ("cream_end", (10.5, 0.5, 0), 0)]
FERRY = [("show_ferry", (0, 0, 0), 0), ("face_corner", (0, 0, 0), 0), ("cream_end", (-0.5, 2.5, 0), 90), ("cream_wall_4", (-0.5, 5, 0), 90),
         ("nets_roof_4", (-0.5, 5, 12), 90), ("cream_end", (-0.5, 7.5, 0), 90)]

MODEL = Model(
    name="harbor_walls_nets",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Cream", "Sand", "Clay"],
    request="Blender/models/nets_area/pieces.md",
    kit=Shown([
        CREAM.item("roof_4"),
        Item("face_3", (-1.5, -0.25, 0, 1.5, 0, 16), MOST, **FACE_FIT),
        Item("face_end", (-0.5, -0.25, 0, 0.5, 0, 16), MOST, **FACE_FIT),
        Item("face_corner", (-1, -0.25, 0, 0.015, 2, 16), MOST, **CORNER_FIT),
    ], show=[
        Look("end, wall 8, end, face 3 and upright, in Sand", QUAY, view=(-0.3, -1, 0.15), player=(-4, -3, 0)),
        Look("the same, as a player sees it", QUAY, eye=((-7, -11, 4.5), (-1, 0, 7.5)), player=(-3.5, -3, 0)),
        Look("face 3 between end and upright, straight ahead", QUAY, eye=((0.5, -30, 8), (0.3, 0, 8)), fov=32),
        Look("the roof edge of face 3, from the street", QUAY, eye=((-3, -9, 4.5), (0, 0, 13.6)), fov=34),
        Look("cream: end, wall 8, the thin face end, face upright on a plain Sage wall", LAUNDRY, view=(0.3, -1, 0.15), player=(-4, -3, 0)),
        Look("the same, as a player sees it", LAUNDRY, eye=((-1, -13, 4.5), (-3.5, 0, 7.5)), player=(-3, -3, 0)),
        Look("a real end on the left, face end on the right, straight ahead", BOTH, eye=((-5, -30, 8), (-5, 0, 8)), fov=32),
        Look("the foot of face end beside wall 8", LAUNDRY, eye=((3, -7, 4.5), (-0.5, 0, 1.2)), fov=34),
        Look("roof 4 of this kit on both sides of the existing roof 8, in Cream", ROOFS, view=(-0.3, -1, 0.15), player=(2, -3, 0)),
        Look("the same, as a player sees it", ROOFS, eye=((-5, -11, 4.5), (0, 0, 9)), player=(1.5, -3, 0)),
        Look("face corner on the plain corner of Ferry, from the front", FERRY, view=(0.5, -1, 0.15), player=(3, -3, 0)),
        Look("the same, from the opening beside it", FERRY, view=(1, -0.35, 0.2), player=(3, 5, 0)),
        Look("face corner, as a player sees it from the front", FERRY, eye=((3, -10, 4.5), (-1, 0, 7)), player=(-3, -2.5, 0)),
        Look("face corner, as a player sees it from the opening", FERRY, eye=((10, 9, 4.5), (0, 2, 7)), player=(2.5, 4.5, 0)),
        Look("the edge of face corner, close by", FERRY, eye=((4, -4, 4.5), (0, 0.5, 4.5)), fov=30),
        Look("the top of face corner, from above", FERRY, eye=((4, -4, 19), (0, 0.5, 15.8)), fov=34),
    ]),
    closeups=[
        Closeup("face 3, roof edge and panel", at=(0, -0.1, 12), size=9, view=(-0.8, -1, 0.1), piece="face_3"),
        Closeup("face 3, end cap", at=(-1.4, -0.1, 12.5), size=4, view=(-1, -0.6, 0.3), piece="face_3"),
        Closeup("top of face end", at=(0, -0.1, 14), size=5, view=(-0.8, -1, 0.3), piece="face_end"),
        Closeup("top of face corner, with the skin", at=(-0.2, 0.6, 15), size=4, view=(0.9, -1, 0.6), piece="face_corner"),
        Closeup("foot of face corner", at=(-0.2, 0.4, 1.2), size=4, view=(0.9, -1, 0.5), piece="face_corner"),
        Closeup("back of face corner, that lies on the plain corner", at=(-0.4, 0.8, 14.5), size=5, view=(-0.8, 1, 0.4), piece="face_corner"),
    ],
    notes=["Made from the scripts of `harbor_walls` and `harbor_walls_cream`, with their profiles and colors. When one of those changes, run this again.",
           "`face_3`, `face_end` and `face_corner` lie on a plain wall that has to stay. Their origin lies on that wall, for `face_corner` on its corner.",
           "The calm wall of `face_3` lies 0.08 further forward than that of a real wall, as with `harbor_walls_cream_face_4`, because it can't go behind the plain wall. All bands lie at the same depth.",
           "`face_corner` reaches 0.015 past the corner and ends at 15.98. The hidden back of its skin goes 0.05 into the plain building, so it is thick enough for the checks."],
    known_problems=["Between `face_end` and the pieces beside it is a groove of 0.03 on each side, as with a real `end`. Behind it lies the plain wall of the neighbor, so close by a hairline of its color shows."],
    rounds=3,
)


def lay(shape):
    """The helpers of harbor_walls put everything on a wall at y = -0.5. These pieces lie on y = 0."""
    return shape.move(0, 0.5, 0)


def two_ends(shell, z, low, high):
    """Give the closed ends of a swept shell one color below z and another above it. Both sides of the ends have a point at z."""
    faces, colors = [], []
    for f, c in zip(shell.f, shell.c):
        if len(f) > 4:
            faces += [tuple(i for i in f if shell.v[i].z < z + 1e-4), tuple(i for i in f if shell.v[i].z > z - 1e-4)]
            colors += [low, high]
        else:
            faces.append(f)
            colors.append(c)
    return raw(shell.v, faces, colors)


def face_3(m):
    b, half = SAND, 1.5
    cover = lambda profile, up: [(max(d, 0.03), z + up, c) for d, z, c in profile if d > -1]
    rows = cover(SAND.WALL_PROFILE, 0)[:-1] + cover(CLAY.ROOF_PROFILE, 12)      # without the point at 12 that both have
    rows += [(0, 16, CLAY.WALL), (0, 12, SAND.WALL), (0, 0, SAND.WALL_DARK)]
    part = m.part("face_3")
    part.add(two_ends(b.sweep(rows, [lambda d: (-half, -d), lambda d: (half, -d)]), 12, SAND.WALL, CLAY.WALL))
    upper = (b.COURSE + 0.53 + b.BAND) / 2
    w, h = 2.0, 3.4
    part.add(lay(b.flat(b.octagon(w, h, 0.5), 0, upper, 0.01, 0.1, SAND.WALL, SAND.WALL_LIGHT, 0.06)))
    part.add(*(lay(s) for s in b.corners(w, h, 0, upper, 0.1, h_bolt=0.06)))
    # two fins as far apart as the three of the other roof edges, with the same room beside them
    for dx in (-0.425, 0.425):
        part.add(lay(b.flat(b.octagon(0.44, 2.35, 0.05), dx, 13.975, 0.04, 0.17, CLAY.WALL, CLAY.WALL_LIGHT, 0.05)))
    part.add(lay(b.flat(b.octagon(2.15, 2.25, 0.3), 0, 13.975, 0.01, 0.07, CLAY.WALL_DARK)))


def face_end(m):
    """The rows of `end` in harbor_walls: (z, half width, d of the front)."""
    b, s, f = CREAM, 0.47, 0.13
    rows = [(0, 0.5, 0.22), (b.FOOT - 0.12, 0.5, 0.22), (b.FOOT, s, f), (b.COURSE, s, f), (b.COURSE + 0.13, 0.5, 0.2), (b.COURSE + 0.4, 0.5, 0.2),
            (b.COURSE + 0.53, s, f), (b.BAND, s, f), (b.BAND + 0.15, 0.5, 0.2), (12.35, 0.5, 0.2), (12.5, s, f), (15.45, s, f),
            (15.6, 0.5, 0.24), (15.87, 0.5, 0.24), (16, 0.4, 0.12)]
    colors = [b.WALL_DARK, b.WALL_LIGHT, b.WALL, b.TRIM_DARK, b.TRIM, b.TRIM_LIGHT, b.WALL, b.WALL_DARK, b.WALL_DARK, b.WALL_LIGHT, b.WALL,
              b.TRIM_DARK, b.TRIM, b.TRIM_LIGHT]
    rings = []
    for z, x, d in rows:
        c = min(0.12, d - 0.01)
        rings.append([(-x, 0, z), (x, 0, z), (x, c - d, z), (x - c, -d, z), (-x + c, -d, z), (-x, c - d, z)])
    m.part("face_end").add(loft(rings, lambda k, s: b.lighter(colors[k]) if s in (2, 4) else colors[k]))


def face_corner(m):
    """A post on the front, in one closed shape with the skin around the corner. The hidden end of the skin is slanted, so it is not in one plane with the end of the plain wall. Its edge at the corner is straight over the full height."""
    b, rings = CREAM, []
    for z, x, d in ((0, 1, 0.24), (b.FOOT - 0.1, 1, 0.24), (b.FOOT, 0.97, 0.15), (15.35, 0.97, 0.15), (15.45, 1, 0.24), (15.87, 1, 0.24),
                    (TOP, 1, 0.24 - 0.12 * (TOP - 15.87) / 0.13)):              # the top cut of the upright, but it stops at TOP
        c = min(0.12, d - 0.02)
        rings.append([(-x, 0, z), (-SUNK, 0, z), (-SUNK, LONG - SUNK, z), (SKIN, LONG, z), (SKIN, CHANGE, z), (SKIN, c - d, z), (SKIN - c, -d, z),
                      (-x + c, -d, z), (-x, c - d, z)])
    part = m.part("face_corner")
    part.add(loft(rings, lambda _, s: "Cream" if s in (2, 3) else POST))
    middle = -0.5                                                               # the same details as on face_upright
    part.add(lay(b.flat(b.octagon(0.56, 2.2, 0.12), middle, 13.2, 0.08, 0.17, "Cream Dark")))
    for i in range(3):
        part.add(box((0.34, 0.12, 0.4), (middle, -0.165, 12.6 + 0.6 * i), "Cream", 0.03, "Cream Light"))
    part.add(*(lay(b.screw(middle, z, 0.15, color="Cream Dark")) for z in (1.95, 11.6)))


def build(m):
    CREAM.build(m, ("roof_4",))
    face_3(m)
    face_end(m)
    face_corner(m)


run(MODEL, build)
