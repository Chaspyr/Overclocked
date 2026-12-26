"""jolt_charge: the short, square block from Ping's belt that shakes everyone close to it, taken in the right hand."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.inhand import InHand

MODEL = Model(
    name="jolt_charge",
    kind="effect",
    size=(0.54, 0.54, 0.62),
    max_triangles=900,
    colors=["Gunmetal", "Ping", "Ink"],
    origin="custom",                            # the center of the full size
    palette="agent",
    request="Blender/requests/021-ability-objects.md",
    game=InHand("ping", (-0.131, -0.218, -0.007), (-99.1, 4.5, 22.2), view=((-0.95, -1.75, -0.75), (-12, 0, -24)),
                carry=((-0.65, -0.95, -0.35), (0, 0, -24)), also=("patch",), ground=1.6),
    closeups=[
        Closeup("as the player sees it, from behind and above", at=(0, 0, 0), size=1.0, view=(0.3, 1, 0.75)),
        Closeup("front", at=(0, 0, 0), size=0.95, view=(-0.35, -1, 0.15)),
        Closeup("bumpers between the band and the top", at=(0, -0.15, 0.17), size=0.62, view=(-0.3, -1, 0.2)),
        Closeup("hinge that closes the band, at the back on its own left", at=(0.2, 0.2, 0), size=0.5, view=(1, 0.75, 0.3)),
        Closeup("top", at=(0, 0, 0.29), size=0.75, view=(-0.35, -0.6, 1)),
        Closeup("bottom", at=(0, 0, -0.29), size=0.75, view=(0.35, -0.6, -1)),
    ],
    notes=[
        "**Turned a little to the right:** `View` and `Carry` both turn the block 24 degrees, because without it the rolled-up sleeve cuts into the back corner of the block. Use the turn in both.",
        "**The thumb** lies on the band, in the gap below the upper end, between two bumpers.",
        "Both ends are the same, with the fins of the lower one turned a quarter. The small hinge on the band is at the back on its own left (+X, +Y in Blender).",
    ],
    known_problems=[],
    rounds=4,
)


def prefer(at, palm, thumb):
    """A thumb that points up, a palm flat against the side of the block, and a hand at the middle height."""
    return 5 * (1 - thumb.z) + 20 * (1 - palm.x) + 60 * max(abs(at.z + 0.03) - 0.03, 0)


def octagon(half, cut):
    """A square with cut corners, seen from above."""
    a, b = half, half - cut
    return [(-b, -a), (b, -a), (a, -b), (a, b), (b, a), (-b, a), (-a, b), (-a, -b)]


def build(m):
    top = 0.31
    band, band_cut, band_high = 0.27, 0.095, 0.120          # half the width, the cut corner, half the height
    end, end_cut = 0.246, 0.095
    end_low, end_high = 0.205, 0.290                        # the gap for the bumpers lies between band_high and end_low
    foot = 0.150                                            # the bumpers and their bolts stand here, on both sides
    p = m.part()

    # 1. the wide band
    p.add(prism(octagon(band, band_cut), 2 * band_high, "Z", color="Ping").bevel(0.018, where=lambda q: abs(q.z) > band_high - 0.001)
          .paint("Ping Dark", lambda c, n: n.z < -0.3).paint("Gunmetal", lambda c, n: abs(n.z) > 0.99))

    # 2. the two heavy ends, each on four rubber bumpers
    for s in (1, -1):
        plate = prism(octagon(end, end_cut), end_high - end_low, "Z", at=(0, 0, (end_low + end_high) / 2), color="Gunmetal")
        plate.bevel(0.018, "Gunmetal Light", where=lambda q: q.z > end_high - 0.001)
        plate.panel("top", 0.045, 0.030, "Ink", "Gunmetal")
        parts = [plate]
        for x in (-0.070, 0, 0.070):                        # cooling fins in the sunken middle
            parts.append(box((0.040, 0.250, 0.05), at=(x, 0, end_high - 0.029), color="Gunmetal Light"))
        middle = (band_high + end_low) / 2
        rubber = lathe([(0.046, band_high - 0.02), (0.064, band_high + 0.018), (0.040, middle), (0.064, end_low - 0.018), (0.046, end_low + 0.02)], 5, "Ink", spin=180)      # a corner points to +Y
        nut = lathe([(0.040, end_high - 0.035), (0.040, top)], 6, "Gunmetal Light")
        for x in (-foot, foot):
            for y in (-foot, foot):
                parts += [rubber.copy().rotate(z=math.degrees(math.atan2(-x, y))).move(x, y), nut.copy().move(x, y)]
        g = Group(*parts)
        if s < 0:
            g.rotate(x=180).rotate(z=90)
        p.add(g)

    # 3. the hinge that closes the band, on the cut corner at the back that the player sees
    out = (2 * band - band_cut) / math.sqrt(2)
    r, long, gap = 0.036, 0.088, 0.026
    barrel = lathe([(r, -long), (r, -gap), (r, gap), (r, long)], 6, at=(0, -out - 0.006, 0), colors=["Gunmetal Light", "Ink", "Gunmetal Light"])
    leaf = box((0.100, 0.05, 0.130), at=(0, -out + 0.011, 0), color="Gunmetal")
    p.add(Group(barrel, leaf).rotate(z=135))

if __name__ == "__main__":
    run(MODEL, build)
