"""tangle_cable: the loose pieces of Branch's long green cable, two straight pieces with round ends and the plug at its end."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.body import loft, slab

# the cable
WIDE, LONG, HIGH = 0.26, 1.4, 0.16
REACH = (LONG - WIDE) / 2           # the middle of a round end
STEPS = 4                           # sides of a round end
RINGS = [(0.130, 0), (0.119, 0.085), (0.082, 0.134)]    # (half width, height), below the ridge at HIGH
LOW, UP = "Branch Dark", "Branch"

# the two leaves on piece_b
B_HIGH = 0.24                       # the tips
LEAF = [(0, 0, 0.150), (0.13, 0.068, 0.168), (0.27, 0.075, 0.196), (0.43, -0.012, B_HIGH), (0.27, -0.075, 0.196), (0.13, -0.068, 0.168)]  # (along, across, height)
LEAF_TOP, LEAF_UNDER = (0.20, 0, 0.232), (0.20, 0, 0.110)      # the middle of its back, and of its underside inside the cable
LEAF_TURN = 13                      # degrees away from the cable, to the side

# the plug, seen from its prongs (-Y) to the cable (+Y)
PLUG = (0.42, 0.8, 0.26)
PRONG = 0.28                        # how far the prongs stick out
PLUG_IN = 0.14                      # how far the cable goes in: its round end is then hidden completely

# where the pieces lie on the sheet
A_X, B_X, PLUG_X = -0.7, 0, 0.7

MODEL = Model(
    name="tangle_cable",
    kind="effect",
    size=(PLUG_X + PLUG[0] / 2 - A_X + WIDE / 2, LONG, PLUG[2]),      # the three next to each other
    max_triangles=370,
    colors=["Branch", "Gunmetal"],
    palette="agent",
    request="Blender/requests/024-byte-branch-objects.md",
    origin="custom",
    allow_floating=("piece_a", "piece_b", "plug"),
    game=LaidCable(plug_in=PLUG_IN),
    closeups=[
        Closeup("piece a, its round end", at=(A_X, -0.5, 0.08), size=0.75, view=(-0.6, -1, 0.7)),
        Closeup("piece b", at=(B_X, 0, 0.1), size=0.9, view=(-0.8, -0.8, 0.7)),
        Closeup("piece b, from above", at=(B_X, 0, 0.1), size=0.9, view=(0, -0.05, 1)),
        Closeup("piece b, from low on the side", at=(B_X, 0, 0.1), size=0.9, view=(-1, 0.3, 0.35)),
        Closeup("plug, from its prongs", at=(PLUG_X, 0, 0.12), size=1.0, view=(-0.6, -1, 0.7)),
        Closeup("plug, where the cable goes in", at=(PLUG_X, 0, 0.12), size=1.0, view=(0.7, 1, 0.6)),
    ],
    known_problems=["Without color, the top of the cable is about as bright as the terracotta floor. There the dark band low on its sides shows the shape."],
    notes=["The round end of the cable goes 0.14 into the plug: then the middle of the plug lies 0.39 past the last point of the cable. With less than 0.13 the round end starts to show.",
           "The back of the plug is closed. Seen without a cable it has no hole."],
    rounds=3,
)


def ring(half, z):
    """The outline of the cable at one height, counterclockwise seen from above, with a half circle at both ends."""
    turn = [math.pi * i / STEPS for i in range(STEPS + 1)]
    return [(half * math.cos(a), REACH + half * math.sin(a), z) for a in turn] + \
           [(-half * math.cos(a), -REACH - half * math.sin(a), z) for a in turn]


def cable_piece():
    """A cable that lies on the ground: dark and nearly upright low on its sides, round above that, up to a ridge in the middle."""
    n = 2 * (STEPS + 1)
    v = [p for half, z in RINGS for p in ring(half, z)] + [(0, REACH, HIGH), (0, -REACH, HIGH)]
    far, near = len(v) - 2, len(v) - 1
    f, c = [tuple(reversed(range(n)))], [LOW]
    for b in range(len(RINGS) - 1):
        for i in range(n):
            j = (i + 1) % n
            f.append((b * n + i, b * n + j, (b + 1) * n + j, (b + 1) * n + i))
            c.append(LOW if b == 0 else UP)
    top = (len(RINGS) - 1) * n
    for start, tip in ((0, far), (STEPS + 1, near)):
        for i in range(STEPS):
            f.append((top + start + i, top + start + i + 1, tip))
            c.append(UP)
    f += [(top + STEPS, top + STEPS + 1, near, far), (top + n - 1, top, far, near)]
    c += [UP, UP]
    return raw(v, f, c)


def leaf():
    """A thick young leaf that lies along the cable to +Y and a little to +X, with its tip up."""
    a = math.radians(LEAF_TURN)
    v = [(0.008 + s * math.sin(a) + w * math.cos(a), s * math.cos(a) - w * math.sin(a), z) for s, w, z in [*LEAF, LEAF_TOP, LEAF_UNDER]]
    n = len(LEAF)
    f = [((i + 1) % n, i, n) for i in range(n)] + [(i, (i + 1) % n, n + 1) for i in range(n)]
    return raw(v, f, ["Branch Light"] * n + ["Branch Dark"] * n)


def bud():
    """The knot in the middle that both leaves grow from. In the color of the cable: a dark one looks like an eye from above."""
    v = [(0.055, 0, 0.14), (0, 0.075, 0.15), (-0.055, 0, 0.14), (0, -0.075, 0.15), (0, 0, 0.188), (0, 0, 0.10)]
    return raw(v, [f for i in range(4) for f in ((i, (i + 1) % 4, 4), ((i + 1) % 4, i, 5))], UP)


def cable_plug():
    """The plug, lying flat on its bottom around (0, 0). Its prongs point to -Y, the cable goes in at +Y.
    A wide front plate, a grip that gets narrower, and a collar around the cable. For tangle_roll: copy this and make it smaller."""
    front, back = -PLUG[1] / 2 + PRONG, PLUG[1] / 2
    wide, high = PLUG[0] / 2, PLUG[2]
    rows = [(front, wide - 0.03, high - 0.03, "Gunmetal Light"),        # (y, half width, height, color up to the next one)
            (front + 0.03, wide, high, "Gunmetal"),
            (front + 0.13, wide, high, "Gunmetal Light"),
            (front + 0.165, 0.168, 0.208, "Gunmetal"),
            (front + 0.355, 0.150, 0.184, "Gunmetal Light"),
            (front + 0.38, 0.173, 0.212, "Gunmetal"),
            (back - 0.02, 0.173, 0.212, "Gunmetal Light"),
            (back, 0.165, 0.195, "Gunmetal Light")]
    body = loft([slab(y, w, 0, h, c=0.35) for y, w, h, _ in rows], [r[3] for r in rows[:-1]])
    body.paint("Gunmetal", "front").paint("Gunmetal", "back")

    def prong(x):                       # an upright blade: a round one looks like an eye from the front
        def six(y, k):
            return [(x + a * k, y, 0.13 + b * k) for a, b in ((0, -0.085), (0.048, -0.060), (0.048, 0.060), (0, 0.085), (-0.048, 0.060), (-0.048, -0.060))]
        return loft([six(-PLUG[1] / 2, 0.6), six(-PLUG[1] / 2 + 0.05, 1), six(front + 0.05, 1)], "Gunmetal Light")
    return Group(body, prong(-0.1), prong(0.1))


def build(m):
    m.part("piece_a", origin=(A_X, 0, HIGH / 2)).add(cable_piece().move(A_X))
    m.part("piece_b", origin=(B_X, 0, B_HIGH / 2)).add(Group(cable_piece(), bud(), leaf(), leaf().rotate(z=180)).move(B_X))
    m.part("plug", origin=(PLUG_X, 0, PLUG[2] / 2)).add(cable_plug().move(PLUG_X))


run(MODEL, build)
