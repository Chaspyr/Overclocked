"""mute_felt: the round piece of felt from Banner's belt, taken in the right hand. Two layers of cloth with a bar across them."""
import math
import os
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Vector
from oc import *
from oc.body import loft, place, surface
from oc.inhand import InHand

MODEL = Model(
    name="mute_felt",
    kind="effect",
    size=(0.75, 0.16, 0.75),
    max_triangles=900,
    colors=["Banner", "Cream", "Ink"],
    palette="agent",
    origin="custom",                            # the center of the full size
    request="Blender/requests/023-loop-banner-objects.md",
    game=InHand("banner", (0.065, -0.031, -0.179), (23.8, -113.9, -110.3), view=((-0.95, -1.75, -0.75), (10, 0, -4)),
                carry=((-0.65, -0.95, -0.35), (0, 0, 15))),
    closeups=[
        Closeup("front", at=(0, 0, 0), size=0.95, view=(-0.25, -1, 0.2)),
        Closeup("the two layers at the edge", at=(0.27, 0, 0.08), size=0.42, view=(1, -0.55, 0.35)),
        Closeup("upper end of the bar", at=(0.27, 0, 0.27), size=0.42, view=(0.35, -1, 0.75)),
        Closeup("back, as Banner sees it", at=(0, 0, 0), size=0.95, view=(0.43, 0.8, 0.34)),
        Closeup("stitches", at=(-0.17, -0.05, 0.17), size=0.42, view=(-0.6, -1, 0.5)),
        Closeup("the plain lower rim, where the hand holds it", at=(0.05, 0, -0.25), size=0.6, view=(0.3, -0.8, -1)),
    ],
    notes=[
        "The front is the light tone of the accent and the back the darker one. Both have the same stitches, and the bar goes around both sides.",
        "The hand holds the plain lower rim: the thumb lies on the back, the fingertips on the front, and both ends of the bar stay free.",
    ],
    known_problems=[],
    rounds=4,
)

SIDES = 18
HALF = 0.08                                     # half the full depth: the outside of the bar


ANGLES = (-11, 19, 72, 103, 134, 165, 197)      # the stitches, in degrees from +X to the top. None at the bottom, for the hand


def prefer(at, palm, thumb):
    """The palm lies under the lower rim and leans back a little, so that the fingertips reach the front of the felt.
    It stays on the +X side, so that the thumb leaves the end of the bar free."""
    return 60 * max(at.z + 0.20, 0) + 6 * max(0.45 - palm.z, 0) + 12 * max(0.38 - palm.y, 0) + 40 * max(0.065 - at.x, 0, at.x - 0.10)

def cloth(r, middle, way, color, seed, waves):
    """One thick layer of felt, cut by hand. way: -1 looks to the front, 1 to the back."""
    rng = random.Random(seed)
    rim = []
    for i in range(SIDES):
        a = 2 * math.pi * (i + 0.5 + rng.uniform(-0.14, 0.14)) / SIDES
        rim.append((a, r + sum(size * math.sin(n * a + turn) for n, size, turn in waves) + rng.uniform(-0.004, 0.004)))
    # (distance inward from the rim or share of the radius, height above the middle of the disc, unevenness)
    rings = [(0.55, None, 0.060, 0.004), (None, 0.046, 0.054, 0.003), (None, 0.014, 0.040, 0.002), (None, 0, 0.018, 0.003), (None, 0.022, -0.012, 0)]
    v, f = [(middle[0], way * 0.063, middle[1])], []
    for share, inward, high, uneven in rings:
        for a, far in rim:
            d = far * share if share else far - inward
            v.append((middle[0] + d * math.cos(a), way * (high + rng.uniform(-uneven, uneven)), middle[1] + d * math.sin(a)))
    ring = lambda k, i: 1 + k * SIDES + i % SIDES
    f += [(0, ring(0, i), ring(0, i + 1)) for i in range(SIDES)]
    for k in range(len(rings) - 1):
        f += [(ring(k, i), ring(k + 1, i), ring(k + 1, i + 1), ring(k, i + 1)) for i in range(SIDES)]
    f.append(tuple(ring(len(rings) - 1, i) for i in reversed(range(SIDES))))
    return raw(v, f, color)


def stitch(length, width, high):
    """One thick thread that comes out of the cloth and dives in again. It lies along X and faces the front."""
    def across(x, w, top, low):
        return [Vector((x, low, -w / 2)), Vector((x, -top, -w * 0.30)), Vector((x, -top, w * 0.30)), Vector((x, low, w / 2))]
    return loft([across(-length / 2, width * 0.75, 0.001, 0.014), across(-length * 0.30, width, high, 0.014),
                 across(length * 0.30, width, high, 0.014), across(length / 2, width * 0.75, 0.001, 0.014)], "Cream")


def bar(long, wide):
    """A strap around the felt, over the front and the back. Its two ends are sewn flat together past the rim."""
    def across(x, w, y):
        c = 0.016
        return [Vector((x, -y, -w + c)), Vector((x, -y, w - c)), Vector((x, -y + c, w)), Vector((x, y - c, w)),
                Vector((x, y, w - c)), Vector((x, y, -w + c)), Vector((x, y - c, -w)), Vector((x, -y + c, -w))]
    w = wide / 2
    half = [across(long, w - 0.016, 0.032), across(long - 0.020, w, 0.048), across(0.320, w - 0.001, 0.070)]
    strap = loft([[Vector((-p.x, p.y, p.z)) for p in r] for r in half] + [across(0, w - 0.007, HALF)] + half[::-1], "Ink")
    # one stitch right through each end. It shows on both sides
    y = 0.069
    ends = [prism([(-0.048, 0), (-0.033, -y), (0.033, -y), (0.048, 0), (0.033, y), (-0.033, y)], 0.030, axis="X", color="Cream").rotate(x=90, y=lean).move(x)
            for x, lean in ((-0.415, 8), (0.415, -7))]
    return Group(strap, *ends)


def build(m):
    wide = 0.112                                # the bar
    long = 0.375 * math.sqrt(2) - wide / 2 + 0.014      # so that its corners reach the full size
    far = 0.258                                 # the stitches, from the middle
    p = m.part()

    # 1. two layers of felt, each cut by hand and not quite on top of each other
    front = cloth(0.322, (0.011, 0.009), -1, "Banner", 3, ((3, 0.009, 0.4), (5, 0.006, 2.0)))
    back = cloth(0.330, (-0.011, -0.007), 1, "Banner Dark", 8, ((3, 0.009, 2.6), (4, 0.007, 0.9)))
    p.add(front, back)

    # 2. the bar, from the lower corner at -X to the upper one at +X, as on her belt
    p.add(bar(long, wide).rotate(y=-45))

    # 3. thick stitches along the edge, front and back. None where the hand holds it
    rng = random.Random(11)
    for layer, side, angles in ((front, -1, ANGLES), (back, 1, ANGLES)):
        for angle in angles:
            a = math.radians(angle + rng.uniform(-2, 2))
            d = far + rng.uniform(-0.006, 0.006)
            q, n = surface(layer, (d * math.cos(a), side, d * math.sin(a)), (0, -side, 0))
            lean = a + math.radians(12 + rng.uniform(-6, 6)) * side
            p.add(place(stitch(0.098 + rng.uniform(-0.009, 0.009), 0.042, 0.018), q, n, (math.cos(lean), 0, math.sin(lean))))


if __name__ == "__main__":
    run(MODEL, build)
