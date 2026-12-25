"""harbor_walls_cream: the walls of harbor_walls in Cream with Cream Dark trim, and two flat pieces for a plain wall of a neighbor."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.recolor import recolored

BASE = recolored("harbor_walls", WALL="Cream", TRIM="Cream Dark", TRIM_LIGHT="Cream Light", TRIM_DARK="Cream Dark")
KEEP = ("wall_16", "wall_8", "wall_4", "corner_out", "corner_in", "end", "upright", "roof_8", "roof_out", "roof_in")
FACE_FIT = dict(out=0, dents=("front",), dent=0.24, below=16, exact=("left", "right", "back", "top"))
MOST = 2500

# a wall of its own pieces that runs on over a plain wall of a neighbor, up to an opening
NEXT = [("wall_8", (-8.5, 0, 0), 0), ("roof_8", (-8.5, 0, 12), 0), ("face_4", (-2.5, -0.5, 0), 0), ("face_upright", (0, -0.5, 0), 0)]
SQUARE = [("wall_16", (-9, 0, 0), 0), ("roof_8", (-13, 0, 12), 0), ("roof_8", (-5, 0, 12), 0), ("end", (-0.5, 0, 0), 0), ("wall_8", (4, 0, 0), 0), ("roof_8", (4, 0, 12), 0),
          ("upright", (8.5, 0, 0), 0)]
CORNERS = [("wall_8", (-5, 0.5, 0), 0), ("roof_8", (-5, 0.5, 12), 0), ("corner_in", (0, 0, 0), 0), ("roof_in", (0, 0, 12), 0),
           ("wall_8", (0.5, -5, 0), -90), ("roof_8", (0.5, -5, 12), -90), ("corner_out", (-10.5, 1.5, 0), -90), ("roof_out", (-10.5, 1.5, 12), -90)]

MODEL = Model(
    name="harbor_walls_cream",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Cream"],
    request="Blender/requests/009-basin.md",
    kit=Kit([
        *(BASE.item(n) for n in KEEP),
        Item("face_4", (-2, -0.25, 0, 2, 0, 16), MOST, **FACE_FIT),
        Item("face_upright", (-0.5, -0.25, 0, 0.5, 0, 16), MOST, **FACE_FIT),
    ], show=[
        Show("wall 16, end, wall 8 and an upright", SQUARE, view=(-0.3, -1, 0.2), player=(5, -3, 0)),
        Show("the same wall, as a player sees it", SQUARE, eye=((-2, -20, 4.5), (2, 0, 6.5)), player=(4, -4, 0)),
        Show("wall 8, then face 4 and face upright, which lie on a plain wall", NEXT, view=(-0.4, -1, 0.2), player=(-6, -3, 0)),
        Show("the same, as a player sees it", NEXT, eye=((-9, -12, 4.5), (-3, 0, 7)), player=(-3, -3, 0)),
        Show("inner and outer corner", CORNERS, view=(-0.7, -1, 0.35), player=(-4, -4, 0)),
    ]),
    closeups=[
        Closeup("wall, upper part", at=(0, -0.5, 9), size=14, view=(-0.3, -1, -0.15), piece="wall_16"),
        Closeup("face 4, from the side", at=(0, -0.1, 12), size=9, view=(-1, -0.8, 0.1), piece="face_4"),
        Closeup("top of the face upright", at=(0, -0.2, 13.5), size=6, view=(-0.8, -1, 0.1), piece="face_upright"),
    ],
    notes=["Made from the script of `harbor_walls` with other color settings, so the shapes are exactly the same. When `harbor_walls` changes, run this again.",
           "`face_4` and `face_upright` lie flat on a plain wall that has to stay, at most 0.25 thick. Their origin lies on that wall, and their bands join those of the other walls."],
    known_problems=[],
    rounds=1,
)


def build(m):
    b = BASE
    b.build(m, KEEP)

    # --- flat on a plain wall: the same profile, but never behind the wall ---
    cover = lambda profile, up: [(max(d, 0.03), z + up, c) for d, z, c in profile if d > -1]
    rows = cover(b.WALL_PROFILE, 0)[:-1] + cover(b.ROOF_PROFILE, 12)            # without the point at 12 that both have
    rows += [(0, 16, "Cream"), (0, 0, "Cream Dark")]
    part = m.part("face_4")
    part.add(b.sweep(rows, [lambda d: (-2, -d), lambda d: (2, -d)]))
    upper = (b.COURSE + 0.53 + b.BAND) / 2
    lay = lambda s: s.move(0, 0.5, 0)                                           # flat() puts everything on a wall at y = -0.5
    part.add(lay(b.flat(b.octagon(2.6, 3.4, 0.5), 0, upper, 0.01, 0.1, "Cream", "Cream Light", 0.06)))
    part.add(*(lay(s) for s in b.corners(2.6, 3.4, 0, upper, 0.1, h_bolt=0.06)))
    for dx in (-0.85, 0, 0.85):                                                 # the fins of the roof edge, in front of a dark panel
        part.add(lay(b.flat(b.octagon(0.44, 2.35, 0.05), dx, 13.975, 0.04, 0.17, "Cream", "Cream Light", 0.05)))
    part.add(lay(b.flat(b.octagon(3.0, 2.25, 0.3), 0, 13.975, 0.01, 0.07, "Cream Dark")))

    part = m.part("face_upright")
    rings = []
    for z, x, d in ((0, 0.5, 0.24), (b.FOOT - 0.1, 0.5, 0.24), (b.FOOT, 0.47, 0.15), (15.35, 0.47, 0.15), (15.45, 0.5, 0.24), (15.87, 0.5, 0.24), (16, 0.5, 0.12)):
        c = min(0.12, d - 0.02)
        rings.append([(-x, 0, z), (x, 0, z), (x, c - d, z), (x - c, -d, z), (-x + c, -d, z), (-x, c - d, z)])
    part.add(loft(rings, lambda _, s: "Cream Light"))
    part.add(lay(b.flat(b.octagon(0.56, 2.2, 0.12), 0, 13.2, 0.08, 0.17, "Cream Dark")))
    for i in range(3):
        part.add(box((0.34, 0.12, 0.4), (0, -0.165, 12.6 + 0.6 * i), "Cream", 0.03, "Cream Light"))
    part.add(*(lay(b.screw(0, z, 0.15, color="Cream Dark")) for z in (1.95, 11.6)))


run(MODEL, build)
