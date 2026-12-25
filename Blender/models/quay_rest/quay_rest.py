"""quay_rest: what is left of the plain Quay buildings behind and below the finished walls, straight from the plan."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.area import plan_of, rest

PLAN = plan_of()
LOW, HIGH = rest(PLAN, "quay").bounds()
MODEL = Model(
    name="quay_rest",
    kind="building piece",
    size=tuple(HIGH - LOW),
    max_triangles=1200,
    colors=["Clay", "Sand", "Stone"],
    origin="custom",
    allow_floating=("",),
    closeups=[
        Closeup("from the southwest, above the promenade", at=(98, 14, 4), size=90, view=(0.7, 0.7, 0.9)),
        Closeup("the north side of the passage to Nets", at=(95, 40, 8), size=24, view=(-0.3, 1, 0.4)),
        Closeup("from below", at=(95, 20, -8), size=110, view=(0.2, 0.4, -1)),
    ],
    notes=[
        "Plain on purpose. The roofs lie behind the finished roof edges, and the few walls in it are only seen from other areas.",
        "Its origin is the middle of the map at street height, so its place is 0, 0, 0 without rotation, like the meshes of `boardwalk_blocks`.",
        "It is made from `Docs/maps/boardwalk.json`: the buildings of `boardwalk_blocks_quay` minus the row of 1 stud where the finished walls and edges stand. When the plan changes, run the script again.",
    ],
)


def build(m):
    m.part().add(rest(PLAN, "quay"))


run(MODEL, build)
