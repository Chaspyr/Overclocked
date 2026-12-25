"""post_rest: what is left of the plain buildings of the Post Office behind and below the finished walls, straight from the plan."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.area import plan_of, rest

PLAN, GROUP = plan_of(), ("post_office",)
LOW, HIGH = rest(PLAN, GROUP).bounds()
MODEL = Model(
    name="post_rest",
    kind="building piece",
    size=tuple(HIGH - LOW),
    max_triangles=1500,
    colors=["Clay", "Mist"],
    origin="custom",
    allow_floating=("",),
    closeups=[
        Closeup("from the south", at=(0, -76, 4), size=130, view=(0, 0.8, 0.8)),
        Closeup("the street to the Bakery, without its walls", at=(46, -71, 4), size=60, view=(-0.6, 0.6, 0.9)),
        Closeup("beside the Cold Hall", at=(-62, -80, 6), size=24, view=(0.6, 0.6, 0.7)),
        Closeup("from below", at=(0, -76, -8), size=190, view=(0.2, 0.4, -1)),
    ],
    notes=[
        "Plain on purpose. The roofs lie behind the finished roof edges, and the few walls in it are only seen from other areas.",
        "Its origin is the middle of the map at street height, so its place is 0, 0, 0 without rotation, like the meshes of `boardwalk_blocks`.",
        "It is made from `Docs/maps/boardwalk.json`: the buildings of `boardwalk_blocks_post_office` in one shape, minus the row of 1 stud where the finished walls stand. When the plan changes, run the script again.",
    ],
)


def build(m):
    m.part().add(rest(PLAN, GROUP))


run(MODEL, build)