"""recovery_pot: the clay pot with a young plant from Branch's belt, taken in the right hand."""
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
    name="recovery_pot",
    kind="effect",
    size=(0.5, 0.5, 0.8),
    max_triangles=900,
    colors=["Hair Ginger", "Leather", "Branch", "Hair Blonde"],
    palette="agent",
    origin="custom",                             # the center of the full size
    request="Blender/requests/024-byte-branch-objects.md",
    game=InHand("branch", (-0.047, -0.071, -0.262), (-98.7, -41.6, 6.2), view=((-0.88, -1.75, -0.72), (0, 0, 0))),
    closeups=[
        Closeup("as the player sees it, from behind and above", at=(0, 0, 0.05), size=1.0, view=(0.35, 1, 0.75)),
        Closeup("front", at=(0, 0, 0), size=0.95, view=(-0.25, -1, 0.2)),
        Closeup("leaves from the front", at=(0, 0, 0.2), size=0.6, view=(-0.5, -1, 0.5)),
        Closeup("rim, soil and stake from behind", at=(0.05, 0.05, 0.04), size=0.55, view=(0.5, 1, 0.8)),
        Closeup("from above", at=(0, 0, 0.1), size=0.7, view=(0.02, -0.15, 1)),
        Closeup("from below", at=(0, 0, -0.3), size=0.75, view=(0.3, -0.6, -1)),
    ],
    notes=[
        "**Hold:** the hand carries the pot from below and from her right, tilted by about 42 degrees. Four fingers lie around the front of the pot, the thumb behind it, and everything stays below the rim.",
        "**For recovery_plant:** `clay_pot(k)` makes the pot with its soil, standing on z = 0, and `leaf(...)` makes one folded leaf.",
        "The wooden stake is in Hair Blonde, the same color as the handle of the tool in the pocket of her apron.",
    ],
    rounds=5,
)

SIDES = 12
FLAT = math.cos(math.pi / SIDES)                 # from the middle of a flat side to a corner
BASE = -0.4                                      # the bottom of the pot, seen from the center of the full size


def prefer(at, palm, thumb):
    """Upright, with the thumb on top, around the pot below the rim."""
    return 5 * (1 - thumb.z) + 30 * max(abs(at.z + 0.26) - 0.05, 0)


def clay_pot(k=1.0):
    """The clay pot with its soil, standing on z = 0. k: its scale. 0.42 high and 0.44 wide at k = 1."""
    outline = [                                  # (distance to a flat side, height), color of the ring above it
        (0.112, 0.000, "Hair Ginger Dark"),
        (0.126, 0.016, "Hair Ginger"),
        (0.160, 0.318, "Hair Ginger Dark"),      # the body, plain for the hand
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


def leaf(angle, start, middle, tip, wide, colors, thick=0.050, side=0.0, fold=0.35):
    """A thick, pointed leaf with a fold along its middle. start, middle, tip: (distance to the axis, height); the leaf bends toward
    middle. side: how far the tip lies beside its direction. colors: left half, right half, and the outside of the leaf."""
    a = math.radians(angle)
    out, across = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))
    p0, p1, p2 = (out * r + Vector((0, 0, z)) for r, z in (start, middle, tip))
    p2 += across * side
    rings = []
    for t, w, h in ((0, 0.42, 1.0), (0.26, 0.86, 1.0), (0.52, 1.0, 1.0), (0.78, 0.62, 0.95)):
        c = p0 * (1 - t) ** 2 + p1 * 2 * t * (1 - t) + p2 * t * t
        d = ((p1 - p0) * (1 - t) + (p2 - p1) * t).normalized()
        s = (across - d * across.dot(d)).normalized()
        n = d.cross(s)
        if n.dot(out) > 0 or (abs(n.dot(out)) < 1e-6 and n.z < 0):
            n = -n                               # to the inside and the top of the leaf
        w, h = w * wide, h * thick / 2
        lift = fold * w
        rings.append([c - s * w + n * (lift + h * 0.5), c + n * h * 0.6, c + s * w + n * (lift + h * 0.5),
                      c + s * w + n * (lift - h * 0.7), c - n * h * 1.6, c - s * w + n * (lift - h * 0.7)])
    left, right, back = colors
    tones, n = (left, right, right, back, back, left), len(rings)
    v = [q for ring in rings for q in ring] + [p2]
    f, c = [(5, 4, 3, 2, 1, 0)], [back]
    for b in range(n):                           # the last ring runs to one point
        for i in range(6):
            j = (i + 1) % 6
            f.append((b * 6 + i, b * 6 + j, b * 6 + 6 + j, b * 6 + 6 + i) if b < n - 1 else (b * 6 + i, b * 6 + j, len(v) - 1))
            c.append(tones[i])
    return raw(v, f, c)


def build(m):
    p = m.part()
    p.add(clay_pot().move(0, 0, BASE))

    # the leaves, from low and wide to high in the middle. Uneven angles, so that they never make a cross
    light, green, dark = "Branch Light", "Branch", "Branch Dark"
    plant = [
        leaf(-62, (0.030, 0.365), (0.115, 0.545), (0.286, 0.600), 0.062, (green, light, dark), side=0.02),
        leaf(6, (0.030, 0.365), (0.135, 0.530), (0.250, 0.500), 0.054, (green, light, green), side=-0.02),
        leaf(74, (0.030, 0.365), (0.105, 0.560), (0.258, 0.640), 0.060, (light, green, dark)),
        leaf(143, (0.030, 0.365), (0.130, 0.530), (0.284, 0.520), 0.056, (green, light, green), side=0.03),
        leaf(212, (0.030, 0.365), (0.108, 0.560), (0.281, 0.622), 0.060, (light, green, dark), side=-0.02),
        leaf(-128, (0.014, 0.365), (0.040, 0.590), (0.135, 0.712), 0.054, (light, green, green), side=0.02),
        leaf(70, (0.004, 0.365), (0.000, 0.600), (0.060, 0.801), 0.060, (light, green, green), side=-0.02),
    ]
    p.add(*(x.move(0, 0, BASE) for x in plant))

    # a few baked clay balls on the soil, and a small wooden stake for the young plant
    for a, r, size in ((108, 0.122, 0.060), (134, 0.118, 0.050), (-26, 0.122, 0.056)):
        x, y = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        p.add(blob((size, size, size * 0.85), at=(x, y, BASE + 0.386), color="Hair Ginger Dark", detail=1))
    stake = prism([(-0.029, 0), (0.029, 0), (0.029, 0.232), (-0.029, 0.272)], 0.052, color="Hair Blonde")
    stake.bevel(0.010, "Hair Blonde Light", where=lambda c: c.z > 0.03)
    p.add(stake.rotate(x=-7, y=13).rotate(z=20).move(0.082, 0.080, BASE + 0.345))

if __name__ == "__main__":
    run(MODEL, build)
