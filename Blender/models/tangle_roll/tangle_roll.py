"""tangle_roll: the roll of thick green cable from Branch's belt, taken in the right hand. She throws it, and it becomes a patch of cable."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Vector
from oc import *
from oc.body import loft, place, slab
from oc.inhand import InHand

MODEL = Model(
    name="tangle_roll",
    kind="effect",
    size=(0.6, 0.24, 0.6),
    max_triangles=900,
    colors=["Branch", "Gunmetal", "Leather"],
    palette="agent",
    origin="custom",                             # the center of the full size, with the plug
    request="Blender/requests/024-byte-branch-objects.md",
    game=InHand("branch", (-0.180, -0.045, -0.042), (-98.5, -7.9, 12.6), view=((-0.95, -1.75, -0.72), (0, 0, -15))),
    closeups=[
        Closeup("front", at=(0, 0, 0), size=0.85, view=(-0.25, -1, 0.2)),
        Closeup("back, as the player sees it", at=(0, 0, 0), size=0.85, view=(0.3, 1, 0.35)),
        Closeup("plug from the front", at=(0.23, 0, 0.16), size=0.42, view=(0.3, -1, 0.4)),
        Closeup("plug from behind", at=(0.23, 0, 0.16), size=0.42, view=(0.4, 1, 0.5)),
        Closeup("the loose end comes out from between the windings", at=(0.12, 0, -0.22), size=0.5, view=(0.7, -0.3, -0.7)),
        Closeup("windings from above, with a strip", at=(-0.05, 0, 0.22), size=0.55, view=(-0.3, -0.7, 1)),
        Closeup("side where the hand holds", at=(-0.25, 0, -0.05), size=0.55, view=(-1, -0.6, 0.3)),
    ],
    notes=[
        "**Hold:** at the side on her right, around the bundle and through the hole. The plug, both strips and more than half of the hole stay free.",
        "**Six windings:** three outside, two inside, and the loose end, which crosses the outer ones and ends in the plug.",
    ],
    known_problems=["Straight from the front, the black outline shows the ring, the hole and the plug, but not the grooves between the windings. Those show in the outline from above."],
    rounds=3,
)

SIDES = 14
WIRE = 0.043                                     # half the thickness of the cable, to a corner
# the five windings, as places in the cross-section: (distance to the middle of the ring, y)
A, B, C, D, E = (0.232, -0.080), (0.236, 0.0), (0.232, 0.080), (0.174, 0.042), (0.174, -0.042)
STRIPS = (93, -62)                              # degrees around the ring, 0 is +X and 90 is up
HAND = 180


def spot(a, r, y=0.0):
    """A point around the middle of the ring."""
    return Vector((r * math.cos(math.radians(a)), y, r * math.sin(math.radians(a))))


def off(a, b):
    return abs((a - b + 180) % 360 - 180)


def loose(k, a):
    """How far winding k lies out of its place at angle a: tight below the strips and in the hand, looser in between."""
    free = min(1, min(off(a, s) for s in STRIPS) / 40) * min(1, max(off(a, HAND) - 35, 0) / 25)
    t = math.radians(a)
    dr = 0.010 * math.sin(2 * t + 2.1 * k) + 0.009 * math.sin(3 * t + 1.3 * k)
    dy = 0.010 * math.sin(2 * t + 1.7 * k + 1)
    return dr * free, dy * free


def windings():
    """The bundle: one closed skin around five windings, with a deep groove between every two."""
    order = [(A, (-135, -75, -15)), (B, (-32, 32)), (C, (15, 75, 135)), (D, (90, 150, 210)), (E, (150, 210, 270))]
    between = [(0.239, -0.040), (0.239, 0.040), (0.202, 0.057), (0.166, 0.0), (0.202, -0.057)]    # the grooves after each winding
    v, n = [], 0
    for s in range(SIDES):
        a = 360 * (s + 0.5) / SIDES
        ring = []
        for k, ((r, y), turns) in enumerate(order):
            dr, dy = loose(k, a)
            ring += [spot(a, r + dr + WIRE * math.cos(math.radians(p)), y + dy + WIRE * math.sin(math.radians(p))) for p in turns]
            er, ey = loose((k + 1) % 5, a)
            ring.append(spot(a, between[k][0] + (dr + er) / 2, between[k][1] + (dy + ey) / 2))
        n = len(ring)
        v += ring
    colors = []
    for _, turns in order:
        colors += ["Branch"] * (len(turns) - 1) + ["Branch Dark"] * 2
    f, c = [], []
    for s in range(SIDES):
        t = (s + 1) % SIDES
        for i in range(n):
            j = (i + 1) % n
            f.append((s * n + i, s * n + j, t * n + j, t * n + i))
            c.append(colors[i])
    return raw(v, f, c)


def strip(a, half, low, high, wide, lean, tongue=False):
    """A strip of Leather around the bundle. low, high: its inner and outer distance to the middle. wide: half its size in y.
    tongue: the end that is pulled through and lies over it, on the side of the player."""
    def ring(t, k):
        lo, hi, w, cut = low + k, high - k, wide - k, 0.034
        return [Vector((r, y, t)) for r, y in ((lo, -w + cut * 1.7), (lo + cut * 1.4, -w), (hi - cut, -w), (hi, -w + cut), (hi, w - cut), (hi - cut, w), (lo + cut * 1.4, w), (lo, w - cut * 1.7))]
    band = loft([ring(-half, 0.010), ring(-half + 0.010, 0), ring(half - 0.010, 0), ring(half, 0.010)], "Leather")
    if tongue:
        band = Group(band, box((0.040, 0.085, 0.052), at=(high - 0.004, 0.050, -0.002), color="Leather", rot=(-13, 0, 0)))
    return band.spin(lean, "X").spin(-a, "Y")


def plug():
    """The plug of tangle_cable, small: a wide front plate, a grip that gets narrower, a collar and two upright blades.
    The prongs point to -Y, the cable goes in at y = 0. Its thickness lies around z = 0."""
    k, high = 0.077, 0.104
    rows = [(-0.150, k - 0.010, high - 0.020, "Gunmetal Light"), (-0.138, k, high, "Gunmetal"), (-0.098, k, high, "Gunmetal Light"),
            (-0.084, 0.060, 0.080, "Gunmetal"), (-0.034, 0.053, 0.072, "Gunmetal"), (-0.028, 0.063, 0.086, "Gunmetal"), (0, 0.060, 0.082, "Gunmetal")]
    body = loft([slab(y, w, -h / 2, h / 2, c=0.35) for y, w, h, _ in rows], [r[3] for r in rows[:-1]])
    body.paint("Gunmetal", "front")

    def prong(x):
        def four(y, q):
            return [(x + s * 0.0195 * q, y, t * 0.032 * q) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        return loft([four(-0.236, 0.75), four(-0.222, 1), four(-0.140, 1)], "Gunmetal Light")
    return Group(body, prong(-0.039), prong(0.039))


def build(m):
    p = m.part()
    # 1. the bundle, and the strips that hold it together. The lower one also holds the loose end
    parts = [windings(),
             strip(STRIPS[0], 0.036, 0.121, 0.290, 0.137, 7, tongue=True),
             strip(STRIPS[1], 0.036, 0.121, 0.319, 0.137, -6)]
    # 2. the loose end: it comes out from between the windings, crosses them and leaves the ring
    tail = [spot(-114, 0.234, 0.074), spot(-88, 0.262, 0.060), spot(-62, 0.272, 0.040), spot(-36, 0.278, 0.020), spot(-12, 0.288, 0.004), Vector((0.297, 0, 0.050)), Vector((0.292, 0, 0.125))]
    end = pipe(tail, 0.042, "Branch", 6)
    end.v[:6] = [tail[0] + (q - tail[0]) * 0.5 for q in end.v[:6]]        # its start stays hidden inside the bundle
    parts.append(end)
    # 3. the plug at its end
    parts.append(place(plug(), (0.293, 0, 0.100), Vector((0.055, 0, 1)), (0.15, -1, 0)))
    whole = Group(*parts)
    low, high = whole.bounds()
    p.add(whole.move(*(-(low + high) / 2)))
    print("oc> SIZE", tuple(round(x, 3) for x in high - low), "middle of the ring", tuple(round(x, 3) for x in -(low + high) / 2))


def prefer(at, palm, thumb):
    """At its side: the palm looks to the hole, low enough to keep the thumb and the index finger off the upper strip, and the thumb is not turned far up."""
    return 6 * max(0.8 - palm.x, 0) + 40 * max(abs(at.z + 0.055) - 0.015, 0) + 2 * max(abs(thumb.z) - 0.35, 0)


if __name__ == "__main__":
    run(MODEL, build)
