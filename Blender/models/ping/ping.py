"""ping: a cheerful radio technician with two puffs of coily hair, a scarf, and a radio with three rising bars on her back."""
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

SKIN, LIGHT, SHADE = "Skin Deep", "Skin Deep Light", "Skin Deep Dark"
HAIR, HAIR_L = "Hair Black", "Hair Black Light"

TORSO = ("UpperTorso", "LowerTorso")
LEGS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperLeg", "LowerLeg", "Foot"))
ARMS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperArm", "LowerArm", "Hand"))

MODEL = Model(
    name="ping",
    kind="agent",
    size=(2.0, 1.2, 5.15),
    max_triangles=10000,
    colors=["Rust", "Petrol", "Graphite", "Ink", "Leather", "Gunmetal", "Skin Deep", "Hair Black", "Cream", "Ping"],
    request="Blender/requests/018-ping-patch.md",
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
        Limit("Torso without arms, radio, scarf and straps", TORSO, width=1.5, depth=1.05, without=("back", "collar")),
        Limit("Torso with scarf and straps, without radio", TORSO, width=1.5, depth=1.15, without=("back",)),
        Limit("Radio", ("UpperTorso",), width=0.9, back=0.555, only=("back",)),
        Limit("Hips and both legs", ("LowerTorso", *LEGS), width=1.35, depth=1.05),
        Limit("Whole body", ("Head", *TORSO, *ARMS, *LEGS), width=2.0),
    ],
    closeups=[
        Closeup("left hand, from the front and inside", at=(0.76, -0.05, 2.22), size=0.8, view=(-0.55, -1, 0.15)),
        Closeup("right hand, from outside", at=(-0.78, -0.05, 2.25), size=0.8, view=(-1, -0.7, 0.2)),
        Closeup("left forearm and hand, as in first person", at=(0.85, -0.02, 2.62), size=1.1, view=(0.25, 0.8, 1)),
        Closeup("bracelet of glass beads", at=(0.84, -0.03, 2.52), size=0.55, view=(0.9, -0.8, 0.5)),
        Closeup("chest with scarf, badge and pockets", at=(0, -0.3, 3.2), size=1.7, view=(-0.35, -1, 0.15)),
        Closeup("badge with three rising bars", at=(-0.30, -0.35, 3.30), size=0.6, view=(-0.3, -1, 0.15)),
        Closeup("back with radio", at=(0, 0.35, 3.25), size=1.7, view=(0.5, 1, 0.35)),
        Closeup("shoulder with scarf and strap", at=(0.25, 0, 3.65), size=1.2, view=(0.7, -0.5, 0.9)),
        Closeup("the same shoulder from behind and above", at=(0.25, 0.1, 3.65), size=1.2, view=(0.55, 0.8, 0.9)),
        Closeup("belt on the right, scanner", at=(-0.28, -0.3, 2.35), size=1.1, view=(-0.6, -1, 0.2)),
        Closeup("belt on the left, blocks", at=(0.30, -0.3, 2.30), size=1.1, view=(0.5, -1, 0.2)),
        Closeup("puffs from behind and above", at=(0, 0.1, 4.75), size=1.5, view=(0.35, 1, 0.75)),
        Closeup("parting and headband from the front and above", at=(0, -0.1, 4.75), size=1.4, view=(-0.3, -1, 0.9)),
        Closeup("left ear with earring", at=(0.42, 0.05, 4.45), size=1.0, view=(1, -0.3, 0.1)),
        Closeup("right ear with earring", at=(-0.42, 0.05, 4.45), size=1.0, view=(-1, -0.3, 0.1)),
        Closeup("boots with laces", at=(0.2, -0.05, 0.42), size=1.5, view=(0.8, -1, 0.5)),
        Closeup("boots from behind", at=(0, 0.2, 0.5), size=1.6, view=(-0.4, 1, 0.3)),
    ],
    known_problems=[],
    rounds=8,
    notes=[
        "Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.",
        "Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.",
        "Radio: the tops of the three bars lie at x 0.366, 0 and -0.366, and z 3.290, 3.580 and 3.870.",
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


def hoop(rings, color):
    """A closed loop of cross-sections, such as a headband or a scarf. color: color(ring, side)."""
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


# --- the head --------------------------------------------------------------------

EYE = Vector((0.190, -0.226, 4.442))     # the middle of the left eyeball
EYE_R = 0.165
MID = 0.04                               # where the ears sit, front to back
BACK = [(4.02, 0.27), (4.20, 0.32), (4.30, 0.365), (4.42, 0.405), (4.55, 0.42), (4.66, 0.40), (4.74, 0.34), (4.80, 0.20)]


def lid(x, z, out):
    """The depth of an eyelid that lies around the eyeball."""
    r = EYE_R + out
    return EYE.y - math.sqrt(max(r * r - (x - EYE.x) ** 2 - (z - EYE.z) ** 2, 0.0))


# Every row runs from the middle of the face to the ear. (front, half width, roundness, points (x, z, forward), height at ear, at back)
# forward: studs in front of the round base shape. A lid is written as ("lid", x, z, out).
ROWS = {
    "under": (-0.15, 0.19, 2.0, [(0, 4.06, 0), (.02, 4.06, 0), (.045, 4.06, 0), (.07, 4.06, 0), (.095, 4.065, 0), (.12, 4.07, 0), (.14, 4.075, 0), (.16, 4.08, 0), (.178, 4.09, 0)], 4.10, 4.14),
    "jaw": (-0.400, 0.345, 1.85, [(0, 3.990, 0), (.040, 3.990, 0), (.080, 3.996, 0), (.124, 4.010, 0), (.170, 4.032, 0), (.218, 4.062, 0), (.264, 4.098, 0), (.302, 4.136, 0), (.330, 4.178, 0)], 4.20, 4.17),
    "chin": (-0.424, 0.368, 1.95, [(0, 4.040, .022), (.040, 4.040, .020), (.084, 4.046, .012), (.134, 4.060, .006), (.188, 4.084, .006), (.240, 4.110, .003), (.288, 4.142, 0), (.328, 4.174, 0), (.354, 4.212, 0)], 4.24, 4.22),
    "dip": (-0.428, 0.390, 2.0, [(0, 4.076, .000), (.050, 4.077, .000), (.100, 4.088, .002), (.142, 4.110, 0), (.196, 4.132, 0), (.250, 4.158, .003), (.302, 4.186, .003), (.342, 4.214, 0), (.374, 4.245, 0)], 4.27, 4.265),
    "lip_low": (-0.445, 0.408, 2.15, [(0, 4.090, .020), (.052, 4.093, .018), (.106, 4.122, .010), (.160, 4.206, .002), (.205, 4.178, .004), (.256, 4.196, .003), (.306, 4.218, 0), (.350, 4.243, 0), (.384, 4.27, 0)], 4.295, 4.30),
    "lip_in": (-0.448, 0.414, 2.2, [(0, 4.132, .030), (.050, 4.135, .028), (.104, 4.156, .016), (.162, 4.210, .002), (.214, 4.204, .008), (.260, 4.222, .006), (.312, 4.240, .004), (.358, 4.266, 0), (.392, 4.29, 0)], 4.315, 4.33),
    "lip_up": (-0.448, 0.418, 2.2, [(0, 4.198, .024), (.050, 4.200, .022), (.106, 4.207, .014), (.162, 4.212, .002), (.206, 4.222, .008), (.260, 4.24, .006), (.314, 4.26, 0), (.362, 4.282, 0), (.398, 4.305, 0)], 4.33, 4.35),
    "lip_top": (-0.448, 0.422, 2.25, [(0, 4.240, .020), (.036, 4.250, .021), (.100, 4.240, .012), (.164, 4.216, .002), (.208, 4.24, .010), (.262, 4.26, .010), (.316, 4.278, .003), (.364, 4.298, 0), (.402, 4.32, 0)], 4.35, 4.38),
    "nose_low": (-0.450, 0.428, 2.35, [(0, 4.280, .016), (.038, 4.280, .014), (.092, 4.282, .024), (.158, 4.304, .016), (.212, 4.292, .020), (.264, 4.302, .026), (.322, 4.316, .016), (.374, 4.33, .002), (.408, 4.35, 0)], 4.38, 4.42),
    "nose_tip": (-0.452, 0.436, 2.5, [(0, 4.322, .076), (.044, 4.318, .070), (.093, 4.312, .040), (.142, 4.330, .010), (.214, 4.322, .030), (.266, 4.352, .032), (.326, 4.350, .026), (.378, 4.372, .004), (.415, 4.39, 0)], 4.41, 4.47),
    "nose_mid": (-0.452, 0.438, 2.6, [(0, 4.364, .054), (.034, 4.364, .049), (.076, 4.360, .022), (.122, 4.372, -.004), (.192, 4.368, .006), (.264, 4.375, .014), (.326, 4.392, .010), (.380, 4.41, 0), (.418, 4.425, 0)], 4.445, 4.52),
    "eye_low": (-0.452, 0.436, 2.7, [(0, 4.404, .040), (.030, 4.404, .035), ("lid", .098, 4.422, .013), ("lid", .140, 4.401, .015), ("lid", .192, 4.393, .016), ("lid", .245, 4.400, .015), ("lid", .291, 4.424, .024), (.382, 4.445, 0), (.418, 4.46, 0)], 4.475, 4.57),
    "eye_mid": (-0.453, 0.435, 2.7, [(0, 4.443, .032), (.029, 4.443, .028), ("lid", .088, 4.438, .027), ("lid", .140, 4.448, .012), ("lid", .192, 4.448, .012), ("lid", .245, 4.448, .012), ("lid", .309, 4.462, .014), (.383, 4.475, 0), (.418, 4.495, 0)], 4.51, 4.61),
    "eye_top": (-0.454, 0.434, 2.7, [(0, 4.490, .024), (.030, 4.490, .020), ("lid", .096, 4.467, .015), ("lid", .141, 4.502, .018), ("lid", .194, 4.514, .019), ("lid", .249, 4.509, .018), ("lid", .304, 4.484, .015), (.383, 4.51, 0), (.417, 4.53, 0)], 4.54, 4.65),
    "lash": (-0.454, 0.433, 2.7, [(0, 4.515, .018), (.031, 4.515, .014), ("lid", .086, 4.477, .018), ("lid", .134, 4.521, .028), ("lid", .194, 4.537, .030), ("lid", .257, 4.532, .030), ("lid", .326, 4.508, .026), (.383, 4.535, 0), (.416, 4.555, 0)], 4.565, 4.68),
    "crease": (-0.455, 0.432, 2.7, [(0, 4.548, .012), (.034, 4.548, .009), (.080, 4.538, -.026), (.133, 4.556, -.016), (.198, 4.568, -.008), (.264, 4.562, -.004), (.332, 4.540, -.008), (.385, 4.56, 0), (.415, 4.58, 0)], 4.59, 4.71),
    "brow": (-0.455, 0.430, 2.6, [(0, 4.60, .008), (.035, 4.60, .008), (.086, 4.60, .002), (.142, 4.605, .002), (.205, 4.610, .002), (.268, 4.608, .003), (.330, 4.598, .002), (.385, 4.60, 0), (.414, 4.615, 0)], 4.635, 4.735),
    "brow_top": (-0.450, 0.426, 2.5, [(0, 4.664, .004), (.042, 4.664, .004), (.092, 4.666, .004), (.148, 4.668, .004), (.21, 4.670, .002), (.272, 4.668, 0), (.332, 4.656, 0), (.381, 4.645, 0), (.411, 4.640, 0)], 4.65, 4.75),
    "forehead": (-0.392, 0.408, 2.4, [(0, 4.752, 0), (.045, 4.753, 0), (.095, 4.754, 0), (.15, 4.750, 0), (.21, 4.738, .006), (.27, 4.718, .018), (.325, 4.692, .025), (.368, 4.672, .012), (.398, 4.668, 0)], 4.685, 4.765),
    "top": (-0.300, 0.31, 2.2, [(0, 4.780, 0), (.045, 4.780, 0), (.09, 4.780, 0), (.14, 4.780, 0), (.18, 4.778, 0), (.22, 4.774, 0), (.26, 4.768, 0), (.285, 4.762, 0), (.300, 4.760, 0)], 4.765, 4.78),
    "crown": (-0.18, 0.20, 2.0, [(0, 4.795, 0), (.03, 4.795, 0), (.06, 4.795, 0), (.09, 4.795, 0), (.115, 4.795, 0), (.14, 4.795, 0), (.16, 4.795, 0), (.175, 4.795, 0), (.19, 4.795, 0)], 4.795, 4.795),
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
TEETH = 0.044                            # how far the upper teeth come down
# The smile goes a touch further up on her left: how far each point of a row rises there, counted from the middle
SMILE = {"lip_low": (0, .002, .005, .010, .006, .003), "lip_in": (0, .002, .005, .011, .008, .004), "lip_up": (0, .001, .004, .011, .008, .004),
         "lip_top": (0, .001, .004, .011, .008, .004), "nose_low": (0, 0, .001, .004, .005, .003), "nose_tip": (0, 0, 0, .002, .004, .003)}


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
    """The whole head as one surface, with hollows for the eyes and the open smile. Also returns its points."""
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
        if name == "dip" and c < 2:
            return SHADE
        if name == "lip_low" and c < 3:
            return LIGHT
        if name == "lip_up" and c < 3:
            return SHADE
        if name in ("nose_tip", "nose_mid") and 4 <= c < 6:
            return LIGHT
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
        for f in cells:
            for v in f:
                pts[name, v] = pts[v] + (Vector((-pts[v].x * .25, 0.08, 0)) if name == "mouth" else Vector((0, 0.09, 0)))
        edges = [(f[k], f[(k + 1) % len(f)]) for f in cells for k in range(len(f))]
        for a, b in edges:
            if (b, a) not in edges:
                faces.append((a, b, (name, b), (name, a)))
                colors.append(HAIR if name == "mouth" else SHADE)
        for f in cells:
            faces.append(tuple((name, v) for v in f))
            colors.append(HAIR if name == "mouth" else SHADE)
    last = len(NAMES) - 1
    faces += [tuple(dict.fromkeys(same[0, i] for i in reversed(range(n)))), tuple((last, i) for i in range(n))]
    colors += [SHADE, HAIR]
    used = sorted({v for f in faces for v in f}, key=repr)
    index = {v: i for i, v in enumerate(used)}
    return raw([pts[v] for v in used], [tuple(index[v] for v in f) for f in faces], colors), pts, at


def eyes(p):
    h = lambda r: math.sqrt(EYE_R ** 2 - r * r)
    iris, pupil = 0.071, 0.033
    for s in (1, -1):
        ball = lathe([(0.10, 0.02), (0.150, h(0.150)), (0.112, h(0.112)), (iris, h(iris)), (pupil, h(pupil))], 12, axis="front",
                     colors=["Cream Light", "Cream Light", "Cream Light", "Ink"])
        ball.paint(HAIR, "front").paint("Gunmetal", lambda c, n: c.y < -h(iris + 0.002) and c.z < -0.012 and n.y > -0.999)
        p.add(ball.move(EYE.x * s, EYE.y, EYE.z))
        # one light facet, on the same side in both eyes
        p.add(lathe([(0.019, -0.05), (0.019, 0.0)], 6, "Cream Light", axis="front",
                    at=(EYE.x * s + 0.025, EYE.y - EYE_R - 0.007, EYE.z + 0.022)))


def brow(face, line):
    """An eyebrow that follows the skin from the nose to the temple. line: (x, height, half its width, how far it stands out)."""
    rings = []
    for x, z, h, out in line:
        (q0, n0), (q1, n1) = (surface(face, (x, -2, z + k), (0, 1, 0)) for k in (-h, h))
        n = (n0 + n1).normalized()
        rings.append([q0 + n * out, q1 + n * out, q1 - n * .06, q0 - n * .06])
    return loft(rings, HAIR)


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
    # raised, curved eyebrows
    line = [(.084, 4.646, .015, .020), (.140, 4.670, .019, .024), (.212, 4.686, .018, .024), (.280, 4.674, .0145, .018), (.334, 4.643, .0125, .012)]
    for s, up in ((1, .005), (-1, 0)):
        p.add(brow(face, [(x * s, z + up, h, out) for x, z, h, out in line]))
    # ears with a small round earring close to the lobe
    for s in (1, -1):
        ear = prism([(-.045, -.055), (-.024, -.108), (.020, -.120), (.052, -.085), (.092, .010), (.100, .070), (.066, .114), (.0, .110), (-.045, .055)],
                    0.085, "X", color=SKIN, bevel=0.016, edge=LIGHT)
        ear.panel("right", 0.022, 0.028, SHADE, SHADE)
        stud = lathe([(.032, -.03), (.040, .000), (.040, .012), (.026, .024)], 8, "Ping", axis="right", at=(.034, .002, -.094))
        ear = Group(ear, stud).spin(-24, "Z").spin(-6, "X").move(0.432, 0.065, 4.425)
        p.add(ear if s > 0 else ear.mirror("X"))
    # the neck leans forward
    p.add(loft([sec(3.76, 0.13, 0.13, 0, 0.03), sec(3.88, 0.160, 0.160, 0, 0.02), sec(4.02, 0.158, 0.168, 0, -0.002),
                sec(4.20, 0.165, 0.175, 0, -0.01)], [SKIN, SKIN, SHADE]))


# --- hair and headband ---
# The hair lies on a rounded shape around the skull. Each half is combed from the parting and the hairline to its own puff
CENTER = Vector((0, 0.02, 4.45))
HAIR_SIZE = dict(side=0.450, front=0.49, back=0.455, up=0.405, down=0.36, power=2.6)
PUFF = Vector((0.375, 0.135, 0.470)).normalized()
PUFF_R = 0.226
POLE = Vector((0, 0.25, 0.75)).normalized()


def on_hair(d, lift=0.0):
    """The point of the hair in direction d from the middle of the head."""
    k = HAIR_SIZE
    d = d.normalized()
    size = (k["side"], k["front"] if d.y < 0 else k["back"], k["up"] if d.z > 0 else k["down"])
    r = sum((abs(a) / b) ** k["power"] for a, b in zip(d, size)) ** (-1 / k["power"])
    return CENTER + d * (r + lift)


# where the hair begins, on her left side: from the middle of the forehead, past the temple and the ear, to the neck
HAIRLINE = [(.013, -.40, 4.768), (.12, -.395, 4.772), (.235, -.355, 4.748), (.325, -.285, 4.696), (.383, -.19, 4.600), (.420, -.10, 4.450),
            (.430, .045, 4.548), (.412, .18, 4.425), (.325, .295, 4.310), (.195, .352, 4.222), (.013, .375, 4.180)]
# the parting, from the neck over the head to the forehead
PARTING = [(.013, .44, 4.34), (.013, .45, 4.53), (.013, .38, 4.72), (.013, .20, 4.84), (.013, -.02, 4.86), (.013, -.20, 4.84), (.013, -.33, 4.80)]


def around_pole(d):
    """How a direction lies as seen from the top of the head: the side it is on (0 in front, pi in the neck) and how far away."""
    front = Vector((0, -POLE.z, POLE.y))
    return math.atan2(abs(d.x), d.dot(front)), POLE.angle(d)


EDGE = [around_pole(Vector(q) - CENTER) for q in HAIRLINE]


def under_hair(q):
    """Whether a point of the head lies behind the hairline. There the skull has the color of the hair."""
    side, far = around_pole(q - CENTER)
    return far < between([(max(a, 0), b) for a, b in EDGE], side)[0]


def puff(seed):
    """A full puff of coily hair: one round volume whose surface is broken up into soft clumps. The upper side of each clump is lighter."""
    ball = blob((2, 2, 2), detail=3)
    count, reach = 19, .50
    clumps = []
    for i in range(count):
        z = 1 - (2 * i + 1) / count
        a = i * 2.39996 + seed + 0.25 * math.sin(i * 5.3 + seed * 3)
        q = Vector((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z + 0.12 * math.sin(i * 3.7 + seed))).normalized()
        clumps.append((q, 1 + 0.06 * math.sin(i * 2.9 + seed * 5)))
    out = []
    for p in ball.v:
        d = p.normalized()
        out.append(d * PUFF_R * max(tall * (0.80 + 0.22 * max(1 - (d.angle(q) / reach) ** 2, 0)) for q, tall in clumps))
    ball.v = out
    ball.c = [HAIR_L if ball._normal(i).z > ball._center(i).normalized().z + .10 else HAIR for i in range(len(ball.f))]
    return ball


def hair(p):
    line = [Vector(q) - CENTER for q in HAIRLINE + PARTING]
    fine = []
    for a, b in zip(line, line[1:] + line[:1]):
        fine += [a, turn(a, b, .5) * ((a.length + b.length) / 2)]
    parted = len(HAIRLINE) * 2 - 2           # from here on the points lie along the parting
    rows = ((0, -.034, 0), (.07, .004, .3), (.22, .008, .25), (.42, .010, .6), (.62, .010, 1), (.80, .004, .6))
    rings = []
    for t, lift, rib in rows:
        ring = []
        for i, q in enumerate(fine):
            up = lift + rib * (.008 if i % 2 else -.006)
            if t == 0 and i >= parted:
                up = -.026
            v = on_hair(turn(q, PUFF, t), up)
            v.x = max(v.x, .012)
            ring.append(v)
        rings.append(ring)
    half = loft(rings, lambda _, side: HAIR_L if side // 2 % 3 == 1 else HAIR)
    p.add(half, half.copy().mirror("X"))
    # the scalp that shows in the parting
    way = [Vector((0, *q[1:])) - CENTER for q in [HAIRLINE[-1], *PARTING, HAIRLINE[0]]]
    scalp = []
    for d in way:
        q, n = on_hair(d, -.018), d.normalized()
        scalp.append([q + Vector((.022, 0, 0)), q + Vector((-.022, 0, 0)), q + Vector((-.022, 0, 0)) - n * .05, q + Vector((.022, 0, 0)) - n * .05])
    p.add(loft(scalp, SKIN))
    # the puffs, each with a tie around its foot
    for s in (1, -1):
        d = Vector((PUFF.x * s, PUFF.y, PUFF.z))
        ball = puff(.4 if s > 0 else 2.1)
        ball.move(*(on_hair(PUFF, .150) if s > 0 else on_hair(d, .150)))
        low, high = ball.bounds()
        ball.move(min(.596 - high.x, 0) if s > 0 else max(-.596 - low.x, 0), 0, 5.146 - high.z)
        p.add(ball)
        tie = lathe([(.11, -.05), (.176, -.05), (.188, .0), (.172, .030), (.11, .030)], 10, "Ink", ring=True)
        p.add(tie.transform(Matrix.Translation(on_hair(d, .020)) @ Vector((0, 0, 1)).rotation_difference(d).to_matrix().to_4x4()))


def turn(a, b, t):
    """The direction a part t of the way from a to b."""
    return a.normalized().slerp(b.normalized(), t)


def headband(p):
    """A band of cloth that lies on the hair: over the head in front of the puffs, behind the ears and around the back."""
    top, back = Vector((0, -.175, 4.85)), Vector((0, .44, 4.37))
    middle, along = (top + back) / 2, (top - back) / 2
    across = Vector((0, -along.z, along.y)).normalized()        # points to the front and up
    if across.y > 0:
        across = -across
    count, rings = 26, []
    for i in range(count):
        a = 2 * math.pi * i / count
        q = middle + along * math.cos(a) + Vector((.5 * math.sin(a), 0, 0))
        wide = .096
        rings.append([on_hair(q + across * wide * w - CENTER, lift) for w, lift in ((-1, -.04), (-1, .017), (-.93, .038), (0, .050), (.93, .038), (1, .017), (1, -.04))])
    # the band ends just above the hair in one even line. What fills the parting and the hollows under it has the color of the hair
    p.add(hoop(rings, lambda _, side: (HAIR, "Ping Dark", "Ping Dark", "Ping", "Ping", HAIR, HAIR)[side]))


def head(p):
    face, pts, at = face_surface()
    p.add(face)
    eyes(p)
    face_parts(p, face, pts, at)
    hair(p)
    headband(p)


# --- the body --------------------------------------------------------------------

# the shirt: height, half width, half depth, front to back, how far the middle of the front sticks out, how much lower the front lies
SHIRT = [(2.475, .440, .300, .02, .01, 0), (2.56, .455, .312, .02, .015, 0), (2.80, .468, .325, .008, .03, 0), (3.05, .488, .328, .0, .035, 0),
         (3.30, .520, .318, .0, .03, 0), (3.50, .555, .285, .01, .02, 0), (3.60, .480, .240, .015, .01, .14), (3.69, .26, .18, .025, .005, .28)]
# the jacket over it: height, half of the opening in front, how much wider than the shirt
JACKET = [(2.600, .250, .030), (2.618, .250, .086), (2.785, .228, .090), (2.803, .226, .050), (2.93, .212, .062), (3.10, .195, .048), (3.30, .182, .046),
          (3.50, .225, .044), (3.60, .230, .044), (3.68, .130, .036)]


def upper_torso(p):
    shirt = loft([sec(z, w, d, 0, y, front=f, back=.01, tilt=t) for z, w, d, y, f, t in SHIRT], "Graphite")
    p.add(shirt)
    p.add(sheet(shirt, [[(-w, z), (0, z), (w, z)] for z, w in ((2.485, .088), (2.80, .086), (3.05, .084), (3.40, .078))], .030, "Ink"))
    p.add(box((1.35, 0.20, 0.17), at=(0, 0.01, SHOULDER[2] - 0.04), color="Rust"))                  # the arms turn around this
    p.add(loft([sec(3.60, 0.150, 0.150, 0, 0.015), sec(3.93, 0.138, 0.138, 0, 0.02)], SKIN))

    # the open jacket: one solid shape with a notch in front that the shirt sticks out of
    rings = []
    for z, half, grow in JACKET:
        w, d, y, f, t = between(SHIRT, z)
        w, d = w + grow, d + grow
        k = .36 * min(w, d)
        half = min(half, w - k - .01)
        edge = -d - f * (1 - half / (w - k))
        side = [(half, edge), (w - k, -d), (w, -d + k), (w, d - k), (w - k, d)]
        outline = side + [(0, d + .01)] + [(-a, b) for a, b in reversed(side)] + [(-half + .01, edge + .11), (half - .01, edge + .11)]
        rings.append([Vector((a, y + b, z + b * t + max(z - 3.42, 0) * .28)) for a, b in outline])
    jacket = loft(rings, lambda band, side: "Rust Dark" if side in (10, 12) else "Rust Light" if band < 3 else "Rust")
    p.add(jacket)
    cloth = Together(shirt, jacket)

    for s in (1, -1):                        # two chest pockets with a flap
        x0, x1 = .232, .388
        p.add(sheet(jacket, [[(x0 * s, z), (x1 * s, z)] for z in (2.925, 3.115)], .038, "Rust Light"))
        p.add(sheet(jacket, [[((x0 - .012) * s, 3.075), ((x0 + x1) / 2 * s, 3.050), ((x1 + .012) * s, 3.075)],
                             [((x0 - .012) * s, 3.150), ((x0 + x1) / 2 * s, 3.150), ((x1 + .012) * s, 3.150)]], .064, "Rust Dark", .025))
    # the badge on her right: three bars that rise towards the middle of the chest
    q, n = surface(jacket, (-.286, -2, 3.285), (0, 1, 0))
    c = .028
    plate = prism([(-.088 + c, -.090), (.088 - c, -.090), (.088, -.090 + c), (.088, .090 - c), (.088 - c, .090), (-.088 + c, .090), (-.088, .090 - c), (-.088, -.090 + c)],
                  .06, color="Ink")
    bars = [box((.038, .05, tall), base=(x, -.028, -.066), color=color) for x, tall, color in
            ((-.052, .048, "Gunmetal Light"), (0, .090, "Gunmetal Light"), (.052, .132, "Ping"))]
    p.add(place(Group(plate, *bars), q, n))

    scarf(p, cloth)
    straps(p, jacket)
    radio(p)


def scarf(p, cloth):
    """Tied close around the neck, flat on the chest, with a point in front and a small one at the back."""
    # angle from the front: where the lower edge is looked for on the cloth (height at the neck, slope), height and distance of the rim
    rows = [(0, 3.225, 0, 3.740, .222), (16, 3.290, .15, 3.750, .224), (32, 3.380, .36, 3.780, .230), (47, 3.365, .72, 3.815, .234), (64, 3.375, 1, 3.855, .237), (86, 3.425, 1, 3.866, .222),
            (116, 3.420, 1, 3.852, .214), (148, 3.350, 1, 3.880, .238), (180, 3.285, 1, 3.895, .254)]
    axis, rings = .03, []
    for k, (a, look, slope, top, rim) in enumerate(rows + [(360 - a, *rest) for a, *rest in rows[-2:0:-1]]):
        d = Vector((math.sin(math.radians(a)), -math.cos(math.radians(a)), 0))
        away = (d + Vector((0, 0, slope))).normalized()
        side_ = 60 < min(a, 360 - a) < 120  # on the shoulder the cloth is nearly level: a shorter fold, or it tucks in under itself
        (q0, n0), (q1, n1) = (surface(cloth, Vector((0, axis, z)) + away * 2, -away) for z in (look, look + (.022 if side_ else .062)))
        out = lambda r, z: Vector((d.x * r, axis + d.y * r, z))
        mid = q1.lerp(out(rim, top), .5) + d * (.026 if min(a, 360 - a) > 100 else .018 if side_ else .056 if 30 < min(a, 360 - a) < 60 else .032 if k % 2 else .048) + Vector((0, 0, .010))
        rings.append([q0 - n0 * .05, q0 + n0 * .030, q1 + n1 * .036, q1 + n1 * (.050 if side_ else .060), mid, out(rim + .016, top), out(rim - .050, top - .014), out(.14, 3.66)])
    # between the shoulder and the back the folds are cut into triangles by hand, or the cloth comes through on one side
    n, m, f, tones = 8, len(rings), [], []
    for r in range(m):
        for i in range(n):
            a, b, c, d = r * n + i, r * n + (i + 1) % n, (r + 1) % m * n + (i + 1) % n, (r + 1) % m * n + i
            f += [(a, b, c), (a, c, d)] if r == 6 else [(a, b, d), (b, c, d)] if r == 9 else [(a, b, c, d)]
            tones += ["Ping" if i in (3, 4) else "Ping Dark"] * (2 if r in (6, 9) else 1)
    p.add(raw([q for ring in rings for q in ring], f, tones), label="collar")


def simpler(path, off):
    """Leaves out the points of a path (point, normal) that lie within off of the line without them."""
    a, b = path[0][0], path[-1][0]
    along = (b - a).normalized()
    far, k = max(((q - a - along * (q - a).dot(along)).length, k) for k, (q, _) in enumerate(path))
    return simpler(path[:k + 1], off)[:-1] + simpler(path[k:], off) if far > off else [path[0], path[-1]]


def straps(p, jacket):
    """Two leather straps, from the radio over the shoulders, down the chest and under the arms back to the radio."""
    def hit(start, toward):
        return surface(jacket, start, toward)
    # the cloth is felt every degree, and a point stays at each edge the strap crosses. First over the shoulder, then under the arm
    over = []
    for deg in range(18, 159):
        a = math.radians(deg)
        x = .345 + .065 * (1 - math.cos(a)) / 2
        over.append(hit((x, 2 * math.cos(a), 3.2 + 2 * math.sin(a)), (0, -math.cos(a), -math.sin(a))))
    under = []
    for deg in range(49, 141):
        a = math.radians(deg)
        z = between(((49, 3.325), (67, 3.11), (112, 2.975), (140, 2.95)), deg)[0]
        under.append(hit((2 * math.sin(a), -2 * math.cos(a), z), (-math.sin(a), math.cos(a), 0)))
    way = simpler(over, .013) + simpler(under, .016)[1:]
    rings = []
    for i, (q, n) in enumerate(way):
        before, after = ((way[k][0] - q).normalized() for k in (max(i - 1, 0), min(i + 1, len(way) - 1)))
        d = (after - before).normalized()
        near = [way[k][1] for k in (max(i - 1, 0), i, min(i + 1, len(way) - 1))]
        n = (near[0] + near[1] * 2 + near[2]).normalized()
        s = d.cross(n).normalized()
        n = s.cross(d)
        rings.append([q + s * .048 - n * .035, q + s * .044 + n * .034, q - s * .044 + n * .034, q - s * .048 - n * .035])
    strap_ = loft(rings, "Leather")
    p.add(strap_, strap_.copy().mirror("X"), label="collar")


def radio(p):
    """A flat radio with an Ink strip at the bottom and three bars like those of a phone: low on her left, high on her right."""
    c, half = .07, .410
    low, top = 2.855, 3.385
    # only the edges at the back are beveled: nobody sees the side against the jacket
    plate = loft([[Vector((x, y, z)) for x, z in ((-half + c, low + i), (half - c, low + i), (half - i, low + c), (half - i, top - c),
                                                  (half - c, top - i), (-half + c, top - i), (-half + i, top - c), (-half + i, low + c))]
                  for y, i in ((.305, 0), (.458, 0), (.480, .022))], lambda band, _: "Gunmetal Light" if band else "Gunmetal").paint("Gunmetal", "back")
    parts = [plate, box((2 * half + .044, .222, .085), at=(0, .3925, 2.965), color="Ink")]
    for x, high, cap_ in ((.366, 3.290, .180), (0, 3.580, .210), (-.366, 3.870, .300)):
        base = 3.045
        parts.append(box((.134, .175, high - cap_ - base + .04), base=(x, .455, base), color="Gunmetal Light"))
        parts.append(box((.152, .200, cap_), base=(x, .4535, high - cap_), color="Ping", bevel=.018))
    p.add(*parts, label="back")


def lower_torso(p):
    p.add(loft([
        sec(1.84, .13, .13, 0, 0),
        sec(1.92, .30, .18, 0, 0),
        sec(2.06, .425, .240, 0, .01),
        sec(2.20, .475, .300, 0, .015),
        sec(2.44, .43, .28, 0, .02),
        sec(2.68, .22, .15, 0, .02)], "Petrol"))
    belt = p.add(strap(((2.295, .485, .335, 0, .016, 0), (2.425, .475, .328, 0, .018, 0)), "Leather"))
    p.add(box((.16, .07, .145), at=(0, -.325, 2.36), color="Gunmetal Light"))
    p.add(box((.085, .05, .065), at=(0, -.350, 2.36), color="Ink"))
    # Pulse: a round, flat scanner on her right, held by a clip
    q, n = surface(belt, (-.285, -2, 2.36), (0, 1, 0))
    disc = lathe([(.118, -.045), (.150, -.015), (.150, .036), (.134, .062), (.066, .062), (.058, .036)], 12, axis="front",
                 colors=["Gunmetal", "Gunmetal", "Gunmetal Light", "Ping", "Ink"]).paint("Ink", lambda c, n: n.y < -.99 and math.hypot(c.x, c.z) < .02)
    p.add(place(Group(disc.move(0, -.040, -.055), box((.085, .09, .075), at=(0, -.030, .098), color="Leather")), q, (n.x - .25, n.y, 0)))
    # Jolt: two short, square blocks on her left
    for x, facing in ((.205, .06), (.390, .55)):
        q, n = surface(belt, (x, -2, 2.36), (0, 1, 0))
        a, b, c = .082, .098, .026
        block = prism([(-a + c, -b), (a - c, -b), (a, -b + c), (a, b - c), (a - c, b), (-a + c, b), (-a, b - c), (-a, -b + c)], .125, color="Gunmetal")
        band = box((2 * a + .044, .169, .100), color="Ping")
        p.add(place(Group(block, band).move(0, -.045, -.045), q, (facing, -1, 0)))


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
    """The left arm: a sleeve that is rolled up to just below the elbow, and a bare forearm. The right arm is its mirror image."""
    ex, ey, ez = ELBOW
    wx, wy, wz = WRIST
    upper.add(loft([*cap(ELBOW, .146, False), sec(ez, .146, .156, ex, ey), sec(3.16, .176, .196, .774, .034, tilt=-.10),
                    sec(3.29, .160, .182, .748, .026), sec(3.51, .160, .186, .684, .012), sec(3.59, .130, .164, .643, .010),
                    sec(3.645, .090, .130, .603, .010), sec(3.675, .050, .085, .575, .010)], "Rust"))
    lower.add(loft([sec(wz - .06, .040, .05, wx, wy), sec(wz, .076, .084, wx, wy), sec(2.74, .114, .127, .828, .007)], SKIN))
    lower.add(loft([sec(2.795, .120, .130, .824, .014), sec(2.86, .148, .160, .815, .026), sec(ez, .142, .152, ex, ey), *cap(ELBOW, .142, True)], "Rust"))
    # two rolls of the cuff, the lower one a little tighter
    lower.add(loft([sec(2.715, .120, .132, .829, .004, tilt=.10), sec(2.722, .156, .170, .829, .004, tilt=.10), sec(2.788, .172, .186, .824, .014, tilt=.10),
                    sec(2.796, .160, .174, .824, .015, tilt=.10), sec(2.806, .176, .190, .822, .017, tilt=.10), sec(2.856, .178, .192, .816, .025, tilt=.10),
                    sec(2.868, .130, .142, .814, .027, tilt=.10)], lambda b, _: "Rust Dark" if b in (0, 3) else "Rust Light"))
    hand_of(hand)


def bracelet(lower):
    """Round glass beads on the left wrist, each its own shape."""
    count, z = 12, 2.515
    around = [Vector((WRIST[0] + math.copysign(abs(math.cos(a)) ** .85, math.cos(a)) * .110, WRIST[1] + .004 + math.copysign(abs(math.sin(a)) ** .85, math.sin(a)) * .121, z))
              for a in (2 * math.pi * (i + .5) / count for i in range(count))]
    for i, q in enumerate(around):
        d = (around[(i + 1) % count] - around[i - 1]).normalized()
        long = min((around[(i + 1) % count] - q).length, (q - around[i - 1]).length) / 2 + .003
        bead = lathe([(.018, -long), (.040, -long * .42), (.040, long * .42), (.018, long)], 6, ("Ping", "Cream Light", "Ping", "Rust Light")[i % 4])
        lower.add(bead.transform(Matrix.Translation(q) @ Vector((0, 0, 1)).rotation_difference(d).to_matrix().to_4x4()))


def leg(upper, lower, foot):
    """The left leg. The right leg is its mirror image."""
    hx, hy, hz = HIP
    kx, ky, kz = KNEE
    ax, ay, az = ANKLE
    thigh = upper.add(loft([
        *cap(KNEE, .212, False),
        sec(kz, .212, .226, kx, ky),
        sec(1.34, .226, .246, .302, -.014, tilt=-.10),
        sec(1.60, .250, .276, .298, -.002),
        sec(1.80, .268, .296, .290, 0),
        sec(hz + .03, .250, .280, hx, hy),
        *cap((hx, hy, hz + .03), .235, True)], "Petrol"))
    # a pocket at the back
    upper.add(sheet(thigh, [[(.180, 1.765), (.270, 1.735), (.360, 1.765)], [(.172, 1.935), (.270, 1.935), (.368, 1.935)]], .026, "Petrol Dark", toward=(0, -1, 0)))
    # a pocket on the thigh
    upper.add(box((.12, .27, .29), at=(.522, .01, 1.62), color="Petrol Light", bevel=.022, rot=(0, 3, 0)))
    upper.add(box((.150, .300, .095), at=(.530, .01, 1.755), color="Petrol Dark", bevel=.018, rot=(0, 3, 0)))
    lower.add(loft([
        sec(.680, .150, .160, .333, .058),
        sec(.690, .226, .242, .333, .058),
        sec(.80, .222, .238, .328, .044),
        sec(.900, .232, .250, .322, .028),
        sec(.985, .214, .230, .315, .012),
        sec(1.080, .220, .234, .308, -.006),
        sec(kz, .208, .222, kx, ky),
        *cap(KNEE, .208, True)], "Petrol"))
    lower.add(strap(((.660, .248, .264, .333, .058, 0), (.770, .246, .262, .330, .050, 0)), "Petrol Dark"))
    # the shaft of the boot, with the laces wound around it once
    lower.add(loft([*cap(ANKLE, .150, False), sec(az, .150, .158, ax, ay), sec(.56, .176, .190, ax, ay), sec(.70, .180, .196, .332, .058)], "Leather"))
    lower.add(strap(((.556, .204, .220, ax, ay, 0), (.642, .208, .224, ax, ay - .002, 0)), "Ping"))

    # the boot is built straight ahead and then turned out a little
    shape = [loft([slab(y, w, lo, hi, c=.58) for y, w, lo, hi in (
        (-.350, .188, .07, .315), (-.25, .184, .07, .375), (-.12, .178, .07, .480), (.0, .178, .07, .545), (.20, .182, .07, .550), (.31, .172, .07, .520), (.385, .110, .08, .40))], "Leather")]
    shape.append(loft([slab(y, w, lo, hi, c=.70) for y, w, lo, hi in ((-.560, .100, .07, .200), (-.515, .165, .07, .275), (-.42, .206, .07, .325), (-.335, .212, .07, .345), (-.312, .175, .08, .315))], "Leather"))
    shape.append(loft([slab(y, w, 0, h, c=.30) for y, w, h in ((-.575, .105, .105), (-.522, .182, .112), (-.40, .226, .112), (-.20, .212, .105), (.02, .200, .105), (.28, .204, .112), (.375, .165, .112), (.415, .108, .105))], "Ink"))
    for y, z, w in ((-.300, .352, .205), (-.228, .392, .200), (-.156, .450, .196), (-.088, .508, .192)):                        # laces
        shape.append(box((w, .054, .054), at=(0, y, z), color="Ping", rot=(36, 0, 0)))
    foot.add(Group(*shape).move(ax, -.024, 0).spin(6, "Z", (ax, ay, 0)))


def build(m):
    head(m.body("Head"))
    upper_torso(m.body("UpperTorso"))
    lower_torso(m.body("LowerTorso"))
    for names, make in ((("UpperArm", "LowerArm", "Hand"), arm), (("UpperLeg", "LowerLeg", "Foot"), leg)):
        for side in ("Left", "Right"):
            limb = [m.body(side + n) for n in names]
            make(*limb)
            if side == "Right":
                for part in limb:
                    part.mirror("X")
            elif make is arm:
                bracelet(limb[1])


run(MODEL, build)
