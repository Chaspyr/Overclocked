"""laundry_rest: what is left of the plain buildings of Laundry and the Alley behind and below the finished walls, straight from the plan."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.area import plan_of, rest

PLAN, GROUP = plan_of(), ("laundry", "alley")
# along the water nobody comes near these walls, so they stay plain: (x0, z0, x1, z1)
PLAIN = ((96, 111, 128, 112), (127, -64, 128, 112))
# beside the street, finished Cream walls also stand along the floor of Steps, which belongs to a neighbor. rest() doesn't know those
for beside in ((14, 46, 15, 48), (14, 58, 15, 60)):
    PLAN.height[PLAN.cut(beside)] = 0
LOW, HIGH = rest(PLAN, GROUP, PLAIN).bounds()
MODEL = Model(
    name="laundry_rest",
    kind="building piece",
    size=tuple(HIGH - LOW),
    max_triangles=1500,
    colors=["Clay", "Sage", "Stone", "Mist"],
    origin="custom",
    allow_floating=("",),
    closeups=[
        Closeup("from the southwest, above the yard", at=(-76, 62, 4), size=110, view=(0.7, 0.7, 0.9)),
        Closeup("the Alley, without its walls", at=(-82, 0, 4), size=90, view=(0.4, -0.8, 0.9)),
        Closeup("the two corners beside Steps", at=(-15, 53, 6), size=30, view=(0.9, 0.3, 0.7)),
        Closeup("from the water", at=(-128, 60, 4), size=90, view=(-1, 0.3, 0.2)),
        Closeup("from below", at=(-75, 40, -8), size=170, view=(0.2, 0.4, -1)),
    ],
    notes=[
        "Plain on purpose. The roofs lie behind the finished roof edges, and the few walls in it are only seen from other areas or over the water.",
        "Its origin is the middle of the map at street height, so its place is 0, 0, 0 without rotation, like the meshes of `boardwalk_blocks`.",
        "It is made from `Docs/maps/boardwalk.json`: the buildings of `boardwalk_blocks_laundry` and `boardwalk_blocks_alley` in one shape, minus the row of 1 stud where the finished walls stand. When the plan changes, run the script again.",
    ],
)


def build(m):
    m.part().add(rest(PLAN, GROUP, PLAIN))


run(MODEL, build)
