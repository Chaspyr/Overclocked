"""bakery_rest: what is left of the plain Bakery buildings behind the finished walls, straight from the plan."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.area import plan_of, rest

PLAN = plan_of()
CRATES = next(c["rect"] for c in PLAN.data["cover"] if c["what"] == "Crates")
LOW, HIGH = rest(PLAN, "bakery").bounds()
MODEL = Model(
    name="bakery_rest",
    kind="building piece",
    size=tuple(HIGH - LOW),
    max_triangles=300,
    colors=["Clay", "Cream", "Stone", "Mist"],
    origin="custom",
    allow_floating=("",),
    closeups=[
        Closeup("north side, seen from the Post Office", at=(58, -72, 8), size=40, view=(-1, 0.6, 0.6)),
        Closeup("south side", at=(80, -20, 8), size=40, view=(0.4, 1, 0.6)),
        Closeup("filler between the crates", at=(108.2, -58, 2), size=8, view=(0.5, -1, 0.5)),
    ],
    notes=[
        "Plain on purpose. The roofs lie behind the finished roof edges, and the few walls in it are only seen from other areas.",
        "Its origin is the middle of the map at street height, so its place is 0, 0, 0 without rotation, like the meshes of `boardwalk_blocks`.",
        "It is made from `Docs/maps/boardwalk.json`: the buildings of `boardwalk_blocks_bakery` minus the row of 1 stud where the finished walls stand. Below those walls it is solid ground up to street height. When the plan changes, run the script again.",
        "The small block between the two crates closes the slit between their rounded edges, so nobody can look through cover that stops bullets.",
    ],
)


def build(m):
    part = m.part()
    part.add(rest(PLAN, "bakery"))
    x0, z0, x1, z1 = CRATES                                     # the crate is the first 4, the half crate the last 2
    part.add(box((0.56, 2.9, 3.75), base=(-(x0 + 3.82), (z0 + z1) / 2, 0.05), color="Mist Dark"))


run(MODEL, build)
