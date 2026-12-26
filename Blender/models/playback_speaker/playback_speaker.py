"""playback_speaker: the small square speaker from Byte's belt, taken in the right hand. He throws it, and it plays fake sounds."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.inhand import InHand

MODEL = Model(
    name="playback_speaker",
    kind="effect",
    size=(0.5, 0.36, 0.5),                       # it is 0.54 high, within the 0.05 of the request: that is for the opening in the handle
    max_triangles=900,
    colors=["Gunmetal", "Ink", "Byte", "Leather"],
    palette="agent",
    origin="custom",                             # the center of the full size
    request="Blender/requests/024-byte-branch-objects.md",
    game=InHand("byte", (-0.088, -0.037, -0.233), (-45.7, -53.9, -38.9), view=((-0.95, -1.75, -0.72), (0, 0, -6)), floors=2.4),
    closeups=[
        Closeup("front", at=(0, 0, 0), size=0.72, view=(-0.25, -1, 0.2)),
        Closeup("the large cone", at=(0, -0.13, -0.08), size=0.42, view=(-0.6, -1, 0.45)),
        Closeup("back, as the player sees it", at=(0, 0, 0), size=0.72, view=(0.35, 1, 0.35)),
        Closeup("the small cone", at=(0, 0.13, -0.07), size=0.40, view=(0.6, 1, 0.5)),
        Closeup("handle with leather", at=(0, 0, 0.18), size=0.55, view=(-0.5, -0.8, 0.75)),
        Closeup("its own left side", at=(0.2, 0, -0.03), size=0.65, view=(1, -0.35, 0.3)),
        Closeup("from below", at=(0, 0, -0.2), size=0.70, view=(0.4, -0.6, -1)),
    ],
    notes=[
        "**Hold:** from below, at the lower corner on Byte's right. The fingertips end at the lower edge of the front, so the large cone, both ports and the handle stay free, and the thumb lies against the side.",
        "**Height:** 0.54 instead of 0.5, for a real opening in the handle. Standing on the ground at 2.4 times, its center is 0.65 above the floor.",
    ],
    known_problems=[
        "About a third of the flat of the palm touches the speaker, because the hand holds it at a corner. With the palm flat below it, the fingers cover the lower half of the large cone.",
    ],
    rounds=4,
)


def prefer(at, palm, thumb):
    """From below: the palm looks up, and the fingertips stay off the large cone in front."""
    cost = 6 * max(0.60 - palm.z, 0) + 40 * max(at.z + 0.14, 0)
    for y in (0.116, 0.040, -0.040, -0.118):     # the four fingertips, seen from the hold point
        tip = at + palm * 0.08 - thumb * y + palm.cross(thumb) * 0.068
        if tip.y < 0:
            cost += 40 * max(0.125 - math.hypot(tip.x, tip.z + 0.0825), 0)
    return cost

def build(m):
    bottom, top, high = -0.270, 0.105, 0.270     # the case, and the top of the handle
    wide, deep, cut = 0.225, 0.143, 0.048        # half the width and depth of the case, and its cut corners
    mid = (bottom + top) / 2
    p = m.part()
    to = lambda r, sides: r / math.cos(math.pi / sides)     # from the middle of a flat side to a corner

    # 1. the case, with cut corners as on the belt
    corners = [(wide - cut, top), (wide, top - cut), (wide, bottom + cut), (wide - cut, bottom)]
    case = prism(corners + [(-x, z) for x, z in reversed(corners)], 2 * deep, color="Gunmetal").bevel(0.014, "Gunmetal Light", angle=50)
    p.add(case)

    # 2. a large cone in front and a smaller one behind: a ring, a soft roll, a deep funnel, and the accent cap down in it
    def cone(side, z, r, sides, floor, cap):
        """r: inside of the ring. floor: how deep the funnel goes, from the middle. cap: radius of the cap."""
        lip = r - 0.022
        funnel = [(cap - 0.012, floor), (lip, deep - 0.020), (lip + 0.011, deep - 0.004), (r + 0.012, deep - 0.026), (r + 0.012, deep + 0.05)]
        case.cut(lathe([(to(a, sides), b) for a, b in funnel], sides, axis=side, at=(0, 0, z), colors=["Ink", "Gunmetal", "Ink", "Ink"]))
        ring = [(r, deep - 0.040), (r + 0.030, deep - 0.040), (r + 0.030, deep + 0.027), (r + 0.004, 0.180)]
        p.add(lathe([(to(a, sides), b) for a, b in ring], sides, axis=side, ring=True, at=(0, 0, z), color="Gunmetal Light"))
        dome = [(cap, floor - 0.020), (cap, floor + 0.034), (cap * 0.74, floor + 0.068), (cap * 0.30, floor + 0.084)][:4 if sides == 12 else 3]
        p.add(lathe([(to(a, 8), b) for a, b in dome], 8, axis=side, at=(0, 0, z), color="Byte"))
    cone("front", mid, 0.138, 12, 0.050, 0.076)
    cone("back", mid + 0.012, 0.112, 10, 0.070, 0.062)

    # 3. a round port in each side
    for s, side in ((1, "right"), (-1, "left")):
        z = mid - 0.035
        case.cut(cylinder(to(0.060, 6), 0.1, at=(s * (wide - 0.034 + 0.05), 0, z), color="Ink", sides=6, axis=side))
        p.add(cylinder(to(0.034, 6), 0.06, at=(s * (wide - 0.036), 0, z), color="Byte", sides=6, axis=side))

    # 4. a handle bent from a strip of tin, a little crooked, riveted to the sides
    t = 0.042
    outer = [(-0.243, 0.004), (-0.243, 0.176), (-0.170, 0.258), (0.150, 0.266), (0.243, 0.196), (0.243, 0.004)]
    inner = [(0.243 - t, 0.004), (0.243 - t, 0.176), (0.136, 0.266 - t), (-0.152, 0.258 - t), (-0.243 + t, 0.160), (-0.243 + t, 0.004)]
    p.add(prism(outer + inner, 0.105, color="Gunmetal Light"))
    for s in (-1, 1):
        p.add(cylinder(0.026, 0.036, at=(s * 0.235, 0, 0.044), color="Gunmetal", sides=6, axis="X"))

    # 5. a strip of leather wound around it, each turn a little different
    for x, d, h in ((-0.070, 0.128, 0.066), (-0.006, 0.142, 0.076), (0.060, 0.130, 0.068)):
        p.add(box((0.068, d, h), at=(x, 0, 0.2325 + x * 0.025), color="Leather", rot=(0, 0, 7)))

    # 6. screws in the corners
    for y, side, spots in ((-1, "front", (bottom + 0.048, top - 0.048)), (1, "back", (top - 0.048,))):
        for x in (-0.186, 0.186):
            for z in spots:
                p.add(cylinder(0.022, 0.06, at=(x, y * (deep - 0.018), z), color="Gunmetal Light", sides=6, axis=side))

if __name__ == "__main__":
    run(MODEL, build)
