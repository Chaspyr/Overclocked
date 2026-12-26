"""windup_key: the large wind-up key from Byte's back, taken in the right hand. With it he winds up five mice at once."""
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
    name="windup_key",
    kind="effect",
    size=(0.66, 0.16, 0.8),
    max_triangles=900,
    colors=["Byte", "Gunmetal", "Ink"],
    palette="agent",
    origin="custom",                             # the center of the full size
    request="Blender/requests/024-byte-branch-objects.md",
    game=InHand("byte", (0.063, -0.038, -0.155), (-94.3, -0.1, 29.6), view=((-0.95, -1.75, -0.72), (-10, 0, -20))),
    closeups=[
        Closeup("front", at=(0, 0, 0), size=1.0, view=(-0.25, -1, 0.15)),
        Closeup("back, as the player sees it", at=(0, 0, 0), size=1.0, view=(0.3, 1, 0.35)),
        Closeup("one wing with its hole", at=(0.19, -0.03, 0.22), size=0.48, view=(-0.5, -1, 0.4)),
        Closeup("bar, rivets and collar", at=(0, -0.05, 0.10), size=0.42, view=(-0.5, -1, 0.35)),
        Closeup("between the wings from above", at=(0, 0, 0.3), size=0.75, view=(0.15, 0.5, 1)),
        Closeup("square socket", at=(0, 0, -0.38), size=0.36, view=(-0.45, -0.7, -1)),
    ],
    notes=[
        "**Hold:** the hand closes around the shaft with the thumb up, just below the collar. Both wings with their holes stay free above it, and the square end sticks out below the little finger.",
        "**Size:** 0.84 high and 0.20 deep, within the 0.05 of the request. The shaft is 0.18 thick, because the palm would not touch a thinner one, and the extra height keeps the square end visible below the hand.",
    ],
    known_problems=[],
    rounds=3,
)


def prefer(at, palm, thumb):
    """The thumb points up, and the hand lies between the collar and the socket."""
    return 5 * (1 - thumb.z) + 30 * max(abs(at.z + 0.165) - 0.015, 0)


def ring_plate(outer, inner, half, cut):
    """A flat plate with a hole and beveled edges on both sides. outer, inner: lists of (x, z) with the same number of points."""
    n = len(outer)

    def toward(ring, d):                         # every side of the outline moved over by d, so the bevel is equally wide everywhere
        out = []
        for i in range(n):
            a, b, c = (Vector(ring[k % n]) for k in (i - 1, i, i + 1))
            u, w = (b - a).normalized(), (c - b).normalized()
            p, q = Vector((-u.y, u.x)), Vector((-w.y, w.x))
            m = (p + q).normalized()
            out.append(b + m * (d / m.dot(p)))
        return out
    small, wide = toward(outer, cut), toward(inner, -cut)
    rings = [(outer, -half + cut), (outer, half - cut), (small, half), (wide, half), (inner, half - cut), (inner, -half + cut), (wide, -half), (small, -half)]
    colors = ["Byte Dark", "Byte", "Byte", "Byte", "Byte Dark", "Byte", "Byte", "Byte"]
    v = [(x, y, z) for ring, y in rings for x, z in ring]
    f, c = [], []
    for b in range(8):
        e = (b + 1) % 8
        for i in range(n):
            j = (i + 1) % n
            f.append((b * n + i, b * n + j, e * n + j, e * n + i))
            c.append(colors[b])
    return raw(v, f, c)


def build(m):
    high = 0.420                                 # half the full height
    flat = math.cos(math.pi / 8)
    shaft, collar = 0.090, 0.102                 # from the axis to a flat side
    end, hole = 0.102, 0.064                     # half the width of the square end and of its socket
    z_end, z_collar = -0.332, 0.010              # top of the square end, bottom of the collar
    tilt, half = 11, 0.048                       # how far the wings point up, half their thickness
    p = m.part()

    # 1. the wings: the outline of those on his back, 0.71 times as large and a little more angular, so they are no round glasses
    k, x0 = 0.71, 0.290
    side = [(.050, .068), (.140, .150), (.232, .218), (.336, .236), (.412, .172), (.440, .074)]
    outer = [(x, -z) for x, z in side] + side[::-1]
    inner = [(x0 + (x - x0) * .56, z * .56) for x, z in outer]
    small = lambda ring: [((x - .050) * k, z * k) for x, z in ring]
    wing = ring_plate(small(outer), small(inner), half, 0.012).rotate(y=-tilt)
    low, top = wing.bounds()
    wing.move(0.330 - top.x, 0, high - top.z)
    p.add(wing, wing.copy().mirror("X"))

    # 2. the bar that holds both wings, with two rivets through it. It ends just above the roots of the wings, so a deep V stays open
    root = high - top.z
    p.add(box((0.104, 0.140, root + 0.064 - z_collar - 0.062), base=(0, 0, z_collar + 0.062), color="Byte Dark", bevel=0.014, edge="Byte"))
    for z in (root - 0.050, root + 0.020):
        for s in ("front", "back"):
            p.add(cylinder(0.024, 0.050, at=(0, (-1 if s == "front" else 1) * (0.070 - 0.007), z), color="Gunmetal Light", sides=6, axis=s))

    # 3. the shaft with its collar
    p.add(lathe([(r / flat, z) for r, z in ((0.080, z_collar - 0.02), (collar - 0.012, z_collar), (collar, z_collar + 0.012), (collar, z_collar + 0.034), (collar - 0.012, z_collar + 0.044), (0.076, z_collar + 0.044), (0.076, z_collar + 0.058), (0.092, z_collar + 0.058), (0.092, z_collar + 0.082), (0.080, z_collar + 0.094))], 8,
                colors=["Gunmetal", "Gunmetal Light", "Gunmetal Light", "Gunmetal Light", "Gunmetal Light", "Ink", "Gunmetal", "Gunmetal", "Gunmetal Light"]))
    rod = cylinder(shaft / flat, z_collar + 0.01 - (z_end - 0.02), base=(0, 0, z_end - 0.02), color="Gunmetal", sides=8)

    # 4. the square end with its socket
    foot = box((2 * end, 2 * end, z_end + high), base=(0, 0, -high), color="Gunmetal Light", bevel=0.014, edge="Gunmetal Light")
    foot = foot.join(rod)
    foot.cut(box((2 * hole, 2 * hole, 0.4), at=(0, 0, -high + 0.072 - 0.2), color="Ink"))
    p.add(foot)


if __name__ == "__main__":
    run(MODEL, build)
