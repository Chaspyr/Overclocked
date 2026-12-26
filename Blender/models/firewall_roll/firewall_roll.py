"""firewall_roll: the rolled-up screen from Patch's back, held upright in the right hand."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import numpy as np
from mathutils import Vector
from oc import *
from oc.body import loft
from oc.inhand import InHand

PINK, PINK_D, METAL, METAL_L = "Patch", "Patch Dark", "Gunmetal", "Gunmetal Light"

MODEL = Model(
    name="firewall_roll",
    kind="effect",
    size=(0.42, 0.42, 1.12),
    max_triangles=900,
    colors=["Gunmetal", "Patch", "Ink", "Leather"],
    origin="custom",                             # the center of the full size
    request="Blender/requests/021-ability-objects.md",
    palette="agent",
    game=InHand("patch", (-0.137, -0.067, -0.02), (-110.4, -24.3, -3.5), view=((-1.02, -2.05, -0.76), (-12, 0, 0)), also=("ping",)),
    closeups=[
        Closeup("as the player sees it, from behind and above", at=(0, 0, 0), size=1.35, view=(0.55, 1, 0.6)),
        Closeup("front, from its left", at=(0, 0, 0), size=1.35, view=(0.6, -1, 0.15)),
        Closeup("upper end: rolled around the core", at=(0, 0, 0.5), size=0.6, view=(0.4, 0.7, 1)),
        Closeup("strap, buckle and loose edge", at=(0.08, 0.12, 0.27), size=0.55, view=(0.75, 1, 0.25)),
        Closeup("loose edge and grid", at=(0.12, 0.08, -0.15), size=0.6, view=(0.6, 1, 0.2)),
        Closeup("lower end", at=(0, 0, -0.5), size=0.6, view=(0.6, 0.7, -1)),
    ],
    notes=[
        "**The hand of Ping** fits the same hold: the numbers are equal, because both agents have the same hand.",
        "**The loose edge** and the buckle are at the back on its own left (+X, +Y), because the player looks there. From straight in front the edge is hidden.",
        "**The grid** is left out where the palm and the fingers lie, so on its own right and most of the front.",
        "**Thin places** in the report are lines and buckle parts that lie sunk into the roll or the strap, and the lip of the cloth, which is 0.041 thick. None of them stands free.",
    ],
    known_problems=[],
    rounds=6,
)

SIDES = 11
EDGE = 20                                        # where the loose edge lies, in degrees from +X to +Y: towards the player
THICK, PITCH = 0.041, 0.052                      # of the cloth, and of the cloth with the gap below it
R_END, R_MID, PINCH = 0.2295, 0.2060, 0.018      # to the corner at the loose edge. The strap pulls the cloth in
TOP, HEM = 0.56, 0.165                           # half the length, and the length of an accent end
STRAP, STRAP_H = 0.245, 0.037                    # height and half width of the strap
SHIFT = Vector((0, 0, 0))                        # puts the center of the full size at the origin, see below
WAVE = ((-TOP, -5), (-0.395, 0), (-0.10, 7), (0.16, 1), (0.33, -2), (TOP, -7))    # the loose edge is not quite straight: height, degrees


def spot(r, k, z, turn=0.0):
    """k counts the corners of the spiral. 0 to SIDES is the outer layer, and SIDES its loose edge."""
    a = math.radians(EDGE + turn + 360 * k / SIDES)
    return Vector((r * math.cos(a), r * math.sin(a), z)) + SHIFT


def spiral(r, k):
    """How far the cloth lies from the axis at corner k, when its loose edge lies at r."""
    return r - PITCH * (SIDES - k) / SIDES


def wave(z):
    return float(np.interp(z, *zip(*WAVE)))


_hem = [spot(spiral(R_END, k), k, 0, wave(TOP) if k == SIDES else 0) for k in range(SIDES + 1)]
SHIFT = -Vector([(min(p[i] for p in _hem) + max(p[i] for p in _hem)) / 2 for i in range(3)])


def on(r, k, z, out=0.0):
    """A point on the flat faces of the outer layer, also between two corners."""
    a = math.floor(min(k, SIDES - 1))
    p, q = (spot(spiral(r, n), n, z, wave(z) if n == SIDES else 0) for n in (a, a + 1))
    n = (q - p).cross(Vector((0, 0, 1))).normalized()
    return p.lerp(q, k - a) + n * out


def roll():
    """One closed surface: the rolled-up cloth with its loose edge, and the spiral with the core at both ends."""
    v, f, c = [], [], []

    def add(p):
        v.append(p)
        return len(v) - 1

    def face(corners, color):
        f.append(tuple(corners))
        c.append(color)

    def gap(r, k, z):                            # in the gap below the cloth at corner k
        return spot(spiral(r, k) - (THICK + PITCH) / 2, k, z)

    # height, distance of the loose edge, depth of the folds, color of the band above
    s, low, near, far = 0.012, TOP - HEM, STRAP_H, STRAP_H + 0.045
    rows = [(-TOP, R_END - s, 0, PINK), (-TOP + s, R_END, 0, PINK), (-low - s, R_END, 0, PINK_D), (-low, R_MID, 0, METAL),
            (-0.10, R_MID, 0, METAL), (STRAP - far, R_MID, 0, METAL), (STRAP - near, R_MID - PINCH, 0.010, METAL), (STRAP + near, R_MID - PINCH, 0.010, METAL),
            (STRAP + far, R_MID, 0, METAL), (low, R_MID, 0, PINK_D), (low + s, R_END, 0, PINK), (TOP - s, R_END, 0, PINK), (TOP, R_END - s, 0, None)]
    deep = 0.034                                 # of the groove between the layers at both ends
    rings = []
    for n, (z, r, fold, _) in enumerate(rows):
        turn = wave(z)
        ring = [add(spot(spiral(r, k) + (fold * (-1) ** k if 0 < k < SIDES else 0), k, z, turn if k == SIDES else 0)) for k in range(SIDES + 1)]
        ring.append(add(spot(r - THICK, SIDES, z, turn)))
        inner = {0: -TOP + deep, 1: -TOP + deep + s, len(rows) - 1: TOP - deep, len(rows) - 2: TOP - deep - s}.get(n, z)
        ring.append(add(gap(r, SIDES, inner).lerp(gap(r, SIDES - 1, inner), 0.45)))
        rings.append(ring)
    for (_, _, _, color), a, b in zip(rows, rings, rings[1:]):
        pink = color in (PINK, PINK_D)
        for i in range(len(a)):
            j = (i + 1) % len(a)
            tone = color if i < SIDES else (PINK if pink else METAL_L) if i == SIDES else PINK_D if pink else "Ink"
            face([a[i], a[j], b[j], b[i]], tone)

    for ring, side, turns in ((rings[0], -1, 1), (rings[-1], 1, 2)):
        r, z, floor = R_END - s, side * TOP, side * (TOP - deep)
        first = SIDES - SIDES * turns            # the corner where the visible cloth begins
        over = {k: ring[k] if k >= 0 else add(spot(spiral(r, k), k, z)) for k in range(first, SIDES + 1)}
        under = {k: ring[SIDES + 1] if k == SIDES else add(spot(spiral(r, k) - THICK, k, z)) for k in range(first, SIDES + 1)}
        low = {k: ring[SIDES + 2] if k == SIDES else add(gap(r, k, floor)) for k in range(first, SIDES + 1)}

        def cap(corners, color):
            face(corners if side > 0 else corners[::-1], color)
        for k in range(first, SIDES):
            cap([over[k], over[k + 1], under[k + 1], under[k]], PINK)
            cap([under[k], under[k + 1], low[k + 1], low[k]], PINK_D)
            if k - SIDES >= first:
                cap([low[k], low[k + 1], over[k + 1 - SIDES], over[k - SIDES]], PINK_D)
        # the core: a thick Ink tube
        core = spiral(r, first) - PITCH - 0.004
        rim = [add(spot(core, k, side * (TOP - 0.014))) for k in range(SIDES)]
        middle = add(SHIFT + Vector((0, 0, side * (TOP - 0.070))))
        for i in range(SIDES):
            k, j = first + i, (i + 1) % SIDES
            cap([low[k], low[k + 1], rim[j], rim[i]] if i < SIDES - 1 else [low[k], low[k + 1], low[first], rim[0], rim[i]], "Ink")
            cap([rim[i], rim[j], middle], "Ink")
        cap([over[first], under[first], low[first], low[first + SIDES]], PINK)
    return raw(v, f, c)


def line(points, color=METAL_L, wide=0.030, high=0.013):
    """A thin raised line on the cloth. points: (r, k, z), and how far it stands out there if not high."""
    rings = []
    level = points[0][2] == points[-1][2]
    for r, k, z, *own in points:
        h = own[0] if own else high
        low = min(-0.030, h - 0.044)
        if level:
            rings.append([on(r, k, z - wide, low), on(r, k, z, h), on(r, k, z + wide, low)])
        else:
            d = wide / 0.1
            rings.append([on(r, k - d, z, low), on(r, k, z, h), on(r, k + d, z, low)])
    return loft(rings, color)


def build(m):
    p = m.part()
    p.add(roll())

    # the strap lies over the loose edge
    r = R_MID - PINCH
    ring = lambda z, out: [spot(spiral(r, k or SIDES) + out, k, z) for k in range(SIDES)]
    a, b = STRAP - STRAP_H, STRAP + STRAP_H
    p.add(loft([ring(a, -0.045), ring(a, 0.018), ring(b, 0.018), ring(b, -0.045)], "Leather"))
    # buckle on the side of the player, and the end of the strap that comes out of it
    def facing(k):
        out = (on(r, k, STRAP, 1) - on(r, k, STRAP)).normalized()
        return on(r, k, STRAP, 0.018), math.degrees(math.atan2(out.y, out.x)) + 90
    at, turn = facing(1.5)
    w, h, c = 0.061, 0.052, 0.016                # wider than high and small corners, without a bar: it may not look like an 8 or a 0. With corners below 0.012 the opening folds over itself
    buckle = prism([(-w + c, -h), (w - c, -h), (w, -h + c), (w, h - c), (w - c, h), (-w + c, h), (-w, h - c), (-w, -h + c)], 0.050, color=METAL_L)
    buckle.panel("front", 0.022, 0.015, color="Leather")
    p.add(buckle.rotate(z=turn).move(*at))
    at, turn = facing(2.45)
    h = STRAP_H - 0.007
    p.add(prism([(0.05, -h), (0.05, h), (-0.022, h), (-0.042, 0), (-0.022, -h)], 0.044, color="Leather").rotate(z=turn).move(*at.lerp(on(r, 2.45, STRAP), 0.25)))

    # the coarse grid of the screen, away from the palm and the fingers
    for z in (-0.285, -0.120, 0.045):
        p.add(line([(R_MID, k, z) for k in (0.05, 1, 2, 3)] + [(R_MID, 3.9, z, -0.004)]))
        p.add(line([(R_MID, 8.3, z, -0.004)] + [(R_MID, k, z) for k in (9, 10, SIDES - 0.12)]))
    for k in (1.5, 3.2, 9.5):
        p.add(line([(R_MID, k, z) for z in (-0.400, STRAP - STRAP_H - 0.045)]))


def prefer(at, palm, thumb):
    return 5 * (1 - thumb.z) + 40 * max(abs(at.z + 0.045) - 0.025, 0)      # the fingers stay below the strap


if __name__ == "__main__":
    run(MODEL, build)
