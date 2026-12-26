"""tin_mouse: the wind-up mouse from Byte's belt, made from an old tin. He holds it in the right hand, and it drives over the map."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Vector
from oc import *
from oc.body import loft, place, surface
from oc.inhand import InHand

KEY_Y, KEY_Z = 0.075, 0.1525                     # the upright line the key turns around, and the middle of its wings

MODEL = Model(
    name="tin_mouse",
    kind="effect",
    size=(0.36, 0.64, 0.44),
    max_triangles=900,
    colors=["Gunmetal", "Byte", "Ink"],
    palette="agent",
    origin="custom",                             # the center of the full size, key included
    request="Blender/requests/024-byte-branch-objects.md",
    moves=[Move("key", turn=90, axis="Z", label="the key turns")],
    game=InHand("byte", (0.109, 0.055, -0.109), (128.1, -52.5, -155.0), view=((-0.95, -1.75, -0.72), (0, 0, -88)), floors=2.4, spin=("key", 0.045)),
    closeups=[
        Closeup("front and side", at=(0, -0.02, 0), size=0.80, view=(-0.8, -1, 0.45)),
        Closeup("face", at=(0, -0.20, -0.02), size=0.46, view=(0.25, -1, 0.25)),
        Closeup("as the player sees it, from behind and above", at=(0, 0.02, 0), size=0.80, view=(0.45, 1, 0.6)),
        Closeup("key", at=(0, KEY_Y, 0.12), size=0.42, view=(-0.35, 1, 0.35)),
        Closeup("seam and ears from above", at=(0, 0, 0.05), size=0.75, view=(0.12, 0.2, 1)),
        Closeup("wheels and rivets", at=(0.15, 0.03, -0.14), size=0.55, view=(1, -0.25, 0.15)),
        Closeup("tail", at=(0, 0.24, -0.08), size=0.40, view=(0.8, 0.8, 0.35)),
        Closeup("from below", at=(0, 0, -0.2), size=0.80, view=(0.4, -0.5, -1)),
    ],
    notes=[
        "**Hold:** from below. The palm lies under the base, the fingers go up along the mouse's own left side, and the thumb lies under the base on the other side. Ears, eyes, nose and key stay free.",
        "**In first person** the mouse is turned 88 degrees, so its nose points to the right of the player. Straight ahead, the key covers the ears and nobody can tell what it is.",
        "**The wings of the key are dark,** with an accent shaft. In the accent they ran together with the ears from 30 studs.",
        "**The wheels don't touch the ground.** They end 0.02 above the flat bottom, and don't turn.",
    ],
    rounds=5,
)


def hollow(outer, inner, thick, face, wall):
    """A flat plate with a hole, seen from the front. outer, inner: lists of (x, z) with the same number of points."""
    n, t = len(outer), thick / 2
    v = [Vector((x, y, z)) for ring, y in ((outer, -t), (outer, t), (inner, t), (inner, -t)) for x, z in ring]
    f, c = [], []
    for b in range(4):
        for i in range(n):
            j, e = (i + 1) % n, (b + 1) % 4
            f.append((b * n + i, b * n + j, e * n + j, e * n + i))
            c.append((wall, face, wall, face)[b])
    return raw(v, f, c)


# the tin body from the nose to the back: y, half its width, its lower and upper side
BODY = [(-0.292, 0.028, -0.146, -0.088), (-0.245, 0.064, -0.176, -0.042), (-0.175, 0.110, -0.185, 0.004), (-0.075, 0.143, -0.185, 0.038),
        (0.045, 0.153, -0.185, 0.050), (0.145, 0.141, -0.185, 0.032), (0.210, 0.106, -0.182, -0.022), (0.240, 0.058, -0.165, -0.078)]


def prefer(at, palm, thumb):
    """From below: the palm looks up, and the hand stays low, away from ears and key."""
    return 8 * max(0.8 - palm.z, 0) + 60 * max(at.z + 0.12, 0)


def build(m):
    low, wide, long_ = -0.22, 0.18, 0.32         # the bottom, half the width, half the length
    p = m.part()

    # 1. the bent tin body with its pointed nose
    rings = []
    for y, w, a, b in BODY:
        half = [(0.94, 0), (1, 0.36), (0.80, 0.78), (0.34, 1)]
        rings.append([Vector((x * w, y, a + (b - a) * h)) for x, h in half + [(-x, h) for x, h in reversed(half)]])
    tin = loft(rings, "Gunmetal Light")
    p.add(tin)

    # 2. the folded seam along its back: one edge of the tin lies over the other
    fold, back = [], [Vector((0, y, z)) for y, _, _, z in BODY]
    for a, q, b in zip(back[:-1], back[1:], [*back[2:], Vector((0, 0.255, -0.120))]):
        up = Vector((1, 0, 0)).cross((b - a).normalized())
        fold.append([Vector((x, 0, 0)) + q + up * (h - (0.012 if not fold else 0)) for x, h in ((0.020, -0.03), (0.020, 0.005), (0.006, 0.018), (-0.020, 0.018), (-0.020, -0.03))])
    p.add(loft(fold, "Gunmetal"))

    # 3. the dark base with cut corners, and two axles with wheels that show at the sides
    foot = [(0.148, -0.140), (0.148, 0.165), (0.095, 0.222), (-0.095, 0.222), (-0.148, 0.165), (-0.148, -0.140), (-0.062, -0.238), (0.062, -0.238)]
    p.add(prism(foot, 0.052, "Z", at=(0, 0, low + 0.026), color="Ink"))
    for y in (-0.092, 0.125):
        r, out = 0.052, 0.168
        p.add(lathe([(r * 0.45, -out), (r, -out + 0.010), (r, out - 0.010), (r * 0.45, out)], 8, axis="X", at=(0, y, low + 0.070), color="Ink")
              .paint("Gunmetal Light", lambda c, n: abs(n.x) > 0.99))

    # 4. two large round ears, turned out a little so they show from the front and from the side
    r = 0.084
    ear = lathe([(r, -0.018), (r, 0.012), (r * 0.70, 0.020), (r * 0.58, 0.006)], 10, axis="front", color="Byte")
    ear.paint("Byte Dark", "back")
    ear.rotate(x=-14).rotate(z=30)
    ear.move(wide - ear.bounds()[1].x, -0.110, 0.078)
    p.add(ear.mirrored("X"))

    # 5. the nose and two round eyes
    p.add(lathe([(0.026, -0.03), (0.036, 0.004), (0, 0.034)], 8, "Ink", axis="front", at=(0, -long_ + 0.034, -0.116)))
    for s in (-1, 1):
        q, n = surface(tin, (s * 0.30, -0.40, 0.14), Vector((s * 0.066, -0.205, -0.050)) - Vector((s * 0.30, -0.40, 0.14)))
        p.add(place(lathe([(0.029, -0.03), (0.028, 0.006), (0, 0.020)], 8, "Ink", axis="front"), q, n))

    # 6. a short, stiff tail
    tail = pipe([(0, 0.200, -0.125), (0, 0.255, -0.110), (0, 0.283, -0.060), (0, 0.291, 0.010)], 0.030, "Gunmetal", 6)
    p.add(tail.move(y=long_ - tail.bounds()[1].y))

    # 7. rivets low on the sides
    for s in (-1, 1):
        for y in (0.010, 0.190):
            q, n = surface(tin, (s * 0.4, y, -0.075), (-s, 0, 0))
            p.add(place(lathe([(0.021, -0.035), (0.015, 0.011)], 6, "Gunmetal", axis="front"), q, n))

    # 8. the wind-up key, with the same wings as the key on his back
    k = m.part("key", origin=(0, KEY_Y, KEY_Z))
    half = [(0.012, 0.020), (0.052, 0.050), (0.102, 0.0675), (0.146, 0.040)]
    outer = [(x, -z) for x, z in half] + half[::-1]
    inner = [(0.090 + (x - 0.090) * 0.52, z * 0.52) for x, z in outer]
    wing = hollow(outer, inner, 0.040, "Gunmetal", "Ink").move(0, KEY_Y, KEY_Z)
    k.add(wing, wing.copy().mirror("X"))
    k.add(lathe([(0.030, -0.025), (0.032, 0.066), (0.043, 0.084), (0.026, 0.100), (0.026, 0.200)], 6, "Byte Dark", at=(0, KEY_Y, 0)))


if __name__ == "__main__":
    run(MODEL, build)
