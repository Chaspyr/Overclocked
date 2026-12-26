"""undo_tape: the cassette tape from Loop's belt, taken in the right hand. He leaves it on the ground and returns to it."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Vector
from oc import *
from oc.inhand import InHand

MODEL = Model(
    name="undo_tape",
    kind="effect",
    size=(0.75, 0.22, 0.5),
    max_triangles=900,
    colors=["Gunmetal", "Cream", "Loop", "Ink"],
    palette="agent",
    origin="custom",                             # the center of the full size
    request="Blender/requests/023-loop-banner-objects.md",
    game=InHand("loop", (-0.157, -0.06, -0.133), (4.5, -87.9, -78.7), view=((-0.95, -1.75, -0.72), (-15, 0, -15)), lying=1.6),
    closeups=[
        Closeup("front", at=(0, 0, 0), size=0.95, view=(-0.2, -1, 0.2)),
        Closeup("one hole with teeth", at=(0.17, -0.08, 0.06), size=0.42, view=(-0.45, -1, 0.5)),
        Closeup("back, as the player sees it", at=(0, 0.1, 0), size=0.95, view=(0.25, 1, 0.35)),
        Closeup("one hole in the back", at=(0.17, 0.1, 0.06), size=0.42, view=(0.45, 1, 0.5)),
        Closeup("bottom edge with the tape", at=(0, -0.02, -0.22), size=0.8, view=(-0.3, -0.7, -1)),
        Closeup("top edge with notches, and the short side", at=(0.2, 0, 0.12), size=0.6, view=(0.8, -0.8, 0.9)),
    ],
    notes=[
        "**Hold:** from below, at the corner on Loop's right. The palm lies under the thicker edge, the fingers go up in front of it and end at the rim of the hole, and the thumb lies against the short side. Both holes stay free.",
        "**On its back** it rests on the stripe and on the bottom edge, which end in one plane at y = 0.11, so it doesn't wobble.",
    ],
    known_problems=[
        "Lying on the ground 30 studs away, a standing player looks at it from only 9 degrees. Then the two rims show as light bumps, with the Ink in them only 1 to 2 pixels high on a 1080p screen.",
    ],
    rounds=5,
)


def prefer(at, palm, thumb):
    """From below: the palm looks up, low enough to leave the holes free."""
    return 6 * max(0.75 - palm.z, 0) + 80 * max(at.z + 0.150, 0)


def build(m):
    x1, z0, z1 = 0.363, -0.205, 0.250            # the case: half its width, its lower and upper side
    front, back = -0.032, 0.092                  # its front and back. Label, stripe and rims lie on it
    cut = 0.060                                  # the cut corners
    s0, s1, wide = -0.080, 0.170, 0.375          # the stripe around the case: bottom, top, half its width
    hx, hz = 0.172, 0.045                        # the middle of a hole
    hole, rim, sides = 0.098, 0.134, 10          # its radius and that of the rim, to a flat side
    flat = math.cos(math.pi / sides)
    p = m.part()

    # 1. the case, with cut corners and the two notches in the top of a real cassette
    half = [(x1 - cut, z1), (x1, z1 - cut), (x1, z0 + cut * 0.7), (x1 - cut * 0.7, z0)]
    outline = half + [(-x, z) for x, z in reversed(half)]
    case = prism(outline, back - front, at=(0, (front + back) / 2, 0), color="Gunmetal").bevel(0.013, "Gunmetal Light", angle=50)
    for s in (-1, 1):
        case.cut(box((0.060, 1, 0.1), at=(s * 0.215, 0, z1 - 0.030 + 0.05), color="Gunmetal"))
    case.cut(box((0.60, 1, 0.200), at=(0, 0, hz), color="Ink"))              # room for the wells, hidden below the stripe

    # 2. the Cream label on both sides, and the wide stripe that runs around the case, as on the belt
    lx = 0.284
    for a, b, c in ((-0.147, s0 + 0.008, 0), (s1 - 0.008, 0.204, 1)):
        k = 0.030
        pts = [(-lx, a), (lx, a), (lx, b - k), (lx - k, b), (-lx + k, b), (-lx, b - k)] if c else [(-lx + k, a), (lx - k, a), (lx, a + k), (lx, b), (-lx, b), (-lx, a + k)]
        p.add(prism(pts, 0.042 + 0.101, at=(0, (0.101 - 0.042) / 2, 0), color="Cream"))
    band = box((2 * wide, 0.052 + 0.110, s1 - s0), at=(0, (0.110 - 0.052) / 2, (s0 + s1) / 2), color="Loop", bevel=0.012)
    for x in (-hx, hx):                          # the front wells have six sides, because the round rim covers their walls
        band.cut(cylinder(0.104 / math.cos(math.pi / 6), 0.2, at=(x, 0.010 - 0.1, hz), color="Ink", sides=6, axis="front"))
        band.cut(cylinder(0.084 / math.cos(math.pi / 8), 0.2, at=(x, 0.066 + 0.1, hz), color="Ink", sides=8, axis="front"))
    p.add(case, band)

    # 3. the holes: a raised light rim, and chunky teeth that reach into the dark
    for x in (-hx, hx):
        p.add(lathe([(rim / flat, -0.030), (rim / flat, 0.098), ((rim - 0.012) / flat, 0.110), ((hole + 0.004) / flat, 0.110), ((hole - 0.004) / flat, -0.030)], sides, axis="front", ring=True,
                    at=(x, 0, hz), colors=["Cream", "Cream Light", "Cream Light", "Ink", "Ink"]))
        for i in range(6):
            tooth = prism([(-0.021, 0.110), (-0.015, 0.058), (0.015, 0.058), (0.021, 0.110)], 0.090, at=(0, -0.027, 0), color="Cream")
            p.add(tooth.rotate(y=60 * i).move(x, 0, hz))
        for i in range(3):
            tooth = prism([(-0.021, 0.095), (-0.015, 0.046), (0.015, 0.046), (0.021, 0.095)], 0.042, at=(0, 0.079, 0), color="Cream")
            p.add(tooth.rotate(y=120 * i).move(x, 0, hz))

    # 4. the thicker edge at the bottom, with the opening where the tape shows
    edge = prism([(-0.282, -0.250), (0.282, -0.250), (0.226, -0.160), (-0.226, -0.160)], 0.195, at=(0, 0.0125, 0), color="Gunmetal")
    edge.bevel(0.014, "Gunmetal Light", angle=60)
    edge.cut(box((0.300, 0.090, 0.1), at=(0, 0.0125, -0.215 - 0.05), color="Ink"))
    p.add(edge, box((0.34, 0.050, 0.050), at=(0, 0.0125, -0.200), color="Gunmetal Light"))

    # 5. four screws
    for x, z in ((0.314, 0.204), (0.325, -0.150)):
        for s in (-1, 1):
            p.add(cylinder(0.022, 0.05, at=(s * x, front - 0.012 + 0.025, z), color="Gunmetal Light", sides=6, axis="front"))


if __name__ == "__main__":
    run(MODEL, build)
