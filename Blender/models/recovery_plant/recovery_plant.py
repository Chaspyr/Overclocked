"""recovery_plant: the clay pot from Branch's belt with its plant grown up. It stands on the map and heals her teammates."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Vector
from oc import *
from oc.ground import Standing

MODEL = Model(
    name="recovery_plant",
    kind="effect",
    size=(1.5, 1.5, 2.5),
    max_triangles=1500,
    colors=["Hair Ginger", "Leather", "Branch", "Hair Blonde"],
    palette="agent",
    request="Blender/requests/024-byte-branch-objects.md",
    game=Standing(),
    closeups=[
        Closeup("front, from the eyes of a player", at=(0, 0, 1.35), size=2.7, view=(-0.25, -1, 0.35)),
        Closeup("back, from the eyes of a player", at=(0, 0, 1.35), size=2.7, view=(0.3, 1, 0.35)),
        Closeup("heart and lower leaves", at=(0, -0.2, 1.3), size=1.5, view=(-0.6, -1, 0.3)),
        Closeup("rim, soil and stake", at=(0.3, 0.3, 1.1), size=1.3, view=(0.8, 1, 0.6)),
        Closeup("from above", at=(0, 0, 1.3), size=1.9, view=(0.02, -0.15, 1)),
        Closeup("top", at=(0, 0, 2.05), size=1.3, view=(0.7, -1, 0.4)),
    ],
    rounds=5,
)

ARCH = ((0, 0.42), (0.22, 0.82), (0.44, 1.0), (0.66, 0.82), (0.85, 0.44))      # one ring more, for a leaf that hangs over
SIDES = 12
FLAT = math.cos(math.pi / SIDES)                 # from the middle of a flat side to a corner


def clay_pot(k=1.0):
    """The clay pot with its soil, standing on z = 0. k: its scale. 0.42 high and 0.44 wide at k = 1. From recovery_pot.py."""
    outline = [                                  # (distance to a flat side, height), color of the ring above it
        (0.112, 0.000, "Hair Ginger Dark"),
        (0.126, 0.016, "Hair Ginger"),
        (0.160, 0.318, "Hair Ginger Dark"),
        (0.198, 0.324, "Hair Ginger Dark"),      # the underside of the rim
        (0.214, 0.339, "Hair Ginger"),
        (0.216, 0.402, "Hair Ginger Light"),
        (0.204, 0.420, "Hair Ginger Light"),
        (0.172, 0.420, "Hair Ginger Dark"),
        (0.160, 0.350, None)]
    pot = lathe([(r / FLAT, z) for r, z, _ in outline], SIDES, colors=[c for *_, c in outline[:-1]])
    # the soil: a low, uneven heap that starts below the rim
    soil = lathe([(0.130, 0.300), (0.172, 0.345), (0.172, 0.368), (0.095, 0.388), (0, 0.392)], 9, "Leather", spin=11)
    for i, p in enumerate(soil.v):
        if i >= 18:
            p.z += (0.010, -0.006, 0.004, -0.009, 0.007, 0.0, -0.007)[i * 5 % 7]
    # the hole at the bottom that lets the water out
    pot.cut(cylinder(0.034, 0.10, at=(0, 0, 0), color="Leather", sides=6))
    return Group(pot, soil).scale(k, k, k)


def leaf(angle, start, middle, tip, wide, colors, thick=0.11, side=0.0, fold=0.35, rings=((0, 0.42), (0.26, 0.90), (0.50, 1.0), (0.76, 0.62))):
    """A thick, pointed leaf with a fold along its middle, as in recovery_pot.py. start, middle, tip: (distance to the axis, height);
    the leaf bends toward middle. side: how far the tip lies beside its direction.
    colors: left half, right half, and the two halves of the outside of the leaf. rings: (place along the leaf, share of the width)."""
    a = math.radians(angle)
    out, across = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))
    p0, p1, p2 = (out * r + Vector((0, 0, z)) for r, z in (start, middle, tip))
    p2 += across * side
    places, rings = rings, []
    for t, w in places:
        c = p0 * (1 - t) ** 2 + p1 * 2 * t * (1 - t) + p2 * t * t
        d = ((p1 - p0) * (1 - t) + (p2 - p1) * t).normalized()
        s = (across - d * across.dot(d)).normalized()
        n = d.cross(s)
        if n.dot(out) > 0 or (abs(n.dot(out)) < 1e-6 and n.z < 0):
            n = -n                               # to the inside and the top of the leaf
        if d.z < 0:
            n = -n if n.z < 0 else n             # past the highest point of a leaf that hangs over
        w, h = w * wide, thick / 2
        lift = fold * w
        rings.append([c - s * w + n * (lift + h * 0.5), c + n * h * 0.6, c + s * w + n * (lift + h * 0.5),
                      c + s * w + n * (lift - h * 0.7), c - n * h * 1.6, c - s * w + n * (lift - h * 0.7)])
    left, right, under_right, under_left = colors
    tones, n = (left, right, right, under_right, under_left, left), len(rings)
    v = [q for ring in rings for q in ring] + [p2]
    f, c = [(5, 4, 3, 2, 1, 0)], [under_left]
    for b in range(n):                           # the last ring runs to one point
        for i in range(6):
            j = (i + 1) % 6
            f.append((b * 6 + i, b * 6 + j, b * 6 + 6 + j, b * 6 + 6 + i) if b < n - 1 else (b * 6 + i, b * 6 + j, len(v) - 1))
            c.append(tones[i])
    return raw(v, f, c)


def build(m):
    p = m.part()
    K = 2.4                                      # how much larger than the pot in the hand
    WIDE, HIGH = 1.5, 2.5
    p.add(clay_pot(K))

    light, green, dark = "Branch Light", "Branch", "Branch Dark"
    # the closed, dark heart behind the leaves, so that nobody can look through the plant
    p.add(lathe([(0.22, 0.88), (0.34, 1.08), (0.355, 1.36), (0.27, 1.62), (0, 1.80)], 7, dark, spin=9))

    low = (dark, green, dark, dark)
    mid = (green, light, green, dark)
    high = (light, green, green, dark)          # a dark half outside, or the top fades into the floor in gray
    leaves = [
        # layer 1: broad, hanging over the rim. angle, start, middle, tip, half width. The gap at 90 is for the stake
        leaf(8, (0.14, 0.93), (0.46, 1.50), (0.76, 1.08), 0.235, low, side=0.05, fold=0.2, rings=ARCH),
        leaf(54, (0.14, 0.93), (0.44, 1.42), (0.78, 1.13), 0.180, low, side=-0.06, fold=0.2, rings=ARCH),
        leaf(127, (0.14, 0.93), (0.44, 1.46), (0.78, 1.04), 0.185, low, side=0.05, fold=0.2, rings=ARCH),
        leaf(173, (0.14, 0.93), (0.46, 1.52), (0.76, 1.16), 0.235, low, side=0.04, fold=0.2, rings=ARCH),
        leaf(222, (0.14, 0.93), (0.45, 1.47), (0.79, 1.05), 0.240, low, side=-0.03, fold=0.2, rings=ARCH),
        leaf(271, (0.14, 0.93), (0.46, 1.54), (0.76, 1.14), 0.235, low, side=0.05, fold=0.2, rings=ARCH),
        leaf(319, (0.14, 0.93), (0.44, 1.48), (0.79, 1.06), 0.235, low, side=-0.04, fold=0.2, rings=ARCH),
        # layer 2: the broadest leaves, as wide as the first layer, so that the plant is a bush and not a cone
        leaf(33, (0.12, 1.10), (0.34, 1.72), (0.76, 1.83), 0.255, mid, side=0.05, rings=ARCH),
        leaf(104, (0.12, 1.10), (0.32, 1.80), (0.72, 1.70), 0.245, mid, side=-0.05, rings=ARCH),
        leaf(186, (0.12, 1.10), (0.34, 1.74), (0.74, 1.89), 0.255, mid, rings=ARCH),
        leaf(246, (0.12, 1.10), (0.33, 1.72), (0.74, 1.70), 0.245, mid, side=0.05, rings=ARCH),
        leaf(312, (0.12, 1.10), (0.33, 1.78), (0.76, 1.86), 0.250, mid, side=-0.04, rings=ARCH),
        # layer 3: up and outward
        leaf(68, (0.08, 1.35), (0.18, 1.98), (0.56, 2.20), 0.210, high, side=0.04),
        leaf(143, (0.08, 1.35), (0.17, 1.95), (0.52, 2.07), 0.205, high, side=-0.04),
        leaf(214, (0.08, 1.35), (0.18, 2.00), (0.55, 2.24), 0.185, high),
        leaf(286, (0.10, 1.35), (0.20, 1.92), (0.52, 2.08), 0.210, high, side=0.05),
        leaf(358, (0.07, 1.38), (0.15, 2.02), (0.55, 2.17), 0.205, high, side=-0.03),
        # the top
        leaf(232, (0.07, 1.46), (0.13, 2.02), (0.25, 2.30), 0.155, (light, green, green, dark), side=0.04),
        leaf(84, (0.03, 1.47), (0.00, 2.10), (0.07, 2.50), 0.200, (green, dark, light, green), side=-0.04),
    ]
    p.add(*fitted(leaves, WIDE, HIGH))

    # as in the small pot: baked clay balls on the soil, and the wooden stake
    for a, r, size in ((40, 0.36, 0.13), (240, 0.36, 0.13)):
        x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        p.add(blob((size, size, size * 0.85), at=(x, y, 0.925), color="Hair Ginger Dark", detail=1))
    stake = prism([(-0.065, 0), (0.065, 0), (0.065, 0.54), (-0.065, 0.63)], 0.11, color="Hair Blonde")
    stake.bevel(0.022, "Hair Blonde Light", where=lambda c: c.z > 0.05)
    p.add(stake.rotate(x=-9, y=5).rotate(z=-1).move(0.0, 0.35, 0.82))


def fitted(leaves, wide, high):
    """The leaves, stretched a little so that their tips end exactly at the full size."""
    g = Group(*leaves)
    a, b = g.bounds()
    g.move(-(a.x + b.x) / 2, -(a.y + b.y) / 2, 0).scale(wide / (b.x - a.x), wide / (b.y - a.y), 1)
    return [g.move(0, 0, high - b.z)]


if __name__ == "__main__":
    run(MODEL, build)
