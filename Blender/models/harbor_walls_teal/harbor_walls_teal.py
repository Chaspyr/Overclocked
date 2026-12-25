"""harbor_walls_teal: the roof edges and the ridge of harbor_walls in Teal, for the cold side of the map."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.recolor import recolored

BASE = recolored("harbor_walls", WALL="Teal", TRIM="Mist Light", TRIM_LIGHT="Mist Light", TRIM_DARK="Mist")
KEEP = ("roof_16", "roof_8", "roof_4", "roof_out", "roof_in", "ridge")
ROW = [("roof_16", (0, 0, 0), 0), ("roof_8", (12, 0, 0), 0), ("roof_4", (18, 0, 0), 0), ("ridge", (-3, 4, 4), 0), ("ridge", (5, 4, 4), 0)]
CORNERS = [("roof_8", (-5, 0.5, 0), 0), ("roof_in", (0, 0, 0), 0), ("roof_8", (0.5, -5, 0), -90), ("roof_out", (-10.5, 1.5, 0), -90)]

MODEL = Model(
    name="harbor_walls_teal",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Teal", "Mist"],
    kit=Kit([BASE.item(n) for n in KEEP], show=[
        Show("roof edge 16 + 8 + 4, with ridges on the roof", ROW, view=(-0.3, -1, 0.25)),
        Show("the same from below, as a player sees it", ROW, eye=((4, -18, -7.5), (6, 0, 2))),
        Show("inner and outer corner", CORNERS, view=(-0.7, -1, 0.5)),
    ]),
    closeups=[
        Closeup("roof edge", at=(0, -0.5, 2), size=6, view=(-0.5, -1, -0.3), piece="roof_8"),
        Closeup("ridge", at=(-2.7, -1, 1.9), size=5.5, view=(-0.8, -1, 0.5), piece="ridge"),
    ],
    notes=["Asked for in `Blender/requests/009-basin.md`, under Roof edges.", "Made from the script of `harbor_walls` with other color settings, so the shapes are exactly the same. When `harbor_walls` changes, run this again.",
           "The coping is Mist Light, like frost on a roof edge."],
    known_problems=[],
    rounds=1,
)


def build(m):
    BASE.build(m, KEEP)


run(MODEL, build)
