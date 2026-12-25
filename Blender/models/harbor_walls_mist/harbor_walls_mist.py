"""harbor_walls_mist: the walls of harbor_walls in Mist with Mist Dark and Cream trim, for Ferry and the Post Office, and two thin pieces for plain walls of a neighbor."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.recolor import recolored

BASE = recolored("harbor_walls", WALL="Mist")
CLAY = recolored("harbor_walls")                        # the roof edge of face_4, in the street to Nets
NETS = recolored("harbor_walls_nets")                   # its thin pieces show how to end on a plain wall
KEEP = ("wall_16", "wall_8", "wall_4", "corner_out", "corner_in", "end", "upright")
MOST = 2500

ROW = [("wall_16", (-9, 0, 0), 0), ("end", (-0.5, 0, 0), 0), ("wall_8", (4, 0, 0), 0), ("end", (8.5, 0, 0), 0), ("wall_4", (11, 0, 0), 0), ("upright", (13.5, 0, 0), 0)]
OUTER = [("wall_8", (-5.5, 0, 0), 0), ("corner_out", (0, 1, 0), 0), ("wall_8", (1, 6.5, 0), 90)]
INNER = [("wall_8", (-5, 0.5, 0), 0), ("corner_in", (0, 0, 0), 0), ("wall_8", (0.5, -5, 0), -90)]
THIN = [("wall_8", (-6.5, 0.5, 0), 0), ("face_4", (-0.5, 0, 0), 0), ("face_end", (2, 0, 0), 0), ("upright", (3, 0.5, 0), 0)]

MODEL = Model(
    name="harbor_walls_mist",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Mist", "Cream", "Clay"],
    request="Blender/requests/014-ferry-post-office.md",
    kit=Kit([
        *(BASE.item(n) for n in KEEP),
        Item("face_4", (-2, -0.25, 0, 2, 0, 16), MOST, **NETS.FACE_FIT),
        Item("face_end", (-0.5, -0.25, 0, 0.5, 0, 16), MOST, **NETS.FACE_FIT),
    ], show=[
        Show("wall 16, end, wall 8, end, wall 4 and an upright", ROW, view=(-0.3, -1, 0.2), player=(5, -3, 0)),
        Show("the same wall, as a player sees it", ROW, eye=((-2, -20, 4.5), (2, 0, 6.5)), player=(4, -4, 0)),
        Show("outer corner", OUTER, view=(0.75, -1, 0.3), player=(-3, -3, 0)),
        Show("inner corner", INNER, view=(-0.7, -1, 0.35), player=(-4, -4, 0)),
        Show("wall 8, then the thin face 4 and face end, and an upright", THIN, view=(0.3, -1, 0.2), player=(-4, -3, 0)),
        Show("the same, as a player sees it", THIN, eye=((4, -13, 4.5), (-1, 0, 7.5)), player=(-3, -3, 0)),
    ]),
    closeups=[
        Closeup("wall, upper part", at=(0, -0.5, 9), size=14, view=(-0.3, -1, -0.15), piece="wall_16"),
        Closeup("top of the upright", at=(0, -0.5, 13), size=7, view=(-0.6, -1, -0.2), piece="upright"),
        Closeup("face 4, from the side", at=(0, -0.1, 12), size=9, view=(-1, -0.8, 0.1), piece="face_4"),
        Closeup("top of face end", at=(0, -0.1, 14), size=5, view=(-0.8, -1, 0.3), piece="face_end"),
    ],
    notes=["Made from the script of `harbor_walls` with another wall color, so the shapes are exactly the same. When `harbor_walls` changes, run this again.",
           "The roof edges and ridges that go with it are those of `harbor_walls` (Clay), `harbor_walls_teal` and `harbor_walls_cream`.",
           "`face_4` and `face_end` lie on the plain walls beside the openings to Nets and Laundry, which are part of the finished `nets_rest` and `laundry_rest`. They are at most 0.25 thick and their origin lies on that wall. `face_4` has its own Clay roof edge."],
    known_problems=[],
    rounds=1,
)


def face_4(m):
    """As face_4 of harbor_walls_cream, with a Mist wall up to 12 and a Clay roof edge above it."""
    b, half, lay = BASE, 2, NETS.lay
    cover = lambda profile, up: [(max(d, 0.03), z + up, c) for d, z, c in profile if d > -1]
    rows = cover(BASE.WALL_PROFILE, 0)[:-1] + cover(CLAY.ROOF_PROFILE, 12)      # without the point at 12 that both have
    rows += [(0, 16, CLAY.WALL), (0, 12, BASE.WALL), (0, 0, BASE.WALL_DARK)]
    part = m.part("face_4")
    part.add(NETS.two_ends(b.sweep(rows, [lambda d: (-half, -d), lambda d: (half, -d)]), 12, BASE.WALL, CLAY.WALL))
    upper = (b.COURSE + 0.53 + b.BAND) / 2
    part.add(lay(b.flat(b.octagon(2.6, 3.4, 0.5), 0, upper, 0.01, 0.1, BASE.WALL, BASE.WALL_LIGHT, 0.06)))
    part.add(*(lay(s) for s in b.corners(2.6, 3.4, 0, upper, 0.1, h_bolt=0.06)))
    for dx in (-0.85, 0, 0.85):                                                 # the fins of the roof edge, in front of a dark panel
        part.add(lay(b.flat(b.octagon(0.44, 2.35, 0.05), dx, 13.975, 0.04, 0.17, CLAY.WALL, CLAY.WALL_LIGHT, 0.05)))
    part.add(lay(b.flat(b.octagon(3.0, 2.25, 0.3), 0, 13.975, 0.01, 0.07, CLAY.WALL_DARK)))


def build(m):
    BASE.build(m, KEEP)
    face_4(m)
    NETS.face_end.__globals__["CREAM"] = BASE           # the same thin end, in Mist
    NETS.face_end(m)


run(MODEL, build)