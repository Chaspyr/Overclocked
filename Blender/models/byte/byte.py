"""byte: a shy toy maker with round glasses, a small knot on top, a midnight work shirt and a wind-up key on his back."""
import math
import os
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Matrix, Vector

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

SKIN, LIGHT, SHADE = "Skin Fair", "Skin Fair Light", "Skin Fair Dark"
HAIR, HAIR_L = "Hair Black", "Hair Black Light"
PINK, PINK_D = "Byte", "Byte Dark"

TORSO = ("UpperTorso", "LowerTorso")
LEGS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperLeg", "LowerLeg", "Foot"))
ARMS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperArm", "LowerArm", "Hand"))

# --- gear, in studs ---
KEY = Vector((0, 0, 3.272))              # the middle of the wind-up key, which lies on the pack
MOUSE = Vector((-0.318, -0.400, 2.235))  # the middle of the underside of the tin mouse
SPEAKER = Vector((0.322, -0.385, 2.300))
WATCH = Vector((0.838, -0.026, 2.545))   # the middle of the wrist below the watch
WATCH_WAY = Vector((0.80, -0.60, 0))     # where the face of the watch looks: outward and a little to the front

MODEL = Model(
    name="byte",
    kind="agent",
    size=(2.0, 1.2, 5.15),
    max_triangles=10000,
    colors=["Midnight", "Canvas", "Graphite", "Ink", "Leather", "Gunmetal", "Skin Fair", "Hair Black", "Hair Blonde", "Cream", "Byte"],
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
        Limit("Head with hair, knot and glasses", ("Head",), width=1.2, depth=1.25, high=5.15),
        Limit("Torso without arms, pack, collar and straps", TORSO, width=1.5, depth=1.05, without=("back", "collar")),
        Limit("Torso with collar and straps, without pack", TORSO, width=1.5, depth=1.15, without=("back",)),
        Limit("Pack with key", ("UpperTorso",), width=0.9, back=0.555, only=("back",)),
        Limit("Hips and both legs with belt gear and shoes", ("LowerTorso", *LEGS), width=1.35, depth=1.05),
        Limit("Whole body with arms and hands", ("Head", *TORSO, *ARMS, *LEGS), width=2.0),
    ],
    closeups=[
        Closeup("left hand, from the front and inside", at=(0.76, -0.05, 2.22), size=0.8, view=(-0.55, -1, 0.15)),
        Closeup("right hand, from outside", at=(-0.78, -0.05, 2.25), size=0.8, view=(-1, -0.7, 0.2)),
        Closeup("left forearm and hand, as in first person", at=(0.85, -0.02, 2.62), size=1.1, view=(0.25, 0.8, 1)),
        Closeup("watch, straight", at=(0.86, -0.04, 2.55), size=0.7, view=(0.9, -0.8, 0.15)),
        Closeup("chest: collar, buttons, pockets", at=(0, -0.3, 3.1), size=1.7, view=(-0.35, -1, 0.15)),
        Closeup("chest from his left, tools", at=(0.15, -0.3, 3.15), size=1.4, view=(0.7, -1, 0.15)),
        Closeup("back with pack and key", at=(0, 0.35, 3.2), size=1.7, view=(0.5, 1, 0.35)),
        Closeup("wind-up key, straight", at=(0, 0.35, 3.2), size=1.2, view=(0, 1, 0.05)),
        Closeup("wind-up key from the side", at=(0, 0.35, 3.2), size=1.2, view=(1, 0.12, 0.05)),
        Closeup("right shoulder from behind and above", at=(-0.42, 0.1, 3.55), size=1.1, view=(-0.55, 1, 1.1)),
        Closeup("belt on the right, tin mouse", at=(-0.30, -0.3, 2.35), size=0.9, view=(-0.6, -1, 0.2)),
        Closeup("belt on the left, speaker", at=(0.30, -0.3, 2.35), size=0.9, view=(0.6, -1, 0.2)),
        Closeup("hair and knot from behind and above", at=(0, 0.1, 4.65), size=1.6, view=(-0.55, 1, 0.75)),
        Closeup("hair, knot and glasses from the front and above", at=(0, -0.1, 4.65), size=1.6, view=(0.3, -1, 0.7)),
        Closeup("left ear and arm of the glasses", at=(0.42, -0.1, 4.45), size=1.1, view=(1, -0.35, 0.05)),
        Closeup("right ear and arm of the glasses", at=(-0.42, -0.1, 4.45), size=1.1, view=(-1, -0.35, 0.05)),
        Closeup("glasses, eyes and smile", at=(0, -0.42, 4.33), size=0.85, view=(0.0, -1, 0.0)),
        Closeup("glasses, from a little above", at=(0, -0.42, 4.40), size=0.85, view=(-0.25, -1, 0.35)),
        Closeup("smile, straight", at=(-0.02, -0.42, 4.17), size=0.42, view=(0, -1, 0)),
        Closeup("smile, from below and his right", at=(-0.02, -0.42, 4.17), size=0.5, view=(-0.6, -1, -0.45)),
        Closeup("shoes from the front", at=(0.2, -0.05, 0.42), size=1.5, view=(0.8, -1, 0.3)),
        Closeup("shoes from behind", at=(0, 0.2, 0.5), size=1.6, view=(-0.4, 1, 0.3)),
        Closeup("pocket on the left leg", at=(0.45, 0, 1.4), size=1.6, view=(1, -0.5, 0.1)),
    ],
    known_problems=[
        "The accent is 9.95% of the visible surface, just below the 10% to 15%, because the key became thinner. The Blender session chose this for the look; the main session still has to agree. The laces also go once around the shoe, like the band in the sketch.",
        "From 100 studs the key is a clear pink shape with two wings, but each hole is only one or two pixels: a darker spot. From 60 studs the holes are clear.",
        "From above at about 35 degrees or steeper, the top of the frames covers part of the eyes. From about 35 degrees aside, the frame covers a narrow strip of the far iris on the side of the nose. The pupil stays visible.",
        "While aiming, the right forearm lies on the chest: the wrist covers most of the second button, and the hand hides the tools in the left pocket. This comes from the hold.",
        "The frames and their arms lie directly against skin, the one exception for the accent. The rings rest against the sides of the nose.",
        "The tooth is on purpose only a sliver behind the lips at his right corner. From 16 studs it is at most one lighter pixel, and from farther away it does not show.",
    ],
    rounds=10,
    notes=[
        "Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.",
        "Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.",
        f"Mouse: the tin mouse on the lower torso stands on ({MOUSE.x:g}, {MOUSE.y:g}, {MOUSE.z:g}) in Blender.",
        f"Playback: the speaker on the lower torso lies around ({SPEAKER.x:g}, {SPEAKER.y:g}, {SPEAKER.z:g}) in Blender.",
        f"Multitask: the wind-up key on the upper torso lies around (0, 0.48, {KEY.z:g}) in Blender. It is part of the mesh of the upper torso.",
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
    """A thick patch that follows a surface, such as a pocket. rows: lists of (x, z) of the same length."""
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


def between(table, z):
    """Straight lines between the rows (z, a, b, ...) of a table."""
    z = min(max(z, table[0][0]), table[-1][0])
    for low, high in zip(table, table[1:]):
        if z <= high[0]:
            t = (z - low[0]) / (high[0] - low[0])
            return [a + (b - a) * t for a, b in zip(low[1:], high[1:])]


def along(table, t):
    """A value from an evenly spread list, for t from 0 to 1."""
    return between([(k / (len(table) - 1), v) for k, v in enumerate(table)], t)[0]


def hollow(outer, inner, y0, y1, face, wall):
    """A flat plate with a hole, seen from the front or the back. outer, inner: lists of (x, z) with the same number of points."""
    n = len(outer)
    v = [Vector((x, y, z)) for ring, y in ((outer, y0), (outer, y1), (inner, y1), (inner, y0)) for x, z in ring]
    f, c = [], []
    for b in range(4):
        for i in range(n):
            j, e = (i + 1) % n, (b + 1) % 4
            f.append((b * n + i, b * n + j, e * n + j, e * n + i))
            c.append((wall, face, wall, wall)[b])
    return raw(v, f, c)


# --- the head --------------------------------------------------------------------

EYE = Vector((0.192, -0.234, 4.430))     # the middle of the left eyeball
EYE_R = 0.165
MID = 0.04                               # where the ears sit, front to back
BACK = [(4.02, 0.27), (4.20, 0.32), (4.30, 0.365), (4.42, 0.40), (4.55, 0.415), (4.68, 0.40), (4.77, 0.35), (4.85, 0.20)]


def lid(x, z, out):
    """The depth of an eyelid that lies around the eyeball."""
    r = EYE_R + out
    return EYE.y - math.sqrt(max(r * r - (x - EYE.x) ** 2 - (z - EYE.z) ** 2, 0.0))


# Every row runs from the middle of the face to the ear. (front, half width, roundness, points (x, z, forward), height at ear, at back)
# forward: studs in front of the round base shape. A lid is written as ("lid", x, z, out).
# A smooth, oval face with a clear jaw: high, soft cheekbones, a low bridge and a small, round nose
ROWS = {
    "under": (-0.15, 0.20, 2.0, [(0, 4.05, 0), (.022, 4.05, 0), (.048, 4.05, 0), (.075, 4.05, 0), (.10, 4.055, 0), (.125, 4.06, 0), (.147, 4.065, 0), (.168, 4.07, 0), (.187, 4.09, 0)], 4.13, 4.15),
    "jaw": (-0.412, 0.380, 2.1, [(0, 3.978, 0), (.050, 3.978, 0), (.096, 3.980, 0), (.145, 3.990, 0), (.196, 4.004, 0), (.246, 4.022, 0), (.290, 4.048, 0), (.328, 4.076, 0), (.356, 4.108, 0)], 4.140, 4.17),
    "chin": (-0.428, 0.400, 2.2, [(0, 4.036, .024), (.050, 4.036, .024), (.102, 4.040, .018), (.150, 4.050, .008), (.205, 4.068, .004), (.258, 4.090, 0), (.306, 4.120, 0), (.346, 4.150, 0), (.380, 4.19, 0)], 4.22, 4.22),
    "dip": (-0.434, 0.410, 2.2, [(0, 4.084, .019), (.050, 4.085, .019), (.100, 4.091, .017), (.150, 4.107, .004), (.204, 4.132, .002), (.258, 4.158, .004), (.311, 4.186, .003), (.355, 4.214, 0), (.388, 4.245, 0)], 4.27, 4.265),
    "lip_low": (-0.442, 0.416, 2.2, [(0, 4.122, .012), (.046, 4.123, .012), (.092, 4.136, .009), (.138, 4.174, .004), (.204, 4.176, .003), (.260, 4.196, .003), (.314, 4.218, 0), (.360, 4.243, 0), (.395, 4.27, 0)], 4.295, 4.30),
    "lip_in": (-0.446, 0.420, 2.25, [(0, 4.157, .016), (.046, 4.158, .015), (.092, 4.164, .011), (.139, 4.178, .004), (.214, 4.196, .024), (.264, 4.216, .022), (.318, 4.235, .018), (.363, 4.260, .010), (.399, 4.285, .006)], 4.315, 4.33),
    "lip_up": (-0.446, 0.423, 2.25, [(0, 4.164, .021), (.046, 4.164, .020), (.092, 4.170, .014), (.138, 4.180, .004), (.206, 4.222, .009), (.263, 4.240, .009), (.318, 4.260, .002), (.365, 4.282, 0), (.402, 4.305, 0)], 4.33, 4.35),
    "lip_top": (-0.446, 0.426, 2.3, [(0, 4.193, .013), (.034, 4.199, .014), (.088, 4.193, .010), (.140, 4.188, .004), (.208, 4.240, .012), (.265, 4.260, .013), (.320, 4.278, .005), (.368, 4.298, 0), (.406, 4.32, 0)], 4.35, 4.38),
    "nose_low": (-0.449, 0.431, 2.4, [(0, 4.264, .013), (.031, 4.264, .012), (.074, 4.269, .017), (.140, 4.292, .010), (.206, 4.288, .017), (.268, 4.302, .025), (.326, 4.316, .016), (.377, 4.332, .003), (.414, 4.352, 0)], 4.38, 4.42),
    "nose_tip": (-0.450, 0.436, 2.55, [(0, 4.312, .078), (.037, 4.310, .071), (.074, 4.302, .030), (.126, 4.318, .005), (.210, 4.324, .022), (.266, 4.356, .032), (.328, 4.358, .028), (.381, 4.376, .004), (.419, 4.392, 0)], 4.41, 4.47),
    "nose_mid": (-0.450, 0.437, 2.65, [(0, 4.362, .050), (.029, 4.362, .045), (.062, 4.356, .014), (.116, 4.366, -.008), (.196, 4.362, .004), (.268, 4.374, .013), (.329, 4.394, .012), (.383, 4.411, 0), (.421, 4.427, 0)], 4.445, 4.52),
    "eye_low": (-0.450, 0.434, 2.7, [(0, 4.402, .034), (.026, 4.402, .030), ("lid", .100, 4.414, .013), ("lid", .143, 4.399, .015), ("lid", .194, 4.394, .016), ("lid", .246, 4.400, .015), ("lid", .293, 4.421, .024), (.383, 4.440, 0), (.419, 4.458, 0)], 4.475, 4.57),
    "eye_mid": (-0.451, 0.432, 2.7, [(0, 4.438, .026), (.026, 4.438, .022), ("lid", .091, 4.428, .027), ("lid", .143, 4.436, .012), ("lid", .194, 4.436, .012), ("lid", .247, 4.437, .012), ("lid", .311, 4.446, .013), (.383, 4.470, 0), (.418, 4.492, 0)], 4.51, 4.61),
    "eye_top": (-0.453, 0.430, 2.7, [(0, 4.480, .020), (.027, 4.480, .016), ("lid", .100, 4.455, .015), ("lid", .145, 4.483, .018), ("lid", .197, 4.492, .019), ("lid", .251, 4.487, .018), ("lid", .306, 4.466, .015), (.383, 4.500, 0), (.417, 4.52, 0)], 4.54, 4.66),
    "lash": (-0.454, 0.428, 2.7, [(0, 4.506, .018), (.029, 4.506, .014), ("lid", .091, 4.465, .018), ("lid", .139, 4.501, .027), ("lid", .198, 4.514, .028), ("lid", .258, 4.508, .027), ("lid", .322, 4.484, .020), (.383, 4.525, 0), (.415, 4.545, 0)], 4.56, 4.69),
    "crease": (-0.456, 0.427, 2.7, [(0, 4.540, .017), (.033, 4.540, .014), (.080, 4.529, -.018), (.136, 4.541, -.008), (.200, 4.550, -.001), (.266, 4.544, .001), (.333, 4.526, -.005), (.384, 4.552, 0), (.414, 4.57, 0)], 4.585, 4.72),
    "brow": (-0.456, 0.425, 2.6, [(0, 4.590, .012), (.037, 4.590, .012), (.088, 4.590, .007), (.144, 4.596, .008), (.207, 4.602, .008), (.270, 4.599, .007), (.330, 4.589, .003), (.383, 4.600, 0), (.412, 4.615, 0)], 4.635, 4.745),
    "brow_top": (-0.450, 0.422, 2.5, [(0, 4.660, .003), (.042, 4.660, .003), (.092, 4.662, .003), (.148, 4.664, .003), (.21, 4.666, .002), (.272, 4.664, 0), (.330, 4.654, 0), (.379, 4.648, 0), (.408, 4.646, 0)], 4.655, 4.77),
    "forehead": (-0.415, 0.408, 2.4, [(0, 4.755, 0), (.045, 4.755, 0), (.095, 4.755, 0), (.15, 4.753, 0), (.21, 4.748, 0), (.27, 4.738, 0), (.325, 4.725, 0), (.366, 4.715, 0), (.396, 4.710, 0)], 4.715, 4.79),
    "crown": (-0.2, 0.22, 2.0, [(0, 4.82, 0), (.03, 4.82, 0), (.06, 4.82, 0), (.09, 4.82, 0), (.12, 4.82, 0), (.15, 4.82, 0), (.175, 4.82, 0), (.195, 4.82, 0), (.21, 4.82, 0)], 4.82, 4.82),
}
NAMES = list(ROWS)
COLS = 12                                # cells from the front to the back of one half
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


# A shy smile: the mouth is almost closed, and only his right corner pulls up. Just before that corner the lips part a little.
# How far each point goes up, counted from the middle
SMILE = {"dip": (0, 0, 0, .004, .004), "lip_low": (0, .001, .009, .030, .020, .010), "lip_in": (0, .000, .007, .030, .020, .010), "lip_up": (0, .001, .014, .030, .020, .010),
         "lip_top": (0, .002, .016, .030, .020, .010), "nose_low": (0, .001, .003, .010, .012, .008), "nose_tip": (0, 0, .002, .003, .009, .007)}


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
    """The whole head as one surface, with hollows for the eyes and the parted lips. Also returns its points."""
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
                    up = SMILE.get(name, ())
                    if not left or c == 0:
                        z += up[c] if c < len(up) else 0
                        if c == 3 and name.startswith("lip"):
                            x += .014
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
        if name in ("nose_tip", "nose_mid") and c == 0:
            return LIGHT
        if name == "nose_low" and c < 2:
            return SHADE
        if name in ("lip_low", "lip_up") and c < 3:
            return SHADE
        if name == "eye_top" and 2 <= c < 6:
            return HAIR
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
            paint = HAIR if under_hair(sum((pts[v] for v in f), Vector()) / len(f)) else color(r, i)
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
                pts[name, v] = pts[v] + (Vector((-pts[v].x * .2, 0.08, 0)) if name == "mouth" else Vector((0, 0.09, 0)))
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
    colors += [SHADE, HAIR]
    used = sorted({v for f in faces for v in f}, key=repr)
    index = {v: i for i, v in enumerate(used)}
    return raw([pts[v] for v in used], [tuple(index[v] for v in f) for f in faces], colors), pts, at


def eyes(p):
    h = lambda r: math.sqrt(EYE_R ** 2 - r * r)
    iris, pupil = 0.064, 0.031
    for s in (1, -1):
        ball = lathe([(0.150, h(0.150) - .010), (0.112, h(0.112) + .006), (iris, h(iris)), (pupil, h(pupil))], 12, axis="front",
                     colors=["Cream Light", "Cream Light", "Leather"])
        ball.paint("Ink", "front").paint("Ink", lambda c, n: c.y < -h(iris + 0.002) and c.z > 0.030)
        p.add(ball.move(EYE.x * s, EYE.y, EYE.z))
        # one light facet, on the same side in both eyes
        p.add(lathe([(0.0170, -0.05), (0.0170, 0.0)], 6, "Cream Light", axis="front",
                    at=(EYE.x * s + 0.023, EYE.y - EYE_R - 0.007, EYE.z + 0.022)))


def brow(face, line):
    """An eyebrow that follows the skin from the nose to the temple. line: (x, height, half its width, how far it stands out)."""
    rings = []
    for x, z, h, out in line:
        (q0, n0), (q1, n1) = (surface(face, (x, -2, z + k), (0, 1, 0)) for k in (-h, h))
        n = (n0 + n1).normalized()
        rings.append([q0 + n * out, q1 + n * out, q1 - n * .06, q0 - n * .06])
    return loft(rings, HAIR)


def face_parts(p, face, pts, at):
    # a small piece of one tooth, only behind the parted lips near the raised corner. It fills that opening from lip to lip
    n = 2 * COLS
    rows = []
    for t in (1.62, 1.82, 2.0, 2.62):
        c, u = min(int(t), 2), t - min(int(t), 2)
        up, low = (pts[same_row, (n - c) % n].lerp(pts[same_row if c < 2 else at["lip_in"], (n - c - 1) % n], u) for same_row in (at["lip_up"], at["lip_in"]))
        y = max(up.y, low.y) + .014
        rows.append([Vector((up.x, y, low.z - .010)), Vector((up.x, y, up.z + .010)), Vector((up.x, y + .030, up.z + .010)), Vector((up.x, y + .030, low.z - .010))])
    p.add(loft(rows, "Cream Light"))
    # soft brows. The inner ends lie a touch higher, which makes him look shy and kind
    line = [(.086, 4.655, .0165, .020), (.146, 4.665, .0205, .024), (.210, 4.667, .0195, .024), (.274, 4.654, .0165, .021), (.334, 4.627, .0125, .014)]
    for s, up in ((1, 0), (-1, .005)):
        p.add(brow(face, [(x * s, z + up, h, o) for x, z, h, o in line]))
    # ears
    for s in (1, -1):
        ear = prism([(-.046, -.058), (-.027, -.112), (.018, -.128), (.052, -.092), (.098, .006), (.106, .074), (.071, .120), (.0, .116), (-.046, .06)],
                    0.086, "X", color=SKIN, bevel=0.016, edge=LIGHT)
        ear.panel("right", 0.022, 0.028, SHADE, SHADE)
        ear.spin(-25, "Z").spin(-6, "X").move(0.440, 0.064, 4.400)
        p.add(ear if s > 0 else ear.mirror("X"))
    # the neck leans forward
    p.add(loft([sec(3.76, 0.140, 0.140, 0, 0.03, front=.002), sec(3.88, 0.184, 0.180, 0, 0.02, front=.002), sec(3.965, 0.183, 0.180, 0, 0.012, front=.014), sec(4.05, 0.184, 0.186, 0, 0.002, front=.002),
                sec(4.20, 0.188, 0.192, 0, -0.01, front=.002)], [SKIN, SKIN, SKIN, SHADE]))


# --- glasses ---
RIM = Vector((0.203, -0.478, 4.418))     # the middle of the left ring
RIM_IN, RIM_OUT = 0.160, 0.195           # the opening is much larger than the iris, so nothing covers it from above, below or aside


def glasses(p):
    """Two round, closed frames without lenses, a bridge over the nose and arms to the ears."""
    n = 14
    ring = lambda r: [(r * math.cos(a), r * math.sin(a)) for a in (2 * math.pi * (i + .5) / n for i in range(n))]
    for s in (1, -1):
        rim = hollow(ring(RIM_OUT), ring(RIM_IN), -.022, .022, PINK, PINK)
        # the face of the frame is light, its walls are the darker tone, so it also reads against the skin
        rim.paint(PINK_D, lambda c, q: abs(q.y) < .5)
        rim.spin(2, "Z").move(*RIM)
        p.add(rim if s > 0 else rim.mirror("X"))
        path = [(.357, -.470, 4.520), (.397, -.458, 4.532), (.462, -.250, 4.532), (.484, -.060, 4.526), (.474, .062, 4.504)]
        path, rings = [Vector(q) for q in path], []
        for i, q in enumerate(path):
            d = (path[min(i + 1, 4)] - path[max(i - 1, 0)]).normalized()
            out = d.cross(Vector((0, 0, 1))).normalized() * -.018
            rings.append([q + out * a + Vector((0, 0, .017 * b)) for a, b in ((1, -1), (1, 1), (-1, 1), (-1, -1))])
        arm = loft(rings, PINK)
        p.add(arm if s > 0 else arm.mirror("X"))
    rows = [(-.044, -.486, 4.462), (-.017, -.502, 4.476), (.017, -.502, 4.476), (.044, -.486, 4.462)]
    p.add(loft([[Vector((x, y - .014, z - .014)), Vector((x, y - .014, z + .014)), Vector((x, y + .016, z + .014)), Vector((x, y + .016, z - .014))] for x, y, z in rows], PINK))


# --- the hair ---
# A smooth, thick mass around the skull. Everything is combed up into the knot, except for the fringe, the sides and the neck
CENTER = Vector((0, 0.02, 4.45))
HAIR_SIZE = dict(side=0.456, front=0.522, back=0.472, up=0.448, down=0.42, power=2.5)
POLE = Vector((0, 0.27, 1)).normalized()


def on_hair(d, lift=0.0):
    """The point of the hair in direction d from the middle of the head."""
    k = HAIR_SIZE
    d = d.normalized()
    size = (k["side"], k["front"] if d.y < 0 else k["back"], k["up"] if d.z > 0 else k["down"])
    r = sum((abs(a) / b) ** k["power"] for a, b in zip(d, size)) ** (-1 / k["power"])
    q = d * (r + lift)
    low = max(-q.z / .28, 0) ** 1.6              # toward the neck the hair lies closer and closer to the head
    return CENTER + Vector((q.x * (1 - .16 * low), q.y * (1 - .25 * low) if q.y > 0 else q.y, q.z))


# where the hair begins, on his left side: from the middle of the forehead, past the temple and the ear, to the neck
HAIRLINE = [(0, -.42, 4.775), (.12, -.415, 4.775), (.235, -.375, 4.755), (.325, -.300, 4.700), (.385, -.205, 4.640), (.418, -.110, 4.562),
            (.430, .045, 4.552), (.412, .185, 4.390), (.338, .265, 4.250), (.235, .320, 4.170), (.150, .330, 4.200), (.060, .335, 4.125), (0, .335, 4.150)]


def around_pole(d):
    """How a direction lies as seen from the knot: the side it is on (0 in front, plus is his left) and how far away."""
    front = Vector((0, -1, 0))
    front = (front - POLE * front.dot(POLE)).normalized()
    left = front.cross(POLE)
    left = left if left.x > 0 else -left
    return math.atan2(d.dot(left), d.dot(front)), POLE.angle(d)


EDGE = sorted(around_pole(Vector((x * s, y, z)) - CENTER) for x, y, z in HAIRLINE for s in ((1, -1) if x else (1,)))
EDGE = [(EDGE[-1][0] - 2 * math.pi, EDGE[-1][1]), *EDGE, (EDGE[0][0] + 2 * math.pi, EDGE[0][1])]


def under_hair(q):
    """Whether a point of the head lies behind the hairline. There the skull has the color of the hair."""
    side, far = around_pole(q - CENTER)
    return far < between(EDGE, side)[0]


def lock(way, wide, color, up=0.0, high=.028, lean=0.0, tip=.16, bands=8, rise=.012):
    """One wide lock that lies on the hair along a smooth curve, and gets narrower in one curve until its tip.
    way: points it passes, felt from the middle of the head. up: how far it lies above the mass. lean: how much its left edge lies higher.
    rise: how far the tip stands away from the head."""
    q = [Vector(p) - CENTER for p in way]
    q = [q[0] * 2 - q[1], *q, q[-1] * 2 - q[-2]]
    spans = len(q) - 3
    line = []
    for i in range(bands + 1):
        k = min(int(i / bands * spans), spans - 1)
        u, (a, b, c, d) = i / bands * spans - k, q[k:k + 4]
        line.append(on_hair(0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3)))
    rings = []
    for i, p in enumerate(line):
        t = i / bands
        d = (line[min(i + 1, bands)] - line[max(i - 1, 0)]).normalized()
        s = d.cross(p - CENTER).normalized()
        f = .55 + .45 * math.sin(t / .45 * math.pi / 2) if t < .45 else tip + (1 - tip) * math.cos((t - .45) / .55 * math.pi / 2) ** .8
        w, h = wide * f, high * (.35 + .65 * f)
        lift = up + (-.045 * (1 - t / .25) if t < .25 else rise * max((t - .6) / .4, 0))
        rings.append([on_hair(p + s * w * a - CENTER, lift + e) for a, e in
                      ((1, lean), (.42, h + lean * .5), (-.42, h * .9 - lean * .5), (-1, -.004 - lean), (-.62, -.056), (.62, -.056))])
    return loft(rings, color)


def hair(p):
    # the mass, close to the head, from the hairline to the knot, with an edge that has real thickness
    line = [Vector(q) - CENTER for q in HAIRLINE]
    line += [Vector((-q.x, q.y, q.z)) for q in line[-2:0:-1]]
    rings = [[on_hair(q, -.045) for q in line]]
    for t in (.03, .22, .48, .74, .95):
        rings.append([on_hair(q.normalized().slerp(POLE, t)) for q in line])
    p.add(loft(rings, HAIR))
    # eight locks of different widths and lengths. They all fall one way: over the forehead and down the back to his left
    # the fringe, with ends of different lengths above the glasses
    p.add(lock(((-.20, .08, 4.88), (-.31, -.15, 4.83), (-.335, -.330, 4.632)), .115, HAIR, .002, lean=-.004))
    p.add(lock(((.09, .02, 4.90), (.21, -.23, 4.86), (.285, -.385, 4.678)), .150, HAIR, .002, lean=.006))
    p.add(lock(((-.10, .02, 4.90), (-.10, -.26, 4.87), (.075, -.460, 4.672)), .165, HAIR_L, .008, lean=.008, bands=9))
    p.add(lock(((-.16, .00, 4.90), (-.22, -.24, 4.86), (-.155, -.440, 4.690)), .085, HAIR, .036, lean=-.004))
    # the sides, short, from the temple back over the ear
    for s, c, x, z in ((1, HAIR_L, .20, 4.29), (-1, HAIR, .29, 4.36)):
        p.add(lock(((.33 * s, -.20, 4.78), (.43 * s, .02, 4.70), (.42 * s, .22, 4.56), (.33 * s, .37, 4.42), (x * s, .42, z)), .118, c, -.002, .018, tip=.12, rise=0))
    # the back: one very wide lock from the right of the knot to the left of the neck, and another beside it
    p.add(lock(((-.14, .30, 4.86), (-.27, .38, 4.62), (-.190, .34, 4.190)), .120, HAIR_L, .013, .024, tip=.2, rise=0))
    p.add(lock(((-.05, .38, 4.86), (-.04, .46, 4.60), (.060, .35, 4.140)), .175, HAIR, .014, .026, lean=.006, tip=.2, bands=9, rise=0))
    # the knot: thick strands wound into a small ball, with the accent tie around its foot
    a = POLE.orthogonal().normalized()
    b = POLE.cross(a)
    foot = on_hair(POLE, 0)
    rings = []
    for k, (h, w) in enumerate(((-.090, .080), (-.045, .138), (.012, .152), (.062, .132), (.098, .070))):
        rings.append([foot + POLE * (.150 + h) + (a * math.cos(t) + b * math.sin(t)) * w * (.90, 1.05, 1.02)[i % 3]
                      for i, t in ((i, 2 * math.pi * i / 9 + k * .45) for i in range(9))])
    knot = loft(rings, lambda _, side: HAIR_L if side % 3 == 1 else HAIR)
    p.add(knot.move(0, 0, 5.147 - knot.bounds()[1].z))
    tie = lathe([(.070, -.040), (.134, -.040), (.158, .010), (.146, .070), (.070, .070)], 10, PINK, ring=True, colors=[PINK_D, PINK_D, PINK, PINK, PINK])
    p.add(tie.transform(Matrix.Translation(foot + POLE * .022) @ Vector((0, 0, 1)).rotation_difference(POLE).to_matrix().to_4x4()))


def head(p):
    face, pts, at = face_surface()
    p.add(face)
    eyes(p)
    face_parts(p, face, pts, at)
    hair(p)
    glasses(p)


# --- the body --------------------------------------------------------------------

# the shirt: height, half width, half depth, front to back, how far the middle of the front sticks out, how much lower the front lies
SHIRT = [(2.470, .462, .312, .016, .010, 0), (2.530, .505, .338, .010, .016, 0), (2.620, .520, .345, .006, .022, 0), (2.700, .502, .336, .005, .022, 0),
         (3.060, .538, .342, .0, .028, 0), (3.350, .585, .322, .003, .026, 0), (3.500, .606, .298, .008, .022, .02), (3.600, .605, .250, .015, .010, .13),
         (3.668, .530, .222, .019, .006, .20), (3.706, .430, .185, .023, .005, .25)]


def simpler(path, off):
    """Leaves out the points of a path (point, normal) that lie within off of the line without them."""
    a, b = path[0][0], path[-1][0]
    d = (b - a).normalized()
    far, k = max(((q - a - d * (q - a).dot(d)).length, k) for k, (q, _) in enumerate(path))
    return simpler(path[:k + 1], off)[:-1] + simpler(path[k:], off) if far > off else [path[0], path[-1]]


def straps(p, shirt):
    """Two leather straps, from the pack over the shoulders, down the chest and under the arms back to the pack."""
    hit = lambda start, to: surface(shirt, start, to)
    way = []
    for deg in range(26, 140):                # over the shoulder, felt every degree
        a = math.radians(deg)
        way.append(hit((.365, 2 * math.cos(a), 3.2 + 2 * math.sin(a)), (0, -math.cos(a), -math.sin(a))))
    low = way[-1][0].z
    way += [hit((.365 + .070 * k / 20, -2, low + (3.050 - low) * k / 20), (0, 1, 0)) for k in range(1, 21)]
    under = []
    for deg in range(58, 142):
        a = math.radians(deg)
        z = between(((58, 3.020), (72, 2.985), (141, 2.985)), deg)[0]
        under.append(hit((2 * math.sin(a), -2 * math.cos(a), z), (-math.sin(a), math.cos(a), 0)))
    way = simpler(way, .015) + simpler(under, .015)
    rings = []
    for i, (q, n) in enumerate(way):
        before, after = ((way[k][0] - q).normalized() for k in (max(i - 1, 0), min(i + 1, len(way) - 1)))
        d = (after - before).normalized()
        near = [way[k][1] for k in (max(i - 1, 0), i, min(i + 1, len(way) - 1))]
        n = (near[0] + near[1] * 2 + near[2]).normalized()
        s = d.cross(n).normalized()
        n = s.cross(d)
        rings.append([q + s * .046 - n * .035, q + s * .042 + n * .034, q - s * .042 + n * .034, q - s * .046 - n * .035])
    one = loft(rings, "Leather")
    p.add(one, one.copy().mirror("X"), label="collar")


def pack(p):
    """A flat pack with a large wind-up key that lies on it: two wide wings, each with a real hole."""
    c, half, low, top = .085, .445, 2.800, 3.600
    body = loft([[Vector((x, y, z)) for x, z in ((-half + c, low + i), (half - c, low + i), (half - i, low + c), (half - i, top - c),
                                                 (half - c, top - i), (-half + c, top - i), (-half + i, top - c), (-half + i, low + c))]
                 for y, i in ((.270, 0), (.375, 0), (.400, .025))], ["Ink", "Graphite"]).paint("Graphite", "back")
    parts = [body, box((.560, .05, .034), at=(0, .397, 3.567), color="Gunmetal Light")]
    x0, z0 = .290, KEY.z
    half_wing = [(.050, .068), (.140, .150), (.232, .222), (.322, .232), (.398, .176), (.440, .070)]
    outer = [(x, -z) for x, z in half_wing] + half_wing[::-1]
    inner = [(x0 + (x - x0) * .52, z * .52) for x, z in outer]     # a real hole with the same shape as the wing, so it reads as a key
    wing = hollow(outer, inner, .450, .551, PINK, PINK_D).move(0, 0, z0)
    wing.paint(PINK_D, lambda q, n: n.y < .5)
    parts += [wing, wing.copy().mirror("X")]
    # the shaft carries the wings, a little away from the pack, and goes into a dark socket
    parts.append(box((.130, .150, .380), at=(0, .455, z0 - .100), color=PINK_D))
    parts.append(lathe([(.108, .360), (.108, .466), (.090, .480), (.060, .480), (.056, .455)], 10, axis="back", at=(0, 0, 2.940), colors=["Graphite", "Gunmetal", "Gunmetal", "Ink"]).paint("Ink", "back"))
    p.add(*parts, label="back")


def upper_torso(p):
    tones = {0: "Midnight Dark", 2: "Midnight Dark"}
    shirt = loft([sec(z, w, d, 0, y, c=.5, front=f, back=.01, tilt=t) for z, w, d, y, f, t in SHIRT], lambda b, _: tones.get(b, "Midnight"))
    p.add(shirt)
    p.add(box((1.35, 0.20, 0.17), at=(0, 0.01, SHOULDER[2] - 0.04), color="Midnight"))              # the arms turn around this
    p.add(loft([sec(3.54, 0.166, 0.184, 0, -0.030), sec(3.66, 0.174, 0.176, 0, 0.005), sec(3.80, 0.176, 0.172, 0, 0.015), sec(3.93, 0.146, 0.146, 0, 0.02)], SKIN))
    # the row of buttons on a dark strip
    p.add(sheet(shirt, [[(-.052, z), (.052, z)] for z in (2.485, 2.62, 2.70, 3.06, 3.35, 3.480)], .016, "Midnight Dark"))
    for z in (2.580, 2.785, 2.990, 3.195, 3.395):
        q, _ = surface(shirt, (0, -2, z), (0, 1, 0))
        p.add(lathe([(.060, -.028), (.060, .026)], 8, PINK, axis="front", at=q))
    # two chest pockets. The one on his right stays flat, because his forearm lies there while he aims
    for s in (1, -1):
        p.add(sheet(shirt, [[(.120 * s, z), (.342 * s, z)] for z in (2.900, 3.130)], .022, "Midnight Light"))
    p.add(sheet(shirt, [[(-.112, z), (-.350, z)] for z in (3.095, 3.165)], .036, "Midnight"))
    # small tools in the left one: a screwdriver, a pencil and tweezers
    for x, wide, top, c in ((.172, .042, 3.265, "Gunmetal Light"), (.232, .050, 3.325, PINK), (.292, .040, 3.285, "Hair Blonde")):
        q, n = surface(shirt, (x, -2, (3.10 + top) / 2), (0, 1, 0))
        p.add(place(box((wide, .080, top - 3.09), at=(0, -.020, 0), color=c), q, n))

    # open at the neck, with a large collar that lies folded over and ends in two points
    p.add(sheet(shirt, [[(-w, z), (0, z), (w, z)] for z, w in ((3.462, .008), (3.540, .090), (3.650, .185))], .024, SKIN, .06))
    rings = []
    for i in range(9):
        a = math.radians(20 + 320 * i / 8)
        s, c = math.sin(a), math.cos(a)
        f = (1 + c) / 2                       # 1 in front, 0 at the back
        tip = .110 if i in (0, 8) else 0
        put = lambda r, z, x=0: Vector((r * s + x * (1 if s > 0 else -1), .022 - r * c * (1.0 if c > 0 else .96), z))
        rings.append([put(.205, 3.56), put(.226 + .02 * f, 3.840 - .135 * f), put(.268 + .02 * f, 3.845 - .140 * f),
                      put(.375 - .015 * f, 3.655 - .080 * f - tip, tip * .35), put(.335 - .02 * f, 3.630 - .075 * f - tip, tip * .35)])
    p.add(loft(rings, lambda _, side: ("Midnight Dark", "Midnight Light", "Midnight Light", "Midnight Dark", "Midnight Dark")[side]), label="collar")
    straps(p, shirt)
    pack(p)


def mouse():
    """A small toy mouse made of tin. It stands on (0, 0, 0) and looks to +X. Its flat side faces the front."""
    rings = []
    for x, d, h in ((-.158, .030, .050), (-.132, .070, .118), (-.040, .084, .158), (.062, .070, .124), (.140, .034, .056)):
        rings.append([Vector((x, a * d, .036 + b * h)) for a, b in ((-1, 0), (1, 0), (.96, .52), (.48, 1), (-.48, 1), (-.96, .52))])
    parts = [loft(rings, "Gunmetal Light")]
    parts.append(prism([(-.184, -.040), (-.126, -.100), (.074, -.098), (.176, -.036), (.176, .036), (.074, .098), (-.126, .100), (-.184, .040)], .062, "Z", at=(0, 0, .010), color="Ink"))
    for x, y in ((-.066, -.036), (.076, .030)):      # two round ears
        parts.append(lathe([(.074, -.030), (.074, .030)], 8, PINK, axis="front", at=(x, y, .192)))
    parts.append(lathe([(.020, -.02), (.020, .022)], 6, "Ink", axis="front", at=(.086, -.056, .104)))
    parts.append(box((.036, .040, .036), at=(.152, 0, .066), color="Ink"))
    return Group(*parts)


def lower_torso(p):
    p.add(loft([
        sec(1.84, .13, .13, 0, 0),
        sec(1.92, .30, .18, 0, 0),
        sec(2.06, .420, .240, 0, .01),
        sec(2.20, .460, .300, 0, .015),
        sec(2.44, .43, .28, 0, .02),
        sec(2.68, .22, .15, 0, .02)], "Canvas"))
    p.add(strap(((2.290, .482, .332, 0, .014, 0), (2.430, .474, .326, 0, .016, 0)), "Leather"))
    p.add(box((.165, .07, .145), at=(0, -.325, 2.362), color="Gunmetal Light"))
    p.add(box((.090, .05, .068), at=(0, -.350, 2.362), color="Ink"))
    # Mouse, on his right
    p.add(mouse().rotate(0, 0, -26).move(*MOUSE))
    # Playback: a small square speaker, on his left
    a, c = .132, .024
    parts = [prism([(-a + c, -a), (a - c, -a), (a, -a + c), (a, a - c), (a - c, a), (-a + c, a), (-a, a - c), (-a, -a + c)], .150, at=(0, .015, 0), color="Gunmetal")]
    parts.append(lathe([(.116, .030), (.116, .102), (.102, .102), (.086, .084)], 10, axis="front", colors=["Gunmetal Light", "Gunmetal Light", "Ink"]).paint("Ink", "front"))
    parts.append(lathe([(.072, .05), (.072, .116), (.044, .132)], 8, PINK, axis="front"))
    p.add(Group(*parts).rotate(0, 0, 26).move(*SPEAKER))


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
    """The left arm: a sleeve, rolled up to just below the elbow. The right arm is its mirror image."""
    ex, ey, ez = ELBOW
    wx, wy, wz = WRIST
    upper.add(loft([*cap(ELBOW, .148, False), sec(ez, .148, .158, ex, ey), sec(3.045, .152, .166, .793, .038, tilt=-.18), sec(3.120, .184, .204, .780, .035, tilt=-.14),
                    sec(3.200, .160, .180, .765, .031, tilt=-.04), sec(3.330, .170, .192, .742, .024), sec(3.440, .174, .196, .714, .017), sec(3.535, .162, .190, .680, .012),
                    sec(3.610, .130, .166, .640, .010), sec(3.665, .085, .125, .600, .010), sec(3.690, .050, .085, .575, .010)],
                   lambda b, _: "Midnight Dark" if b == 3 else "Midnight"))
    lower.add(loft([
        sec(wz - .06, .040, .05, wx, wy),
        sec(wz, .080, .088, wx, wy),
        sec(2.54, .088, .100, wx, wy + .005),
        sec(2.66, .110, .126, .834, -.004),
        sec(2.80, .126, .140, .82, .018)], SKIN))
    lower.add(loft([sec(2.800, .120, .132, .818, .018), sec(2.870, .146, .158, .812, .028), sec(ez, .144, .154, ex, ey), *cap(ELBOW, .144, True)], "Midnight"))
    # the sleeve is rolled up twice
    lower.add(strap(((2.690, .144, .158, .832, -.002, -.05), (2.835, .168, .182, .818, .020, -.05)), "Midnight Light"))
    lower.add(strap(((2.810, .160, .174, .820, .018, -.05), (2.885, .164, .178, .812, .028, -.05)), "Midnight Light"))
    hand_of(hand)


def watch(lower):
    """On the left wrist: an accent strap with a dark edge, and a dark, empty face."""
    x, y, z = WATCH
    lower.add(strap(((z - .100, .102, .114, x, y, 0), (z + .098, .108, .122, x, y + .006, 0)), "Ink"))
    lower.add(strap(((z - .080, .118, .128, x, y, 0), (z + .078, .123, .135, x, y + .006, 0)), PINK))
    face = lathe([(.100, -.04), (.100, .026), (.086, .042), (.072, .042), (.068, .030)], 8, axis="front", colors=["Gunmetal", "Gunmetal Light", "Gunmetal Light", "Ink"]).paint("Ink", "front")
    lower.add(place(face, WATCH + WATCH_WAY.normalized() * .118, WATCH_WAY))


def leg(upper, lower, foot):
    """The left leg. The right leg is its mirror image."""
    hx, hy, hz = HIP
    kx, ky, kz = KNEE
    ax, ay, az = ANKLE
    upper.add(loft([
        *cap(KNEE, .206, False),
        sec(kz, .206, .220, kx, ky),
        sec(1.290, .222, .240, .300, -.017, tilt=-.12),
        sec(1.365, .212, .230, .299, -.012, tilt=-.12),
        sec(1.600, .248, .270, .295, -.004),
        sec(1.840, .270, .292, .288, 0),
        sec(hz + .03, .250, .282, hx, hy),
        *cap((hx, hy, hz + .03), .235, True)], lambda b, _: "Canvas Dark" if b == 3 else "Canvas"))
    # a pocket on the thigh, with a flap
    upper.add(box((.12, .270, .270), at=(.535, .0, 1.615), color="Canvas Light", bevel=.018, rot=(0, 3, 0)))
    upper.add(box((.142, .296, .085), at=(.540, .0, 1.738), color="Canvas", rot=(0, 3, 0)))
    lower.add(loft([
        sec(.660, .150, .160, .328, .055),
        sec(.740, .196, .210, .326, .049),
        sec(.820, .206, .222, .322, .038, tilt=.08),
        sec(.890, .190, .204, .318, .026, tilt=.08),
        sec(1.020, .204, .220, .311, .005),
        sec(kz, .202, .216, kx, ky),
        *cap(KNEE, .202, True)], lambda b, _: "Canvas Dark" if b == 2 else "Canvas"))
    # turned up at the ankle
    lower.add(strap(((.575, .218, .234, .333, .062, 0), (.745, .226, .242, .327, .050, 0)), "Canvas Light"))
    lower.add(loft([*cap(ANKLE, .13, False), sec(az, .13, .135, ax, ay), sec(.70, .150, .160, .330, .058)], "Ink"))

    # a plain leather shoe, built straight ahead and then turned out a little
    shape = [loft([slab(y, w, lo, hi, c=.58) for y, w, lo, hi in (
        (-.360, .196, .06, .325), (-.22, .190, .06, .380), (-.08, .184, .06, .450), (.10, .184, .06, .46), (.27, .182, .06, .43), (.365, .152, .06, .37), (.402, .098, .07, .27))], "Leather")]
    shape.append(loft([slab(y, w, lo, hi, c=.62) for y, w, lo, hi in ((-.578, .100, .07, .200), (-.515, .168, .06, .272), (-.42, .208, .06, .318), (-.335, .212, .06, .340), (-.300, .175, .08, .312))], "Leather"))
    shape.append(loft([sec(.28, .184, .200, 0, ay + .02), sec(.42, .184, .200, 0, ay + .012), sec(.540, .180, .192, 0, ay + .004), sec(.585, .162, .172, 0, ay)], "Leather"))
    shape.append(loft([slab(y, w, 0, h, c=.28) for y, w, h in ((-.594, .112, .100), (-.530, .186, .105), (-.40, .228, .105), (-.20, .214, .100), (.02, .202, .100), (.28, .204, .105), (.385, .166, .105), (.420, .108, .100))], "Ink"))
    for y, z, w in ((-.375, .325, .230), (-.295, .354, .245), (-.215, .388, .255), (-.135, .424, .255)):                         # laces, and the end of them wound around the ankle
        shape.append(box((w, .064, .062), at=(0, y, z), color=PINK, rot=(24, 0, 0)))
    shape.append(strap(((.415, .204, .219, 0, ay + .010, .04), (.525, .200, .214, 0, ay + .004, .04)), PINK))
    foot.add(Group(*shape).move(ax, 0, 0).spin(6, "Z", (ax, ay, 0)))


def build(m):
    head(m.body("Head"))
    upper_torso(m.body("UpperTorso"))
    lower_torso(m.body("LowerTorso"))
    for side in ("Left", "Right"):
        for names, make in ((("UpperArm", "LowerArm", "Hand"), arm), (("UpperLeg", "LowerLeg", "Foot"), leg)):
            limb = [m.body(side + n) for n in names]
            make(*limb)
            if side == "Left" and make is arm:
                watch(limb[1])
            if side == "Right":
                for part in limb:
                    part.mirror("X")


run(MODEL, build)
