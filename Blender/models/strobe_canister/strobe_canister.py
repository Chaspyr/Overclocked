"""strobe_canister: the flash canister from Surge's belt, as it flies through the air."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

MODEL = Model(
    name="strobe_canister",
    kind="effect",
    size=(0.7, 0.7, 1.25),
    max_triangles=400,
    colors=["Gunmetal", "Surge", "Cream"],
    origin="custom",                             # the center of the full size: it turns around that point
    request="Blender/requests/006-coolant-strobe.md",
    game=Thrown(),
    closeups=[
        Closeup("front", at=(0, 0, 0), size=1.5, view=(0, -1, 0.12)),
        Closeup("cap from above", at=(0, 0, 0.42), size=1.0, view=(-0.35, -0.75, 1.1)),
        Closeup("from below", at=(0, 0, -0.45), size=1.05, view=(0.4, -0.7, -1.0)),
        Closeup("straight from below", at=(0, 0, -0.6), size=0.9, view=(0, -0.12, -1)),
        Closeup("one window", at=(0, -0.3, -0.45), size=0.55, view=(-0.55, -1, -0.25)),
        Closeup("lever", at=(0.2, 0.2, 0.3), size=0.9, view=(1, 0.25, 0.35)),
        Closeup("pull ring", at=(-0.2, -0.2, 0.42), size=0.7, view=(-1, -0.6, 0.7)),
    ],
    known_problems=[],
    rounds=4,
)

FLAT = math.cos(math.radians(22.5))              # from the middle of a flat side to a corner, for eight sides


def side(points, width, color):
    """An outline of (distance from the axis, height) with a width, on the front."""
    return prism([(-r, z) for r, z in points], width, axis="X", color=color)


def build(m):
    top, low = 0.625, -0.625
    swell, waist, neck = 0.35, 0.332, 0.185      # from the axis to a flat side
    foot, band_low, band_high = -0.565, -0.22, 0.10
    rim, collar = 0.33, 0.47                     # where the cap starts, and where its neck starts
    window = 0.185                               # width of the windows around the body

    # 1. the big shape: the canister of Surge, a little larger in width
    can = lathe([(r / FLAT, z) for r, z in (
        (waist - 0.06, low), (waist, foot), (waist, band_low), (swell, band_high), (waist, rim), (neck, collar), (neck, top - 0.035), (neck - 0.035, top))], 8,
        colors=["Gunmetal Light", "Gunmetal", "Surge", "Gunmetal", "Gunmetal Light", "Gunmetal Light", "Gunmetal Light"])
    can.paint("Gunmetal", lambda c, n: abs(n.z) > 0.99)

    # 2. four notches that run around the bottom edge, with a lamp in each
    notch = side([(0.45, -0.29), (0.45, -0.75), (0.14, -0.75), (0.26, -0.29)], window, "Gunmetal")
    can.cut(notch.radial(4))
    body = m.part()
    body.add(can)

    glow = m.part("", glow=True)
    lamp = side([(waist - 0.022, -0.28), (waist - 0.022, foot - 0.005), (waist - 0.07, low + 0.022), (0.15, low + 0.022), (0.24, -0.28)],
                window + 0.02, "Cream Light")
    glow.add(lamp.radial(4))

    # 3. four lamps on the slope of the cap, above the others
    lens = box((0.16, 0.15, 0.08), color="Cream Light", taper=(0.85, 0.85))
    lens.rotate(math.degrees(math.atan2(collar - rim, waist - neck))).move(0, -(waist + neck) / 2, (rim + collar) / 2)
    glow.add(lens.radial(4))

    # 4. a safety lever, on a corner between the lamps
    lever = side([(0.10, 0.57), (0.25, 0.57), (0.415, 0.40), (0.415, 0.02), (0.335, 0.02), (0.335, 0.37)],
                 0.15, "Gunmetal Light")
    body.add(lever.rotate(z=135))

    # 5. the pull ring, opposite the lever, with its top sunk into the neck
    ring = tube(0.135, 0.075, 0.055, color="Surge", sides=6, spin=30)
    body.add(ring.rotate(45).move(0, -0.265, 0.47).rotate(z=-45))


run(MODEL, build)
