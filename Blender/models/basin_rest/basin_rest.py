"""basin_rest: what is left of the plain Basin buildings behind and below the finished walls, straight from the plan."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.area import plan_of, rest

PLAN = plan_of()
# beside M1, 5 squares of the wall belong to the plain blocks of Steps. Two of face_4 cover them and these 3, which stay plain
M1 = next(o["line"] for o in PLAN.data["openings"] if o["id"] == "M1")
PLAIN = ((M1[2] + 6, M1[3], M1[2] + 9, M1[3] + 1),)
LOW, HIGH = rest(PLAN, "basin", PLAIN).bounds()
MODEL = Model(
    name="basin_rest",
    kind="building piece",
    size=tuple(HIGH - LOW),
    max_triangles=1200,
    colors=["Clay", "Cream"],
    origin="custom",
    allow_floating=("",),
    closeups=[
        Closeup("from the south, above the square", at=(0, 10, 4), size=90, view=(-0.2, 1, 0.9)),
        Closeup("the west drain, without its walls", at=(42, -4, 0), size=36, view=(-0.7, 0.5, 0.7)),
        Closeup("from below", at=(0, -10, -8), size=140, view=(0.2, 0.4, -1)),
    ],
    notes=[
        "Plain on purpose. The roofs lie behind the finished roof edges, and the few walls in it are only seen from other areas.",
        "Its origin is the middle of the map at street height, so its place is 0, 0, 0 without rotation, like the meshes of `boardwalk_blocks`.",
        "It is made from `Docs/maps/boardwalk.json`: the buildings of `boardwalk_blocks_basin` minus the row of 1 stud where the finished walls and edges stand. When the plan changes, run the script again.",
        "3 studs of the southern wall, east of M1, stay in it: there `harbor_walls_cream_face_4` lies on the plain wall, as on the part that belongs to Steps.",
    ],
)


def build(m):
    m.part().add(rest(PLAN, "basin", PLAIN))


run(MODEL, build)
