"""harbor_walls_cool: the walls of harbor_walls in Teal with Teal Dark and Cream trim, for the Cold Hall."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.recolor import recolored

BASE = recolored("harbor_walls", WALL="Teal")
KEEP = ("wall_16", "wall_8", "wall_4", "corner_in", "end", "upright")

ROW = [("wall_16", (-9, 0, 0), 0), ("end", (-0.5, 0, 0), 0), ("wall_8", (4, 0, 0), 0), ("end", (8.5, 0, 0), 0), ("wall_4", (11, 0, 0), 0), ("upright", (13.5, 0, 0), 0)]
CORNER = [("wall_8", (-5, 0.5, 0), 0), ("corner_in", (0, 0, 0), 0), ("wall_8", (0.5, -5, 0), -90)]

MODEL = Model(
    name="harbor_walls_cool",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Teal", "Cream"],
    request="Blender/requests/010-cold-hall.md",
    kit=Kit([BASE.item(n) for n in KEEP], show=[
        Show("wall 16, end, wall 8, end, wall 4 and an upright", ROW, view=(-0.3, -1, 0.2), player=(5, -3, 0)),
        Show("the same wall, as a player sees it", ROW, eye=((-2, -20, 4.5), (2, 0, 6.5)), player=(4, -4, 0)),
        Show("inner corner", CORNER, view=(-0.7, -1, 0.35), player=(-4, -4, 0)),
    ]),
    closeups=[
        Closeup("wall, upper part", at=(0, -0.5, 9), size=14, view=(-0.3, -1, -0.15), piece="wall_16"),
        Closeup("top of the upright", at=(0, -0.5, 13), size=7, view=(-0.6, -1, -0.2), piece="upright"),
    ],
    notes=["Made from the script of `harbor_walls` with another wall color, so the shapes are exactly the same. When `harbor_walls` changes, run this again.",
           "The roof edges and ridges that go with it are those of `harbor_walls_teal`."],
    known_problems=[],
    rounds=1,
)


def build(m):
    BASE.build(m, KEEP)


run(MODEL, build)
