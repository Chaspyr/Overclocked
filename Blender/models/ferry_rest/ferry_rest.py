"""ferry_rest: what is left of the plain buildings of Ferry behind and below the finished walls, straight from the plan."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.area import plan_of, rest

PLAN, GROUP = plan_of(), ("ferry",)
# along the water nobody comes near these walls, so they stay plain: (x0, z0, x1, z1)
PLAIN = ((-98, 111, -31, 112), (31, 111, 96, 112))
# beside Steps, a finished Cream wall also stands along the floor of a neighbor. rest() doesn't know that one
PLAN.height[PLAN.cut((-17, 86, -16, 88))] = 0
LOW, HIGH = rest(PLAN, GROUP, PLAIN).bounds()
MODEL = Model(
    name="ferry_rest",
    kind="building piece",
    size=tuple(HIGH - LOW),
    max_triangles=1500,
    colors=["Clay", "Mist", "Stone"],
    origin="custom",
    allow_floating=("",),
    closeups=[
        Closeup("from the south, above the water", at=(0, 100, 4), size=130, view=(0, 0.8, 0.8)),
        Closeup("the street to Nets, without its walls", at=(50, 96, 4), size=70, view=(-0.6, 0.6, 0.9)),
        Closeup("the corner beside Steps", at=(16, 87, 6), size=24, view=(-0.9, 0.3, 0.7)),
        Closeup("from below", at=(0, 93, -8), size=190, view=(0.2, 0.4, -1)),
    ],
    notes=[
        "Plain on purpose. The roofs lie behind the finished roof edges, and the few walls in it are only seen over the water.",
        "Its origin is the middle of the map at street height, so its place is 0, 0, 0 without rotation, like the meshes of `boardwalk_blocks`.",
        "It is made from `Docs/maps/boardwalk.json`: the buildings of `boardwalk_blocks_ferry` in one shape, minus the row of 1 stud where the finished walls stand. When the plan changes, run the script again.",
    ],
)


def build(m):
    m.part().add(rest(PLAN, GROUP, PLAIN))


run(MODEL, build)