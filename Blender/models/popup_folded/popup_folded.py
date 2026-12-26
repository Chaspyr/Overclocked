"""popup_folded: the small folded sign from Banner's belt, taken in the right hand. Three stiff panels that want to spring open."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Vector
from oc import *
from oc.body import coil, loft
from oc.inhand import InHand

MODEL = Model(
    name="popup_folded",
    kind="effect",
    size=(0.7, 0.2, 0.55),
    max_triangles=900,
    colors=["Graphite", "Banner", "Cream", "Ink", "Gunmetal", "Mustard"],
    palette="agent",
    origin="custom",                             # the center of the full size
    request="Blender/requests/023-loop-banner-objects.md",
    game=InHand("banner", (-0.186, -0.057, -0.161), (118.8, -145.6, -178.8), view=((-0.95, -1.75, -0.72), (-10, 9, -20))),
    closeups=[
        Closeup("front", at=(0, 0, 0), size=0.9, view=(-0.2, -1, 0.15)),
        Closeup("back, as Banner sees it", at=(0, 0, 0), size=0.9, view=(0.3, 1, 0.45)),
        Closeup("the layers from above", at=(0, 0, 0.2), size=0.85, view=(0.02, -0.12, 1)),
        Closeup("the layers from the side with the spring", at=(0.2, 0, 0.05), size=0.7, view=(1, -0.5, 0.45)),
        Closeup("spring", at=(0.3, 0, 0.06), size=0.36, view=(0.9, -0.9, 0.5)),
        Closeup("hinge on the other side", at=(-0.3, 0, -0.05), size=0.45, view=(-1, 0.6, 0.3)),
        Closeup("cross", at=(-0.17, -0.1, 0.12), size=0.36, view=(-0.35, -1, 0.3)),
        Closeup("from below", at=(0, 0, -0.2), size=0.85, view=(0.2, -0.45, -1)),
    ],
    notes=["**Hold:** the hand carries the sign at the lower corner on Banner's right, with the palm below it, the thumb against the edge and the fingers over the lower border. The cross stays free on both sides.",
           "**The cross** is in the corner at -X, high up, on the front and on the back: from behind that is the top right corner, as on `popup_sign`. The folds lie at +X (with the spring) and at -X."],
    known_problems=[],
    rounds=5,
)

W, H, T = 0.585, 0.455, 0.042                     # one panel: width, height, thickness
BORDER, LIP, DEEP = 0.046, 0.011, 0.014          # the border, its sloping inner part, and how deep the field lies
FAN = 11.5                                      # degrees that the outer panels are turned, seen from the front
OPEN = 0.050                                     # the gap between two panels at the open side of a fold
CROSS = 0.205                                    # the Cream square


def prefer(at, palm, thumb):
    """At the lower corner on her right: the palm looks up, away from the cross."""
    return 6 * max(0.65 - palm.z, 0) + 60 * max(at.z + 0.16, 0) + 40 * max(at.x + 0.10, 0)


def rect(w, h, y):
    return [Vector((x * w / 2, y, z * h / 2)) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def raised(points, top, ridge, colors):
    """A painted stroke on the field: a flat outline with one ridge point, sunk in at the back. colors: one per side."""
    n = len(points)
    v = [(x, 0.016, z) for x, z in points] + [(x, 0.0, z) for x, z in points] + [(ridge[0], -top, ridge[1])]
    f = [tuple(reversed(range(n)))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)] + [(i + n, (i + 1) % n + n, 2 * n) for i in range(n)]
    return raw(v, f, [colors[0], *colors, *colors])


def painted():
    """One outer panel, with its picture to the front: border, field, cross and half a sun that goes on behind the fold."""
    f, b = -T / 2, 0.009
    panel = loft([rect(W - 0.044, H - 0.044, T / 2), rect(W, H, T / 2), rect(W, H, f + b), rect(W - 2 * b, H - 2 * b, f), rect(W - 2 * (BORDER - LIP), H - 2 * (BORDER - LIP), f), rect(W - 2 * BORDER, H - 2 * BORDER, f + DEEP)],
                 ["Banner Dark", "Banner", "Banner", "Banner", "Banner Dark"])
    panel.paint("Graphite", lambda c, n: abs(n.y) > 0.99 and c.y > f + DEEP / 2 and abs(c.x) < 0.01 and abs(c.z) < 0.01)
    out, field = [panel], f + DEEP

    # the sun: its middle lies on the inner edge of the border
    sx, sz, r = W / 2 - BORDER + 0.004, 0.0, 0.094
    disc = [(sx + r * math.cos(a), sz + r * math.sin(a)) for a in (math.radians(90 + 180 * i / 6) for i in range(7))]
    out.append(prism(disc, 0.026, at=(0, field - 0.010 + 0.013, 0), color="Mustard").paint("Mustard Light", "front"))
    for angle, reach, wide in ((108, 0.186, 0.028), (144, 0.215, 0.034), (180, 0.260, 0.038), (216, 0.215, 0.034), (252, 0.186, 0.028)):
        a = math.radians(angle)
        d, s = Vector((math.cos(a), math.sin(a))), Vector((-math.sin(a), math.cos(a)))
        q = lambda k, off=0.0: tuple(Vector((sx, sz)) + d * k + s * off)
        out.append(raised([q(0.116, -wide * 0.7), q(0.150, -wide), q(reach), q(0.150, wide), q(0.116, wide * 0.7)], 0.012, q(0.146),
                          ["Mustard", "Mustard", "Mustard Light", "Mustard Light", "Mustard"]).move(0, field, 0))

    # the cross, a block that stands out
    k, r2, half = 0.027 * math.sqrt(2), math.sqrt(0.5), CROSS / 2
    corners = []
    for i in range(4):
        c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[i]
        for px, pz in ((k, 0), ((0.069 + 0.027) * r2 + 0.020, (0.069 - 0.027) * r2 + 0.020), ((0.069 - 0.027) * r2 + 0.020, (0.069 + 0.027) * r2 + 0.020)):
            corners.append((px * c - pz * s, px * s + pz * c))
    block = loft([rect(CROSS, CROSS, 0.010), rect(CROSS, CROSS, f - 0.007), rect(CROSS - 0.018, CROSS - 0.018, f - 0.016)], ["Cream Dark", "Cream Dark"])
    block.paint("Cream Light", "front")
    block.cut(prism(corners, 0.1, at=(0, f - 0.016 + 0.010 - 0.05, 0), color="Ink"))
    out.append(block.move(-W / 2 + BORDER + half - 0.004, 0, H / 2 - BORDER - half + 0.004))
    return Group(*out)


def build(m):
    parts = []
    step = T + 0.004 + OPEN / 2                                                 # between the middles of two panels
    slope = math.degrees(OPEN / W)

    # 1. three panels, folded to and fro: the first fold lies at +X, the second at -X
    parts.append(painted().rotate(0, FAN, 0).rotate(0, 0, slope * 0.6).move(0, -step, 0))
    b = 0.009
    middle = loft([rect(W - 2 * b, H - .01 - 2 * b, T / 2), rect(W, H - .01, T / 2 - b), rect(W, H - .01, -T / 2 + b), rect(W - 2 * b, H - .01 - 2 * b, -T / 2)], ["Gunmetal Light"] * 3)
    middle.paint("Ink", lambda c, n: abs(n.y) > 0.99)
    parts.append(middle.rotate(0, 0, -slope * 0.4))
    parts.append(painted().mirror("Y").rotate(0, -FAN, 0).rotate(0, 0, slope * 0.6).move(0, step, 0))

    # 2. the spring in the first fold, thick enough to push the panels apart
    x, y, z = W / 2 + 0.022, -(T / 2 + 0.008), 0.050
    parts.append(coil((x, y), 0.034, 0.0135, z - 0.076, z + 0.076, 3.5, "Gunmetal Light", steps=6))
    parts.append(cylinder(0.023, 0.180, at=(x, y, z), color="Ink", sides=6))
    for s in (-1, 1):
        parts.append(cylinder(0.046, 0.030, at=(x, y, z + s * 0.094), color="Ink", sides=8))
    # 3. a plain hinge in the second fold
    x, y = -W / 2 - 0.004, T / 2 + 0.004
    for s in (-1, 1):
        parts.append(cylinder(0.031, 0.060, at=(x, y, -0.060 + s * 0.045), color="Ink", sides=6))
    parts.append(cylinder(0.019, 0.180, at=(x, y, -0.060), color="Gunmetal Light", sides=6))

    # the center of the full size is the origin
    low, high = Group(*parts).bounds()
    m.part().add(Group(*parts).move(*(-(low + high) / 2)))


if __name__ == "__main__":
    run(MODEL, build)
