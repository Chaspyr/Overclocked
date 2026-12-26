"""branch: a calm gardener in her fifties, in a neatly folded headscarf, a long coat and an apron, with a small greenhouse on her back."""
import math

import numpy as np
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from oc import *

# --- where the body turns, for the left side (+X). The same numbers as Surge ---
ROOT = (0, 0, 2.15)
WAIST = (0, 0.02, 2.54)
NECK = (0, 0.02, 3.88)
SHOULDER = (0.67, 0.01, 3.55)
ELBOW = (0.805, 0.04, 2.95)
WRIST = (0.84, -0.03, 2.43)
HIP = (0.27, 0.0, 2.02)
KNEE = (0.30, -0.02, 1.17)
ANKLE = (0.335, 0.07, 0.50)

SKIN, LIGHT, SHADE = "Skin Olive", "Skin Olive Light", "Skin Olive Dark"
CLOTH, CLOTH_L, CLOTH_D = "Mulberry", "Mulberry Light", "Mulberry Dark"
GREEN, GREEN_L, GREEN_D = "Branch", "Branch Light", "Branch Dark"

TORSO = ("UpperTorso", "LowerTorso")
LEGS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperLeg", "LowerLeg", "Foot"))
ARMS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperArm", "LowerArm", "Hand"))

MODEL = Model(
    name="branch",
    kind="agent",
    size=(2.0, 1.2, 5.15),
    max_triangles=10000,
    colors=["Mulberry", "Moss", "Cocoa", "Graphite", "Ink", "Leather", "Gunmetal", "Skin Olive", "Hair Brown", "Hair Black", "Hair Ginger",
            "Hair Blonde", "Pine", "Cream", "Branch"],
    request="Blender/requests/020-byte-branch.md",
    origin="custom",
    export="fbx",
    palette="agent",
    holds="ak47",
    rig=Rig(root=ROOT, waist=WAIST, neck=NECK, shoulder=SHOULDER, elbow=ELBOW, wrist=WRIST, hip=HIP, knee=KNEE, ankle=ANKLE),
    like="surge",
    head_turn=40,
    grip=(0.705, -0.03, 2.165),
    limits=[
        Limit("Head with everything on it", ("Head",), width=1.2, depth=1.25, high=5.15),
        Limit("Torso without arms, greenhouse, scarf and straps", TORSO, width=1.5, depth=1.05, without=("back", "collar")),
        Limit("Torso with scarf and straps, without greenhouse", TORSO, width=1.5, depth=1.15, without=("back",)),
        Limit("Greenhouse on the back", ("UpperTorso",), width=0.9, back=0.555, only=("back",)),
        Limit("Hips and both legs", ("LowerTorso", *LEGS), width=1.35, depth=1.05),
        Limit("Whole body", ("Head", *TORSO, *ARMS, *LEGS), width=2.0),
    ],
    closeups=[
        Closeup("left hand, from the front and inside", at=(0.76, -0.05, 2.22), size=0.8, view=(-0.55, -1, 0.15)),
        Closeup("right hand, from outside", at=(-0.78, -0.05, 2.25), size=0.8, view=(-1, -0.7, 0.2)),
        Closeup("left forearm and hand, as in first person", at=(0.85, -0.02, 2.62), size=1.1, view=(0.25, 0.8, 1)),
        Closeup("chest with apron, pocket and scarf", at=(0, -0.3, 3.15), size=1.7, view=(-0.35, -1, 0.15)),
        Closeup("pocket with tools and thyme", at=(0, -0.35, 2.90), size=0.8, view=(0.3, -1, 0.3)),
        Closeup("back with greenhouse and straps", at=(0, 0.35, 3.25), size=1.7, view=(0.5, 1, 0.35)),
        Closeup("greenhouse, straight from behind", at=(0, 0.5, 3.33), size=1.1, view=(0, 1, 0.05)),
        Closeup("greenhouse from the side", at=(0, 0.35, 3.3), size=1.5, view=(1, 0.35, 0.1)),
        Closeup("shoulder with scarf and straps", at=(0.25, 0, 3.60), size=1.2, view=(0.7, -0.5, 0.9)),
        Closeup("the same shoulder from behind and above", at=(0.25, 0.1, 3.60), size=1.2, view=(0.55, 0.8, 0.9)),
        Closeup("belt on the right, clay pot", at=(-0.28, -0.3, 2.35), size=1.1, view=(-0.6, -1, 0.3)),
        Closeup("belt on the left, roll of cable", at=(0.30, -0.3, 2.30), size=1.1, view=(0.5, -1, 0.2)),
        Closeup("headscarf from behind and above", at=(0, 0.1, 4.55), size=1.6, view=(0.35, 1, 0.75)),
        Closeup("headscarf from the front and above", at=(0, -0.1, 4.5), size=1.5, view=(-0.3, -1, 0.9)),
        Closeup("headscarf from her left", at=(0.1, 0.05, 4.4), size=1.5, view=(1, -0.3, 0.1)),
        Closeup("headscarf from her right", at=(-0.1, 0.05, 4.4), size=1.5, view=(-1, -0.3, 0.1)),
        Closeup("edge of the scarf under the chin", at=(0, -0.3, 3.95), size=0.9, view=(0.35, -1, -0.25)),
        Closeup("coat from the front, below the belt", at=(0, -0.1, 1.75), size=1.6, view=(0.4, -1, 0.1)),
        Closeup("coat from behind, below the belt", at=(0, 0.1, 1.75), size=1.6, view=(-0.4, 1, 0.1)),
        Closeup("boots", at=(0.2, -0.05, 0.50), size=1.5, view=(0.8, -1, 0.5)),
        Closeup("boots from behind", at=(0, 0.2, 0.5), size=1.6, view=(-0.4, 1, 0.3)),
    ],
    known_problems=[
        "Skin is 7.17% of the visible surface, below the target of 10%: only the face and the hands are bare, as the request describes.",
        "Accent is 5.87%, below the target of 10%. The edge of the headscarf is thin and ends at the cheeks, and the hem of the coat is half as high as before. The Blender session chose this for the look; the main session still has to agree.",
        "The headscarf has an accent edge only along the face. The sketch also shows one at the back of the neck, which would lie behind the greenhouse.",
        "The chin is round, so the opening of the headscarf ends in a wide curve below it. The point comes from the two layers that cross under the chin, not from the opening itself.",
        "Below the bun of hair the headscarf goes in towards the nape, because the greenhouse needs that room when she looks up. From the side there is a step there, not one flowing line.",
        "Some light folds at the sides of the headscarf start with a blunt top.",
        "Looking up 40 degrees, the headscarf rests against the greenhouse roof and sinks 0.018 studs into the back or greenhouse, within the limit of 0.02.",
        "The coat below the hips is two solid halves on the upper legs. While running and crouching they come apart at the split, and the apron with them.",
        "While crouching, the coat on the raised leg covers part of the belt.",
        "The greenhouse roof stays below the head, because the headscarf has to clear it when she looks up. Straight from behind the round roof lies within the outline of the body, and from the side the outline shows a block, not a curve.",
        "The greenhouse has a dark glass band over its roof and sides, besides the four windows at the back.",
        "While aiming, the right hand and forearm cover the tools and the thyme in the pocket.",
        "Her age shows only in the lines beside the eyes and the mouth. From a distance she can look younger than fifty.",
    ],
    rounds=15,
    notes=[
        "Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.",
        "Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.",
    ],
)


# --- helpers ---------------------------------------------------------------------


def rod(points, radii, color, sides=6, flat=1.0, spin=0.5):
    """A round bar whose radius changes along the way, for fingers. color: one name or one per band."""
    pts = [Vector(p) for p in points]
    dirs = [(b - a).normalized() for a, b in zip(pts, pts[1:])]
    side = dirs[0].orthogonal().normalized()
    rings = []
    for i, p in enumerate(pts):
        d = (dirs[max(i - 1, 0)] + dirs[min(i, len(dirs) - 1)]).normalized()
        side = (side - d * side.dot(d)).normalized()
        w = d.cross(side)
        rings.append([p + (side * math.cos(a) + w * math.sin(a) * flat) * radii[i]
                      for a in (2 * math.pi * (k + spin) / sides for k in range(sides))])
    return loft(rings, color)


def sheet(shape, rows, out, color, sink=0.05, toward=(0, 1, 0)):
    """A thick patch that follows a surface, such as a pocket or an eyebrow. rows: lists of (x, z) of the same length.
    color: one name, or one per band between the rows."""
    d = Vector(toward)
    top, low = [], []
    hits = [[surface(shape, Vector((x, 0, z)) - d * 2, d) for x, z in row] for row in rows]
    aways = [(sum((n for _, n in column), Vector()).normalized() - d * 0.6).normalized() for column in zip(*hits)]
    for row in hits:
        for (q, _), away in zip(row, aways):
            top.append(q + away * out)
            low.append(q - away * sink)
    n, m, k = len(rows[0]), len(rows), len(top)
    f, paint = [], []
    for r in range(m - 1):
        for c in range(n - 1):
            a, b = r * n + c, (r + 1) * n + c
            f += [(a, a + 1, b + 1, b), (k + b, k + b + 1, k + a + 1, k + a)]
            paint += [color if isinstance(color, str) else color[r]] * 2
    rim = ([c for c in range(n)] + [r * n + n - 1 for r in range(1, m)]
           + [(m - 1) * n + c for c in range(n - 2, -1, -1)] + [r * n for r in range(m - 2, 0, -1)])
    f += [(b, a, k + a, k + b) for a, b in zip(rim, rim[1:] + rim[:1])]
    return raw(top + low, f, paint + [color if isinstance(color, str) else color[-1]] * len(rim))


def between(table, z):
    """Straight lines between the rows (z, a, b, ...) of a table."""
    z = min(max(z, table[0][0]), table[-1][0])
    for low, high in zip(table, table[1:]):
        if z <= high[0]:
            t = (z - low[0]) / (high[0] - low[0])
            return [a + (b - a) * t for a, b in zip(low[1:], high[1:])]


def hoop(rings, color):
    """A closed loop of cross-sections, such as a scarf around the neck. color: color(ring, side)."""
    n, m = len(rings[0]), len(rings)
    f = [(r * n + i, r * n + (i + 1) % n, (r + 1) % m * n + (i + 1) % n, (r + 1) % m * n + i) for r in range(m) for i in range(n)]
    return raw([p for ring in rings for p in ring], f, [color(r, i) for r in range(m) for i in range(n)])


class Together:
    """Several shapes as one, to find the outermost surface with surface()."""

    def __init__(self, *shapes):
        self.v, self.f = [], []
        for s in shapes:
            self.f += [tuple(i + len(self.v) for i in f) for f in s.f]
            self.v += s.v


def soft(t):
    """From 0 to 1 with a gentle start and end."""
    t = min(max(t, 0), 1)
    return t * t * (3 - 2 * t)


def turn(a, b, t):
    """The direction a part t of the way from a to b."""
    return a.normalized().slerp(b.normalized(), t)


def leaf(base, tip, wide, thick, color, bend=(0, 0, 0), at=.45, face=(0, -1, 0)):
    """A thick, pointed leaf. bend: how far its middle lies beside the straight line."""
    a, b = Vector(base), Vector(tip)
    d = (b - a).normalized()
    n = Vector(face)
    n = (n - d * n.dot(d)).normalized()
    s = d.cross(n)
    m = a.lerp(b, at) + Vector(bend)
    v = [a, m + s * wide, m + n * thick, m - s * wide, m - n * thick, b]
    f = [(0, i, i % 4 + 1) for i in range(1, 5)] + [(5, i % 4 + 1, i) for i in range(1, 5)]
    return raw(v, f, color)


# --- the face --------------------------------------------------------------------

EYE = Vector((0.184, -0.226, 4.452))     # the middle of the left eyeball
EYE_R = 0.165
MID = 0.04                               # where the ears sit, front to back
BACK = [(4.02, 0.28), (4.20, 0.33), (4.30, 0.37), (4.42, 0.405), (4.55, 0.42), (4.68, 0.41), (4.77, 0.38), (4.83, 0.31), (4.87, 0.20)]


def lid(x, z, out):
    """The depth of an eyelid that lies around the eyeball."""
    r = EYE_R + out
    return EYE.y - math.sqrt(max(r * r - (x - EYE.x) ** 2 - (z - EYE.z) ** 2, 0.0))


# Every row runs from the middle of the face to the ear. (front, half width, roundness, points (x, z, forward), height at ear, at back)
# forward: studs in front of the round base shape. A lid is written as ("lid", x, z, out).
ROWS = {
    "under": (-0.15, 0.20, 2.0, [(0, 4.08, 0), (.02, 4.08, 0), (.045, 4.08, 0), (.07, 4.08, 0), (.10, 4.083, 0), (.125, 4.086, 0), (.147, 4.09, 0), (.168, 4.095, 0), (.187, 4.10, 0)], 4.11, 4.14),
    "jaw": (-0.394, 0.376, 2.0, [(0, 4.010, 0), (.044, 4.010, 0), (.088, 4.014, 0), (.132, 4.026, 0), (.182, 4.046, 0), (.232, 4.073, 0), (.280, 4.106, 0), (.322, 4.143, 0), (.355, 4.184, 0)], 4.20, 4.17),
    "chin": (-0.422, 0.394, 2.1, [(0, 4.062, .026), (.046, 4.062, .024), (.092, 4.067, .015), (.141, 4.078, .008), (.196, 4.096, .008), (.248, 4.118, .006), (.298, 4.146, .002), (.341, 4.178, 0), (.374, 4.213, 0)], 4.24, 4.22),
    "dip": (-0.428, 0.409, 2.15, [(0, 4.108, -.002), (.046, 4.108, -.002), (.090, 4.113, 0), (.142, 4.128, 0), (.200, 4.146, .003), (.256, 4.168, .006), (.310, 4.192, .004), (.354, 4.219, 0), (.389, 4.249, 0)], 4.27, 4.265),
    "lip_low": (-0.444, 0.418, 2.2, [(0, 4.129, .013), (.046, 4.132, .012), (.095, 4.152, .005), (.150, 4.204, -.002), (.202, 4.188, .003), (.258, 4.204, .008), (.312, 4.224, .003), (.359, 4.247, 0), (.394, 4.272, 0)], 4.295, 4.30),
    "lip_in": (-0.448, 0.422, 2.25, [(0, 4.170, .018), (.047, 4.172, .016), (.096, 4.183, .008), (.151, 4.217, -.002), (.214, 4.210, .008), (.262, 4.228, .010), (.315, 4.246, .006), (.361, 4.270, 0), (.397, 4.292, 0)], 4.315, 4.33),
    "lip_up": (-0.448, 0.425, 2.25, [(0, 4.183, .015), (.047, 4.185, .014), (.096, 4.194, .007), (.151, 4.220, -.002), (.206, 4.228, .010), (.262, 4.246, .012), (.315, 4.264, .003), (.364, 4.286, 0), (.401, 4.307, 0)], 4.33, 4.35),
    "lip_top": (-0.448, 0.429, 2.3, [(0, 4.212, .011), (.032, 4.221, .012), (.090, 4.214, .005), (.151, 4.223, -.002), (.208, 4.244, .014), (.264, 4.264, .015), (.318, 4.282, .006), (.367, 4.301, 0), (.405, 4.322, 0)], 4.35, 4.38),
    "nose_low": (-0.450, 0.434, 2.4, [(0, 4.274, .014), (.030, 4.274, .012), (.067, 4.280, .016), (.130, 4.300, .010), (.204, 4.296, .020), (.266, 4.306, .029), (.324, 4.320, .018), (.376, 4.336, .002), (.412, 4.354, 0)], 4.38, 4.42),
    "nose_tip": (-0.453, 0.440, 2.55, [(0, 4.316, .106), (.033, 4.314, .097), (.069, 4.306, .034), (.122, 4.326, .004), (.208, 4.326, .028), (.266, 4.360, .032), (.328, 4.358, .026), (.382, 4.380, .004), (.420, 4.396, 0)], 4.41, 4.47),
    "nose_mid": (-0.453, 0.440, 2.65, [(0, 4.370, .097), (.027, 4.370, .090), (.060, 4.364, .026), (.114, 4.378, -.010), (.190, 4.376, .000), (.264, 4.384, .012), (.328, 4.402, .010), (.384, 4.420, 0), (.420, 4.434, 0)], 4.445, 4.52),
    "eye_low": (-0.453, 0.438, 2.7, [(0, 4.416, .076), (.025, 4.416, .069), ("lid", .094, 4.433, .013), ("lid", .135, 4.417, .015), ("lid", .185, 4.412, .016), ("lid", .237, 4.418, .015), ("lid", .284, 4.438, .024), (.380, 4.457, 0), (.419, 4.470, 0)], 4.48, 4.57),
    "eye_mid": (-0.454, 0.437, 2.7, [(0, 4.458, .058), (.025, 4.458, .052), ("lid", .084, 4.447, .027), ("lid", .135, 4.456, .012), ("lid", .185, 4.457, .012), ("lid", .237, 4.457, .012), ("lid", .304, 4.465, .014), (.383, 4.486, 0), (.418, 4.503, 0)], 4.515, 4.62),
    "eye_top": (-0.454, 0.435, 2.7, [(0, 4.500, .042), (.026, 4.500, .036), ("lid", .093, 4.472, .016), ("lid", .137, 4.493, .020), ("lid", .188, 4.500, .021), ("lid", .240, 4.497, .020), ("lid", .299, 4.479, .016), (.383, 4.516, 0), (.417, 4.534, 0)], 4.545, 4.67),
    "lash": (-0.454, 0.434, 2.7, [(0, 4.525, .032), (.027, 4.525, .027), ("lid", .083, 4.481, .019), ("lid", .132, 4.514, .029), ("lid", .188, 4.525, .030), ("lid", .247, 4.522, .029), ("lid", .321, 4.500, .024), (.383, 4.540, 0), (.416, 4.558, 0)], 4.57, 4.70),
    "crease": (-0.455, 0.432, 2.7, [(0, 4.556, .022), (.030, 4.556, .018), (.078, 4.543, -.026), (.131, 4.558, -.018), (.194, 4.567, -.010), (.259, 4.563, -.008), (.326, 4.545, -.010), (.384, 4.565, 0), (.415, 4.584, 0)], 4.595, 4.73),
    "brow": (-0.457, 0.431, 2.6, [(0, 4.604, .013), (.035, 4.604, .013), (.086, 4.604, .004), (.142, 4.611, .003), (.205, 4.616, .003), (.268, 4.613, .003), (.330, 4.602, .002), (.385, 4.606, 0), (.415, 4.620, 0)], 4.64, 4.77),
    "brow_top": (-0.452, 0.428, 2.5, [(0, 4.676, .002), (.042, 4.676, .002), (.092, 4.678, .002), (.148, 4.680, .002), (.21, 4.681, .002), (.272, 4.678, 0), (.332, 4.665, 0), (.381, 4.652, 0), (.411, 4.646, 0)], 4.66, 4.79),
    "forehead": (-0.408, 0.412, 2.4, [(0, 4.780, 0), (.045, 4.781, 0), (.095, 4.780, 0), (.15, 4.775, 0), (.21, 4.762, .004), (.27, 4.740, .014), (.325, 4.710, .018), (.368, 4.688, .010), (.398, 4.682, 0)], 4.70, 4.815),
    "top": (-0.340, 0.34, 2.2, [(0, 4.835, 0), (.045, 4.835, 0), (.09, 4.835, 0), (.14, 4.832, 0), (.19, 4.826, 0), (.24, 4.816, 0), (.285, 4.804, 0), (.31, 4.794, 0), (.33, 4.790, 0)], 4.795, 4.83),
    "crown": (-0.2, 0.22, 2.0, [(0, 4.865, 0), (.03, 4.865, 0), (.06, 4.865, 0), (.09, 4.865, 0), (.12, 4.865, 0), (.15, 4.865, 0), (.175, 4.865, 0), (.195, 4.865, 0), (.21, 4.865, 0)], 4.865, 4.865),
}
NAMES = list(ROWS)
# Which points stay: a few large planes for the chin, the jaw, the cheeks, the temples and the forehead
MOUTH = dict.fromkeys(("lip_low", "lip_up", "lip_top"), "lip_in")
CHEEK = {**MOUTH, "nose_low": "nose_tip", "nose_mid": "nose_tip", "brow": "brow_top"}
SIDE = {**CHEEK, "chin": "jaw", "dip": "jaw", "eye_low": "eye_mid", "eye_top": "eye_mid", "lash": "eye_mid", "crease": "brow_top"}


def kept(name, c):
    """The point that takes the place of point c in this row. c counts from the middle of the face to the back of the head."""
    low = NAMES.index(name) <= NAMES.index("nose_mid")
    if c < 2:
        return {"eye_top": "eye_mid", "lash": "crease", "brow": "brow_top"}.get(name, name), 0 if name in ("under", "jaw", "chin") else c
    if c == 2:
        return {"brow": "brow_top"}.get(name, name), c
    if c == 3:
        if name in ("under", "jaw", "chin", "dip"):
            return {"dip": "chin"}.get(name, name), 4
        return {**MOUTH, "nose_tip": "nose_low", "nose_mid": "nose_low", "brow": "brow_top"}.get(name, name), c
    if c in (5, 7) and low:
        c = 4 if c == 5 else 8
    if c in (4, 5):
        return {**CHEEK, "dip": "chin"}.get(name, name), c
    if c == 6:
        return {**CHEEK, "chin": "jaw", "dip": "jaw"}.get(name, name), c
    if c == 7:
        return {"eye_low": "eye_mid", "eye_top": "eye_mid", "lash": "crease", "brow": "brow_top"}.get(name, name), c
    return {**SIDE, "forehead": "forehead" if c < 10 else "top"}.get(name, name), c


COLS = 12                                # cells from the front to the back of one half
# The smile goes up on both sides, on her left a touch higher: how far each point of a row goes up there
SMILE = {"lip_low": (0, .001, .004, .010, .007, .003), "lip_in": (0, .001, .005, .013, .008, .004), "lip_up": (0, .001, .005, .013, .009, .004),
         "lip_top": (0, .001, .005, .012, .009, .004), "nose_low": (0, 0, 0, .003, .005, .003)}


def plane_of(name, c):
    """The large plane of the face that a cell of skin belongs to. None: the cell keeps its own shape."""
    low = NAMES.index(name)
    is_in = lambda a, b: NAMES.index(a) <= low <= NAMES.index(b)
    if is_in("lip_low", "nose_low") and c > 2:
        return "cheek" if c < 6 else "cheek side" if c < 9 else None
    if is_in("nose_tip", "nose_mid") and c > 1:
        return "cheekbone" if c < 6 else "cheekbone side" if c < 9 else None


def flatten(pts, same, at, n, half):
    """Moves points of the cheeks a little until every large plane is flat. Mouth, nose, eyelids and the round chin stay."""
    planes = {}
    for r, name in enumerate(NAMES[:-1]):
        for i in range(n):
            plane = plane_of(name, half(i))
            if plane:
                side = 1 if i < COLS else -1
                for v in ((r, i), (r, (i + 1) % n), (r + 1, (i + 1) % n), (r + 1, i)):
                    planes.setdefault((plane, side), {})[same[v]] = True
    first, last = at["lip_low"], at["crease"]
    column = lambda i: min(i, n - i)
    stays = lambda v: (column(v[1]) > 8 or v[0] == at["under"] or first <= v[0] <= at["lip_top"] and column(v[1]) < 4
                       or at["nose_low"] <= v[0] <= last and column(v[1]) < (4 if v[0] < at["eye_low"] else 8))
    start = {v: pts[v].copy() for group in planes.values() for v in group}
    for _ in range(60):
        moves = {}
        for group in planes.values():
            q = np.array([pts[v][:] for v in group])
            middle = q.mean(axis=0)
            normal = np.linalg.svd(q - middle)[2][2]
            for v, d in zip(group, (q - middle) @ normal):
                moves.setdefault(v, []).append(Vector(normal * -d))
        for v, m in moves.items():
            if not stays(v):
                to = pts[v] + sum(m, Vector()) / len(m) - start[v]
                pts[v] = start[v] + to * min(1, .016 / max(to.length, 1e-6))


def face_surface():
    """The whole head as one surface, with hollows for the eyes. The closed mouth is a dark line between the lips."""
    n = 2 * COLS
    pts = {}
    for r, name in enumerate(NAMES):
        front, wide, p, points, ear_z, back_z = ROWS[name]
        for left in (True, False):
            for c in range(COLS + 1):
                if c < 9:
                    q = points[c]
                    is_lid = q[0] == "lid"
                    x, z, out = q[1:] if is_lid else q
                    if left:
                        up = SMILE.get(name, ())
                        z += up[c] if c < len(up) else 0
                        if c == 3 and name.startswith("lip"):
                            x += .005
                    y = (lid(x, z, out) if is_lid
                         else MID - (MID - front) * max(1 - (x / wide) ** p, 0) ** (1 / p) - out)
                else:
                    back = between(BACK, back_z)[0] if name != "under" else 0.2
                    x, y = {9: (wide, MID), 10: (wide * 0.94, MID + (back - MID) * 0.52), 11: (wide * 0.6, MID + (back - MID) * 0.87),
                            12: (0, back)}[c]
                    z = {9: ear_z, 10: ear_z + (back_z - ear_z) * 0.6, 11: back_z, 12: back_z}[c]
                i = c if left else (n - c) % n
                if left or c not in (0, COLS):
                    pts[r, i] = Vector((x if left else -x, y, z))
    at = {name: i for i, name in enumerate(NAMES)}
    # one calm plane between the bridge of the nose and the inner corner of the eye
    for near, i in ((1, 2), (n - 1, n - 2)):
        a, b, c = pts[at["eye_low"], near], pts[at["crease"], near], pts[at["eye_mid"], i]
        flat = (b - a).cross(c - a)
        for name, j in (("eye_low", i), ("eye_top", i), ("lash", i), ("eye_mid", near)):
            q = pts[at[name], j]
            q.y = a.y - (flat.x * (q.x - a.x) + flat.z * (q.z - a.z)) / flat.y
    same = {}
    for r, name in enumerate(NAMES):
        for c in range(COLS + 1):
            to, k = kept(name, c)
            same[r, c % n] = at[to], k % n
            same[r, (n - c) % n] = at[to], (n - k) % n
    half = lambda i: i if i < COLS else n - 1 - i           # the cell counted from the front, on either side
    flatten(pts, same, at, n, half)

    def color(r, i):
        c, name = half(i), NAMES[r]
        if name == "under":
            return SHADE
        if name in ("nose_tip", "nose_mid", "eye_low", "eye_mid", "eye_top", "lash") and c == 0:
            return LIGHT
        if name == "nose_low" and c < 2:
            return SHADE
        if name in ("lip_low", "lip_up") and c < 3:
            return SHADE
        if name == "lip_in" and c < 3:
            return "Hair Brown"

        if name == "eye_top" and 2 <= c < 6:
            return "Hair Black"
        if name == "lash" and 2 <= c < 6:
            return SHADE
        return SKIN

    faces, colors, holes = [], [], {}
    for r in range(len(NAMES) - 1):
        for i in range(n):
            f, c = ((r, i), (r, (i + 1) % n), (r + 1, (i + 1) % n), (r + 1, i)), half(i)
            if r in (at["eye_low"], at["eye_mid"]) and 2 <= c < 6:
                holes.setdefault("left" if i < COLS else "right", []).append(f)
                continue
            f = tuple(dict.fromkeys(same.get(v, v) for v in f))
            if len(f) < 3:
                continue
            if len(f) == 4:              # the fold of a face with four corners always points outward
                p, q, u, v = (pts[k] for k in f)
                out = (q - p).cross(u - p)
                out *= 1 if out.dot((p + u) / 2 - Vector((0, 0, 4.4))) > 0 else -1
                parts = ((0, 1, 2), (0, 2, 3)) if out.dot(v - p) < 0 else ((0, 1, 3), (1, 2, 3))
                parts = [tuple(f[k] for k in t) for t in parts]
            else:
                parts = [f]
            faces += parts
            colors += [color(r, i)] * len(parts)
    for name, cells in holes.items():
        for f in cells:
            for v in f:
                pts[name, v] = pts[v] + Vector((0, 0.09, 0))
        edges = [(f[k], f[(k + 1) % len(f)]) for f in cells for k in range(len(f))]
        for a, b in edges:
            if (b, a) not in edges:
                faces.append((a, b, (name, b), (name, a)))
                colors.append(SHADE)
        for f in cells:
            faces.append(tuple((name, v) for v in f))
            colors.append(SHADE)
    last = len(NAMES) - 1
    faces += [tuple(dict.fromkeys(same[0, i] for i in reversed(range(n)))), tuple((last, i) for i in range(n))]
    colors += [SHADE, SKIN]
    used = sorted({v for f in faces for v in f}, key=repr)
    index = {v: i for i, v in enumerate(used)}
    return raw([pts[v] for v in used], [tuple(index[v] for v in f) for f in faces], colors)


def eyes(p):
    h = lambda r: math.sqrt(EYE_R ** 2 - r * r)
    iris, pupil = 0.067, 0.031
    for s in (1, -1):
        ball = lathe([(0.10, 0.02), (0.150, h(0.150)), (0.112, h(0.112)), (iris, h(iris)), (pupil, h(pupil))], 12, axis="front",
                     colors=["Cream Light", "Cream Light", "Cream Light", "Hair Brown"])
        ball.paint("Hair Black", "front").paint("Hair Brown Light", lambda c, n: c.y < -h(iris + 0.002) and c.z < -0.008 and n.y > -0.999)
        p.add(ball.move(EYE.x * s, EYE.y, EYE.z))
        # one light facet, on the same side in both eyes
        p.add(lathe([(0.0175, -0.05), (0.0175, 0.0)], 6, "Cream Light", axis="front",
                    at=(EYE.x * s + 0.024, EYE.y - EYE_R - 0.007, EYE.z + 0.018)))


def on_skin(face, line, color, sink=.05, away=None):
    """A strip that follows the skin, for eyebrows and lashes. line: (x, height, half its width, how far it stands out).
    away: one direction for the whole strip, where the skin has too many folds."""
    rings = []
    for x, z, h, out in line:
        (q0, n0), (q1, n1) = (surface(face, (x, -2, z + k), (0, 1, 0)) for k in (-h, h))
        n = Vector(away).normalized() if away else (n0 + n1).normalized()
        rings.append([q0 + n * out, q1 + n * out, q1 - n * sink, q0 - n * sink])
    return loft(rings, color)


def line_on(face, a, b, bend, high=.010, deep=.12):
    """A soft line in the skin from a to b, both (x, z): a wedge that rises out of it and thins out at both ends. bend: to the side, in studs."""
    a, b = Vector((a[0], 0, a[1])), Vector((b[0], 0, b[1]))
    out = (surface(face, ((a.x + b.x) / 2, -2, (a.z + b.z) / 2), (0, 1, 0))[1] + Vector((0, -0.6, 0))).normalized()
    side = out.cross(b - a).normalized()
    over = Vector((-(b - a).z, 0, (b - a).x)).normalized()
    rings = []
    for t, rise in ((0, -.003), (.25, high * .8), (.5, high), (.75, high * .7), (1, -.004)):
        at = a.lerp(b, t) + over * (bend * 4 * t * (1 - t))
        q, wide = surface(face, (at.x, -2, at.z), (0, 1, 0))[0], (deep + rise) * 0.85
        rings.append([q + out * rise, q - out * deep + side * wide, q - out * deep - side * wide])
    return loft(rings, SHADE)


def face_parts(p, face):
    # calm, dark eyebrows with a low arch
    line = [(.084, 4.622, .0145, .016), (.138, 4.637, .0190, .022), (.204, 4.650, .0190, .022), (.268, 4.644, .0140, .016), (.334, 4.611, .0115, .012)]
    for s, up in ((1, .004), (-1, 0)):
        p.add(on_skin(face, [(x * s, z + up, h, out) for x, z, h, out in line], "Hair Black", .085))
    for s in (1, -1):
        # the dark lashes end in a small point
        p.add(on_skin(face, [(.290 * s, 4.496, .012, .012), (.314 * s, 4.499, .0125, .012), (.338 * s, 4.508, .0115, .010)], "Hair Black", .06, (.5 * s, -.85, 0)))
        # laugh lines: two beside the eye, one from the nose around the corner of the mouth
        for (x0, z0), (x1, z1), bend, high in (((.350, 4.472), (.394, 4.494), .003, .008), ((.352, 4.444), (.396, 4.436), -.003, .008),
                                               ((.140, 4.296), (.202, 4.180), -.014 * -s, .008)):
            p.add(line_on(face, (x0 * s, z0), (x1 * s, z1), bend, high))


# --- the headscarf ---------------------------------------------------------------
# It lies on a rounded shape around the skull. Every line of cloth runs from the edge along the face to a point at the back of the head
CENTER = Vector((0, 0.02, 4.45))
SCARF = dict(side=0.505, front=0.49, back=0.550, up=0.625, down=0.54, nape=0.47, power=2.2)
POLE = Vector((0, .96, .26)).normalized()
# the edge along the face, on her left side: fairly straight over the forehead, down past the temple and the cheek, to a soft point under the chin
OPENING = [(0, -.41, 4.790), (.095, -.405, 4.789), (.190, -.395, 4.780), (.285, -.365, 4.752), (.358, -.32, 4.690), (.396, -.27, 4.600), (.408, -.235, 4.505),
           (.408, -.21, 4.405), (.392, -.22, 4.305), (.358, -.25, 4.215), (.304, -.29, 4.135), (.236, -.325, 4.065), (.158, -.35, 4.010), (.078, -.365, 3.970), (0, -.370, 3.945)]


def round_head(d):
    """How far the cloth lies from the middle of the head in direction d: flatter behind the crown, fuller over the bun of hair below it."""
    k = SCARF
    size = (k["side"], k["front"] if d.y < 0 else k["back"], k["up"] if d.z > 0 else k["down"] + (k["nape"] - k["down"]) * soft(d.y / .5))
    r = sum((abs(a) / b) ** k["power"] for a, b in zip(d, size)) ** (-1 / k["power"])
    r *= 1 - .035 * soft((d.z - .30) / .4) * soft((d.y - .05) / .45)
    return r + .034 * soft(1.15 - d.angle(Vector((0, .98, -.14))) / 1.0)


# wide folds start at the temples, one behind the other, and run down under the chin and to the nape: where they start, and how high the cloth stands there.
# Both depend on the place around the face: c is 1 over the forehead and -1 under the chin, s is 1 on her left and -1 on her right
FOLDS = ((lambda c, s: .135 + .040 * s, lambda c, s: .040 * soft((.62 + .15 * s - c) / .7)),
         (lambda c, s: .330 + .050 * s + .05 * c, lambda c, s: .044 * soft((.50 - .25 * s - c) / .7) * soft((c + 1.05) / .4)),
         (lambda c, s: .555 - .030 * s - .110 * soft((-c - .15) / .8), lambda c, s: .040 * soft((.35 + .35 * s - c) / .7) * soft((c + 1.10) / .5)))
BACK_EDGE = lambda c, s: .750 - .010 * s - .170 * soft((-c - .10) / .8)      # here the grid at the back begins


def over(a, b, t):
    return a + (b - a) * t


# the folds at the back, seen from her right (0) to her left (1). Each: where its foot starts below the crown and ends at the nape, which way its
# light plane lies, in which row it starts, how high it stands, and its three lines in the grid (foot, crest, end of the light plane)
BACK_FOLDS = ((.175, .105, 1, 2, .044, (1, 2, 3)), (.480, .425, 1, 3, .042, (5, 6, 7)), (.835, .895, -1, 2, .044, (11, 10, 9)))
ACROSS, DOWN = 12, 10


def scarf_back(ring):
    """The cloth at the back: a grid of wide quads from the crown to the nape, inside the last ring. Returns its points, row by row, and its colors."""
    up = Vector((1, 0, 0)).cross(POLE).normalized()
    up = up if up.z > 0 else -up
    def flat(p):                             # the back of the head as a flat map around the middle of the back
        d = (p - CENTER).normalized()
        a, side = d.angle(POLE), Vector((d.x, d.dot(up)))
        return side.normalized() * a
    def on(line, u):
        k = min(int(u * (len(line) - 1)), len(line) - 2)
        return line[k].lerp(line[k + 1], u * (len(line) - 1) - k)
    n, h = len(ring), ACROSS // 2
    top = [flat(ring[(j - h) % n]) for j in range(ACROSS + 1)]
    low = [flat(ring[(n - h - DOWN - j) % n]) for j in range(ACROSS + 1)]
    right = [flat(ring[(-h - r) % n]) for r in range(DOWN + 1)]
    left = [flat(ring[h + r]) for r in range(DOWN + 1)]
    rows, paint = [], []
    for r in range(DOWN + 1):
        v = r / DOWN
        calm = 1 - .60 * soft((v - .65) / .35)                       # everything gets flatter towards the nape
        place, lift = [j / ACROSS for j in range(ACROSS + 1)], [0] * (ACROSS + 1)
        for start, end, way, first, high, (a, b, c) in BACK_FOLDS:
            t = max(r - first, 0) / (DOWN - first)
            grown = soft(t * 1.4)
            foot = over(start, end, v)
            place[a], place[b], place[c] = foot, foot + way * over(.008, .048, grown), foot + way * over(.022, .170, grown)
            stands = high * calm * soft(t / .55)
            lift[b], lift[c] = stands, stands * .40
        place[4], place[8] = (place[3] + place[5]) / 2, (place[7] + place[9]) / 2
        begin = soft(v / .2)
        row = []
        for j in range(ACROSS + 1):
            u = over(j / ACROSS, place[j], begin)
            q = (on(top, u) * (1 - v) + on(low, u) * v + right[r] * (1 - u) + left[r] * u
                 - (top[0] * (1 - u) + top[-1] * u) * (1 - v) - (low[0] * (1 - u) + low[-1] * u) * v)
            a, side = q.length, q.normalized()
            d = POLE * math.cos(a) + (Vector((1, 0, 0)) * side.x + up * side.y) * math.sin(a)
            inside = soft(min(u, 1 - u) / .16) * soft(v / .45) * calm       # the cloth between the folds lies lower, so the head gets no deeper
            row.append(CENTER + d * (round_head(d) - .034 * inside + lift[j] * (1 if 0 < j < ACROSS else 0)))
        rows.append(row)
    for r in range(DOWN):
        colors = [CLOTH] * ACROSS
        for *_, first, _, (a, b, c) in BACK_FOLDS:
            if r >= first:
                colors[min(a, b)], colors[min(b, c)] = CLOTH_D, CLOTH_L
        paint.append(colors)
    return rows, paint


def scarf_shell(face):
    """The cloth around the head, with folds that lie over each other, and a thin accent edge over the forehead and down to the cheeks."""
    tree = BVHTree.FromPolygons(face.v, face.f)
    line = [Vector(q) for q in OPENING]
    line = [Vector((-line[1].x, *line[1][1:]))] + line + [Vector((-line[-2].x, *line[-2][1:]))]
    half, count = [], 22                      # a smooth line through the points
    for i in range(count + 1):
        k = min(int(i / count * (len(OPENING) - 1)), len(OPENING) - 2)
        u, (a, b, c, d) = i / count * (len(OPENING) - 1) - k, line[k:k + 4]
        half.append(0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3))
    ring0 = half + [Vector((-q.x, q.y, q.z)) for q in half[-2:0:-1]]
    middle = Vector((0, 0, 4.40))
    skin = []
    for q in ring0:
        d = (q - middle).normalized()
        skin.append(tree.ray_cast(middle + d * 2, -d)[0] - CENTER)
    n = len(ring0)
    around = [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)) for i in range(n)]
    accent = [1 - soft((min(i, n - i) / count * 14 - 5.5) / 4.2) for i in range(n)]          # gets narrower down the cheeks
    # every row: (part of the way to the back of the head, height above the round shape), as functions of the place around the face
    rows, colors = [], [CLOTH_D, "accent", "accent", CLOTH, CLOTH]
    for k, (at, high) in enumerate(FOLDS):
        after = FOLDS[k + 1][0] if k + 1 < len(FOLDS) else BACK_EDGE
        rows += [(lambda c, s, at=at: at(c, s) - .008, lambda c, s: 0), (at, high),
                 (lambda c, s, at=at, after=after, high=high: at(c, s) + .008 + (after(c, s) - at(c, s)) * .55 * soft((high(c, s) - .008) / .030), lambda c, s, high=high: high(c, s) * .62),
                 (lambda c, s, at=at, after=after: at(c, s) * .25 + after(c, s) * .75, lambda c, s, high=high: high(c, s) * .30)]
        colors += ["step", "crest", CLOTH, CLOTH]
    rows += [(lambda c, s: BACK_EDGE(c, s) - .008, lambda c, s: 0)]
    rings = [[CENTER + turn(q, POLE, t(w)) * (q.length + lift(w)) for q, w in zip(skin, accent)]
             for t, lift in ((lambda w: 0, lambda w: -.030), (lambda w: 0, lambda w: .026 - .021 * w), (lambda w: 0, lambda w: .029),
                             (lambda w: .003 + .015 * w, lambda w: .031 + .005 * w), (lambda w: .040, lambda w: .052))]
    for where, high in rows:
        ring = []
        for q, (c, s) in zip(skin, around):
            t = where(c, s)
            d = turn(q, POLE, t)
            w = soft((t - .026) / .26)
            r = (q.length + .052) * (1 - w) + round_head(d) * w
            ring.append(CENTER + d * (r + high(c, s)))
        rings.append(ring)

    def color(b, side):
        name = colors[b] if b < len(colors) else CLOTH
        if name == "accent":
            return GREEN if min(accent[side], accent[(side + 1) % n]) > .02 else CLOTH_D if b == 1 else CLOTH
        if name not in ("step", "crest"):
            return name
        c, s = around[side]
        high = FOLDS[(b - 4) // 4][1](c, s)
        return CLOTH if high < .012 else CLOTH_D if name == "step" else CLOTH_L
    back, paint = scarf_back(rings[-1])
    # the outer points of the grid are the points of the last ring
    edge = {(0, j): (j - ACROSS // 2) % n for j in range(ACROSS + 1)} | {(DOWN, j): (n - ACROSS // 2 - DOWN - j) % n for j in range(ACROSS + 1)}
    edge |= {(r, 0): (-ACROSS // 2 - r) % n for r in range(DOWN + 1)} | {(r, ACROSS): ACROSS // 2 + r for r in range(DOWN + 1)}
    for (r, j), i in edge.items():
        rings[-1][i] = back[r][j]
    shell = loft(rings, color)
    v, f, c = list(shell.v), list(shell.f)[:-1], list(shell.c)[:-1]
    at = {place: len(v) - n + i for place, i in edge.items()}
    for r in range(DOWN + 1):
        for j in range(ACROSS + 1):
            if (r, j) not in at:
                at[r, j] = len(v)
                v.append(back[r][j])
    for r in range(DOWN):
        for j in range(ACROSS):
            f.append((at[r, j], at[r, j + 1], at[r + 1, j + 1], at[r + 1, j]))
            c.append(paint[r][j])
    return raw(v, f, c)


def scarf_neck():
    """The cloth from the jaw down over the neck. It is round around the joint of the neck, so it looks the same when the head turns, and hangs deep
    into the part on the shoulders."""
    rings, count = [[] for _ in range(6)], 20
    for i in range(count):
        a = 2 * math.pi * i / count - math.pi
        s, c = math.sin(a), math.cos(a)      # c: 1 in front, s: 1 on her left
        wide = .396 + .066 * s * s - .075 * soft((math.degrees(abs(a)) - 92) / 75)
        top = 4.135 - .165 * soft((c + .10) / .85) - .05 * soft(-c)
        for ring, (z, out) in zip(rings, ((top + .07, -.12), (top, -.004), (top * .5 + 1.93, 0), (3.76, 0), (3.64, -.01), (3.54, -.06))):
            h = wide * max(1 - abs((z - NECK[2]) / .520) ** 2.6, .02) ** (1 / 2.6) + out
            ring.append(Vector((s * h, NECK[1] - c * h, z)))
    return loft(rings[::-1], CLOTH)


def fold(cloth, way, high, colors=(CLOTH_L, CLOTH_D, CLOTH_D)):
    """A wide fold that lies on the cloth. way: (point to aim at, from which direction, half its width). high: how far its first and its second
    edge stand out, in the middle. It gets flat and narrow at both ends. colors: its plane, its first and its second edge."""
    hits = []
    for q, d, wide in way:
        hits.append((*surface(cloth, Vector(q) + Vector(d).normalized() * 2, -Vector(d)), wide))
    rings = []
    for i, (q, _, wide) in enumerate(hits):
        a, b = hits[max(i - 1, 0)][0], hits[min(i + 1, len(hits) - 1)][0]
        d = Vector(way[i][1]).normalized()
        s = d.cross(b - a).normalized()
        ends = soft(min(i, len(hits) - 1 - i) / 2.5)
        ring = []
        for side, up in zip((1, -1), high):
            e = q + s * side * wide * (.35 + .65 * ends)
            e, n = surface(cloth, e + d, -d)
            ring.append((e, (n + d).normalized(), -.004 + (up + .004) * ends))
        (e0, n0, h0), (e1, n1, h1) = ring
        mid, n2 = surface(cloth, (e0 + e1) / 2 + d, -d)
        rings.append([e0 - n0 * .045, e0 + n0 * h0, mid + (n2 + d).normalized() * ((h0 + h1) / 2 + .004), e1 + n1 * h1, e1 - n1 * .045])
    tree = BVHTree.FromPolygons(cloth.v, cloth.f)
    for turn_ in range(8):                   # where the cloth comes through, the fold goes up
        if turn_ == 4:                       # and stays even
            old = [[q.copy() for q in ring] for ring in rings]
            for i in range(1, len(rings) - 1):
                for k in (1, 2, 3):
                    rings[i][k] = old[i][k].lerp((old[i - 1][k] + old[i + 1][k]) / 2, .5)
        for i in range(1, len(rings) - 2):
            d = (Vector(way[i][1]).normalized() + Vector(way[i + 1][1]).normalized()).normalized()
            for k in (1, 2):
                a, b, c, e = rings[i][k], rings[i][k + 1], rings[i + 1][k + 1], rings[i + 1][k]
                for u in (.1, .5, .9):
                    for v in (.1, .5, .9):
                        q = a.lerp(b, u).lerp(e.lerp(c, u), v)
                        hit = tree.ray_cast(q + d, -d)[0]
                        low = (hit - q).dot(d) + .008 if hit else 0
                        if low > 0:
                            for r, m, w in ((i, k, (1 - u) * (1 - v)), (i, k + 1, u * (1 - v)), (i + 1, k + 1, u * v), (i + 1, k, (1 - u) * v)):
                                rings[r][m] = rings[r][m] + d * min(low, .03) * w
    return loft(rings, lambda _, side: (colors[1], colors[0], colors[0], colors[2], CLOTH_D)[side])


def headscarf(p, face):
    shell, neck = scarf_shell(face), scarf_neck()
    p.add(shell, neck)
    cloth = Together(shell, neck)
    def across(line, wide):                  # line: (degrees from the front towards her left, height)
        return [((0, NECK[1], z), (math.sin(math.radians(a)), -math.cos(math.radians(a)), 0), wide) for a, z in line]
    # under the chin the cloth from her right lies over the cloth from her left, and runs on to her left shoulder
    p.add(fold(cloth, across([(86, 4.250), (72, 4.150), (57, 4.060), (42, 3.990), (27, 3.940), (12, 3.905), (-3, 3.880), (-18, 3.86)], .058), (.018, .028), (CLOTH, CLOTH_D, CLOTH_D)))
    p.add(fold(cloth, across([(-88, 4.260), (-74, 4.155), (-59, 4.060), (-44, 3.990), (-29, 3.940), (-14, 3.905), (1, 3.875), (16, 3.850), (31, 3.825), (46, 3.800), (61, 3.77), (74, 3.74)], .064), (.040, .046)))


def head(p):
    face = face_surface()
    p.add(face)
    eyes(p)
    face_parts(p, face)
    headscarf(p, face)


# --- the body --------------------------------------------------------------------

# the coat: height, half width, half depth, front to back, how far the middle of the front sticks out, how much lower the front lies
COAT = [(2.333, .425, .262, .02, .025, 0), (2.440, .452, .292, .02, .025, 0), (2.86, .474, .308, .008, .027, 0), (3.30, .572, .314, .0, .035, 0), (3.50, .612, .285, .01, .02, 0), (3.645, .585, .205, .015, .01, .12), (3.725, .37, .14, .030, .005, .30)]


def simpler(path, off):
    """Leaves out the points of a path (point, normal) that lie within off of the line without them."""
    a, b = path[0][0], path[-1][0]
    along = (b - a).normalized()
    far, k = max(((q - a - along * (q - a).dot(along)).length, k) for k, (q, _) in enumerate(path))
    return simpler(path[:k + 1], off)[:-1] + simpler(path[k:], off) if far > off else [path[0], path[-1]]


def band(way, half, high, color):
    """A strap along a path on the cloth. way: (point, direction away from the cloth)."""
    rings = []
    for i, (q, n) in enumerate(way):
        before, after = ((way[k][0] - q).normalized() for k in (max(i - 1, 0), min(i + 1, len(way) - 1)))
        d = (after - before).normalized()
        near = [way[k][1] for k in (max(i - 1, 0), i, min(i + 1, len(way) - 1))]
        n = (near[0] + near[1] * 2 + near[2]).normalized()
        s = d.cross(n).normalized()
        n = s.cross(d)
        rings.append([q + s * half * 1.08 - n * .035, q + s * half + n * high, q - s * half + n * high, q - s * half * 1.08 - n * .035])
    return loft(rings, color)


def upper_torso(p):
    coat = loft([sec(z, w, d, 0, y, c=.42, front=f, back=.01, tilt=t) for z, w, d, y, f, t in COAT], CLOTH)
    coat.paint("Moss", lambda c, n: c.z < 2.42 and n.y < -.5)                                       # below the apron, behind the belt
    p.add(coat)
    p.add(box((.20, .20, .33), at=(0, .02, 3.765), color=CLOTH_D))                                  # inside the cloth around the neck
    p.add(box((1.35, 0.20, 0.17), at=(0, 0.01, SHOULDER[2] - 0.04), color=CLOTH))                   # the arms turn around this

    # the apron: from the chest to the belt, with one large pocket
    edge = [(2.352, .285), (2.440, .300), (2.82, .300), (3.10, .280), (3.345, .236), (3.425, .220)]
    bib = p.add(sheet(coat, [[(-w, z), (0, z), (w, z)] for z, w in edge], .026, ["Moss"] * 4 + ["Moss Light"]))
    pocket = p.add(sheet(bib, [[(-.190, 2.600), (0, 2.600), (.190, 2.600)], [(-.197, 2.82), (0, 2.82), (.197, 2.82)], [(-.202, 2.905), (0, 2.905), (.202, 2.905)]], .034, ["Moss Light", "Moss Dark"]))
    in_pocket(p, bib)
    straps(p, coat)
    p.add(cowl(coat), label="collar")
    greenhouse(p)
    return pocket


def in_pocket(p, bib):
    """Two small tools and a sprig of thyme. They lie flat against the apron, because her forearm lies there when she aims."""
    flat = lambda shape, x, lean, z=2.86: shape.transform(Matrix.Diagonal((1, .60, 1, 1))).rotate(0, lean, 0).move(x, surface(bib, (x, -2, z + .1), (0, 1, 0))[0].y - .014, z)
    p.add(flat(rod([(0, 0, 0), (0, 0, .110), (0, 0, .195), (0, 0, .240)], (.024, .028, .036, .020), ["Gunmetal", "Hair Blonde", "Hair Blonde"], 5), -.120, -5))
    p.add(flat(rod([(0, 0, 0), (0, 0, .10), (0, 0, .165), (0, 0, .245)], (.026, .028, .046, .022), ["Gunmetal Light"] * 3, 4, spin=0), -.030, 3))
    x0 = .092
    y = lambda z: surface(bib, (x0, -2, z), (0, 1, 0))[0].y - .012
    spot = lambda dx, z: Vector((x0 + dx, y(z), z))
    p.add(rod([spot(0, 2.86), spot(.010, 3.02), spot(-.002, 3.14)], (.024, .023, .022), GREEN_D, 3))
    for dx, z, tx, tz, c in ((.004, 2.930, .080, .060, GREEN), (.006, 2.940, -.078, .062, GREEN_L), (.008, 3.015, .072, .066, GREEN_L), (.006, 3.025, -.070, .066, GREEN),
                             (-.002, 3.095, .046, .070, GREEN), (-.004, 3.100, -.044, .072, GREEN_L)):
        a = spot(dx, z)
        p.add(leaf(a, a + Vector((tx, -.006, tz)), .034, .020, c, at=.55))


def straps(p, coat):
    """Leather straps of the greenhouse over the shoulders and under the arms, and next to them those of the apron, which go under the scarf."""
    over = lambda x, deg: surface(coat, (x, 2 * math.cos(math.radians(deg)), 3.2 + 2 * math.sin(math.radians(deg))), (0, -math.cos(math.radians(deg)), -math.sin(math.radians(deg))))
    way = [over(.320 + .115 * soft((deg - 15) / 45), deg) for deg in range(15, 136, 3)]
    x0, z0 = way[-1][0].x, way[-1][0].z
    for t in np.linspace(0, 1, 16)[1:]:
        way.append(surface(coat, (x0 - .040 * math.sin(t * math.pi * .8), -2, z0 + (2.96 - z0) * t), (0, 1, 0)))
    q = way[-1][0]
    first = math.degrees(math.atan2(-q.y, q.x))
    for k in np.linspace(0, 1, 16)[1:]:      # under the arm to the back
        a = math.radians(first + (-46 - first) * k)
        s, c = math.sin(a), math.cos(a)
        way.append(surface(coat, (2 * c, -2 * s, q.z - .15 * math.sin(k * math.pi / 2)), (-c, s, 0)))
    leather = band(simpler(way, .042), .046, .036, "Leather")
    way = [surface(coat, (.196 + .060 * t, -2, 3.385 + .15 * t), (0, 1, 0)) for t in np.linspace(0, 1, 3)]
    moss = band(way, .044, .038, "Moss Light")
    p.add(leather, leather.copy().mirror("X"), moss, moss.copy().mirror("X"), label="collar")


def cowl(coat):
    """The part of the scarf on the neck and shoulders: a loose drape that starts below the jaw and widens to the shoulders in one line.
    Its folds go on from those of the head: from her right side down to her left."""
    low = Vector((0, .02, 3.42))
    rings, count = [], 16
    for i in range(count):
        a = 2 * math.pi * i / count
        s, c = math.sin(a), math.cos(a)      # c: 1 in front, -1 at the back
        up = math.radians(23 + ((3 if c > 0 else 12) - 23) * abs(c) ** 1.6)
        d = Vector((s * math.cos(up), -c * math.cos(up), math.sin(up)))
        hem, _ = surface(coat, low + d * 2, -d)
        around = Vector((s, -c, 0))
        # as high as the turning head leaves free
        wide = .420 + .018 * s * s - .080 * soft(-c * 1.1)
        high = min(-.005, (.092 - .643 * wide * abs(c)) / .766)
        rim = Vector((0, NECK[1], NECK[2] + high)) + around * wide * (1 - .10 * c * c)
        along = hem - rim
        n = Vector((0, 0, 1)).cross(around).cross(along).normalized()
        n = n if n.dot(around) > 0 else -n
        put = lambda t, h: rim + along * t + n * h * (1 - .20 * s * s)
        first, second = .36 + .23 * s, .67 + .11 * s
        rings.append([hem - n * .035, hem + n * .046, put(second + .05, .038), put(second, .066), put(first + .06, .030), put(first, .054), rim + n * .010,
                      rim - around * .10 + Vector((0, 0, -.10))])
    return hoop(rings, lambda _, side: (CLOTH_D, CLOTH, CLOTH_D, CLOTH_L, CLOTH_D, CLOTH, CLOTH_D, CLOTH_D)[side])


def greenhouse(p):
    """A Leather box with a rounded roof of dark windows in a metal frame. Plants grow behind them, and one of them is a cable with a plug."""
    z0, spring, wide, high = 3.150, 3.395, .430, .385
    parts = [box((.836, .270, .270), at=(0, .398, 3.020), color="Leather").bevel(.026, where=lambda q: q.y > .5),
             box((.892, .298, .050), at=(0, .399, 3.142), color="Cocoa Light"),
             box((.540, .04, .140), at=(0, .531, 3.006), color=GREEN)]

    def arch(y, e):
        w, h = wide - e, high - e
        ring = [Vector((w, y, z0 + e)), Vector((w, y, spring))]
        for deg in (24, 47, 69, 90, 111, 133, 156):
            a = math.radians(deg)
            ring.append(Vector((math.copysign(abs(math.cos(a)) ** .86, math.cos(a)) * w, y, spring + math.sin(a) ** .86 * h)))
        return ring + [Vector((-w, y, spring)), Vector((-w, y, z0 + e))]
    metal, glass = "Gunmetal Light", "Pine Dark"
    house = loft([arch(.285, 0), arch(.325, 0), arch(.326, .028), arch(.445, .028), arch(.446, 0), arch(.508, 0), arch(.553, .040), arch(.553, .082), arch(.512, .084)],
                 [metal, metal, glass, metal, metal, metal, metal, "Gunmetal"])
    house.paint(glass, lambda c, n: n.y > .9 and abs(c.y - .512) < 1e-3)
    bar = 3.440
    parts += [house, box((.042, .08, .52), at=(0, .510, 3.47), color=metal), box((.76, .08, .042), at=(0, .510, bar), color=metal)]
    # flat plants on the windows
    stem = lambda pts, c, y=.512: prism(pts, .034, "Y", at=(0, y, 0), color=c)
    kite = lambda x, z, tx, tz, w, c: stem([(x, z), (x + tx * .45 - tz * w, z + tz * .45 + tx * w), (x + tx, z + tz), (x + tx * .45 + tz * w, z + tz * .45 - tx * w)], c, .523)
    for x, s in ((-.205, 1), (.205, -1)):
        parts.append(stem([(x - .016, 3.20), (x + .016, 3.20), (x + .014, 3.55), (x - .014, 3.55)], GREEN_D))
        parts += [kite(x, 3.265, .135, .135, .27, GREEN), kite(x, 3.245, -.135, .135, .27, GREEN)]
    parts += [kite(-.205, 3.465, .135, .110, .27, GREEN_L), kite(-.205, 3.465, -.115, .100, .27, GREEN_L), kite(-.205, 3.520, .008, .150, .27, GREEN_L)]
    # the plug
    parts += [stem([(.165, 3.490), (.245, 3.490), (.268, 3.530), (.268, 3.580), (.142, 3.580), (.142, 3.530)], GREEN_L, .523)]
    parts += [box((.027, .050, .075), at=(.205 + dx, .504, 3.600), color="Cream") for dx in (-.032, .032)]
    p.add(*parts, label="back")


def lower_torso(p):
    hips = p.add(loft([
        sec(1.84, .13, .13, 0, 0),
        sec(1.92, .30, .18, 0, 0),
        sec(2.06, .435, .250, 0, .01),
        sec(2.20, .485, .305, 0, .015),
        sec(2.40, .455, .285, 0, .02),
        sec(2.455, .270, .235, 0, .02),
        sec(2.68, .20, .15, 0, .02)], CLOTH))
    p.add(sheet(hips, [[(-.29, 2.130), (0, 2.130), (.29, 2.130)], [(-.30, 2.300), (0, 2.300), (.30, 2.300)]], .026, "Moss"))
    belt = p.add(strap(((2.300, .498, .352, 0, .016, 0), (2.462, .482, .350, 0, .018, 0)), "Leather"))
    p.add(box((.150, .07, .135), at=(0, -.347, 2.380), color="Gunmetal Light").panel("front", .032, .016, "Ink", "Gunmetal"))
    # Recovery: a clay pot with a few thick leaves, on her right
    at = Vector((-.330, -.425, 2.310))
    pot = lathe([(.082, -.165), (.112, .035), (.138, .036), (.138, .096), (.108, .097)], 8,
                colors=["Hair Ginger Dark", "Hair Ginger", "Hair Ginger", "Hair Ginger"])
    pot.paint("Leather", "top")
    parts = [pot]
    for a, out, high, w, c in ((-90, .085, .150, .046, GREEN_L), (-20, .110, .165, .050, GREEN), (55, .080, .200, .046, GREEN_D), (130, .095, .185, .050, GREEN), (200, .110, .150, .050, GREEN_L), (20, .010, .235, .046, GREEN_L)):
        d = Vector((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
        parts.append(leaf(d * .02 + Vector((0, 0, .055)), d * out + Vector((0, 0, .075 + high)), w, .024, c, bend=d * .022, at=.5, face=d + Vector((0, 0, .3))))
    p.add(Group(*parts).rotate(0, 3, 0).move(*at))
    # Tangle: a roll of cable around a dark core, on her left
    q, n = surface(belt, (.330, -2, 2.34), (0, 1, 0))
    roll = lathe([(.080, -.045), (.162, -.045), (.178, -.002), (.148, .036), (.122, .030), (.088, .062)], 9, axis="front", ring=True,
                 colors=[GREEN_D, GREEN, GREEN, GREEN_D, GREEN, "Ink"])
    core = lathe([(.096, -.025), (.096, .026)], 7, "Graphite", axis="front")
    loop = box((.056, .150, .100), at=(0, .030, .140), color="Leather")
    p.add(place(Group(roll, core, loop).move(0, -.026, -.045), q, (n.x * .5 + .04, n.y, 0)))
    return hips


def hand_of(hand):
    """A bare left hand, closed around a bar that runs from front to back. The same as Haze's, because every weapon fits it."""
    wx, wy, wz = WRIST
    hand.add(loft([sec(wz - .278, .036, .118, wx + .030, wy - .005), sec(wz - .240, .054, .150, wx + .031, wy - .005), sec(wz - .13, .058, .152, wx + .027, wy - .005),
                   sec(wz - .035, .060, .105, wx + .010, wy), sec(wz + .06, .066, .076, wx, wy)], SKIN))
    # four fingers, from the little one at the back to the index finger
    for y, size, open_ in ((.116, .86, 0), (.040, .98, .004), (-.040, 1.03, .010), (-.118, .97, .024)):
        x0, z0, r = wx + .030, wz - .235, .037
        path = [(x0, .0), (x0 + .004, -.062), (x0 - .022, -.132), (x0 - .120 + open_, -.170 - open_), (x0 - .245 + open_ * 1.5, -.098 - open_ * 2)]
        path = [(x0 + (x - x0) * size, wy + y, z0 + z * size) for x, z in path]
        hand.add(rod(path, (r * 1.22, r * 1.12, r * 1.02, r * .98, r * .72), SKIN, 6))
    thumb = [(wx + .008, wy - .060, wz - .085), (wx - .025, wy - .160, wz - .085), (wx - .110, wy - .203, wz - .082), (wx - .198, wy - .198, wz - .135)]
    hand.add(rod(thumb, (.062, .054, .044, .032), SKIN))


def arm(upper, lower, hand):
    """The left arm: a long sleeve that is narrow at the wrist and ends in an accent edge. The right arm is its mirror image."""
    ex, ey, ez = ELBOW
    wx, wy, wz = WRIST
    upper.add(loft([*cap(ELBOW, .142, False), sec(ez, .142, .152, ex, ey), sec(3.075, .150, .166, .789, .038, tilt=-.14), sec(3.165, .170, .190, .772, .033, tilt=-.12),
                    sec(3.235, .150, .172, .760, .029), sec(3.30, .166, .188, .747, .026, tilt=.12), sec(3.39, .154, .178, .720, .020, tilt=.06), sec(3.51, .160, .186, .684, .012), sec(3.59, .130, .164, .643, .010),
                    sec(3.645, .090, .130, .603, .010), sec(3.675, .050, .085, .575, .010)], CLOTH))
    # gathered below the elbow, then narrow and straight
    lower.add(loft([sec(2.500, .070, .080, wx, wy + .002), sec(2.505, .086, .096, .839, -.026), sec(2.64, .110, .122, .834, -.010), sec(2.700, .120, .133, .830, .000, tilt=.10),
                    sec(2.765, .162, .176, .824, .010, tilt=.14), sec(2.835, .140, .152, .817, .022, tilt=.08), sec(ez, .138, .148, ex, ey), *cap(ELBOW, .138, True)], lambda b, _: CLOTH_L if 3 <= b <= 4 else CLOTH))
    lower.add(strap(((2.440, .122, .134, .840, -.030, 0), (2.574, .130, .142, .837, -.022, 0)), GREEN))
    lower.add(loft([sec(wz - .06, .040, .05, wx, wy), sec(wz, .070, .080, wx, wy), sec(2.60, .070, .080, wx, wy)], SKIN))
    hand_of(hand)


def leg(upper, lower, foot, over):
    """The left leg. The right leg is its mirror image, except that one half of the coat lies over the other. over: how far this half stands out (front, back)."""
    hx, hy, hz = HIP
    kx, ky, kz = KNEE
    ax, ay, az = ANKLE
    # the trousers, and around them this half of the coat. It is solid, so there is nothing to look into when the leg bends
    upper.add(loft([*cap(KNEE, .214, False), sec(kz, .214, .228, kx, ky), sec(1.30, .222, .240, .302, -.014), sec(1.46, .23, .25, .302, -.010)], "Cocoa"))
    def panel(z, side, deep, inner=-.055, tilt=0.0):
        """A cross-section of this half of the coat: it reaches a little past the middle, where the coat is split, and is round on the outside."""
        w, x = (side - inner) / 2, (side + inner) / 2
        k, j, f, b = .50 * w, .030, deep + over[0], deep + over[1]
        return [Vector((x + a, y, z + y * tilt)) for a, y in ((w - k, -f), (w, -f + k), (w, b - k), (w - k, b), (-w + j, b),
                                                               (-w, b - j), (-w, -f + j), (-w + j, -f))]
    coat = upper.add(loft([
        panel(1.368, .515, .245, inner=.040),
        panel(1.346, .550, .280, tilt=.03),
        panel(1.352, .562, .292, tilt=.03),
        panel(1.448, .564, .293, tilt=.03),
        panel(1.454, .549, .278, tilt=.03),
        panel(1.76, .548, .290),
        panel(hz + .03, .524, .290),
        panel(hz + .03 + .118, .478, .250),
        panel(hz + .03 + .202, .392, .145)], [CLOTH_D, GREEN_D, GREEN, GREEN_D] + [CLOTH] * 4))
    # the lower edge of the apron lies on the thigh and moves with it
    x = -.012 if over[0] else .012
    upper.add(sheet(coat, [[(x, 1.800), (.150, 1.800), (.285, 1.800)], [(x, 2.050), (.150, 2.050), (.285, 2.050)], [(x, 2.150), (.150, 2.150), (.285, 2.150)]], .026, "Moss"))
    # tucked into high rubber boots
    lower.add(loft([sec(.76, .178, .190, .329, .050), sec(.86, .206, .222, .324, .036), sec(.955, .216, .232, .317, .018), sec(1.055, .206, .220, .309, -.004),
                    sec(kz, .210, .224, kx, ky), *cap(KNEE, .210, True)], lambda b, _: "Cocoa Dark" if b == 0 else "Cocoa"))
    lower.add(loft([*cap(ANKLE, .158, False), sec(az, .158, .168, ax, ay), sec(.64, .182, .196, .333, .062), sec(.800, .204, .220, .328, .046),
                    sec(.802, .222, .238, .328, .046), sec(.872, .226, .242, .326, .038), sec(.874, .15, .16, .326, .038)],
                   lambda b, _: "Gunmetal Light" if b >= 5 else "Graphite"))
    # the foot, built straight ahead and then turned out a little
    shape = [loft([slab(y, w, lo, hi, c=.60) for y, w, lo, hi in (
        (-.565, .100, .07, .205), (-.515, .170, .06, .275), (-.40, .212, .06, .335), (-.27, .200, .06, .375), (-.13, .186, .06, .455), (.10, .184, .06, .46), (.27, .182, .06, .43), (.365, .150, .06, .36), (.400, .095, .07, .26))], "Ink")]
    shape.append(loft([sec(.26, .194, .210, 0, ay + .02), sec(.42, .198, .210, 0, ay + .012), sec(.575, .192, .204, 0, ay)], "Graphite"))
    shape.append(loft([slab(y, w, 0, h, c=.28) for y, w, h in ((-.582, .108, .100), (-.526, .186, .108), (-.40, .230, .108), (-.18, .214, .100), (.02, .202, .100), (.28, .206, .108), (.382, .168, .108), (.418, .110, .100))], "Graphite"))
    foot.add(Group(*shape).move(ax, -.010, 0).spin(6, "Z", (ax, ay, 0)))


def build(m):
    head(m.body("Head"))
    upper_torso(m.body("UpperTorso"))
    lower_torso(m.body("LowerTorso"))
    for names, make in ((("UpperArm", "LowerArm", "Hand"), arm), (("UpperLeg", "LowerLeg", "Foot"), leg)):
        for side in ("Left", "Right"):
            limb = [m.body(side + n) for n in names]
            make(*limb, *([(.012, 0) if side == "Left" else (0, .012)] if make is leg else []))
            if side == "Right":
                for part in limb:
                    part.mirror("X")


run(MODEL, build)
