"""smoke_vapor: a round smoke cloud of big, soft puffs that hides players for 15 seconds."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

MODEL = Model(
    name="smoke_vapor",
    kind="effect",
    size=(20, 20, 20),
    max_triangles=1500,
    colors=["Mist"],
    origin="custom",                             # the middle of the sphere
    request="Blender/requests/005-effects.md",
    cloud=Cloud(stands=4, ball=(8.8, 10)),
    closeups=[
        Closeup("small puffs between large ones", at=(-5, -6, 4), size=10, view=(-0.8, -1, 0.5)),
        Closeup("crown", at=(0, 0, 8), size=16, view=(-0.5, -1, 0.9)),
        Closeup("where it meets the ground", at=(6, -6, -2), size=10, view=(0.8, -1, 0.3)),
    ],
    known_problems=[],
    rounds=5,
)

LOW, HIGH = 8.89, 10        # flat facets cut a little below LOW
POWER = 2.8                 # round tops with steep sides, so that every groove draws a clear line
RINGS = (0.78, 0.42)
EDGE, UNDER_EDGE = 1.5, 2.2

# (degrees around Z from +X to +Y, degrees above the middle, radius). The places come from a search for round domes,
# deep grooves and a bumpy skyline from eight sides. Moving one puff changes the grooves around it.
TIPS = [                    # one near each end of the three axes, for the full size
    (69, 85, 2.3), (-97, 7, 3.4), (7, -2, 3.4), (86, -5, 3.1), (-174, -4, 2.6),
]
LARGE = [(-158, 56, 3.7), (-33, 29, 3.7), (140, 32, 3.8), (33, 32, 3.4)]
MIDDLE = [(47, -7, 2.8), (-138, -9, 3.0), (153, -8, 2.9), (-75, 60, 2.9), (82, 51, 3.0), (0, 60, 2.7), (119, -8, 2.9),
          (-62, -19, 2.9), (-34, -7, 2.9)]
SMALL = [                   # in the hollows between the others
    (-2, 27, 2.1), (131, 64, 2.1), (-104, 39, 2.1), (178, 22, 2.1), (103, -35, 2.3), (172, -30, 2.3), (-115, -26, 2.5),
    (-130, 23, 2.3), (-68, 24, 2.6), (24, -34, 2.5), (99, 22, 2.5), (-156, 18, 2.1), (67, 21, 2.1),
]
UNDER = [(-19, -83, 4.6), (-172, -54, 4.8), (-97, -43, 4.0), (-19, -49, 4.7), (62, -45, 4.0), (137, -52, 4.5)]  # below the ground

def on(turn, up):
    t, u = math.radians(turn), math.radians(up)
    return (LOW * math.cos(u) * math.cos(t), LOW * math.cos(u) * math.sin(t), LOW * math.sin(u))


def build(m):
    items = [Puff(on(t, u), r, 1, POWER) for t, u, r in TIPS + LARGE + MIDDLE]
    items += [Puff(on(t, u), r, 0.95, POWER) for t, u, r in SMALL]
    items += [Puff(on(t, u), r, 1, POWER, UNDER_EDGE) for t, u, r in UNDER]
    m.part().add(puffs(Ball(LOW, HIGH), items, EDGE, RINGS))


run(MODEL, build)
