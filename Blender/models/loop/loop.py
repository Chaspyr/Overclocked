"""loop: a grinning stuntman with a mop of ginger curls, a knitted vest and a tape player with two reels on his back."""
import math
import os
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from oc import *

# --- where the body turns, for the left side (+X). The same numbers as Surge and Haze ---
ROOT = (0, 0, 2.15)
WAIST = (0, 0.02, 2.54)
NECK = (0, 0.02, 3.88)
SHOULDER = (0.67, 0.01, 3.55)
ELBOW = (0.805, 0.04, 2.95)
WRIST = (0.84, -0.03, 2.43)
HIP = (0.27, 0.0, 2.02)
KNEE = (0.30, -0.02, 1.17)
ANKLE = (0.335, 0.07, 0.50)

SKIN, LIGHT, SHADE = "Skin Pale", "Skin Pale Light", "Skin Pale Dark"
HAIR, HAIR_L, HAIR_D = "Hair Ginger", "Hair Ginger Light", "Hair Ginger Dark"
BLUE, BLUE_D = "Loop", "Loop Dark"

TORSO = ("UpperTorso", "LowerTorso")
LEGS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperLeg", "LowerLeg", "Foot"))
ARMS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperArm", "LowerArm", "Hand"))

# --- gear, in studs ---
REEL_X, REEL_Z, REEL_R = 0.224, 3.606, 0.222      # the two reels stand out above the player, and above the shoulders
TAPE = Vector((-0.312, -0.366, 2.325))
BOTTLE = Vector((0.325, -0.415, 2.300))
PISTON = Vector((0.921, -0.012, 0))

MODEL = Model(
    name="loop",
    kind="agent",
    size=(2.0, 1.2, 5.15),
    max_triangles=10000,
    colors=["Moss", "Ink", "Graphite", "Leather", "Gunmetal", "Skin Pale", "Hair Ginger", "Cream", "Loop"],
    request="Blender/requests/019-loop-banner.md",
    origin="custom",
    export="fbx",
    palette="agent",
    holds="ak47",
    rig=Rig(root=ROOT, waist=WAIST, neck=NECK, shoulder=SHOULDER, elbow=ELBOW, wrist=WRIST, hip=HIP, knee=KNEE, ankle=ANKLE),
    like="surge",
    head_turn=40,
    grip=(0.705, -0.03, 2.165),
    limits=[
        Limit("Head with curls and beard", ("Head",), width=1.2, depth=1.25, high=5.15),
        Limit("Torso without arms, player, collar and straps", TORSO, width=1.5, depth=1.05, without=("back", "collar")),
        Limit("Torso with collar and straps, without player", TORSO, width=1.5, depth=1.15, without=("back",)),
        Limit("Tape player", ("UpperTorso",), width=0.9, back=0.555, only=("back",)),
        Limit("Hips and both legs with belt gear and shoes", ("LowerTorso", *LEGS), width=1.35, depth=1.05),
        Limit("Whole body with arms and hands", ("Head", *TORSO, *ARMS, *LEGS), width=2.0),
    ],
    closeups=[
        Closeup("left hand, from the front and inside", at=(0.76, -0.05, 2.22), size=0.8, view=(-0.55, -1, 0.15)),
        Closeup("right hand, from outside", at=(-0.78, -0.05, 2.25), size=0.8, view=(-1, -0.7, 0.2)),
        Closeup("left forearm and hand, as in first person", at=(0.85, -0.02, 2.62), size=1.1, view=(0.25, 0.8, 1)),
        Closeup("air piston on the right forearm", at=(-0.86, -0.02, 2.62), size=0.8, view=(-1, -0.55, 0.15)),
        Closeup("right forearm from the front", at=(-0.86, -0.02, 2.62), size=0.9, view=(-0.25, -1, 0.1)),
        Closeup("chest: V-neck, collar and bands", at=(0, -0.3, 3.1), size=1.7, view=(-0.35, -1, 0.15)),
        Closeup("chest from his left", at=(0.1, -0.3, 3.1), size=1.7, view=(0.7, -1, 0.15)),
        Closeup("back with tape player", at=(0, 0.35, 3.25), size=1.7, view=(0.5, 1, 0.35)),
        Closeup("tape player, straight", at=(0, 0.35, 3.35), size=1.3, view=(0, 1, 0.05)),
        Closeup("right shoulder from behind and above", at=(-0.42, 0.1, 3.55), size=1.1, view=(-0.55, 1, 1.1)),
        Closeup("belt on the right, cassette tape", at=(-0.30, -0.3, 2.35), size=0.9, view=(-0.6, -1, 0.2)),
        Closeup("belt on the left, air bottle", at=(0.30, -0.3, 2.35), size=0.9, view=(0.6, -1, 0.2)),
        Closeup("curls from behind and above", at=(0, 0.1, 4.65), size=1.7, view=(-0.55, 1, 0.75)),
        Closeup("curls from the front and above", at=(0, -0.1, 4.65), size=1.6, view=(0.3, -1, 0.7)),
        Closeup("left ear, beard and curls", at=(0.42, 0.0, 4.40), size=1.1, view=(1, -0.35, 0.05)),
        Closeup("right ear, beard and curls", at=(-0.42, 0.0, 4.40), size=1.1, view=(-1, -0.35, 0.05)),
        Closeup("grin, freckles and beard", at=(0, -0.42, 4.22), size=0.8, view=(0.2, -1, 0.0)),
        Closeup("shoes from the front", at=(0.2, -0.05, 0.42), size=1.5, view=(0.8, -1, 0.3)),
        Closeup("shoes from behind", at=(0, 0.2, 0.5), size=1.6, view=(-0.4, 1, 0.3)),
        Closeup("stripe on the left leg", at=(0.45, 0, 1.3), size=1.9, view=(1, -0.5, 0.1)),
    ],
    known_problems=[
        "Straight from behind the two reels lie in front of the shoulders and the collar. In color they read well, but as a black outline they only show as two bumps beside the neck. From an angle and from the side they do stand out.",
        "The piston on the right forearm is small, 0.25 studs long, to stay clear of the hand and the weapon. Farther away only its accent ring can be told apart.",
        "The diamonds blur into the bands from about 60 studs.",
        "From straight above, and from behind with the head tilted back, a tiny spot of skin at his right temple still shows between two curls. It is face below the hairline, not the skull under the hair.",
    ],
    rounds=10,
    notes=[
        "Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.",
        "Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.",
        f"Undo: the cassette tape on the lower torso lies around ({TAPE.x:g}, {TAPE.y:g}, {TAPE.z:g}) in Blender.",
        f"Kick: the piston on the right lower arm points down along the arm. Its end lies at about ({-PISTON.x:g}, {PISTON.y:g}, 2.512) in Blender.",
        f"Refresh: the reels on the upper torso turn around the Y axis, with their middles at (±{REEL_X:g}, 0.53, {REEL_Z:g}) in Blender. They are part of the mesh of the upper torso.",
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
    """A thick patch that follows a surface, such as the edge of the neck. rows: lists of (x, z) of the same length."""
    d = Vector(toward)
    top, low = [], []
    hits = [[surface(shape, Vector((x, 0, z)) - d * 2, d) for x, z in row] for row in rows]
    aways = [(sum((n for _, n in column), Vector()).normalized() - d * 0.6).normalized() for column in zip(*hits)]
    for row in hits:
        for (q, _), away in zip(row, aways):
            top.append(q + away * out)
            low.append(q - away * sink)
    n, m, k = len(rows[0]), len(rows), len(top)
    f = []
    for r in range(m - 1):
        for c in range(n - 1):
            a, b = r * n + c, (r + 1) * n + c
            f += [(a, a + 1, b + 1, b), (k + b, k + b + 1, k + a + 1, k + a)]
    rim = ([c for c in range(n)] + [r * n + n - 1 for r in range(1, m)]
           + [(m - 1) * n + c for c in range(n - 2, -1, -1)] + [r * n for r in range(m - 2, 0, -1)])
    f += [(b, a, k + a, k + b) for a, b in zip(rim, rim[1:] + rim[:1])]
    return raw(top + low, f, color)


def spot(q, n, wide, high, color, rise=.012, turn=0.0, deep=.06):
    """A flat diamond on a surface, with its root inside. Only 6 triangles."""
    up = Vector((0, 0, 1))
    up = (up - n * up.dot(n)).normalized()
    a = n.cross(up)
    up, a = up * math.cos(turn) + a * math.sin(turn), a * math.cos(turn) - up * math.sin(turn)
    top = q + n * rise
    v = [top - up * high / 2, top + a * wide / 2, top + up * high / 2, top - a * wide / 2, q - n * deep]
    return raw(v, [(0, 1, 2, 3), (1, 0, 4), (2, 1, 4), (3, 2, 4), (0, 3, 4)], color)


def freckle(q, n, size, turn, stretch, corners=4, color=SHADE, rise=.0085):
    """A tiny flat spot on the skin with uneven corners. It gets wider under the skin, so it is a real shape."""
    a = n.orthogonal().normalized()
    b = n.cross(a)
    c, s = math.cos(turn), math.sin(turn)
    a, b = (a * c + b * s) * stretch, (b * c - a * s) / stretch
    shape = {4: ((-1.15, -.8), (.9, -1.1), (1.1, .85), (-.8, 1.05)), 5: ((-1.15, -.45), (-.1, -1.2), (1.1, -.55), (.8, .95), (-.6, 1.05))}[corners]
    ring = lambda at, r: [at + a * r * x + b * r * y for x, y in shape]
    return loft([ring(q - n * .060, .030), ring(q + n * rise, size)], color)


def between(table, z):
    """Straight lines between the rows (z, a, b, ...) of a table."""
    z = min(max(z, table[0][0]), table[-1][0])
    for low, high in zip(table, table[1:]):
        if z <= high[0]:
            t = (z - low[0]) / (high[0] - low[0])
            return [a + (b - a) * t for a, b in zip(low[1:], high[1:])]


# --- the head --------------------------------------------------------------------

EYE = Vector((0.186, -0.230, 4.442))     # the middle of the left eyeball
EYE_R = 0.165
MID = 0.04                               # where the ears sit, front to back
BACK = [(4.02, 0.27), (4.20, 0.32), (4.30, 0.365), (4.42, 0.40), (4.55, 0.42), (4.68, 0.41), (4.77, 0.36), (4.85, 0.20)]


def lid(x, z, out):
    """The depth of an eyelid that lies around the eyeball."""
    r = EYE_R + out
    return EYE.y - math.sqrt(max(r * r - (x - EYE.x) ** 2 - (z - EYE.z) ** 2, 0.0))


# Every row runs from the middle of the face to the ear. (front, half width, roundness, points (x, z, forward), height at ear, at back)
# forward: studs in front of the round base shape. A lid is written as ("lid", x, z, out).
# A long, angular face: a square chin that sticks out, a flat jaw line, a long straight nose, high cheekbones and a brow ridge
ROWS = {
    "under": (-0.15, 0.20, 2.0, [(0, 4.05, 0), (.022, 4.05, 0), (.048, 4.05, 0), (.075, 4.05, 0), (.10, 4.055, 0), (.125, 4.06, 0), (.147, 4.065, 0), (.168, 4.07, 0), (.187, 4.08, 0)], 4.10, 4.14),
    "jaw": (-0.408, 0.374, 2.15, [(0, 3.966, 0), (.045, 3.966, 0), (.092, 3.968, 0), (.140, 3.980, 0), (.190, 4.002, 0), (.238, 4.034, 0), (.286, 4.074, 0), (.326, 4.118, 0), (.356, 4.168, 0)], 4.195, 4.17),
    "chin": (-0.428, 0.390, 2.2, [(0, 4.022, .028), (.045, 4.022, .027), (.092, 4.026, .018), (.145, 4.040, .006), (.200, 4.064, .003), (.252, 4.094, 0), (.302, 4.130, 0), (.344, 4.166, 0), (.374, 4.208, 0)], 4.235, 4.22),
    "dip": (-0.430, 0.402, 2.2, [(0, 4.062, .000), (.055, 4.063, .000), (.112, 4.074, .000), (.160, 4.100, 0), (.210, 4.128, 0), (.260, 4.158, .003), (.312, 4.186, .003), (.354, 4.214, 0), (.387, 4.245, 0)], 4.27, 4.265),
    "lip_low": (-0.446, 0.412, 2.25, [(0, 4.082, .016), (.062, 4.086, .015), (.124, 4.118, .008), (.184, 4.206, 0), (.226, 4.180, .004), (.270, 4.197, .003), (.318, 4.219, 0), (.360, 4.243, 0), (.394, 4.27, 0)], 4.295, 4.30),
    "lip_in": (-0.449, 0.416, 2.3, [(0, 4.116, .024), (.060, 4.120, .022), (.122, 4.148, .012), (.185, 4.206, 0), (.232, 4.206, .010), (.274, 4.224, .008), (.322, 4.242, .004), (.366, 4.266, 0), (.400, 4.29, 0)], 4.315, 4.33),
    "lip_up": (-0.449, 0.418, 2.3, [(0, 4.182, .018), (.060, 4.185, .016), (.122, 4.196, .009), (.185, 4.208, 0), (.224, 4.224, .010), (.272, 4.242, .008), (.322, 4.260, 0), (.366, 4.282, 0), (.402, 4.305, 0)], 4.33, 4.35),
    "lip_top": (-0.449, 0.421, 2.35, [(0, 4.220, .012), (.036, 4.228, .013), (.116, 4.224, .007), (.186, 4.212, 0), (.226, 4.242, .012), (.274, 4.260, .012), (.322, 4.278, .004), (.369, 4.298, 0), (.405, 4.32, 0)], 4.35, 4.38),
    "nose_low": (-0.452, 0.424, 2.45, [(0, 4.264, .016), (.034, 4.264, .015), (.082, 4.270, .020), (.146, 4.296, .010), (.218, 4.290, .018), (.274, 4.302, .024), (.330, 4.316, .014), (.380, 4.332, .002), (.412, 4.352, 0)], 4.38, 4.42),
    "nose_tip": (-0.454, 0.430, 2.6, [(0, 4.308, .112), (.036, 4.306, .102), (.080, 4.300, .036), (.130, 4.320, .006), (.216, 4.326, .024), (.272, 4.356, .036), (.332, 4.358, .032), (.384, 4.376, .004), (.418, 4.392, 0)], 4.41, 4.47),
    "nose_mid": (-0.455, 0.432, 2.7, [(0, 4.368, .092), (.028, 4.368, .086), (.062, 4.360, .018), (.116, 4.370, -.010), (.194, 4.366, .004), (.268, 4.378, .014), (.330, 4.396, .012), (.384, 4.412, 0), (.420, 4.427, 0)], 4.445, 4.52),
    "eye_low": (-0.456, 0.430, 2.8, [(0, 4.408, .068), (.025, 4.408, .063), ("lid", .095, 4.426, .013), ("lid", .137, 4.411, .015), ("lid", .188, 4.406, .016), ("lid", .240, 4.411, .015), ("lid", .286, 4.430, .024), (.379, 4.446, 0), (.416, 4.461, 0)], 4.475, 4.57),
    "eye_mid": (-0.457, 0.429, 2.8, [(0, 4.447, .054), (.024, 4.447, .049), ("lid", .086, 4.440, .027), ("lid", .137, 4.448, .012), ("lid", .188, 4.448, .012), ("lid", .241, 4.448, .012), ("lid", .304, 4.454, .013), (.379, 4.476, 0), (.415, 4.496, 0)], 4.51, 4.61),
    "eye_top": (-0.459, 0.428, 2.8, [(0, 4.492, .042), (.026, 4.492, .037), ("lid", .094, 4.467, .015), ("lid", .139, 4.495, .018), ("lid", .191, 4.504, .019), ("lid", .245, 4.498, .018), ("lid", .299, 4.475, .015), (.380, 4.510, 0), (.414, 4.53, 0)], 4.54, 4.66),
    "lash": (-0.460, 0.427, 2.8, [(0, 4.517, .034), (.028, 4.517, .029), ("lid", .085, 4.477, .018), ("lid", .133, 4.513, .027), ("lid", .192, 4.526, .028), ("lid", .252, 4.519, .027), ("lid", .315, 4.493, .020), (.381, 4.535, 0), (.413, 4.555, 0)], 4.565, 4.69),
    "crease": (-0.462, 0.426, 2.8, [(0, 4.550, .030), (.032, 4.550, .025), (.076, 4.540, -.022), (.131, 4.552, -.012), (.196, 4.562, -.004), (.262, 4.556, -.001), (.328, 4.538, -.008), (.382, 4.562, 0), (.412, 4.58, 0)], 4.59, 4.72),
    "brow": (-0.462, 0.424, 2.7, [(0, 4.594, .024), (.036, 4.594, .024), (.086, 4.594, .014), (.142, 4.600, .014), (.205, 4.606, .015), (.268, 4.603, .013), (.328, 4.593, .006), (.381, 4.602, 0), (.411, 4.617, 0)], 4.635, 4.745),
    "brow_top": (-0.456, 0.422, 2.6, [(0, 4.662, .004), (.042, 4.662, .004), (.092, 4.664, .004), (.148, 4.666, .004), (.21, 4.668, .002), (.272, 4.666, 0), (.330, 4.656, 0), (.378, 4.650, 0), (.408, 4.648, 0)], 4.655, 4.77),
    "forehead": (-0.425, 0.410, 2.5, [(0, 4.765, 0), (.045, 4.765, 0), (.095, 4.765, 0), (.15, 4.763, 0), (.21, 4.758, 0), (.27, 4.748, 0), (.325, 4.735, 0), (.366, 4.725, 0), (.396, 4.720, 0)], 4.725, 4.80),
    "crown": (-0.2, 0.22, 2.0, [(0, 4.85, 0), (.03, 4.85, 0), (.06, 4.85, 0), (.09, 4.85, 0), (.12, 4.85, 0), (.15, 4.85, 0), (.175, 4.85, 0), (.195, 4.85, 0), (.21, 4.85, 0)], 4.85, 4.85),
}
NAMES = list(ROWS)
COLS = 12                                # cells from the front to the back of one half
TEETH = 0.052                            # how far the upper teeth come down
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
    return SIDE.get(name, name), c


# The grin pulls up on his left: how far each point of a row goes up there, counted from the middle. The brow on that side is raised too
GRIN = {"lip_low": (0, .004, .014, .038, .026, .012), "lip_in": (0, .003, .014, .038, .028, .014), "lip_up": (0, .005, .020, .038, .030, .014),
        "lip_top": (0, .005, .020, .038, .030, .014), "nose_low": (0, 0, .004, .014, .016, .010), "nose_tip": (0, 0, .003, .004, .010, .008)}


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
    """The whole head as one surface, with hollows for the eyes and the open grin. Also returns its points."""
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
                        up = GRIN.get(name, ())
                        z += up[c] if c < len(up) else 0
                        if c == 3 and name.startswith("lip"):
                            x += .014
                    if name in ("eye_top", "lash") and 3 <= c <= 5:      # the eye under the raised brow is a little wider open
                        z += .006 if left else -.004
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
    # his nose was broken once: the bridge has a small bend
    for i in (n - 1, 0, 1):
        pts[at["nose_mid"], i].x -= .009
        pts[at["eye_low"], i].x -= .004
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
        if name in ("nose_tip", "nose_mid") and c == 0:
            return LIGHT
        if name == "nose_low" and c < 2:
            return SHADE
        if name == "lip_low" and c < 3:
            return SHADE
        if name == "lip_up" and c < 3:
            return SHADE
        if name == "eye_top" and 2 <= c < 6:
            return "Leather"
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
            if r == at["lip_in"] and c < 3:
                holes.setdefault("mouth", []).append(f)
                continue
            paint = HAIR_D if under_hair(sum((pts[v] for v in f), Vector()) / len(f)) else color(r, i)
            if len(f) == 4:              # the fold of a face with four corners always points outward
                p, q, u, v = (pts[k] for k in f)
                out = (q - p).cross(u - p)
                out *= 1 if out.dot((p + u) / 2 - Vector((0, 0, 4.4))) > 0 else -1
                parts = ((0, 1, 2), (0, 2, 3)) if out.dot(v - p) < 0 else ((0, 1, 3), (1, 2, 3))
                parts = [tuple(f[k] for k in t) for t in parts]
            else:
                parts = [f]
            faces += parts
            colors += [paint] * len(parts)
    for name, cells in holes.items():
        dark = "Leather" if name == "mouth" else SHADE
        for f in cells:
            for v in f:
                pts[name, v] = pts[v] + (Vector((-pts[v].x * .25, 0.08, 0)) if name == "mouth" else Vector((0, 0.09, 0)))
        edges = [(f[k], f[(k + 1) % len(f)]) for f in cells for k in range(len(f))]
        for a, b in edges:
            if (b, a) not in edges:
                faces.append((a, b, (name, b), (name, a)))
                colors.append(dark)
        for f in cells:
            faces.append(tuple((name, v) for v in f))
            colors.append(dark)
    last = len(NAMES) - 1
    faces += [tuple(dict.fromkeys(same[0, i] for i in reversed(range(n)))), tuple((last, i) for i in range(n))]
    colors += [SHADE, HAIR_D]
    used = sorted({v for f in faces for v in f}, key=repr)
    index = {v: i for i, v in enumerate(used)}
    return raw([pts[v] for v in used], [tuple(index[v] for v in f) for f in faces], colors), pts, at


def eyes(p):
    h = lambda r: math.sqrt(EYE_R ** 2 - r * r)
    iris, pupil = 0.064, 0.030
    for s in (1, -1):
        ball = lathe([(0.150, h(0.150) - .035), (0.112, h(0.112)), (iris, h(iris)), (pupil, h(pupil))], 12, axis="front",
                     colors=["Cream Light", "Cream Light", "Ink"])
        ball.paint("Ink", "front").paint("Moss Light", lambda c, n: c.y < -h(iris + 0.002) and c.z < -0.010 and n.y > -0.999)
        p.add(ball.move(EYE.x * s, EYE.y, EYE.z))
        # one light facet, on the same side in both eyes
        p.add(lathe([(0.0175, -0.05), (0.0175, 0.0)], 6, "Cream Light", axis="front",
                    at=(EYE.x * s + 0.023, EYE.y - EYE_R - 0.007, EYE.z + 0.022)))


def brow(face, line):
    """An eyebrow that follows the skin from the nose to the temple. line: (x, height, half its width, how far it stands out)."""
    rings = []
    for x, z, h, out in line:
        (q0, n0), (q1, n1) = (surface(face, (x, -2, z + k), (0, 1, 0)) for k in (-h, h))
        n = (n0 + n1).normalized()
        rings.append([q0 + n * out, q1 + n * out, q1 - n * .06, q0 - n * .06])
    return loft(rings, HAIR_D)


def wrinkle(face, a, b, bend, deep=0.075, high=1.0):
    """A fine line on the skin from a to b, both (x, z): a wedge that rises out of it and thins out at both ends."""
    a, b = Vector((a[0], 0, a[1])), Vector((b[0], 0, b[1]))
    out = (surface(face, ((a.x + b.x) / 2, -2, (a.z + b.z) / 2), (0, 1, 0))[1] + Vector((0, -0.6, 0))).normalized()
    side = out.cross(b - a).normalized()
    rings = []
    for t, rise in ((0, -.003), (.25, .0075), (.5, .0090), (.75, .006), (1, -.004)):
        at = a.lerp(b, t) + Vector((bend[0], 0, bend[1])) * 4 * t * (1 - t)
        q, wide = surface(face, (at.x, -2, at.z), (0, 1, 0))[0], (deep + rise * high) * 0.55
        rings.append([q + out * rise * high, q - out * deep + side * wide, q - out * deep - side * wide])
    return loft(rings, SHADE)


def face_parts(p, face, pts, at):
    # the upper row of teeth. Below it the mouth is dark
    n = 2 * COLS
    rows = []
    for i in (-3, -2, -1, 0, 1, 2, 3):
        a, b = pts[at["lip_in"], i % n], pts[at["lip_in" if abs(i) == 3 else "lip_up"], i % n]
        x, y = a.x * (0.97 if abs(i) == 3 else 1), max(a.y, b.y) + 0.016
        top, low = b.z + 0.012, max(b.z - TEETH, a.z - 0.012)
        rows.append([Vector((x, y, low)), Vector((x, y, top)), Vector((x, y + 0.03, top)), Vector((x, y + 0.03, low))])
    p.add(loft(rows, "Cream Light"))
    # thick eyebrows. The one on his left is raised in a high bend, the other one lies relaxed
    p.add(brow(face, [(x, z, h, o) for x, z, h, o in ((.080, 4.642, .019, .020), (.138, 4.673, .023, .024), (.206, 4.691, .021, .025), (.264, 4.678, .016, .020), (.304, 4.652, .011, .013))]))
    p.add(brow(face, [(-x, z, h, o) for x, z, h, o in ((.076, 4.596, .019, .024), (.138, 4.606, .023, .028), (.210, 4.612, .021, .028), (.280, 4.600, .016, .022), (.340, 4.572, .012, .013))]))
    # the cheeks fold beside the grin
    p.add(wrinkle(face, (.142, 4.338), (.262, 4.262), (.012, .014), high=.9))
    p.add(wrinkle(face, (-.138, 4.326), (-.248, 4.212), (-.014, .014), high=.9))
    # freckles across the nose and the cheeks
    for k, (x, z, size) in enumerate(((.092, 4.356, .8), (.136, 4.382, 1.2), (.172, 4.354, .8), (.222, 4.372, 1.25), (.272, 4.384, .8),
                                      (-.106, 4.372, 1.15), (-.146, 4.348, .8), (-.190, 4.378, 1.25), (-.248, 4.356, .85))):
        q, n_ = surface(face, (x, -2, z), (0, 1, 0))
        p.add(freckle(q, n_, .0092 * size, k * 1.7, (1.15, .9, 1.0, 1.2)[k % 4], 5 if size > 1 else 4))
    # ears
    for s in (1, -1):
        ear = prism([(-.046, -.06), (-.026, -.118), (.018, -.135), (.054, -.095), (.100, .008), (.108, .078), (.072, .126), (.0, .120), (-.046, .06)],
                    0.088, "X", color=SKIN, bevel=0.016, edge=LIGHT)
        ear.panel("right", 0.023, 0.028, SHADE, SHADE)
        ear.spin(-26, "Z").spin(-6, "X").move(0.436, 0.062, 4.405)
        p.add(ear if s > 0 else ear.mirror("X"))
    # the neck leans forward
    p.add(loft([sec(3.76, 0.14, 0.14, 0, 0.03), sec(3.88, 0.176, 0.174, 0, 0.02), sec(4.02, 0.176, 0.180, 0, -0.002),
                sec(4.20, 0.18, 0.19, 0, -0.01)], [SKIN, SKIN, SHADE]))


def beard(p, face):
    """A short beard: a thin layer along the jaw from ear to ear, with a crisp upper edge that stays clear of the mouth."""
    axis = Vector((0, -.02, 0))
    # angle from the front, height of the upper edge and of the lowest point, thickness above and below
    key = [(0, 4.048, 3.940, .018, .030), (13, 4.050, 3.940, .018, .030), (24, 4.082, 3.948, .020, .030), (33, 4.132, 3.966, .021, .030), (44, 4.200, 3.994, .030, .046),
           (55, 4.258, 4.024, .030, .046), (66, 4.330, 4.082, .019, .026), (76, 4.430, 4.128, .018, .024), (84, 4.580, 4.170, .018, .022), (89, 4.740, 4.190, .018, .020), (97, 4.740, 4.215, .018, .018)]
    half = [0, 8, 16, 24, 33, 43, 54, 65, 76, 84, 90, 97]
    angles = [-a for a in half[:0:-1]] + half
    rings = []
    for i, a in enumerate(angles):
        top, low, t1, t2 = between(key, abs(a))
        high = i % 2 and abs(a) < 80
        t2, low = t2 + .007 * high, low - .006 * high
        d = Vector((math.sin(math.radians(a)), -math.cos(math.radians(a)), 0))
        jaw = between([(0, 4.000), (24, 4.010), (40, 4.050), (67, 4.125), (88, 4.205), (100, 4.23)], abs(a))[0]
        skin = lambda z: (surface(face, axis + d * 2 + Vector((0, 0, max(z, jaw))), -d)[0] - axis).dot(d)
        put = lambda r, z: axis + d * r + Vector((0, 0, z))
        z1, z2 = top + (low - top) * .30, top + (low - top) * .74
        rings.append([put(skin(top) - .05, top - .004), put(skin(top) + .012, top), put(skin(z1) + t1, z1), put(skin(z2) + t2, z2),
                      put(skin(low) - .020 + t2 * .5, low), put(skin(low) * .60, low + .085)])

    def color(b, side):
        if side > 3:
            return HAIR_D
        front = abs(b + .5 - (len(angles) - 1) / 2)
        return HAIR_L if side == 2 and (front < 2 or int(front) in (5, 8)) else HAIR
    p.add(loft(rings, color))


# --- the curls ---
# The hair is a full mass around the skull. Every curl starts at the crown side, runs over it to the edge and ends in a hook
CENTER = Vector((0, 0.03, 4.47))
HAIR_SIZE = dict(side=0.466, front=0.492, back=0.468, up=0.538, down=0.40, power=2.35)
POLE = Vector((0.04, 0.24, 1)).normalized()


def on_hair(d, lift=0.0):
    """The point of the hair in direction d from the middle of the head."""
    k = HAIR_SIZE
    d = d.normalized()
    size = (k["side"], k["front"] if d.y < 0 else k["back"], k["up"] if d.z > 0 else k["down"])
    r = sum((abs(a) / b) ** k["power"] for a, b in zip(d, size)) ** (-1 / k["power"])
    return CENTER + d * (r + lift)


# where the hair begins, on his left side: from the middle of the forehead, past the temple and the ear, to the neck
HAIRLINE = [(0, -.425, 4.780), (.12, -.420, 4.784), (.235, -.380, 4.768), (.325, -.300, 4.700), (.385, -.20, 4.590), (.418, -.09, 4.480),
            (.428, .045, 4.550), (.412, .18, 4.420), (.325, .290, 4.290), (.195, .335, 4.205), (0, .345, 4.180)]


def around_pole(d):
    """How a direction lies as seen from the crown: the side it is on (0 in front, plus is his left) and how far away."""
    front = Vector((0, -1, 0))
    front = (front - POLE * front.dot(POLE)).normalized()
    left = front.cross(POLE) * -1
    left = left if left.x > 0 else -left
    return math.atan2(d.dot(left), d.dot(front)), POLE.angle(d)


EDGE = sorted(around_pole(Vector((x * s, y, z)) - CENTER) for x, y, z in HAIRLINE for s in ((1, -1) if x else (1,)))
EDGE = [(EDGE[-1][0] - 2 * math.pi, EDGE[-1][1]), *EDGE, (EDGE[0][0] + 2 * math.pi, EDGE[0][1])]


def under_hair(q):
    """Whether a point of the head lies behind the hairline. There the skull has the color of the hair."""
    side, far = around_pole(q - CENTER)
    return far < between(EDGE, side)[0]


def toward(side, part):
    """The direction at an angle around the crown (degrees), a part of the way from the crown to the hairline."""
    a = math.radians(side)
    a = (a + math.pi) % (2 * math.pi) - math.pi
    front = Vector((0, -1, 0))
    front = (front - POLE * front.dot(POLE)).normalized()
    left = front.cross(POLE)
    left = left if left.x > 0 else -left
    far = between(EDGE, a)[0] * part
    return POLE * math.cos(far) + (front * math.cos(a) + left * math.sin(a)) * math.sin(far)


def curl(side, part, hand, size, tone, turn=250, swirl=0, lift=.036, bands=7):
    """One chunky curl: it comes out of the hair, bends over and ends in a hook. side, part: where it starts, as in toward().
    hand: 1 or -1, the way it hooks. swirl: degrees it leans away from the straight way down."""
    q = on_hair(toward(side, part))
    n0 = (q - CENTER).normalized()
    f = (toward(side, part + .10) - n0).normalized()
    f = (f - n0 * f.dot(n0)).normalized()
    s = f.cross(n0)
    point, points = Vector(q), [Vector(q)]
    for i in range(bands):
        t = i / (bands - 1)
        a = math.radians(swirl + hand * (-32 + (turn + 32) * t ** 1.15))
        point = point + (f * math.cos(a) - s * math.sin(a)) * .088 * size * (1.20 - .55 * t)
        points.append(point.copy())
    along = lambda table, i: between([(k / (len(table) - 1), v) for k, v in enumerate(table)], i / bands)[0]
    out = [on_hair(v - CENTER, along((-.080, .010, .036, .040, .038, .030, .012), i) * lift / .036 * size) for i, v in enumerate(points)]
    rings = []
    for i, v in enumerate(out):
        d = (out[min(i + 1, bands)] - out[max(i - 1, 0)]).normalized()
        n = (v - CENTER).normalized()
        n = (n - d * n.dot(d)).normalized()
        w = d.cross(n) * hand            # the outer side of the hook
        r = .074 * size * along((.60, .95, 1.05, 1.0, .92, .76, .36), i)
        up = lambda x, h: v + w * r * x + n * r * h
        rings.append([up(1.0, -.75), up(.80, .55), up(-.35, .92), up(-.90, -.70)])
    tones = {"L": (HAIR, HAIR_L, HAIR, HAIR_D), "H": (HAIR, HAIR, HAIR_D, HAIR_D), "M": (HAIR, HAIR_L, HAIR_D, HAIR_D), "D": (HAIR_D, HAIR, HAIR_D, HAIR_D)}[tone]
    return loft(rings, lambda _, k: tones[k])


# (angle around the crown: 0 in front, 90 his left; part of the way to the hairline; hand; size; tone; turn; lean)
CURLS = [
    # the crown, where they come out of each other
    (15, -.08, 1, 1.05, "L", 250, 0), (140, -.04, 1, 1.05, "H", 250, 0), (258, -.04, 1, 1.05, "M", 250, 0),
    # the ring around it
    (-12, .28, -1, 1.10, "H", 250, 0), (42, .27, 1, 1.08, "M", 250, 0), (92, .24, 1, 1.05, "H", 250, 0), (147, .20, -1, 1.05, "L", 250, 0),
    (200, .20, 1, 1.05, "H", 250, 0), (250, .22, -1, 1.05, "L", 250, 0), (304, .26, -1, 1.08, "M", 250, 0),
    (-15, .50, -1, 1.02, "M", 250, 0), (32, .50, 1, 1.02, "H", 250, 0), (62, .52, 1, 1.0, "M", 250, 0), (86, .48, 1, 1.0, "L", 250, 0), (120, .43, 1, 1.0, "M", 250, 0), (154, .41, 1, 1.0, "M", 250, 0),
    (187, .40, -1, 1.0, "L", 250, 0), (221, .42, 1, 1.0, "H", 250, 0), (258, .47, -1, 1.0, "M", 250, 0), (302, .52, -1, 1.0, "L", 250, 0),
    # the edge: over the forehead, the temples, above the ears
    (-14, .75, -1, .94, "L", 245, -5), (30, .67, 1, .84, "M", 240, 12), (-54, .74, -1, 1.04, "H", 245, 8), (55, .74, 1, .92, "L", 245, 0),
    (83, .75, 1, .94, "M", 245, 0), (-86, .75, -1, .94, "H", 245, 0),
    # behind the ears and across the back
    (110, .64, 1, .96, "L", 245, 0), (138, .61, -1, .96, "H", 245, 0), (168, .60, 1, .96, "L", 245, 0), (197, .60, -1, .96, "M", 245, 0),
    (225, .62, 1, .96, "L", 245, 0), (252, .68, -1, .92, "H", 245, 0),
    # shorter in the neck
    (134, .83, 1, .70, "M", 225, 0), (164, .81, -1, .70, "H", 225, 0), (194, .81, 1, .70, "L", 225, 0), (225, .83, -1, .70, "H", 225, 0),
]

def hair(p):
    # the mass under the curls, from the hairline to the crown
    line = [Vector(q) - CENTER for q in HAIRLINE]
    line += [Vector((-q.x, q.y, q.z)) for q in line[-2:0:-1]]
    rings = [[CENTER + q * .95 for q in line]]
    # in front the mass hangs over the forehead a little, so no skin shows between the curls from above
    for t, lift, over in ((.07, -.010, .075), (.30, .0, .034), (.62, .0, 0), (.92, .0, 0)):
        rings.append([on_hair(q.normalized().slerp(POLE, t), lift + over * min(max(-q.y / .25, 0), 1)) for q in line])
    out = [loft(rings, HAIR_D)]
    for i, (side, part, hand, size, tone, turn, lean) in enumerate(CURLS):
        lift = .018 if size < .8 else (.060, .030, .074, .042, .052)[i % 5]        # some stand out further than others, so the outline is uneven
        shape = curl(side, part, hand, size, tone, turn, lean, lift, 6 if size < .8 else 7)
        for v in shape.v:
            v.x, v.y, v.z = max(min(v.x, .597), -.597), min(v.y, .630), min(v.z, 5.148)
        out.append(shape)
    p.add(*out)
    return out


def hide_skull(face, cover):
    """Skin that no one can see from the front or the sides, because hair hangs over it, gets the dark tone of the hair."""
    trees = [BVHTree.FromPolygons(s.v, s.f) for s in cover]
    views = [Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
             for a in (math.radians(20 * k) for k in range(-5, 6)) for e in (-.5, -.2, .1, .35)]
    for i, f in enumerate(face.f):
        middle = sum((face.v[k] for k in f), Vector()) / len(f)
        if face.c[i] not in (SKIN, LIGHT, SHADE) or middle.z < 4.50:
            continue
        a, b, c = (face.v[k] for k in f[:3])
        n = (b - a).cross(c - a).normalized()
        spots = [middle] + [middle.lerp(face.v[k], .65) for k in f]
        looks = [(q + n * .004, d) for q in spots for d in views if d.dot(n) > .15]
        seen = sum(all(t.ray_cast(q, d)[0] is None for t in trees) for q, d in looks)
        if seen < .10 * max(len(looks), 1):
            face.c[i] = HAIR_D


def head(p):
    face, pts, at = face_surface()
    eyes(p)
    face_parts(p, face, pts, at)
    beard(p, face)
    hide_skull(face, hair(p))
    p.add(face)


# --- the body --------------------------------------------------------------------

# the vest: height, half width, half depth, front to back, how far the middle of the front sticks out, how much lower the front lies.
# The two bands are rings of the vest itself, and upright, so the diamonds lie flat on them
LOW, HIGH = (2.655, .520, .350, .006, .025, 0), (3.060, .535, .345, .0, .030, 0)
LINE, BAND = .023, .254                  # the thin Cream lines and the band between them
band_rows = lambda b: [(b[0] + up, *b[1:]) for up in (0, LINE, LINE + BAND, 2 * LINE + BAND)]
VEST = [(2.500, .455, .305, .016, .010, 0), (2.606, .508, .342, .010, .020, 0), *band_rows(LOW), *band_rows(HIGH),
        (3.480, .600, .305, .008, .022, .02), (3.600, .605, .250, .015, .010, .13), (3.668, .530, .222, .019, .006, .20), (3.706, .430, .185, .023, .005, .25)]
CUT = .50                                # how much of the corners is cut off


def vest_ring(z, w, d, y, f, t):
    return sec(z, w, d, 0, y, c=CUT, front=f, back=.01, tilt=t)


def vest_shape(tones):
    """The vest and the shoulders of the shirt in one shape. The shirt runs into the top of the sleeve, and the edge
    of the vest goes slanted from the armpit to the shoulder: there the faces are split along that edge."""
    rings = [vest_ring(*row) for row in VEST]
    n, last = 10, len(rings) - 1
    f, c = [tuple(reversed(range(n)))], [tones[0]]
    for b in range(last):
        for i in range(n):
            j = (i + 1) % n
            p, q, r, s = b * n + i, b * n + j, (b + 1) * n + j, (b + 1) * n + i
            side = i % 5                    # 1 and 3 are the corners in front and behind, 2 is the outside
            if b in (10, 12) and side in (1, 3):
                falling = (side == 1) == (b == 10)
                f += [(p, q, s), (q, r, s)] if falling else [(p, q, r), (p, r, s)]
                c += {(10, 1): ["Moss", "Ink"], (10, 3): ["Moss", "Ink"], (12, 1): ["Ink", "Moss"], (12, 3): ["Ink", "Moss"]}[b, side]
                continue
            f.append((p, q, r, s))
            c.append("Ink" if side == 2 and b > 8 or side in (1, 3) and b == 11 else tones[b])
    top = lambda *k: tuple(last * n + i for i in k)
    f += [top(1, 2, 3, 4), top(6, 7, 8, 9), top(0, 1, 4, 5), top(0, 5, 6, 9)]      # the middle lies inside the collar
    c += ["Moss", "Moss", "Ink", "Ink"]
    return raw([v for ring in rings for v in ring], f, c)


def simpler(path, off):
    """Leaves out the points of a path (point, normal) that lie within off of the line without them."""
    a, b = path[0][0], path[-1][0]
    along = (b - a).normalized()
    far, k = max(((q - a - along * (q - a).dot(along)).length, k) for k, (q, _) in enumerate(path))
    return simpler(path[:k + 1], off)[:-1] + simpler(path[k:], off) if far > off else [path[0], path[-1]]


def straps(p, vest):
    """Two leather straps, from the player over the shoulders, down the chest and under the arms back to the player."""
    hit = lambda start, to: surface(vest, start, to)
    way = []
    for deg in range(24, 140):                # over the shoulder, felt every degree
        a = math.radians(deg)
        way.append(hit((.365, 2 * math.cos(a), 3.2 + 2 * math.sin(a)), (0, -math.cos(a), -math.sin(a))))
    low = way[-1][0].z
    way += [hit((.365, -2, low + (3.13 - low) * k / 20), (0, 1, 0)) for k in range(1, 21)]
    under = []
    for deg in range(52, 142):
        a = math.radians(deg)
        z = between(((52, 3.028), (66, 3.002), (141, 3.002)), deg)[0]
        under.append(hit((2 * math.sin(a), -2 * math.cos(a), z), (-math.sin(a), math.cos(a), 0)))
    way = simpler(way, .0145) + simpler(under, .014)
    rings = []
    for i, (q, n) in enumerate(way):
        before, after = ((way[k][0] - q).normalized() for k in (max(i - 1, 0), min(i + 1, len(way) - 1)))
        d = (after - before).normalized()
        near = [way[k][1] for k in (max(i - 1, 0), i, min(i + 1, len(way) - 1))]
        n = (near[0] + near[1] * 2 + near[2]).normalized()
        s = d.cross(n).normalized()
        n = s.cross(d)
        rings.append([q + s * .042 - n * .035, q + s * .038 + n * .036, q - s * .038 + n * .036, q - s * .042 - n * .035])
    one = loft(rings, "Leather")
    p.add(one, one.copy().mirror("X"), label="collar")


def player(p):
    """The tape player: a flat box with cut corners. Two large reels stand out above it, so they show in the outline from behind."""
    c, half, low, top = .075, .432, 3.020, 3.590
    plate = loft([[Vector((x, y, z)) for x, z in ((-half + c, low + i), (half - c, low + i), (half - i, low + c), (half - i, top - c),
                                                  (half - c, top - i), (-half + c, top - i), (-half + i, top - c), (-half + i, low + c))]
                  for y, i in ((.300, 0), (.446, 0), (.470, .024))], lambda band, _: "Gunmetal Light" if band else "Gunmetal").paint("Gunmetal", "back")
    parts = [plate]
    # the accent strip at the top, behind the reels
    b, cc = half + .010, c + .006
    parts.append(prism([(-b, 3.306), (b, 3.306), (b, top - cc + .012), (b - cc, top + .012), (-b + cc, top + .012), (-b, top - cc + .012)], .180, at=(0, .400, 0), color=BLUE))
    for s in (1, -1):
        reel = lathe([(REEL_R, .380), (REEL_R, .530), (REEL_R - .034, .530), (.078, .506), (.058, .552)], 12, axis="back", colors=["Gunmetal", "Gunmetal Light", "Ink", BLUE])
        # three spokes: some of the faces between hub and rim
        for i, f in enumerate(reel.f):
            m = reel._center(i)
            if reel.c[i] == "Ink":
                k = round((math.degrees(math.atan2(m.z, m.x)) - 30 * s) / 30) % 4
                reel.c[i] = "Gunmetal Light" if k == 0 else "Ink"
        reel.paint("Ink", "back")
        parts.append(reel.move(REEL_X * s, 0, REEL_Z))
    # window and keys
    parts.append(prism([(-.225, 3.262), (-.285, 3.120), (.285, 3.120), (.225, 3.262)], .10, at=(0, .440, 0), color="Ink"))
    for x in (-.135, 0, .135):
        parts.append(box((.095, .10, .075), at=(x, .465, 3.190), color="Gunmetal Light"))
    p.add(*parts, label="back")


def upper_torso(p):
    tones = ["Moss Dark", "Moss", "Cream", BLUE, "Cream", "Moss", "Cream", BLUE, "Cream", "Moss", "Moss", "Moss", "Moss"]
    vest = vest_shape(tones)
    p.add(vest)
    p.add(box((1.35, 0.20, 0.17), at=(0, 0.01, SHOULDER[2] - 0.04), color="Ink"))                  # the arms turn around this
    p.add(loft([sec(3.54, 0.160, 0.180, 0, -0.030), sec(3.66, 0.166, 0.170, 0, 0.005), sec(3.93, 0.148, 0.148, 0, 0.02)], SKIN))

    # the ribbed hem
    def ribs(z, w, d, y):
        ring, out = sec(z, w, d, 0, y, c=CUT, front=.012, back=.01), []
        for a, b in zip(ring, ring[1:] + ring[:1]):
            out += [a.lerp(b, k / 3) for k in range(3)]
        mid = Vector((0, y, z))
        return [mid + (q - mid) * (1.022 if i % 2 else .985) for i, q in enumerate(out)]
    p.add(loft([ribs(2.462, .492, .338, .014), ribs(2.606, .497, .334, .010)], lambda _, side: "Moss Light" if side % 2 else "Moss"))

    # a row of diamonds in each band. None behind the player
    for row in (LOW, HIGH):
        z0, w, d, y, f, _ = row
        ring = vest_ring(z0 + LINE + BAND / 2, w, d, y, f, 0)
        for facet, spots in ((0, (.25, .74)), (1, (.55,)), (2, (.24, .76)), (3, (.5,)), *([(4, (.26, .76))] if row is LOW else [])):
            a, b = ring[facet], ring[facet + 1]
            n = (b - a).cross(Vector((0, 0, 1))).normalized()
            for t in spots:
                one = spot(a.lerp(b, t), n, .128, .158, "Cream", rise=.013)
                p.add(one, one.copy().mirror("X"))

    # the V-neck: the shirt shows in it, and a ribbed edge lies around it
    p.add(sheet(vest, [[(-w, z), (0, z), (w, z)] for z, w in ((3.422, .010), (3.495, .078), (3.590, .156), (3.650, .195))], .024, "Ink", .06))
    for s in (1, -1):
        p.add(sheet(vest, [[(0, 3.446), (0, 3.386)], [(.072 * s, 3.512), (.122 * s, 3.464)], [(.152 * s, 3.600), (.212 * s, 3.566)], [(.186 * s, 3.640), (.248 * s, 3.622)]], .046, "Moss Light"))

    # the collar of the shirt lies folded over around the neck and ends in two points
    rings = []
    for i in range(9):
        a = math.radians(22 + 316 * i / 8)
        s, c = math.sin(a), math.cos(a)
        f = (1 + c) / 2                       # 1 in front, 0 at the back
        tip = .070 if i in (0, 8) else 0
        put = lambda r, z: Vector((r * s, .022 - r * c * (1.0 if c > 0 else .96), z))
        rings.append([put(.205, 3.56), put(.226 + .02 * f, 3.835 - .135 * f), put(.264 + .02 * f, 3.838 - .140 * f), put(.350 - .010 * f, 3.665 - .080 * f - tip), put(.315 - .02 * f, 3.640 - .075 * f - tip)])
    p.add(loft(rings, lambda _, side: ("Ink", "Graphite", "Graphite", "Ink", "Ink")[side]), label="collar")

    straps(p, vest)
    player(p)


def lower_torso(p):
    p.add(loft([
        sec(1.84, .13, .13, 0, 0),
        sec(1.92, .30, .18, 0, 0),
        sec(2.06, .420, .240, 0, .01),
        sec(2.20, .460, .300, 0, .015),
        sec(2.44, .43, .28, 0, .02),
        sec(2.68, .22, .15, 0, .02)], "Graphite"))
    p.add(strap(((2.290, .482, .332, 0, .014, 0), (2.430, .474, .326, 0, .016, 0)), "Leather"))
    p.add(box((.165, .07, .145), at=(0, -.325, 2.362), color="Gunmetal Light"))
    p.add(box((.090, .05, .068), at=(0, -.350, 2.362), color="Ink"))
    # Undo: a cassette tape, flat on his right
    a, b, c = .155, .104, .026
    tape = [prism([(-a + c, -b), (a - c, -b), (a, -b + c), (a, b - c), (a - c, b), (-a + c, b), (-a, b - c), (-a, -b + c)], .085, color="Gunmetal")]
    tape.append(box((2 * a + .026, .113, .050), at=(0, 0, .064), color=BLUE))
    for x in (-.066, .066):
        tape.append(lathe([(.040, 0), (.040, .060)], 6, "Ink", axis="front", at=(x, 0, -.020)))
    p.add(Group(*tape).rotate(0, 0, -26).move(*TAPE), box((.12, .10, .075), at=(TAPE.x + .02, TAPE.y + .055, 2.342), color="Leather"))
    # Kick: a short, round air bottle on his left
    p.add(lathe([(.070, -.170), (.112, -.128), (.112, .070), (.060, .128), (.036, .134), (.050, .182)], 8, colors=["Gunmetal", "Gunmetal", "Gunmetal Light", "Ink", "Ink"], at=BOTTLE))
    p.add(lathe([(.124, -.050), (.124, .030)], 8, BLUE, at=BOTTLE))
    p.add(box((.10, .13, .08), at=(BOTTLE.x - .01, BOTTLE.y + .105, 2.350), color="Leather"))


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
    """The left arm: a shirt sleeve, rolled up to just below the elbow. The right arm is its mirror image."""
    ex, ey, ez = ELBOW
    wx, wy, wz = WRIST
    upper.add(loft([*cap(ELBOW, .148, False), sec(ez, .148, .158, ex, ey), sec(3.035, .150, .164, .794, .038, tilt=-.22), sec(3.095, .182, .200, .783, .036, tilt=-.20),
                    sec(3.160, .158, .176, .772, .033, tilt=-.10), sec(3.225, .176, .196, .760, .030, tilt=.02), sec(3.330, .164, .186, .742, .024), sec(3.440, .172, .194, .714, .017), sec(3.535, .162, .190, .680, .012),
                    sec(3.610, .130, .166, .640, .010), sec(3.665, .085, .125, .600, .010), sec(3.690, .050, .085, .575, .010)], "Ink"))
    lower.add(loft([
        sec(wz - .06, .040, .05, wx, wy),
        sec(wz, .080, .088, wx, wy),
        sec(2.54, .088, .100, wx, wy + .005),
        sec(2.66, .110, .126, .834, -.004),
        sec(2.80, .126, .140, .82, .018)], SKIN))
    lower.add(loft([sec(2.800, .120, .132, .818, .018), sec(2.870, .146, .158, .812, .028), sec(ez, .144, .154, ex, ey), *cap(ELBOW, .144, True)], "Ink"))
    lower.add(strap(((2.735, .146, .160, .828, .006, -.05), (2.850, .160, .174, .816, .022, -.05)), "Graphite"))         # the roll of the sleeve
    lower.add(strap(((2.825, .154, .168, .819, .020, -.05), (2.895, .158, .172, .811, .030, -.05)), "Graphite"))
    hand_of(hand)


def piston(lower):
    """Kick: a small air piston on the outside of the right forearm. Built on the left and mirrored afterwards."""
    x, y, _ = PISTON
    lower.add(lathe([(.058, 2.512), (.058, 2.548), (.030, 2.552), (.030, 2.588), (.080, 2.592), (.080, 2.642), (.070, 2.646), (.070, 2.732), (.044, 2.756)], 8, at=(x, y, 0),
                    colors=["Gunmetal Light", "Gunmetal Light", "Ink", "Gunmetal", BLUE, "Gunmetal", "Gunmetal", "Gunmetal Light"]))
    lower.add(box((.100, .095, .120), at=(.865, y, 2.628), color="Gunmetal Light"))
    lower.add(strap(((2.655, .122, .138, .834, -.004, 0), (2.712, .128, .143, .831, .003, 0)), "Leather"))


STRIPE = .142                            # half the width of the stripe at the knee


def trouser(z, w, d, x, y, tilt=0.0, s=None, drop=.030):
    """A cross-section of a trouser leg. Its outer side is the accent stripe, which bulges a little. s: half the width of the stripe."""
    k, s = .52 * min(w, d), s or min(.168, .66 * d)
    pts = [(w - k, -d), (w - drop, -s), (w + .012, 0), (w - drop, s), (w - k, d), (-w + k, d), (-w, d - k), (-w, -d + k), (-w + k, -d)]
    return [Vector((x + a, y + b, z + b * tilt)) for a, b in pts]


def rounded(joint, r, up):
    x, y, z = joint
    # the stripe ends in a half circle around the joint, so the stripes of both parts stay one when the knee bends
    out = [trouser(z + (h if up else -h) * r, w * r, w * r, x, y, s=math.sqrt(max(STRIPE ** 2 - (h * r) ** 2, .012 ** 2)), drop=.016) for h, w in ((.5, .87), (.86, .5))]
    return out if up else out[::-1]


def leg(upper, lower, foot):
    """The left leg. The right leg is its mirror image."""
    hx, hy, hz = HIP
    kx, ky, kz = KNEE
    ax, ay, az = ANKLE
    stripe = lambda b, side: BLUE if side in (1, 2) else "Graphite"
    upper.add(loft([
        *rounded(KNEE, .204, False),
        trouser(kz, .196, .210, kx, ky, s=STRIPE, drop=.016),
        trouser(1.300, .222, .240, .300, -.018, tilt=-.12),
        trouser(1.370, .212, .230, .299, -.012, tilt=-.12),
        trouser(1.600, .246, .268, .295, -.004),
        trouser(1.840, .270, .292, .288, 0),
        trouser(hz + .03, .250, .282, hx, hy),
        *rounded((hx, hy, hz + .03), .235, True)], stripe))
    lower.add(loft([
        trouser(.645, .130, .140, .330, .058),
        trouser(.690, .172, .184, .328, .054),
        trouser(.760, .196, .210, .325, .046, tilt=.10),
        trouser(.835, .180, .194, .321, .036, tilt=.06),
        trouser(1.000, .198, .214, .312, .008),
        trouser(kz, .206, .220, kx, ky, s=STRIPE, drop=.016),
        *rounded(KNEE, .200, True)], stripe))
    lower.add(strap(((.590, .164, .176, .333, .064, 0), (.700, .170, .182, .328, .054, 0)), "Ink"))        # the knitted cuff
    lower.add(loft([*cap(ANKLE, .13, False), sec(az, .13, .135, ax, ay), sec(.66, .135, .145, .331, .060)], "Ink"))

    # a sturdy shoe, built straight ahead and then turned out a little
    shape = [loft([slab(y, w, lo, hi, c=.58) for y, w, lo, hi in (
        (-.350, .194, .06, .325), (-.22, .188, .06, .375), (-.08, .182, .06, .440), (.10, .184, .06, .45), (.27, .182, .06, .42), (.365, .152, .06, .36), (.402, .098, .07, .27))], "Leather")]
    shape.append(loft([slab(y, w, lo, hi, c=.60) for y, w, lo, hi in ((-.566, .105, .07, .205), (-.515, .172, .06, .280), (-.42, .208, .06, .328), (-.325, .212, .06, .346), (-.295, .175, .08, .315))], "Leather"))
    shape.append(loft([sec(.28, .184, .200, 0, ay + .02), sec(.42, .184, .200, 0, ay + .012), sec(.530, .180, .192, 0, ay + .004), sec(.572, .162, .172, 0, ay)], "Leather"))
    shape.append(loft([slab(y, w, 0, h, c=.28) for y, w, h in ((-.580, .112, .100), (-.525, .186, .105), (-.40, .228, .105), (-.20, .214, .100), (.02, .202, .100), (.28, .204, .105), (.385, .166, .105), (.420, .108, .100))], "Ink"))
    shape.append(box((.140, .060, .190), at=(0, .278, .490), color=BLUE))                                  # the loop at the heel
    for y, z, w in ((-.278, .356, .215), (-.200, .386, .215), (-.122, .426, .215)):                        # laces
        shape.append(box((w, .050, .056), at=(0, y, z), color=BLUE, rot=(26, 0, 0)))
    foot.add(Group(*shape).move(ax, 0, 0).spin(6, "Z", (ax, ay, 0)))


def build(m):
    head(m.body("Head"))
    upper_torso(m.body("UpperTorso"))
    lower_torso(m.body("LowerTorso"))
    for side in ("Left", "Right"):
        for names, make in ((("UpperArm", "LowerArm", "Hand"), arm), (("UpperLeg", "LowerLeg", "Foot"), leg)):
            limb = [m.body(side + n) for n in names]
            make(*limb)
            if side == "Right":
                if make is arm:
                    piston(limb[1])
                for part in limb:
                    part.mirror("X")


run(MODEL, build)
