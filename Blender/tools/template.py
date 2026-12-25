"""<name>: <what it is, in one line>."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

MODEL = Model(
    name="crate",                                # the same as the folder and the script
    kind="medium prop",                          # agent, weapon, landmark, building piece, medium prop, small prop
    size=(4, 4, 4),                              # width, depth, height from the request
    max_triangles=2000,                          # from the request
    colors=["Sand", "Teal", "Stone"],            # from the request. " Light" and " Dark" tones come with them
    request="Blender/requests/001-style-test.md",
    moves=[],                                    # Move("Lid", turn=-100, axis="X", label="lid open")
    closeups=[                                   # at least two: where the detail is. moved="Lid" looks while it is open
        Closeup("corner", at=(-1.8, -2, 3.7), size=1.5),
        Closeup("vent", at=(0, -2, 2), size=2.5, view=(-0.4, -1, 0.3)),
    ],
    known_problems=[],                           # honest sentences for the report
    rounds=1,                                    # raise it every time you look at the pictures and fix something
)


def build(m):
    # 1. the big shape
    body = m.part()
    body.add(box((4, 4, 4), base=(0, 0, 0), color="Sand", bevel=0.15, edge="Sand Light"))
    # 2. medium parts
    # 3. small accents
    # A moving part is its own mesh, with its origin where it turns:
    # lid = m.part("Lid", origin=(0, 2, 3.6))
    # A glowing part is its own mesh too:
    # lamp = m.part("Lamp", glow=True)
    # Only if the request asks for collision: as few plain boxes as describe the shape players bump into.
    # m.collision().add(box((4, 4, 4), base=(0, 0, 0)))


run(MODEL, build)
