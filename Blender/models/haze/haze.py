"""haze: a calm cooling technician in a soft hoodie and work vest, with a round bun, headphones and a kettle tank."""
import math

import numpy as np
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Matrix, Vector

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

SKIN, LIGHT, SHADE = "Skin Pale", "Skin Pale Light", "Skin Pale Dark"
HAIR, HAIR_L, HAIR_D = "Hair Blonde", "Hair Blonde Light", "Hair Blonde Dark"

TORSO = ("UpperTorso", "LowerTorso")
LEGS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperLeg", "LowerLeg", "Foot"))
ARMS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperArm", "LowerArm", "Hand"))

MODEL = Model(
    name="haze",
    kind="agent",
    size=(2.0, 1.2, 5.15),
    max_triangles=10000,
    colors=["Pine", "Plum", "Graphite", "Ink", "Leather", "Gunmetal", "Mist", "Skin Pale", "Hair Blonde", "Haze", "Cream"],
    request="Blender/requests/002-haze.md",
    origin="custom",
    export="fbx",
    rig=Rig(root=ROOT, waist=WAIST, neck=NECK, shoulder=SHOULDER, elbow=ELBOW, wrist=WRIST, hip=HIP, knee=KNEE, ankle=ANKLE),
    like="surge",
    head_turn=40,
    grip=(0.705, -0.03, 2.165),
    limits=[
        Limit("Head with hair and headphones", ("Head",), width=1.2, depth=1.25, high=5.15),
        Limit("Torso without arms, tank and hood", TORSO, width=1.5, depth=1.05, without=("tank", "hood")),
        Limit("Torso with hood, without tank", TORSO, width=1.5, depth=1.15, without=("tank",)),
        Limit("Tank", ("UpperTorso",), width=0.9, back=0.555, only=("tank",)),
        Limit("Hips and both legs with boots", ("LowerTorso", *LEGS), width=1.35, depth=1.05),
        Limit("Whole body with arms and hands", ("Head", *TORSO, *ARMS, *LEGS), width=2.0),
    ],
    closeups=[
        Closeup("left hand, from the front and inside", at=(0.76, -0.05, 2.22), size=0.8, view=(-0.55, -1, 0.15)),
        Closeup("right hand, from outside", at=(-0.78, -0.05, 2.25), size=0.8, view=(-1, -0.7, 0.2)),
        Closeup("left arm from outside: hose, sleeve, cuff, nozzle", at=(0.85, 0.0, 3.02), size=1.6, view=(1, -0.35, 0.15)),
        Closeup("left forearm and hand, as in first person", at=(0.85, -0.02, 2.62), size=1.1, view=(0.25, 0.8, 1)),
        Closeup("chest with vest and reflector", at=(0, -0.3, 3.2), size=1.7, view=(-0.35, -1, 0.15)),
        Closeup("back with kettle tank", at=(0, 0.35, 3.15), size=1.7, view=(0.5, 1, 0.35)),
        Closeup("belt on the right, canisters", at=(-0.28, -0.3, 2.35), size=1.1, view=(-0.6, -1, 0.2)),
        Closeup("belt on the left, gloves", at=(0.30, -0.3, 2.30), size=1.1, view=(0.5, -1, 0.2)),
        Closeup("free left ear with the cup behind it", at=(0.42, 0.12, 4.45), size=1.15, view=(1, -0.15, 0.1)),
        Closeup("covered right ear", at=(-0.42, 0.05, 4.45), size=1.15, view=(-1, -0.45, 0.1)),
        Closeup("socks and boots", at=(0.2, -0.05, 0.42), size=1.5, view=(0.8, -1, 0.3)),
        Closeup("boots and socks from behind", at=(0, 0.2, 0.5), size=1.6, view=(-0.4, 1, 0.3)),
    ],
    known_problems=[
        "Haze covers about 7% of the visible surface, below the target of 10% to 15%. Socks, canisters and tank are Gunmetal with one narrow band, and a wider hose or band would spoil the shapes.",
        "Close up, under about 3 studs, the side of the cheek and the jaw still show a few facets that lie almost in one plane. From 6 studs they are barely visible.",
    ],
    rounds=12,
    notes=[
        "Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.",
        "Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.",
        "Tip of the Coolant nozzle, on the left lower arm: about (0.912, -0.14, 2.435) in Blender, on the front and outside of the wrist, pointing down along the arm.",
        "Opening of the kettle spout, on the upper torso, for a puff of steam: about (-0.392, 0.415, 3.39) in Blender, pointing up and to her right.",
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
    """A thick patch that follows a surface, such as a pocket or an eyebrow. rows: lists of (x, z) of the same length."""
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


# --- the head --------------------------------------------------------------------

EYE = Vector((0.188, -0.226, 4.430))     # the middle of the left eyeball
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
    "under": (-0.15, 0.20, 2.0, [(0, 4.06, 0), (.022, 4.06, 0), (.048, 4.06, 0), (.075, 4.06, 0), (.10, 4.065, 0), (.125, 4.07, 0), (.147, 4.075, 0), (.168, 4.08, 0), (.187, 4.09, 0)], 4.10, 4.14),
    "jaw": (-0.392, 0.374, 1.9, [(0, 3.998, 0), (.043, 3.998, 0), (.086, 4.002, 0), (.131, 4.014, 0), (.178, 4.034, 0), (.227, 4.062, 0), (.276, 4.096, 0), (.320, 4.134, 0), (.354, 4.176, 0)], 4.19, 4.17),
    "chin": (-0.418, 0.392, 2.0, [(0, 4.058, .020), (.046, 4.058, .020), (.092, 4.063, .014), (.141, 4.070, .010), (.194, 4.088, .012), (.244, 4.106, 0), (.295, 4.136, 0), (.339, 4.170, 0), (.372, 4.205, 0)], 4.235, 4.22),
    "dip": (-0.425, 0.408, 2.05, [(0, 4.100, 0), (.046, 4.100, 0), (.090, 4.104, 0), (.142, 4.118, 0), (.198, 4.136, 0), (.254, 4.158, .003), (.308, 4.184, .003), (.354, 4.214, 0), (.388, 4.245, 0)], 4.27, 4.265),
    "lip_low": (-0.442, 0.418, 2.15, [(0, 4.116, .012), (.042, 4.117, .012), (.084, 4.134, .005), (.127, 4.171, 0), (.198, 4.178, 0), (.256, 4.196, 0), (.311, 4.218, 0), (.358, 4.243, 0), (.394, 4.27, 0)], 4.295, 4.30),
    "lip_in": (-0.447, 0.422, 2.2, [(0, 4.167, .021), (.044, 4.167, .019), (.084, 4.171, .010), (.130, 4.187, 0), (.212, 4.196, .006), (.258, 4.222, .003), (.315, 4.240, .004), (.360, 4.266, 0), (.397, 4.29, 0)], 4.315, 4.33),
    "lip_up": (-0.447, 0.425, 2.2, [(0, 4.182, .017), (.044, 4.182, .016), (.084, 4.184, .009), (.128, 4.190, 0), (.202, 4.222, .006), (.260, 4.24, .006), (.315, 4.26, 0), (.363, 4.282, 0), (.400, 4.305, 0)], 4.33, 4.35),
    "lip_top": (-0.447, 0.428, 2.25, [(0, 4.216, .011), (.032, 4.225, .012), (.081, 4.212, .005), (.129, 4.200, 0), (.204, 4.24, .010), (.262, 4.26, .010), (.318, 4.278, .003), (.366, 4.298, 0), (.404, 4.32, 0)], 4.35, 4.38),
    "nose_low": (-0.450, 0.433, 2.35, [(0, 4.274, .012), (.030, 4.274, .010), (.068, 4.278, .014), (.134, 4.298, .012), (.200, 4.288, .013), (.264, 4.300, .019), (.322, 4.314, .013), (.374, 4.33, .002), (.411, 4.35, 0)], 4.38, 4.42),
    "nose_tip": (-0.452, 0.436, 2.5, [(0, 4.322, .078), (.036, 4.319, .071), (.070, 4.310, .028), (.124, 4.324, .006), (.206, 4.314, .020), (.262, 4.350, .021), (.324, 4.348, .020), (.376, 4.372, .002), (.415, 4.39, 0)], 4.41, 4.47),
    "nose_mid": (-0.452, 0.436, 2.6, [(0, 4.366, .060), (.029, 4.366, .055), (.062, 4.358, .016), (.116, 4.368, -.008), (.192, 4.364, .002), (.264, 4.373, .010), (.326, 4.392, .008), (.380, 4.41, 0), (.418, 4.425, 0)], 4.445, 4.52),
    "eye_low": (-0.452, 0.434, 2.7, [(0, 4.404, .046), (.026, 4.404, .041), ("lid", .098, 4.416, .013), ("lid", .140, 4.400, .015), ("lid", .190, 4.394, .016), ("lid", .241, 4.399, .015), ("lid", .286, 4.418, .024), (.382, 4.44, 0), (.418, 4.455, 0)], 4.47, 4.57),
    "eye_mid": (-0.452, 0.433, 2.7, [(0, 4.437, .038), (.026, 4.437, .034), ("lid", .088, 4.430, .027), ("lid", .140, 4.435, .012), ("lid", .190, 4.435, .012), ("lid", .241, 4.435, .012), ("lid", .307, 4.444, .014), (.383, 4.47, 0), (.418, 4.49, 0)], 4.505, 4.62),
    "eye_top": (-0.453, 0.432, 2.7, [(0, 4.475, .028), (.027, 4.475, .024), ("lid", .097, 4.453, .016), ("lid", .141, 4.470, .020), ("lid", .192, 4.475, .021), ("lid", .244, 4.472, .020), ("lid", .301, 4.459, .016), (.383, 4.50, 0), (.417, 4.52, 0)], 4.535, 4.67),
    "lash": (-0.453, 0.431, 2.7, [(0, 4.50, .022), (.028, 4.50, .018), ("lid", .088, 4.460, .019), ("lid", .136, 4.489, .028), ("lid", .192, 4.496, .029), ("lid", .252, 4.494, .028), ("lid", .322, 4.480, .020), (.383, 4.525, 0), (.416, 4.545, 0)], 4.56, 4.70),
    "crease": (-0.454, 0.430, 2.7, [(0, 4.532, .016), (.030, 4.532, .013), (.080, 4.520, -.034), ("lid", .134, 4.535, .030), ("lid", .196, 4.541, .030), ("lid", .258, 4.537, .030), (.322, 4.523, -.008), (.384, 4.545, 0), (.416, 4.565, 0)], 4.585, 4.73),
    "fold": (-0.454, 0.429, 2.7, [(0, 4.546, .014), (.031, 4.546, .011), (.076, 4.534, -.018), (.131, 4.552, -.022), (.198, 4.558, -.018), (.264, 4.554, -.012), (.330, 4.539, -.004), (.385, 4.555, 0), (.415, 4.575, 0)], 4.595, 4.745),
    "brow": (-0.455, 0.428, 2.6, [(0, 4.586, .010), (.035, 4.586, .010), (.086, 4.586, .002), (.142, 4.594, .002), (.205, 4.600, .002), (.268, 4.597, .003), (.330, 4.587, .002), (.385, 4.60, 0), (.414, 4.615, 0)], 4.635, 4.77),
    "brow_top": (-0.452, 0.424, 2.5, [(0, 4.645, 0), (.042, 4.645, 0), (.092, 4.647, 0), (.148, 4.649, 0), (.21, 4.651, 0), (.272, 4.651, 0), (.332, 4.645, 0), (.381, 4.640, 0), (.410, 4.640, 0)], 4.65, 4.79),
    "forehead": (-0.392, 0.408, 2.4, [(0, 4.752, 0), (.045, 4.753, 0), (.095, 4.754, 0), (.15, 4.752, 0), (.21, 4.743, .006), (.27, 4.724, .018), (.325, 4.697, .025), (.368, 4.675, .012), (.398, 4.670, 0)], 4.69, 4.815),
    "top": (-0.330, 0.34, 2.2, [(0, 4.795, 0), (.045, 4.795, 0), (.09, 4.795, 0), (.14, 4.795, 0), (.19, 4.792, 0), (.24, 4.787, 0), (.285, 4.780, 0), (.31, 4.775, 0), (.33, 4.775, 0)], 4.785, 4.82),
    "crown": (-0.2, 0.22, 2.0, [(0, 4.825, 0), (.03, 4.825, 0), (.06, 4.825, 0), (.09, 4.825, 0), (.12, 4.825, 0), (.15, 4.825, 0), (.175, 4.825, 0), (.195, 4.825, 0), (.21, 4.825, 0)], 4.825, 4.825),
}
NAMES = list(ROWS)
# Which points stay. Pale skin needs a few large planes: chin, jaw, front and side of the cheek, cheekbone, temple, forehead
MOUTH = dict.fromkeys(("lip_low", "lip_up", "lip_top"), "lip_in")
CHEEK = {**MOUTH, "nose_low": "nose_tip", "nose_mid": "nose_tip", "brow": "brow_top"}
SIDE = {**CHEEK, "chin": "jaw", "dip": "jaw", "eye_low": "eye_mid", "eye_top": "eye_mid", "lash": "eye_mid", "crease": "brow_top", "fold": "brow_top"}


def kept(name, c):
    """The point that takes the place of point c in this row. c counts from the middle of the face to the back of the head."""
    low = NAMES.index(name) <= NAMES.index("nose_mid")
    if c < 2:
        return ({"dip": "chin", "eye_top": "eye_mid", "lash": "crease", "fold": "crease", "brow": "brow_top"}.get(name, name),
                0 if name in ("under", "jaw", "chin", "dip") else c)
    if c == 2:
        return {"dip": "chin", "brow": "brow_top"}.get(name, name), c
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
        return {"eye_low": "eye_mid", "eye_top": "eye_mid", "lash": "crease", "fold": "crease", "brow": "brow_top"}.get(name, name), c
    return {**SIDE, "forehead": "forehead" if c < 10 else "top"}.get(name, name), c


COLS = 12                                # cells from the front to the back of one half

# The smile sits on her right: how far each point of a row goes up there, counted from the middle
SMILE = {"lip_low": (0, .002, .010, .026, .018, .008), "lip_in": (0, .002, .011, .036, .022, .010), "lip_up": (0, .002, .012, .037, .024, .011),
         "lip_top": (0, .002, .011, .035, .024, .011), "nose_low": (0, 0, .002, .010, .012, .008), "eye_low": (0, 0, 0, .002, .004, .003, 0), "nose_tip": (0, 0, 0, 0, .010, .008, .006, .004, .002)}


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
    first, last = at["lip_low"], at["fold"]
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
    """The whole head as one surface, with hollows for the eyes. The closed mouth is a dark strip between the lips."""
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
                    if not left:
                        up = SMILE.get(name, ())
                        z += up[c] if c < len(up) else 0
                        if c == 3 and name.startswith("lip"):
                            x += .013
                    y = (lid(x, z, out) if is_lid
                         else MID - (MID - front) * max(1 - (x / wide) ** p, 0) ** (1 / p) - out)
                else:
                    back = between(BACK, back_z)[0] if name not in ("under", "crown") else 0.2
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
        if name == "lip_in" and c < 3:
            return "Leather"
        if name == "eye_top" and 2 <= c < 6:
            return "Leather"
        if name == "crease" and 2 <= c < 6:
            return SHADE
        return SKIN

    faces, colors, holes = [], [], {}
    for r in range(len(NAMES) - 1):
        for i in range(n):
            f, c = ((r, i), (r, (i + 1) % n), (r + 1, (i + 1) % n), (r + 1, i)), half(i)
            if r in (at["eye_low"], at["eye_mid"]) and 2 <= c < 6:
                holes.setdefault("left" if i < COLS else "right", []).append(f)
            else:
                f = tuple(dict.fromkeys(same.get(v, v) for v in f))
                if len(f) > 2:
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
        for f in cells:
            for v in f:
                pts[name, v] = pts[v] + Vector((0, 0.09, 0))
        edges = [(f[k], f[(k + 1) % 4]) for f in cells for k in range(4)]
        for a, b in edges:
            if (b, a) not in edges:
                faces.append((a, b, (name, b), (name, a)))
                colors.append(SHADE)
        for f in cells:
            faces.append(tuple((name, v) for v in f))
            colors.append(SHADE)
    last = len(NAMES) - 1
    faces += [tuple(dict.fromkeys(same[0, i] for i in reversed(range(n)))), tuple((last, i) for i in range(n))]
    colors += [SHADE, HAIR]
    used = sorted({v for f in faces for v in f}, key=repr)
    index = {v: i for i, v in enumerate(used)}
    return raw([pts[v] for v in used], [tuple(index[v] for v in f) for f in faces], colors)


def eyes(p):
    h = lambda r: math.sqrt(EYE_R ** 2 - r * r)
    iris, pupil = 0.066, 0.030
    for s in (1, -1):
        ball = lathe([(0.10, 0.02), (0.150, h(0.150)), (0.112, h(0.112)), (iris, h(iris)), (pupil, h(pupil))], 12, axis="front",
                     colors=["Cream Light", "Cream Light", "Cream Light", "Ink"])
        ball.paint("Ink", "front").paint("Gunmetal", lambda c, n: c.y < -h(iris + 0.002) and c.z < -0.008 and n.y > -0.999)
        p.add(ball.move(EYE.x * s, EYE.y, EYE.z))
        # one light facet, on the same side in both eyes
        p.add(lathe([(0.0175, -0.05), (0.0175, 0.0)], 6, "Cream Light", axis="front",
                    at=(EYE.x * s + 0.024, EYE.y - EYE_R - 0.007, EYE.z + 0.016)))


def wrinkle(face, a, b, bend, deep=0.075):
    """A fine line on the skin from a to b, both (x, z): a wedge that rises out of it and thins out at both ends."""
    a, b = Vector((a[0], 0, a[1])), Vector((b[0], 0, b[1]))
    out = (surface(face, ((a.x + b.x) / 2, -2, (a.z + b.z) / 2), (0, 1, 0))[1] + Vector((0, -0.6, 0))).normalized()
    side = out.cross(b - a).normalized()
    rings = []
    for t, rise in ((0, -.003), (.25, .0065), (.5, .0075), (.75, .005), (1, -.004)):
        at = a.lerp(b, t) + Vector((0, 0, bend * 4 * t * (1 - t)))
        q, wide = surface(face, (at.x, -2, at.z), (0, 1, 0))[0], (deep + rise) * 0.55
        rings.append([q + out * rise, q - out * deep + side * wide, q - out * deep - side * wide])
    return loft(rings, SHADE)


def face_parts(p, face):
    # eyebrows: soft and relaxed. The one above the smile lies a touch higher
    line = [(.092, 4.600, .0125), (.142, 4.617, .0145), (.205, 4.631, .0135), (.268, 4.625, .0125), (.324, 4.601, .0132)]
    for s, up in ((1, 0), (-1, .007)):
        p.add(sheet(face, [[(x * s, z - h + up) for x, z, h in line], [(x * s, z + h + up) for x, z, h in line]], 0.030, HAIR_D, 0.06))
    # three fine lines beside each eye
    for s in (1, -1):
        for (x0, z0), (x1, z1), bend in (((.338, 4.466), (.388, 4.490), -.003), ((.341, 4.443), (.394, 4.446), -.002), ((.336, 4.421), (.384, 4.400), .003)):
            p.add(wrinkle(face, (x0 * s, z0), (x1 * s, z1), bend))
    # the free ear, on her left. The other one lies under the headphones
    ear = prism([(-.045, -.05), (-.028, -.105), (.018, -.125), (.052, -.09), (.095, .005), (.105, .07), (.07, .118), (.0, .115), (-.045, .06)],
                0.085, "X", color=SKIN, bevel=0.016, edge=LIGHT)
    ear.panel("right", 0.022, 0.028, SHADE, SHADE)
    p.add(ear.spin(-24, "Z").spin(-6, "X").move(0.437, 0.065, 4.415))
    # the neck leans forward
    p.add(loft([sec(3.76, 0.13, 0.13, 0, 0.03), sec(3.88, 0.168, 0.168, 0, 0.02), sec(4.02, 0.166, 0.174, 0, -0.002),
                sec(4.20, 0.17, 0.18, 0, -0.01)], [SKIN, SKIN, SHADE]))


# --- hair and headphones ---
# The hair lies on a rounded shape around the skull. Every strand runs over it, from the hairline straight to the bun
CENTER = Vector((0, 0.02, 4.45))
HAIR_SIZE = dict(side=0.452, front=0.49, back=0.455, up=0.44, down=0.36, power=2.6)
BUN = Vector((0, 0.420, 0.500)).normalized()


def on_hair(d, lift=0.0):
    """The point of the hair in direction d from the middle of the head."""
    k = HAIR_SIZE
    d = d.normalized()
    size = (k["side"], k["front"] if d.y < 0 else k["back"], k["up"] if d.z > 0 else k["down"])
    r = sum((abs(a) / b) ** k["power"] for a, b in zip(d, size)) ** (-1 / k["power"])
    return CENTER + d * (r + lift)


def turn(a, b, t):
    """The direction a part t of the way from a to b."""
    return a.normalized().slerp(b.normalized(), t)


def ribbon(points, ups, wide, high, color, lean=0.0):
    """A strand of hair with a ridge: points on its path, the direction away from the head there, half widths and heights.
    lean: how much its one edge lies higher than the other, so strands overlap."""
    rings = []
    for i, (p, u) in enumerate(zip(points, ups)):
        d = (points[min(i + 1, len(points) - 1)] - points[max(i - 1, 0)]).normalized()
        s = d.cross(u).normalized()
        n = s.cross(d)
        w, h = wide[i], high[i]
        rings.append([p + s * w + n * (-.014 + lean), p + s * w * .40 + n * (h + lean), p - s * w * .45 + n * h * .85, p - s * w - n * (.014 + lean),
                      p - n * .055])
    return loft(rings, color)


# where the hair begins, on her left side: from the middle of the forehead, past the temple and the ear, to the neck
HAIRLINE = [(0, -.40, 4.762), (.12, -.395, 4.766), (.235, -.355, 4.738), (.325, -.285, 4.690), (.385, -.19, 4.575), (.425, -.08, 4.450),
            (.430, .06, 4.545), (.412, .18, 4.425), (.325, .295, 4.330), (.195, .352, 4.222), (0, .375, 4.160)]


def around_bun(d):
    """How a direction lies as seen from the bun: the side it is on (0 in front, pi in the neck) and how far away."""
    front = Vector((0, -BUN.z, BUN.y))
    return math.atan2(abs(d.x), d.dot(front)), BUN.angle(d)


EDGE = [around_bun(Vector(q) - CENTER) for q in HAIRLINE]


def under_hair(q):
    """Whether a point of the head lies behind the hairline. There the skull has the color of the hair."""
    side, far = around_bun(q - CENTER)
    return far < between([(max(a, 0), b) for a, b in EDGE], side)[0]


def strand(way, wide, high, color, lift=0.0, lean=0.0, bands=7, soft=False):
    """A lock that starts thin in the hairline and runs over the head to the bun. way: points it passes on the way.
    soft: it begins flat, sunk into the hair under it, and only gets thicker further back."""
    q = [Vector(p) - CENTER for p in way] + [BUN * 0.5]
    q = [q[0] * 2 - q[1], *q, q[-1] * 2 - q[-2]]
    spans = len(way)
    points, ups, ws, hs = [], [], [], []
    for i in range(bands + 1):
        t = 0.95 * i / bands
        k = min(int(t * spans), spans - 1)
        u, (a, b, c, d) = t * spans - k, q[k:k + 4]
        d = 0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3)
        grow = min(t / (0.46 if soft else 0.22), 1)
        full = grow * grow * (3 - 2 * grow) if soft else math.sin(grow * math.pi / 2)
        over = .014 * max(t - .45, 0) / .5 if color == HAIR_L else 0          # near the bun the light strands lie on top
        points.append(on_hair(d, lift + over + .012 * math.sin(math.pi * t) - (1 - (full if soft else grow)) * ((.029 if soft else .034) + lift)))
        ups.append(d.normalized())
        ws.append(wide * ((.34 + .66 * full) if soft else (.35 + .65 * full)) * (1 - 0.5 * max(t - .4, 0) / .6))
        hs.append(high * ((.56 + .44 * full) if soft else (.35 + .65 * grow)) * (1 - 0.3 * max(t - .4, 0) / .6))
    return ribbon(points, ups, ws, hs, color, lean)


def hair(p):
    # the mass under the strands
    line = [Vector(q) - CENTER for q in HAIRLINE]
    line += [Vector((-q.x, q.y, q.z)) for q in line[-2:0:-1]]
    rings = [[on_hair(turn(q, BUN, t), lift) for q in line] for t, lift in ((0, -.030), (.10, .003), (.28, .006), (.50, .004), (.70, .002), (.90, .002))]
    p.add(loft(rings, lambda _, side: HAIR if side < 5 or side > 14 else HAIR_D))
    # from the neck and from behind the ears, up to the bun
    for way, w, h, c, lift in (
            (((.425, -.085, 4.450),), .070, .032, HAIR, .000), (((-.425, -.085, 4.450),), .070, .032, HAIR, .000),
            (((.432, .070, 4.540),), .076, .034, HAIR_L, .021), (((-.430, .080, 4.500),), .080, .036, HAIR, .001),
            (((.402, .195, 4.390),), .086, .036, HAIR, .000), (((-.398, .200, 4.375),), .086, .034, HAIR, .003),
            (((.275, .320, 4.280),), .086, .034, HAIR_L, .012), (((-.262, .326, 4.248),), .086, .038, HAIR_L, .012),
            (((.125, .362, 4.185),), .080, .038, HAIR, .000), (((-.085, .372, 4.142),), .084, .032, HAIR_D, .004),
            # from the forehead and the temples: parted above her left eye, a little to both sides and then back to the bun
            (((.135, -.395, 4.758), (.165, -.150, 4.87)), .070, .033, HAIR, .014), (((.075, -.400, 4.752), (.030, -.160, 4.88)), .115, .032, HAIR, .002),
            (((.235, -.360, 4.738), (.275, -.110, 4.84)), .118, .032, HAIR, .000), (((-.045, -.405, 4.760), (-.090, -.150, 4.88)), .086, .030, HAIR_L, .018),
            (((.325, -.290, 4.690), (.365, -.040, 4.76)), .084, .030, HAIR_L, .017), (((-.165, -.385, 4.748), (-.215, -.120, 4.86)), .125, .032, HAIR_L, .003),
            (((.390, -.185, 4.590), (.420, .020, 4.64)), .100, .032, HAIR, .003), (((-.275, -.335, 4.720), (-.322, -.070, 4.80)), .078, .030, HAIR, .015),
            (((-.350, -.260, 4.650), (-.395, -.010, 4.71)), .116, .032, HAIR, .001), (((-.402, -.160, 4.560), (-.425, .030, 4.62)), .074, .031, HAIR, .014)):
        front = len(way) > 1
        p.add(strand(way, w, h, c, lift, (.010 if front else .007) * (1 if way[0][0] > 0 else -1), 7 if front else 5, front))
    # one loose strand at each temple, in front of the ear, thinner towards its end
    for s, path in ((1, [(.362, -.245, 4.690), (.414, -.238, 4.61), (.440, -.212, 4.51), (.444, -.180, 4.40), (.426, -.172, 4.30), (.396, -.180, 4.215)]),
                    (-1, [(.362, -.255, 4.690), (.410, -.254, 4.60), (.436, -.232, 4.49), (.437, -.204, 4.38), (.414, -.200, 4.275), (.380, -.215, 4.185)])):
        pts = [Vector((x * s, y, z)) for x, y, z in path]
        rings = []
        for i, (q, k) in enumerate(zip(pts, (.7, .95, 1, .92, .76, .54))):
            d = (pts[min(i + 1, 5)] - pts[max(i - 1, 0)]).normalized()
            wide = d.cross(Vector((s, -.55, 0))).normalized()
            n = wide.cross(d)
            rings.append([q + wide * .031 * k, q + n * .026 * k, q - wide * .031 * k, q - n * .034 * k])
        p.add(loft(rings, HAIR_L))
    # the bun: four thick strands wound into a ball, with a tie around its foot
    a = BUN.orthogonal().normalized()
    b = BUN.cross(a)
    r = 0.212
    middle = on_hair(BUN, 0.145)
    rings = []
    for k, (h, w) in enumerate(((-.80, .62), (-.45, .92), (-.05, 1.02), (.38, .94), (.72, .70), (.93, .34))):
        ring = []
        for i in range(12):
            t = 2 * math.pi * i / 12 + k * 0.50
            ring.append(middle + BUN * (r * h) + (a * math.cos(t) + b * math.sin(t)) * r * w * (0.87, 1.05, 1.03)[i % 3])
        rings.append(ring)
    bun = loft(rings, lambda _, side: HAIR_D if side % 3 == 2 else (HAIR, HAIR_L)[side // 3 % 2])
    p.add(bun.move(0, 0, 5.149 - bun.bounds()[1].z))
    tie = lathe([(.120, -.054), (.208, -.054), (.242, .002), (.212, .064), (.120, .064)], 12, "Haze", ring=True)
    p.add(tie.transform(Matrix.Translation(on_hair(BUN, 0.044)) @ Vector((0, 0, 1)).rotation_difference(BUN).to_matrix().to_4x4()))


def headphones(p):
    # the band lies over the hair, from the cup on her right ear to the one behind her left ear
    k = HAIR_SIZE["power"]
    rings = []
    count = 11
    for i in range(count):
        t = i / (count - 1)
        a = math.radians(177 - 174 * t)
        y = 0.055 + 0.03 * t + 0.20 * max(t - 0.45, 0) ** 1.4 / 0.55 ** 1.4
        s = (1 - (abs(y - CENTER.y) / HAIR_SIZE["back"]) ** k) ** (1 / k)
        cx, cz = (math.copysign(abs(q) ** (2 / k), q) for q in (math.cos(a), math.sin(a)))
        out = Vector((math.cos(a), 0, math.sin(a)))
        at = Vector((cx * (HAIR_SIZE["side"] * s + .058), y, CENTER.z + cz * (HAIR_SIZE["up"] * s + .058)))
        rings.append([at + Vector((0, dy, 0)) + out * dr for dy, dr in ((-.056, -.024), (-.050, .024), (.050, .024), (.056, -.024))])
    p.add(loft(rings, "Ink"))
    for at, facing in (((-.428, .060, 4.415), (-1, -.04, .03)), ((.372, .300, 4.400), (.80, .60, .02))):
        cup = lathe([(.150, -.02), (.194, .008), (.194, .026), (.191, .034), (.191, .116), (.138, .168)], 12, axis="front",
                    colors=["Ink", "Ink", "Haze", "Haze", "Haze"])
        cup.panel("front", 0.036, 0.022, "Haze", "Haze")
        p.add(place(cup, at, facing))


def head(p):
    face = face_surface()
    p.add(face)
    eyes(p)
    face_parts(p, face)
    hair(p)
    headphones(p)


# --- the body --------------------------------------------------------------------

# the hoodie: height, half width, half depth, front to back, how far the middle of the front sticks out, how much lower the front lies.
# It slopes down from the neck and blouses out over a gathered hem
HOODIE = [(2.475, .480, .312, .02, .01, 0), (2.562, .492, .318, .02, .015, 0), (2.625, .635, .355, .004, .045, 0),
          (2.725, .680, .372, -.002, .055, 0), (2.88, .600, .350, .002, .045, 0), (3.10, .532, .335, .0, .035, 0), (3.30, .535, .325, .0, .03, 0),
          (3.50, .570, .290, .01, .02, 0), (3.60, .490, .245, .015, .01, .14), (3.69, .26, .18, .025, .005, .28)]


def hood():
    """The hood lies behind the neck as a full pouch with a thick rolled rim, and comes around to meet low on the chest."""
    # (distance from the neck, height) of the outline, in front, at the side and at the back
    shape = [((.40, 3.34), (.44, 3.55), (.38, 3.46)), ((.455, 3.40), (.500, 3.69), (.545, 3.56)), ((.460, 3.47), (.474, 3.83), (.535, 3.715)),
             ((.432, 3.52), (.418, 3.925), (.475, 3.808)), ((.372, 3.52), (.352, 3.915), (.405, 3.806)), ((.17, 3.52), (.135, 3.70), (.135, 3.70))]
    rings, count = [], 13
    for i in range(count):
        a = math.radians(6 + 348 * i / (count - 1))
        c = math.cos(a)
        ring = []
        for k, (f, s, b) in enumerate(shape):
            r, z = (q + (g - h) / 2 * c + ((g + h) / 2 - q) * c * c for g, q, h in zip(f, s, b))
            if k in (1, 2) and i % 3 == 1:        # the cloth falls in a few soft folds
                r, z = r - .020, z - .012
            ring.append(Vector((r * math.sin(a), .03 - r * c, z)))
        rings.append(ring)
    return loft(rings, lambda _, side: ("Pine", "Pine", "Pine Light", "Pine Light", "Haze", "Pine")[side])


def upper_torso(p):
    hoodie = loft([sec(z, w, d, 0, y, front=f, back=.01, tilt=t) for z, w, d, y, f, t in HOODIE],
                  lambda b, _: "Pine Dark" if b < 1 else "Pine")
    p.add(hoodie)
    p.add(box((1.35, 0.20, 0.17), at=(0, 0.01, SHOULDER[2] - 0.04), color="Pine"))                  # the arms turn around this
    p.add(loft([sec(3.60, 0.155, 0.155, 0, 0.015), sec(3.93, 0.145, 0.145, 0, 0.02)], SKIN))
    p.add(sheet(hoodie, [[(-.25, 2.640), (0, 2.635), (.25, 2.640)], [(-.265, 2.775), (0, 2.775), (.265, 2.775)], [(-.12, 2.985), (0, 2.99), (.12, 2.985)]], .022, "Pine Light"))

    # the open vest: one solid shape with a notch in front that the hoodie sticks out of
    rings = []
    for z, half in ((2.905, .200), (3.10, .172), (3.30, .172), (3.50, .225), (3.60, .280)):
        w, d, y, f, t = between(HOODIE, z)
        w, d = w + (.028 if z < 3 else .044), d + (.028 if z < 3 else .044)          # the hem lies close to the hoodie
        k = .5 * min(w, d)
        edge = -d - f * (1 - half / (w - k))
        side = [(half, edge), (w - k, -d), (w, -d + k), (w, d - k), (w - k, d)]
        outline = side + [(0, d + .01)] + [(-a, b) for a, b in reversed(side)] + [(-half + .01, edge + .11), (half - .01, edge + .11)]
        rings.append([Vector((a, y + b, z + b * t + max(z - 3.42, 0) * .28)) for a, b in outline])
    vest = loft(rings, lambda _, side: "Ink" if side in (10, 12) else "Graphite")
    p.add(vest)

    def on_vest(shape, x, z, up=(0, 0, 1)):
        q, n = surface(vest, (x, -2, z), (0, 1, 0))
        return p.add(place(shape, q, n, up))
    for s in (1, -1):                        # two large pockets
        on_vest(box((.27, .13, .225), at=(0, .02, 0), color="Gunmetal", bevel=.018, edge="Gunmetal Light"), .345 * s, 3.010)
        on_vest(box((.305, .13, .085), at=(0, -.002, .095), color="Gunmetal Light"), .345 * s, 3.010)
    # the reflector on her right
    on_vest(lathe([(.100, -.03), (.100, .028)], 10, axis="front", color="Mist Dark").paint("Mist", "front"), -.335, 3.290)
    on_vest(box((.082, .06, .082), at=(0, -.018, 0), color="Mist Light", rot=(0, 45, 0)), -.335, 3.290)
    on_vest(box((.042, .06, .09), at=(0, .015, 0), color="Ink"), -.335, 3.405)

    p.add(hood(), label="hood")
    for s in (1, -1):                        # drawstrings that lie on the chest
        line = [surface(hoodie, (x * s, -2, z), (0, 1, 0))[0] + Vector((0, -.012, 0)) for x, z in ((.090, 3.43), (.085, 3.31), (.080, 3.20 if s > 0 else 3.16))]
        p.add(pipe(line, .026, "Mist Light", 4))
        p.add(box((.055, .060, .075), at=line[-1], color="Mist Dark"))

    # --- the kettle on her back ---
    z0 = 2.915
    tank = [lathe([(.30, .25), (.405, .32), (.432, .385), (.432, .430), (.380, .490), (.235, .518)], 12, axis="back", at=(0, 0, z0),
                  colors=["Gunmetal", "Gunmetal", "Gunmetal Light", "Gunmetal Light", "Gunmetal"]).paint("Gunmetal", "back")]
    band = [(.436, .368), (.440, .440), (.388, .508), (.238, .538)]                                               # follows the round body
    tank.append(prism([(a, b) for a, b in band] + [(-a, b) for a, b in reversed(band)], .108, "Z", at=(0, 0, z0 + .052), color="Haze"))
    tank.append(lathe([(.165, 3.27), (.165, 3.350), (.115, 3.392)], 8, at=(0, .395, 0), color="Gunmetal Light"))   # lid and knob
    tank.append(lathe([(.034, 3.37), (.052, 3.455)], 6, "Ink", at=(0, .400, 0)))
    tank.append(rod([(-.25, .40, 3.160), (-.345, .41, 3.255), (-.392, .415, 3.390)], (.110, .084, .062), ["Gunmetal", "Gunmetal Light"], 6))
    tank.append(lathe([(.104, .47), (.104, .542)], 8, axis="back", at=(0, 0, z0 - .160), color="Ink").panel("back", .022, .012, "Cream", "Ink"))
    tank.append(box((.026, .05, .070), at=(.008, .531, z0 - .150), color="Ink", rot=(0, 38, 0)))
    p.add(*tank, label="tank")
    # the hose: from the tank over the left shoulder, until it goes into the sleeve
    p.add(pipe([(.20, .37, 3.09), (.33, .428, 3.225), (.475, .405, 3.40), (.550, .285, 3.575), (.580, .140, 3.670), (.612, .030, 3.655), (.640, .012, 3.56)], .070, "Haze", 5))
    p.add(place(lathe([(.092, -.05), (.092, .045)], 6, "Gunmetal Light", axis="front"), (.300, .435, 3.195), (.70, 0, .72), (0, 1, 0)))


def lower_torso(p):
    p.add(loft([
        sec(1.84, .13, .13, 0, 0),
        sec(1.92, .30, .18, 0, 0),
        sec(2.06, .435, .245, 0, .01),
        sec(2.20, .490, .305, 0, .015),
        sec(2.44, .43, .28, 0, .02),
        sec(2.68, .22, .15, 0, .02)], "Plum"))
    p.add(strap(((2.295, .492, .335, 0, .016, 0), (2.425, .482, .328, 0, .018, 0)), "Leather"))
    p.add(box((.15, .07, .14), at=(0, -.325, 2.36), color="Gunmetal Light"))
    p.add(box((.075, .05, .06), at=(0, -.350, 2.36), color="Ink"))
    # two round canisters of Vapor
    for x, y, lean in ((-.215, -.392, 3), (-.425, -.325, 8)):
        p.add(lathe([(.052, -.165), (.096, -.110), (.101, -.052), (.101, .042), (.048, .095), (.048, .135)], 8,
                    colors=["Gunmetal", "Gunmetal", "Haze", "Gunmetal Light", "Ink"]).rotate(0, lean, 0).move(x, y, 2.330))
    # a pair of work gloves, held against the belt by a loop
    for x, y, z, lean, turned, c in ((.415, -.262, 2.335, -5, 40, "Mist Dark"), (.232, -.352, 2.320, 6, 4, "Mist")):
        glove = [box((.150, .070, .150), at=(0, 0, -.065), color=c), box((.160, .085, .075), at=(0, 0, .090), color="Graphite"),
                 box((.044, .055, .110), at=(-.088, 0, -.075), color=c, rot=(0, 28, 0))]
        front = c == "Mist"                   # the other glove lies half behind it
        for fx, long in ((-.057, .105), (-.019, .135), (.019, .125), (.057, .095)) if front else ((-.052, .110), (0, .135), (.052, .100)):
            glove.append(box((.032 if front else .046, .056, long + .04), at=(fx, .002, -.120 - long / 2), color=c))
        glove.append(box((.180, .125, .055), at=(0, .010, .035), color="Leather"))
        p.add(Group(*glove).rotate(0, lean, turned).move(x, y, z))


def hand_of(hand):
    """A bare left hand, closed around a bar that runs from front to back."""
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


SLEEVE_TOP = [(3.40, .166, .190, .722, .020), (3.51, .158, .186, .684, .012), (3.59, .128, .164, .643, .010), (3.645, .090, .130, .603, .010), (3.675, .050, .085, .575, .010)]


def left_arm(upper, lower, hand):
    """The sleeve is pushed up to the elbow. The hose runs along the outside in pieces that end where the arm turns."""
    ex, ey, ez = ELBOW
    wx, wy, wz = WRIST
    upper.add(loft([*cap(ELBOW, .122, False), sec(ez, .122, .127, ex, ey), sec(3.10, .126, .136, .79, .036)], SKIN))
    rows = [(3.005, .125, .135, .797, .038, -.35), (3.018, .166, .180, .795, .038, -.35), (3.095, .182, .200, .786, .036, -.24), (3.140, .156, .174, .780, .035, -.10),
            (3.255, .184, .204, .760, .028, .06)]
    upper.add(loft([sec(z, w, d, x, y, tilt=t) for z, w, d, x, y, t in rows] + [sec(*row) for row in SLEEVE_TOP],
                   lambda b, _: "Pine Light" if b in (0, 1) else "Pine"))
    upper.add(pipe([(.700, .010, 3.420), (.785, .012, 3.500), (.856, .014, 3.485), (.900, .018, 3.395), (.923, .026, 3.27), (.910, .033, 3.15), (.850, .038, 3.06)],
                   .071, "Haze", 6))
    upper.add(place(lathe([(.092, -.045), (.092, .036)], 6, "Gunmetal Light", axis="front"), (.822, .013, 3.502), (.88, 0, -.47), (0, 1, 0)))

    lower.add(loft([
        sec(wz - .06, .040, .05, wx, wy),
        sec(wz, .078, .086, wx, wy),
        sec(2.54, .086, .096, wx, wy + .005),
        sec(2.68, .112, .126, .832, 0),
        sec(2.80, .126, .140, .82, .02),
        sec(ez, .117, .123, ex, ey),
        *cap(ELBOW, .117, True)], SKIN))
    # a round joint in the hose, right on the axis of the elbow, so it stays closed however far the arm bends
    lower.add(lathe([(.070, .88), (.070, .955), (.048, .985)], 8, axis="right", at=(0, ey, ez), colors=["Gunmetal", "Gunmetal Light"]))
    lower.add(pipe([(.920, ey, ez), (.934, -.010, 2.875), (.942, -.092, 2.795), (.902, -.140, 2.70), (.903, -.146, 2.62), (.911, -.141, 2.56)], .060, "Haze", 6))
    lower.add(strap(((2.490, .118, .132, wx, wy + .006, -.06), (2.625, .128, .144, wx - .002, wy + .012, -.06)), "Graphite"))
    lower.add(lathe([(.028, 2.435), (.036, 2.470), (.058, 2.495), (.072, 2.540), (.072, 2.625)], 8, at=(.912, -.140, 0),
                    colors=["Ink", "Gunmetal", "Gunmetal", "Gunmetal Light"]))
    hand_of(hand)


def right_arm(upper, lower, hand):
    """A long, loose sleeve down to the wrist. Built on the left and mirrored afterwards."""
    ex, ey, ez = ELBOW
    wx, wy, wz = WRIST
    upper.add(loft([*cap(ELBOW, .152, False), sec(ez, .152, .164, ex, ey), sec(3.07, .160, .176, .788, .038, tilt=-.15),
                    sec(3.175, .200, .222, .768, .033, tilt=-.10), sec(3.30, .176, .196, .746, .025)] + [sec(*row) for row in SLEEVE_TOP], "Pine"))
    lower.add(loft([sec(wz - .06, .040, .05, wx, wy), sec(wz, .078, .086, wx, wy), sec(2.54, .086, .096, wx, wy + .005)], SKIN))
    lower.add(loft([sec(2.535, .100, .110, wx, wy + .004), sec(2.560, .140, .152, .838, -.020, tilt=.08), sec(2.650, .166, .184, .833, -.008, tilt=.12), sec(2.790, .150, .164, .822, .014),
                    sec(ez, .148, .160, ex, ey), *cap(ELBOW, .148, True)], "Pine"))
    lower.add(strap(((2.450, .108, .120, wx, wy, 0), (2.565, .114, .126, wx, wy + .004, 0)), "Pine Light"))
    hand_of(hand)


def leg(upper, lower, foot):
    """The left leg. The right leg is its mirror image."""
    hx, hy, hz = HIP
    kx, ky, kz = KNEE
    ax, ay, az = ANKLE
    upper.add(loft([
        *cap(KNEE, .214, False),
        sec(kz, .214, .228, kx, ky),
        sec(1.36, .236, .256, .302, -.012, tilt=-.10),
        sec(1.60, .286, .306, .302, -.002),
        sec(1.80, .292, .312, .298, 0),
        sec(hz + .03, .254, .284, hx, hy),
        *cap((hx, hy, hz + .03), .235, True)], "Plum"))
    upper.add(box((.12, .27, .28), at=(.562, .01, 1.63), color="Plum Light", bevel=.02))
    upper.add(box((.152, .295, .085), at=(.568, .01, 1.755), color="Plum Dark"))
    lower.add(loft([
        sec(.715, .140, .150, .328, .054),
        sec(.752, .206, .220, .326, .048),
        sec(.805, .262, .278, .323, .038),
        sec(.885, .288, .304, .319, .026),
        sec(.985, .270, .288, .314, .010),
        sec(1.080, .234, .250, .307, -.008),
        sec(kz, .210, .224, kx, ky),
        *cap(KNEE, .210, True)], "Plum"))
    lower.add(strap(((.700, .182, .196, .329, .055, 0), (.772, .190, .204, .326, .048, 0)), "Plum Dark"))
    # a thick sock, folded over the top of the boot
    lower.add(loft([*cap(ANKLE, .13, False), sec(az, .13, .135, ax, ay), sec(.60, .172, .186, ax, ay - .003), sec(.76, .172, .186, .330, .056)], "Gunmetal Light"))
    lower.add(loft([sec(.474, .170, .180, ax, ay), sec(.490, .216, .232, ax, ay), sec(.552, .228, .244, ax, ay - .002), sec(.611, .228, .244, ax, ay - .003),
                    sec(.688, .214, .230, ax, ay - .006), sec(.702, .165, .175, ax, ay - .006)],
                   ["Gunmetal", "Gunmetal", "Haze", "Gunmetal Light", "Gunmetal Light"]))

    # the boot is built straight ahead and then turned out a little
    shape = [loft([slab(y, w, lo, hi, c=.62) for y, w, lo, hi in (
        (-.350, .196, .06, .330), (-.22, .192, .06, .365), (-.10, .186, .06, .430), (.10, .186, .06, .43), (.27, .182, .06, .40), (.365, .150, .06, .34), (.405, .095, .07, .26))], "Leather")]
    shape.append(loft([slab(y, w, lo, hi, c=.70) for y, w, lo, hi in ((-.565, .095, .07, .200), (-.515, .165, .06, .270), (-.42, .208, .06, .325), (-.33, .214, .06, .345), (-.30, .175, .08, .310))], "Leather"))
    shape.append(loft([sec(.28, .186, .205, 0, ay + .02), sec(.42, .188, .206, 0, ay + .012), sec(.575, .172, .184, 0, ay)], "Leather"))
    shape.append(loft([slab(y, w, 0, h, c=.30) for y, w, h in ((-.578, .100, .095), (-.522, .180, .100), (-.40, .226, .100), (-.20, .212, .095), (.02, .200, .095), (.28, .200, .100), (.385, .160, .100), (.420, .105, .095))], "Ink"))
    for y, z, w in ((-.245, .372, .17), (-.170, .408, .165)):                                             # laces
        shape.append(box((w, .036, .040), at=(0, y, z), color="Ink", rot=(25, 0, 0)))
    foot.add(Group(*shape).move(ax, 0, 0).spin(6, "Z", (ax, ay, 0)))


def build(m):
    head(m.body("Head"))
    upper_torso(m.body("UpperTorso"))
    lower_torso(m.body("LowerTorso"))
    left_arm(*(m.body("Left" + n) for n in ("UpperArm", "LowerArm", "Hand")))
    limb = [m.body("Right" + n) for n in ("UpperArm", "LowerArm", "Hand")]
    right_arm(*limb)
    for side in ("Left", "Right"):
        parts = [m.body(side + n) for n in ("UpperLeg", "LowerLeg", "Foot")]
        leg(*parts)
        if side == "Right":
            limb += parts
    for part in limb:
        part.mirror("X")


run(MODEL, build)
