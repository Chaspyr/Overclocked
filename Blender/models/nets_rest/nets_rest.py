"""nets_rest: what is left of the plain buildings of Nets and Steps behind and below the finished walls, straight from the plan."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.area import plan_of, rest

PLAN, GROUP = plan_of(), ("nets", "steps")
# along the water nobody comes near these walls, so they stay plain: (x0, z0, x1, z1). The last one is a square of roof behind the corner beside Laundry, where no corner piece stands
PLAIN = ((-112, 64, -111, 112), (-112, 111, -60, 112), (14, 60, 15, 61))
LOW, HIGH = rest(PLAN, GROUP, PLAIN).bounds()
MODEL = Model(
    name="nets_rest",
    kind="building piece",
    size=tuple(HIGH - LOW),
    max_triangles=1500,
    colors=["Clay", "Sand", "Cream", "Stone", "Mist"],
    origin="custom",
    allow_floating=("",),
    closeups=[
        Closeup("from the southwest, above the yard", at=(77, 62, 4), size=100, view=(0.7, 0.7, 0.9)),
        Closeup("the bend of Steps, without its walls", at=(0, 54, 4), size=70, view=(-0.4, 0.9, 0.9)),
        Closeup("from the water", at=(112, 88, 4), size=60, view=(1, 0.3, 0.2)),
        Closeup("from below", at=(45, 60, -8), size=150, view=(0.2, 0.4, -1)),
    ],
    notes=[
        "Plain on purpose. The roofs lie behind the finished roof edges, and the few walls in it are only seen from other areas or over the water.",
        "Its origin is the middle of the map at street height, so its place is 0, 0, 0 without rotation, like the meshes of `boardwalk_blocks`.",
        "It is made from `Docs/maps/boardwalk.json`: the buildings of `boardwalk_blocks_nets` and `boardwalk_blocks_steps` in one shape, minus the row of 1 stud where the finished walls stand. When the plan changes, run the script again.",
    ],
)


def build(m):
    m.part().add(rest(PLAN, GROUP, PLAIN))


run(MODEL, build)