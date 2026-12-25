"""The five models of request 001 together at true size."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.group import group

group(
    "Request 001, style test, round 3: crate, wall_doorway, fan_windmill, vector and surge",
    places={  # x, y, height, turn around Z. The front of a model faces the camera at a turn of 0
        "fan_windmill": (-15, 10, 0, 0),
        "wall_doorway": (3, 7, 0, 0),
        "crate": (4.6, 1, 0, 18),
        "vector": (4.6, 1, 4.42, -80),  # on top of the crate, with the side a player sees to the camera
        "surge": (0, 0, 0, -8),
    },
    eyes=[
        ("WHAT A PLAYER SEES FROM 16 STUDS", (-3, -16, 4.5), (0.5, 0, 5), 70),
        ("WHAT A PLAYER SEES FROM 45 STUDS", (6, -45, 4.5), (-4, 0, 11), 50),
    ],
    near=("crate", "vector", "surge"),
    holding=dict(
        agent="surge", weapon="vector",
        palm=(0.705, -0.03, 2.165),      # the middle of what the left hand holds, from Surge's report
        left=(0, -0.82, 0.27),           # on the handguard, from Vector's report
        at=(-0.40, -0.60, 3.12), aim=(6, 0, 16), twist=-34,
        views=[("HOLDING THE VECTOR, front", (0.35, -1, 0.2)), ("HOLDING THE VECTOR, from its left", (1, -0.35, 0.15)),
               ("HOLDING THE VECTOR, from its right", (-1, -0.5, 0.2)), ("HOLDING THE VECTOR, from behind", (-0.6, 1, 0.45))]),
    missing_ok="--draft" in sys.argv,
)
