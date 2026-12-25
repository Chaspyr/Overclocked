"""cold_hall_rest: what is left of the plain Cold Hall buildings behind and below the finished walls, straight from the plan."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.area import plan_of, rest

PLAN = plan_of()
LOW, HIGH = rest(PLAN, "cold_hall").bounds()
MODEL = Model(
    name="cold_hall_rest",
    kind="building piece",
    size=tuple(HIGH - LOW),
    max_triangles=1200,
    colors=["Clay", "Teal"],
    origin="custom",
    allow_floating=("",),
    closeups=[
        Closeup("from the southwest, above the hall", at=(-90, -58, 4), size=90, view=(0.7, 0.7, 0.9)),
        Closeup("the thin wall between B2 and B1", at=(-64, -44, 6), size=36, view=(0.6, -0.6, 0.6)),
        Closeup("from below", at=(-95, -60, -8), size=130, view=(0.2, 0.4, -1)),
    ],
    notes=[
        "Plain on purpose. The roofs lie behind the finished roof edges, and the few walls in it are only seen from other areas.",
        "Its origin is the middle of the map at street height, so its place is 0, 0, 0 without rotation, like the meshes of `boardwalk_blocks`.",
        "It is made from `Docs/maps/boardwalk.json`: the buildings of `boardwalk_blocks_cold_hall` minus the row of 1 stud where the finished walls and edges stand. When the plan changes, run the script again.",
    ],
)


def build(m):
    m.part().add(rest(PLAN, "cold_hall"))


run(MODEL, build)
