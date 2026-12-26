"""tripwire_spool: the spool of pink wire from Patch's belt, taken in the right hand."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import numpy as np
from mathutils import Vector
from oc import *
from oc.inhand import InHand

PINK, PINK_D = "Patch", "Patch Dark"

MODEL = Model(
    name="tripwire_spool",
    kind="effect",
    size=(0.54, 0.54, 0.62),
    max_triangles=900,
    colors=["Ink", "Patch"],
    origin="custom",                             # the center of the full size
    request="Blender/requests/021-ability-objects.md",
    palette="agent",
    game=InHand("patch", (-0.143, -0.082, 0.076), (-107.4, -26.4, -4.0), view=((-0.95, -1.75, -0.75), (-12, 0, 0)), also=("ping",)),
    closeups=[
        Closeup("as the player sees it, from behind and above", at=(0, 0, 0), size=0.95, view=(0.55, 1, 0.75)),
        Closeup("front", at=(0, 0, 0), size=0.85, view=(-0.25, -1, 0.15)),
        Closeup("notch with the tucked-in end", at=(0.09, 0.16, 0.27), size=0.42, view=(0.6, 1, 0.8)),
        Closeup("top", at=(0, 0, 0.3), size=0.7, view=(0.05, 0.25, 1)),
        Closeup("wound wire from its left", at=(0.1, 0, 0), size=0.6, view=(1, 0.15, 0.15)),
        Closeup("from below", at=(0, 0, -0.3), size=0.75, view=(0.3, -0.5, -1)),
    ],
    notes=[
        "**The hand of Ping** fits the same hold: the numbers are equal, because both agents have the same hand.",
        "**The notch** with the loose end is at the back on its own left (+X, +Y), because the player looks there.",
        "**Thinnest place:** 0.034 studs, the floor of the upper end beside the notch. It lies on the wound wire and behind the loose end, so it does not look thin.",
    ],
    known_problems=[],
    rounds=4,
)

SIDES = 12
FLAT = math.cos(math.pi / SIDES)                 # from the middle of a flat side to a corner
NOTCH = 60                                       # degrees from +X to +Y: towards the player


def around(r, angle, z):
    a = math.radians(angle)
    return Vector((r * math.cos(a), r * math.sin(a), z))


def build(m):
    top, wide, hole = 0.31, 0.27, 0.070          # distances to a flat side
    under, core = 0.226, 0.198                   # where the wire meets the ends
    # the wire: where each turn starts, and how far it lies from the axis there. One turn is one row
    starts = [-0.400, -0.318, -0.246, -0.150, -0.084, 0.010, 0.074, 0.168, 0.244, 0.330]
    radii = [0.200, 0.203, 0.210, 0.198, 0.195, 0.212, 0.196, 0.207, 0.202, 0.200]
    groove = 0.176
    deeper = (3.75, 5.75)                        # these turns are dark for one round. They begin and end behind the hand

    # 1. one closed surface: hole, lower end, wound wire, upper end
    v, index, f, c = [], {}, [], []

    def point(r, i, z):
        p = around(r, -90 + 360 * (i + 0.5) / SIDES, z)
        k = tuple(round(x, 5) for x in p)
        if k not in index:
            index[k] = len(v)
            v.append(p)
        return index[k]

    def row(t, i, part):
        """A corner of the wire at turn t: 0 the groove below the row, 1 and 2 the edges of its face."""
        low, high = (float(np.interp(t + n, range(len(starts)), starts)) for n in (0, 1))
        r = float(np.interp(t, range(len(radii)), radii))
        z, r = [(low, groove), (low + 0.20 * (high - low), r), (low + 0.78 * (high - low), r)][part]
        if abs(z) > under - 0.010:
            z, r = math.copysign(under, z), core
        return point(r, i, z)

    def face(corners, color):
        corners = [k for n, k in enumerate(corners) if k != corners[n - 1]]
        if len(set(corners)) > 2:
            f.append(tuple(corners))
            c.append(color)

    for i in range(SIDES):
        n = i + 1
        for turn in range(len(starts) - 2):
            a, b = turn + i / SIDES, turn + n / SIDES
            corners = [(row(a, i, k), row(b, n, k)) for k in range(3)]
            corners.append((row(a + 1, i, 0), row(b + 1, n, 0)))
            for (p, q), (s, u), color in zip(corners, corners[1:], (PINK_D, PINK_D if any(d <= a + 0.01 < d + 1 for d in deeper) else PINK, PINK_D)):
                face([p, q, u, s], color)
        end = [(core, under), (wide / FLAT, 0.244), (wide / FLAT, 0.290), (0.250 / FLAT, top), (0.215 / FLAT, top), (0.203 / FLAT, 0.262),
               (0.126 / FLAT, 0.262), (0.112 / FLAT, 0.300), (hole / FLAT, 0.300)]
        foot = [(core, -under), (wide / FLAT, -0.244), (wide / FLAT, -0.290), (0.250 / FLAT, -top), (hole / FLAT, -top)]
        outline = end + foot[::-1]
        for (r, z), (r2, z2) in zip(outline, outline[1:]):
            face([point(r, i, z), point(r, n, z), point(r2, n, z2), point(r2, i, z2)], "Ink")
    spool = raw(v, f, c)

    # 2. the notch in the upper rim
    spool.cut(box((0.12, 0.076, 0.12), at=(0.257, 0, 0.2855), color="Ink").rotate(z=NOTCH))
    can = m.part()
    can.add(spool)

    # 3. the loose end: over the other rows, up through the notch, and around the hub. It bends where the rows bend
    path = [around(0.148, -80, -0.088), around(0.204, -45, -0.050), around(0.207, -15, 0.005), around(0.207, 15, 0.070), around(0.208, 45, 0.148),
            around(0.225, NOTCH - 1, 0.205), around(0.230, NOTCH, 0.255), around(0.196, NOTCH + 3, 0.277), around(0.161, NOTCH + 25, 0.277),
            around(0.161, NOTCH + 55, 0.277), around(0.161, NOTCH + 85, 0.277)]
    can.add(pipe(path, 0.036, PINK, 4))
    # and one row that lies over the others lower down
    path = [around(0.150, 132, 0.085), around(0.205, 105, 0.050), around(0.207, 75, 0.000), around(0.206, 45, -0.055), around(0.202, 15, -0.100), around(0.148, -18, -0.128)]
    can.add(pipe(path, 0.036, PINK, 4))

if __name__ == "__main__":
    run(MODEL, build)
