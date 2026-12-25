"""knife: a short, sturdy work knife with a wide blade and a cut-off tip."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.body import loft, slab

MODEL = Model(
    name="knife",
    kind="weapon",
    size=(0.2, 1.35, 0.35),
    slack=0.1,
    max_triangles=1500,
    colors=["Graphite", "Ink", "Gunmetal"],
    request="Blender/requests/003-weapons.md",
    origin="custom",                             # (0, 0, 0) is the middle of the handle
    weapon=Weapon("knife"),
    closeups=[
        Closeup("first person side: from behind and above left", at=(0, -0.35, 0), size=1.3, view=(0.5, 1, 0.5)),
        Closeup("from the left (+X)", at=(0, -0.4, -0.02), size=1.45, view=(1, 0.1, 0.12)),
        Closeup("handle and guard", at=(0, 0, 0), size=0.7, view=(1, 0.5, 0.6)),
        Closeup("butt", at=(0, 0.2, 0), size=0.5, view=(0.5, 1, 0.35)),
        Closeup("back of the blade", at=(0, -0.55, 0.08), size=0.9, view=(0.35, 0.8, 1)),
        Closeup("start of the edge", at=(0, -0.33, -0.08), size=0.5, view=(1, -0.4, -0.25)),
        Closeup("cut-off tip", at=(0, -1.0, -0.03), size=0.55, view=(0.8, -1, 0.35)),
        Closeup("edge, from below", at=(0, -0.45, -0.1), size=1.3, view=(0.8, -0.3, -1)),
    ],
    notes=[
        "The hand has room from y = -0.215 (guard) to y = 0.14, where the handle starts to widen toward its end: 0.355 long.",
    ],
    rounds=3,
)

# --- measurements, y runs from the tip (-) to the end of the handle (+) ---
TIP, END = -1.07, 0.28
# blade
BACK = 0.115                                # height of the back
HALF, THIN = 0.044, 0.012                   # half thickness of the blade, and of the edge
CUT = 0.016                                 # the small cut along the back
# guard
GUARD = (-0.285, -0.215)                    # y front, y rear
GUARD_Z = (-0.170, 0.142)
# handle
TANG = 0.027                                # half thickness of the steel that runs through the handle


def blade():
    def ring(y, top, grind, edge, half=HALF, thin=THIN):
        """One cross-section: a flat back, straight sides down to grind, then the slope to the edge."""
        right = [(half - CUT, top), (half, top - CUT), (half, grind), (thin, edge)]
        return [(x, y, z) for x, z in right] + [(-x, y, z) for x, z in reversed(right)]

    rings = [
        ring(-0.25, BACK, -0.094, -0.110, thin=HALF - CUT),     # the blunt part, inside the guard
        ring(-0.325, BACK, -0.094, -0.110, thin=HALF - CUT),
        ring(-0.385, BACK, -0.068, -0.172),                     # here the edge begins
        ring(-1.012, BACK, -0.099, -0.203),
        ring(-1.054, 0.073, -0.101, -0.205),                    # the cut corner at the back of the tip
        ring(TIP, 0.057, -0.101, -0.189, half=HALF - 0.016, thin=THIN - 0.004),
    ]

    def color(band, side):
        if band == 4:
            return "Gunmetal Light"
        return "Gunmetal" if side in (1, 5, 7) or band == 0 and side == 3 else "Gunmetal Light"

    return loft(rings, color).paint("Gunmetal", "front")


def handle():
    rows = [(-0.25, 0.078, -0.108, 0.095), (-0.13, 0.078, -0.108, 0.095), (-0.04, 0.086, -0.114, 0.095),
            (0.06, 0.086, -0.114, 0.095), (0.14, 0.079, -0.114, 0.095), (0.205, 0.088, -0.142, 0.095),
            (0.246, 0.088, -0.142, 0.095), (0.264, 0.070, -0.124, 0.077)]                      # y, half width, low, high
    return loft([slab(y, w, lo, hi, c=0.5) for y, w, lo, hi in rows], "Ink")


def build(m):
    body = m.part("body")

    # 1. the big shape: a wide blade and a thick handle in one line
    body.add(blade(), handle())

    # 2. the guard, and the steel of the blade that runs on through the handle
    y0, y1 = GUARD
    z0, z1 = GUARD_Z
    body.add(prism([(-0.1, z0 + 0.036), (-0.064, z0), (0.064, z0), (0.1, z0 + 0.036), (0.1, z1 - 0.036),
                    (0.064, z1), (-0.064, z1), (-0.1, z1 - 0.036)], y1 - y0, axis="Y", at=(0, (y0 + y1) / 2, 0), color="Graphite",
                   bevel=0.016))
    body.add(prism([(-0.24, 0.0), (-0.24, BACK), (END - 0.035, BACK), (END, BACK - 0.035), (END, -0.08), (END - 0.03, -0.11),
                    (0.2, -0.11), (0.2, 0.0)], 2 * TANG, axis="X", color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # 3. two pins that hold the handle on the steel
    for y in (-0.135, 0.145):
        body.add(cylinder(0.028, 0.198, (0, y, -0.008), "Gunmetal", sides=8, axis="X", bevel=0.008, edge="Gunmetal Light"))


run(MODEL, build)
