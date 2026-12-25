"""surge: a young courier who can't stand still, in a short jacket, with jumper cables, a battery and spring boots."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Vector

from oc import *

# --- where the body turns, for the left side (+X) ---
ROOT = (0, 0, 2.15)
WAIST = (0, 0.02, 2.54)
NECK = (0, 0.02, 3.88)
SHOULDER = (0.67, 0.01, 3.55)
ELBOW = (0.805, 0.04, 2.95)
WRIST = (0.84, -0.03, 2.43)
HIP = (0.27, 0.0, 2.02)
KNEE = (0.30, -0.02, 1.17)
ANKLE = (0.335, 0.07, 0.50)

SKIN, LIGHT, SHADE = "Skin Brown", "Skin Brown Light", "Skin Brown Dark"
HAIR, FADE = "Hair Black", "Hair Black Light"

MODEL = Model(
    name="surge",
    kind="agent",
    size=(2.0, 1.2, 5.15),
    max_triangles=10000,
    colors=["Ink", "Graphite", "Leather", "Gunmetal", "Skin Brown", "Hair Black", "Surge", "Cream"],
    request="Blender/requests/001-style-test.md",
    origin="custom",
    export="fbx",
    rig=Rig(root=ROOT, waist=WAIST, neck=NECK, shoulder=SHOULDER, elbow=ELBOW, wrist=WRIST, hip=HIP, knee=KNEE, ankle=ANKLE),
    closeups=[
        Closeup("left hand, from the front and inside", at=(0.76, -0.05, 2.22), size=0.8, view=(-0.55, -1, 0.15)),
        Closeup("right hand, from outside", at=(-0.78, -0.05, 2.25), size=0.8, view=(-1, -0.7, 0.2)),
        Closeup("chest with cables and clamps", at=(0, -0.3, 3.2), size=1.7, view=(-0.35, -1, 0.15)),
        Closeup("back with battery", at=(0, 0.35, 3.3), size=1.7, view=(0.5, 1, 0.35)),
        Closeup("belt with flash canisters", at=(-0.12, -0.3, 2.38), size=1.1, view=(-0.4, -1, 0.2)),
        Closeup("rev meter on the left wrist", at=(0.85, -0.02, 2.56), size=0.7, view=(1, -0.6, 0.25)),
        Closeup("left boot with its spring", at=(0.36, 0.02, 0.42), size=1.35, view=(1, -0.6, 0.25)),
        Closeup("boots from behind", at=(0, 0.2, 0.5), size=1.6, view=(-0.4, 1, 0.3)),
    ],
    known_problems=[
        "At rest the body stands upright, as the skeleton needs. Leaning forward and restlessness have to come from the animation.",
        "At 100 studs the hair, goggles, cables, forearms and soles stay readable. The clamps, canisters and rev meter do not.",
    ],
    rounds=8,
    notes=[
        "Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.",
        "Right hand: the same at (-0.705, -0.03, 2.165).",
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
    """A thick patch that follows a surface, such as a pocket or a plaster. rows: lists of (x, z) of the same length."""
    d = Vector(toward)
    top, low = [], []
    for row in rows:
        for x, z in row:
            q, normal = surface(shape, Vector((x, 0, z)) - d * 2, d)
            away = (normal - d * 0.6).normalized()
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


# --- the head --------------------------------------------------------------------

EYE = Vector((0.188, -0.232, 4.457))     # the middle of the left eyeball
EYE_R = 0.165
MID = 0.04                               # where the ears sit, front to back
# height: half width, back, for the skull. Hair and strap follow the same shape
SKULL = [(4.00, 0.30, 0.30), (4.20, 0.352, 0.34), (4.30, 0.385, 0.385), (4.45, 0.412, 0.43), (4.60, 0.42, 0.45),
         (4.72, 0.415, 0.445), (4.81, 0.39, 0.42), (4.88, 0.32, 0.35), (4.93, 0.20, 0.23)]


def skull(z):
    z = min(max(z, SKULL[0][0]), SKULL[-1][0])
    for (z0, w0, b0), (z1, w1, b1) in zip(SKULL, SKULL[1:]):
        if z <= z1:
            t = (z - z0) / (z1 - z0)
            return w0 + (w1 - w0) * t, b0 + (b1 - b0) * t


HAIR_FROM, HAIR_LOW = 4.80, 0.78          # above this height the hair is pressed down to this share, so it ends at 5.15


def lid(x, z, out):
    """The depth of an eyelid that lies around the eyeball."""
    r = EYE_R + out
    return EYE.y - math.sqrt(max(r * r - (x - EYE.x) ** 2 - (z - EYE.z) ** 2, 0.0))


# Every row runs from the middle of the face to the ear. (front, half width, roundness, points (x, z, forward), height at ear, at back)
# forward: studs in front of the round base shape. A lid is written as ("lid", x, z, out).
ROWS = {
    "under": (-0.15, 0.19, 2.0, [(0, 4.06, 0), (.02, 4.06, 0), (.045, 4.06, 0), (.07, 4.06, 0), (.095, 4.065, 0), (.12, 4.07, 0), (.14, 4.075, 0), (.16, 4.08, 0), (.178, 4.09, 0)], 4.10, 4.14),
    "jaw": (-0.395, 0.345, 1.75, [(0, 3.995, 0), (.045, 3.995, 0), (.088, 4.0, 0), (.132, 4.014, 0), (.175, 4.036, 0), (.22, 4.064, 0), (.262, 4.096, 0), (.30, 4.13, 0), (.328, 4.17, 0)], 4.20, 4.17),
    "chin": (-0.43, 0.362, 1.85, [(0, 4.05, .015), (.048, 4.05, .015), (.092, 4.054, .006), (.138, 4.066, 0), (.186, 4.086, 0), (.236, 4.112, 0), (.282, 4.142, 0), (.32, 4.172, 0), (.348, 4.21, 0)], 4.24, 4.22),
    "dip": (-0.425, 0.378, 2.0, [(0, 4.104, 0), (.045, 4.104, 0), (.088, 4.108, 0), (.14, 4.122, 0), (.194, 4.14, 0), (.248, 4.162, 0), (.297, 4.188, 0), (.336, 4.215, 0), (.364, 4.245, 0)], 4.272, 4.265),
    "lip_low": (-0.445, 0.388, 2.1, [(0, 4.132, .006), (.042, 4.133, .006), (.086, 4.143, .002), (.142, 4.17, 0), (.198, 4.178, 0), (.253, 4.196, 0), (.302, 4.218, 0), (.343, 4.243, 0), (.372, 4.27, 0)], 4.295, 4.30),
    "lip_in": (-0.45, 0.392, 2.15, [(0, 4.166, .01), (.042, 4.167, .01), (.086, 4.174, .004), (.143, 4.192, 0), (.202, 4.205, .003), (.257, 4.222, .003), (.306, 4.243, 0), (.347, 4.266, 0), (.377, 4.29, 0)], 4.315, 4.33),
    "lip_up": (-0.45, 0.395, 2.2, [(0, 4.186, .014), (.042, 4.187, .014), (.086, 4.19, .008), (.143, 4.200, 0), (.204, 4.222, .006), (.259, 4.24, .006), (.308, 4.26, 0), (.35, 4.282, 0), (.38, 4.305, 0)], 4.33, 4.35),
    "lip_top": (-0.45, 0.398, 2.25, [(0, 4.210, .012), (.036, 4.216, .013), (.082, 4.210, .006), (.145, 4.212, 0), (.206, 4.24, .010), (.262, 4.26, .010), (.312, 4.278, .003), (.354, 4.298, 0), (.384, 4.32, 0)], 4.35, 4.38),
    "nose_low": (-0.452, 0.403, 2.4, [(0, 4.262, .012), (.032, 4.262, .010), (.074, 4.268, .002), (.122, 4.276, .002), (.196, 4.285, .012), (.258, 4.298, .014), (.312, 4.312, .006), (.358, 4.33, 0), (.39, 4.35, 0)], 4.38, 4.42),
    "nose_tip": (-0.455, 0.408, 2.6, [(0, 4.310, .100), (.036, 4.308, .092), (.076, 4.302, .03), (.116, 4.318, .002), (.188, 4.332, .010), (.256, 4.342, .016), (.314, 4.352, .010), (.362, 4.366, 0), (.395, 4.385, 0)], 4.41, 4.47),
    "nose_mid": (-0.455, 0.412, 2.8, [(0, 4.354, .088), (.030, 4.354, .083), (.062, 4.354, .02), (.112, 4.368, -.012), (.186, 4.366, -.004), (.258, 4.372, .004), (.32, 4.392, .004), (.366, 4.41, 0), (.398, 4.425, 0)], 4.445, 4.52),
    "eye_low": (-0.455, 0.414, 2.9, [(0, 4.405, .062), (.026, 4.405, .058), ("lid", .096, 4.424, .013), ("lid", .138, 4.404, .015), ("lid", .19, 4.397, .016), ("lid", .243, 4.404, .015), ("lid", .287, 4.428, .024), (.368, 4.445, 0), (.40, 4.46, 0)], 4.475, 4.57),
    "eye_mid": (-0.455, 0.417, 2.9, [(0, 4.447, .046), (.025, 4.447, .042), ("lid", .088, 4.443, .027), ("lid", .138, 4.455, .012), ("lid", .19, 4.455, .012), ("lid", .243, 4.455, .012), ("lid", .304, 4.462, .012), (.37, 4.48, 0), (.402, 4.50, 0)], 4.51, 4.62),
    "eye_top": (-0.458, 0.42, 2.9, [(0, 4.495, .032), (.026, 4.495, .028), ("lid", .096, 4.474, .015), ("lid", .141, 4.501, .018), ("lid", .194, 4.512, .019), ("lid", .248, 4.507, .018), ("lid", .300, 4.488, .014), (.372, 4.515, 0), (.405, 4.535, 0)], 4.545, 4.67),
    "lash": (-0.458, 0.42, 2.9, [(0, 4.52, .024), (.027, 4.52, .02), ("lid", .086, 4.484, .018), ("lid", .134, 4.517, .026), ("lid", .194, 4.533, .027), ("lid", .254, 4.527, .026), ("lid", .312, 4.505, .018), (.374, 4.54, 0), (.407, 4.56, 0)], 4.575, 4.71),
    "crease": (-0.46, 0.422, 2.8, [(0, 4.55, .018), (.03, 4.55, .015), (.074, 4.54, -.028), (.130, 4.552, -.018), (.196, 4.562, -.010), (.262, 4.556, -.004), (.322, 4.542, -.014), (.377, 4.566, 0), (.408, 4.585, 0)], 4.605, 4.745),
    "brow": (-0.462, 0.422, 2.7, [(0, 4.592, .012), (.035, 4.592, .012), (.085, 4.592, .000), (.142, 4.598, .000), (.205, 4.604, .001), (.268, 4.602, .002), (.328, 4.592, .001), (.377, 4.604, 0), (.409, 4.62, 0)], 4.64, 4.775),
    "brow_top": (-0.46, 0.421, 2.6, [(0, 4.65, 0), (.042, 4.65, 0), (.092, 4.652, 0), (.148, 4.654, 0), (.21, 4.656, 0), (.272, 4.656, 0), (.33, 4.654, 0), (.375, 4.66, 0), (.407, 4.67, 0)], 4.69, 4.80),
    "forehead": (-0.445, 0.415, 2.5, [(0, 4.72, 0), (.045, 4.72, 0), (.095, 4.72, 0), (.15, 4.72, 0), (.21, 4.72, 0), (.27, 4.72, 0), (.325, 4.72, 0), (.368, 4.722, 0), (.40, 4.73, 0)], 4.745, 4.83),
    "top": (-0.36, 0.36, 2.3, [(0, 4.82, 0), (.045, 4.82, 0), (.09, 4.82, 0), (.14, 4.82, 0), (.19, 4.82, 0), (.24, 4.82, 0), (.285, 4.82, 0), (.32, 4.82, 0), (.345, 4.825, 0)], 4.835, 4.86),
    "crown": (-0.2, 0.22, 2.0, [(0, 4.88, 0), (.03, 4.88, 0), (.06, 4.88, 0), (.09, 4.88, 0), (.12, 4.88, 0), (.15, 4.88, 0), (.175, 4.88, 0), (.195, 4.88, 0), (.21, 4.88, 0)], 4.88, 4.88),
}
NAMES = list(ROWS)
CHEEK = ("under", "jaw", "dip", "nose_low", "nose_tip")
KEYS = {4: (*CHEEK, *NAMES[NAMES.index("nose_mid"):]), 5: (*CHEEK, *NAMES[NAMES.index("nose_mid"):]),
        6: (*CHEEK[:4], *NAMES[NAMES.index("nose_mid"):]),
        7: (*CHEEK[:4], "nose_mid", "eye_mid", "crease", "brow_top", "forehead", "top", "crown"),
        8: ("under", "jaw", "nose_low", "eye_mid", "brow_top", "forehead", "top", "crown"),
        10: ("under", "jaw", "nose_low", "eye_mid", "brow_top", "top", "crown")}
COLS = 12                                # cells from the front to the back of one half


def uneven(name, c, x, z):
    """What is different on the left side: the grin pulls up there, and the lid under the raised eyebrow opens wider."""
    dx = dz = 0.0
    if name in ("lip_low", "lip_in", "lip_up", "lip_top", "nose_low"):
        up = {"lip_low": (.004, .008, .018, .030, .022, .010), "lip_in": (.000, .000, .010, .040, .028, .012),
              "lip_up": (.006, .012, .026, .046, .030, .014), "lip_top": (.006, .012, .026, .042, .030, .014),
              "nose_low": (0, 0, .006, .016, .020, .014)}[name]
        if c < 6:
            dz = up[c]
        if c == 3:
            dx = .014
    if name in ("eye_top", "lash", "crease") and 3 <= c <= 5:
        dz = .004
    return x + dx, z + dz


def face_surface():
    """The whole head as one surface, with hollows for the eyes and the mouth."""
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
                        x, z = uneven(name, c, x, z)
                    elif name in ("eye_top", "lash") and 3 <= c <= 5:
                        z -= .007
                    y = (lid(x, z, out) if is_lid
                         else MID - (MID - front) * max(1 - (x / wide) ** p, 0) ** (1 / p) - out)
                else:
                    back = skull(back_z)[1] if name not in ("under", "crown") else 0.2
                    x, y = {9: (wide, MID), 10: (wide * 0.94, MID + (back - MID) * 0.52), 11: (wide * 0.6, MID + (back - MID) * 0.87),
                            12: (0, back)}[c]
                    z = {9: ear_z, 10: ear_z + (back_z - ear_z) * 0.6, 11: back_z, 12: back_z}[c]
                i = c if left else (n - c) % n
                if left or c not in (0, COLS):
                    pts[r, i] = Vector((x if left else -x, y, z))
    at = {name: i for i, name in enumerate(NAMES)}
    # the corners of the mouth lie in the plane of the cheek
    for i in (3, n - 3):
        a, b = pts[at["dip"], i], pts[at["nose_low"], i]
        for r in range(at["lip_low"], at["nose_low"]):
            pts[r, i].y = a.y + (b.y - a.y) * (pts[r, i].z - a.z) / (b.z - a.z)
    # one calm plane between the bridge of the nose and the inner corner of the eye
    for near, i in ((1, 2), (n - 1, n - 2)):
        a, b, c = pts[at["eye_low"], near], pts[at["crease"], near], pts[at["eye_mid"], i]
        flat = (b - a).cross(c - a)
        for name in ("eye_low", "eye_top", "lash"):
            q = pts[at[name], i]
            q.y = a.y - (flat.x * (q.x - a.x) + flat.z * (q.z - a.z)) / flat.y
        q = pts[at["eye_mid"], near]
        q.y = a.y - (flat.x * (q.x - a.x) + flat.z * (q.z - a.z)) / flat.y
    # calm planes: beside the mouth and on the side of the head, only a few rows make a corner
    same = {}
    for c in range(COLS + 1):
        if c < 2:                            # beside the bridge of the nose
            keys = [r for r in range(len(NAMES)) if NAMES[r] not in ("eye_top", "lash")]
        elif c in (2, 3):
            continue
        else:
            keys = [at[k] for k in KEYS[max(k for k in KEYS if k <= c)]]
        for i in {c, (n - c) % n}:
            for low, high in zip(keys, keys[1:]):
                for r in range(low + 1, high):
                    if c == 4:
                        pts[r, i] = pts[low, i].lerp(pts[high, i], (r - low) / (high - low))
                    else:
                        same[r, i] = (low if r - low < high - r else high, i)
    half = lambda i: i if i < COLS else n - 1 - i           # the cell counted from the front, on either side

    def color(r, i):
        c, name = half(i), NAMES[r]
        if name == "under":
            return SHADE
        if name in ("nose_tip", "nose_mid", "eye_low", "eye_mid", "eye_top", "lash", "crease") and c == 0:
            return LIGHT
        if name == "nose_low" and c < 2:
            return SHADE
        if name == "lip_low" and c < 3:
            return LIGHT
        if name == "lip_up" and c < 3:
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
            elif r == at["lip_in"] and c < 3:
                holes.setdefault("mouth", []).append(f)
            else:
                f = tuple(dict.fromkeys(same.get(v, v) for v in f))
                if len(f) > 2:
                    faces.append(f)
                    colors.append(color(r, i))
    for name, cells in holes.items():
        deep = 0.05 if name == "mouth" else 0.09
        for f in cells:
            for v in f:
                pts[name, v] = pts[v] + Vector((0, deep, 0))
        edges = [(f[k], f[(k + 1) % 4]) for f in cells for k in range(4)]
        for a, b in edges:
            if (b, a) not in edges:
                faces.append((a, b, (name, b), (name, a)))
                colors.append(HAIR if name == "mouth" else SHADE)
        for f in cells:
            faces.append(tuple((name, v) for v in f))
            colors.append(HAIR)
    last = len(NAMES) - 1
    faces += [tuple((0, i) for i in reversed(range(n))), tuple((last, i) for i in range(n))]
    colors += [SHADE, HAIR]
    used = sorted({v for f in faces for v in f}, key=repr)
    index = {v: i for i, v in enumerate(used)}
    return raw([pts[v] for v in used], [tuple(index[v] for v in f) for f in faces], colors), pts, at


def eyes(p):
    h = lambda r: math.sqrt(EYE_R ** 2 - r * r)
    for s in (1, -1):
        ball = lathe([(0.10, 0.02), (0.150, h(0.150)), (0.112, h(0.112)), (0.060, h(0.060)), (0.030, h(0.030))], 12, axis="front",
                     at=(0, 0, 0), colors=["Cream Light", "Cream Light", "Cream Light", "Ink"])
        ball.paint("Hair Black", "front").paint("Graphite", lambda c, n: c.y < -h(0.062) and c.z < -0.012 and n.y > -0.999)
        p.add(ball.move(EYE.x * s, EYE.y, EYE.z))
        # one light facet, on the same side in both eyes
        p.add(lathe([(0.016, -0.04), (0.016, 0.0)], 6, "Cream Light", axis="front",
                    at=(EYE.x * s + 0.022, EYE.y - EYE_R - 0.008, EYE.z + 0.024)))


def face_parts(p, face, pts, at):
    # teeth: only visible where the grin opens
    n = 2 * COLS
    rows = []
    for i in (-3, -2, -1, 0, 1, 2, 3):
        a, b = pts[at["lip_in"], i % n], pts[at["lip_up"], i % n]
        x, y = a.x * (0.97 if abs(i) == 3 else 1), max(a.y, b.y) + 0.014
        rows.append([Vector((x, y, a.z - 0.012)), Vector((x, y, b.z + 0.012)), Vector((x, y + 0.03, b.z + 0.012)), Vector((x, y + 0.03, a.z - 0.012))])
    p.add(loft(rows, "Cream Light"))
    # eyebrows: thick, and the left one is raised
    for s, line in ((1, [(.070, 4.612, .024), (.135, 4.645, .029), (.215, 4.678, .027), (.290, 4.668, .020), (.348, 4.630, .011)]),
                    (-1, [(.066, 4.588, .024), (.135, 4.606, .029), (.215, 4.620, .027), (.290, 4.612, .020), (.348, 4.586, .011)])):
        p.add(sheet(face, [[(x * s, z - h) for x, z, h in line], [(x * s, z + h) for x, z, h in line]], 0.030, HAIR, 0.04))
    # a plaster across the nose
    xs = (-.102, -.062, -.030, .030, .062, .102)
    p.add(sheet(face, [[(x, 4.350 + x * 0.12 + dz) for x in xs] for dz in (0, .056)], 0.020, "Cream", 0.04))
    # ears
    for s in (1, -1):
        ear = prism([(-.045, -.06), (-.02, -.115), (.025, -.13), (.055, -.09), (.10, .01), (.108, .08), (.07, .13), (.0, .125), (-.045, .06)],
                    0.085, "X", color=SKIN, bevel=0.016, edge=LIGHT)
        ear.panel("right", 0.022, 0.028, SHADE, SHADE)
        ear.spin(-22, "Z").spin(-6, "X").move(0.425, 0.075, 4.425)
        p.add(ear if s > 0 else ear.mirror("X"))
    # the neck leans forward
    p.add(loft([sec(3.76, 0.13, 0.13, 0, 0.03), sec(3.88, 0.172, 0.172, 0, 0.02), sec(4.02, 0.17, 0.175, 0, -0.005),
                sec(4.20, 0.17, 0.18, 0, -0.01)], [SKIN, SKIN, SHADE]))


def head(p):
    face, pts, at = face_surface()
    p.add(face)
    eyes(p)
    face_parts(p, face, pts, at)
    first = len(p.shells)
    hair(p)
    for shell in p.shells[first:]:           # lower the top without changing the style, so nothing is above the hitbox
        for v in shell.v:
            v.z = min(v.z, HAIR_FROM + (v.z - HAIR_FROM) * HAIR_LOW)
    goggles(p, face)


def around(z, start, grow, points=9):
    """Points on the skull from its right side around the back to the left, beginning at y = start."""
    w, back = skull(z)
    out = []
    end = max(MID + 0.2, start + 0.05)
    side = [start, (start + end) / 2, end]
    for y in side:
        t = (MID - y) / (MID + 0.45) if y < MID else (y - MID) / (back - MID)
        out.append((w * max(1 - abs(t) ** 2.5, 0) ** (1 / 2.5), y))
    out.append((w * 0.6, MID + (back - MID) * 0.87))
    grown = [(x + grow * (0.6 if i == 3 else 1), y + (grow * 0.8 if i == 3 else 0)) for i, (x, y) in enumerate(out)]
    return [Vector((x, y, z)) for x, y in grown] + [Vector((0, back + grow, z))] + [Vector((-x, y, z)) for x, y in reversed(grown)]


def lock(path, wide, thick, tint=1.0, bands=9, color=HAIR, root=0.75):
    """One thick lock of hair along a smooth curve. path: (x, y, z, roll). It gets narrower in one curve until its tip.
    tint: from which part of its length (0 to 1) the same lock has the accent color. roll: degrees its left edge hangs down."""
    q = [Vector(p) for p in path]
    q = [q[0] * 2 - q[1], *q, q[-1] * 2 - q[-2]]
    spans = len(path) - 1

    def at(t):
        k = min(int(t * spans), spans - 1)
        u, (a, b, c, d) = t * spans - k, q[k:k + 4]
        return 0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3)
    rings = []
    for i in range(bands + 1):
        t = i / bands
        p, d = at(t), (at(min(t + 0.02, 1)) - at(max(t - 0.02, 0))).to_3d().normalized()
        f = root + (1 - root) * math.sin(t / 0.4 * math.pi / 2) if t < 0.4 else 0.08 + 0.92 * math.cos((t - 0.4) / 0.6 * math.pi / 2) ** 0.72
        s = Vector((1, 0, 0))
        s = (s - d * s.dot(d)).normalized()
        n, a = s.cross(d), math.radians(p[3])
        s, n = s * math.cos(a) - n * math.sin(a), n * math.cos(a) + s * math.sin(a)
        w, h, o = wide * f, thick * (0.2 + 0.8 * f), p.to_3d()
        rings.append([o + s * w, o + s * w * 0.35 + n * h, o - s * w * 0.45 + n * h * 0.8, o - s * w, o - s * w * 0.6 - n * h * 0.6, o + s * w * 0.6 - n * h * 0.6])
    return loft(rings, lambda b, side: "Surge" if (b + 0.5) / bands > tint else color)


def hair(p):
    # short sides, with sideburns in front of the ears
    rings = []
    for z, start in ((4.19, 0.25), (4.25, 0.21), (4.33, 0.16), (4.38, -0.01), (4.46, -0.04), (4.58, -0.09), (4.68, -0.17), (4.78, -0.20), (4.84, -0.18)):
        rings.append(around(z, start, 0.015 if z < 4.2 else 0.030) + around(z, start, -0.075)[::-1])
    p.add(loft(rings, FADE))
    # the mass under the locks. It follows the skull and stays hidden
    ring = lambda z, w, f, b, x=0: [Vector((x + w * math.copysign(abs(math.cos(a)) ** 0.8, math.cos(a)),
                                            (f if math.sin(a) < 0 else b) * abs(math.sin(a)) ** 0.8, z)) for a in
                                    (2 * math.pi * (k + 0.5) / 12 for k in range(12))]
    p.add(loft([ring(4.76, .36, -.33, .40), ring(4.82, .41, -.35, .44), ring(4.91, .39, -.36, .43, .01), ring(4.98, .30, -.33, .34, .05), ring(5.06, .15, -.22, .20, .10)], HAIR))
    for path, wide, thick, tint, bands, color in (
            # one gesture: up from the forehead, highest behind the goggles, then back in the wind. All of it leans to the left
            ([(-.05, -.33, 4.85, 0), (-.02, -.425, 5.01, 0), (.07, -.25, 5.145, 8), (.13, .04, 5.14, 12), (.18, .34, 5.100, 12), (.24, .655, 5.135, 8)], .200, .090, .66, 11, HAIR),
            ([(.21, -.37, 4.80, 0), (.25, -.385, 4.94, 8), (.315, -.21, 5.05, 24), (.35, .06, 5.03, 34), (.375, .30, 4.965, 30), (.43, .555, 4.965, 20)], .160, .078, .74, 10, FADE),
            ([(-.25, -.36, 4.79, 0), (-.28, -.355, 4.91, -8), (-.29, -.17, 4.985, -20), (-.27, .10, 4.985, -24), (-.245, .34, 4.915, -18), (-.255, .60, 4.915, -10)], .180, .078, .74, 10, HAIR),
            ([(.325, -.27, 4.80, 50), (.390, -.20, 4.845, 56), (.425, -.03, 4.875, 60), (.43, .16, 4.84, 58), (.41, .32, 4.775, 50), (.375, .49, 4.76, 40)], .135, .066, 1, 9, HAIR),
            ([(-.36, -.29, 4.77, -52), (-.395, -.18, 4.82, -58), (-.41, .02, 4.84, -60), (-.40, .20, 4.79, -56), (-.36, .36, 4.71, -48), (-.31, .50, 4.69, -40)], .140, .066, 1, 9, FADE),
            # a narrow one crosses over the top
            ([(-.20, -.35, 4.88, -10), (-.20, -.365, 5.00, -14), (-.14, -.18, 5.095, -14), (-.08, .10, 5.10, -8), (-.05, .34, 5.045, -4), (-.045, .625, 5.04, 0)], .110, .075, .62, 9, FADE),
            # dark ones that lie flat, from the mass into the short hair, over the strap
            ([(.02, .24, 4.98, 0), (.02, .42, 4.90, 0), (.03, .525, 4.74, 0), (.06, .515, 4.50, 0)], .185, .064, 1, 6, HAIR),
            ([(-.22, .22, 4.90, -20), (-.25, .37, 4.84, -26), (-.255, .47, 4.71, -30), (-.22, .465, 4.52, -28)], .150, .064, 1, 6, HAIR),
            ([(.25, .22, 4.93, 20), (.28, .37, 4.84, 26), (.285, .46, 4.68, 30), (.27, .455, 4.44, 30)], .150, .064, 1, 6, HAIR),
            # and two at the temples
            ([(-.37, -.12, 4.84, -50), (-.440, .00, 4.79, -66), (-.472, .14, 4.69, -74), (-.445, .25, 4.55, -70)], .100, .045, 1, 6, HAIR),
            ([(.38, -.04, 4.88, 50), (.455, .08, 4.83, 68), (.475, .23, 4.71, 74), (.43, .33, 4.56, 66)], .110, .045, 1, 6, FADE)):
        p.add(lock(path, wide, thick, tint, bands, color))


def goggles(p, face):
    # strap around the head, over the short hair
    loop = [(0.20, -0.42), (0.33, -0.33), (0.44, -0.12), (0.475, 0.08), (0.44, 0.29), (0.29, 0.46), (0, 0.51)]
    loop = loop + [(-x, y) for x, y in reversed(loop[:-1])]
    rows = [(4.735, .95), (4.747, 1.0), (4.813, 1.0), (4.825, .95)]
    p.add(loft([[Vector((x * k, y * k, z - (y + 0.4) * 0.12)) for x, y in loop] for z, k in rows], "Leather"))
    for s in (1, -1):
        cup = prism([(-.128, -.03), (-.088, -.075), (.088, -.075), (.128, -.03), (.128, .035), (.088, .075), (-.088, .075), (-.128, .035)], 0.15,
                    color="Gunmetal", bevel=0.018, edge="Gunmetal Light")
        cup.panel("front", 0.018, 0.022, "Surge", "Ink")
        p.add(place(cup, (0.153 * s, -0.47, 4.82), (0.28 * s, -1, 0.30)))
    p.add(box((0.10, 0.08, 0.055), at=(0, -0.51, 4.82), color="Gunmetal", bevel=0.012))


# --- the body --------------------------------------------------------------------

def clamp():
    """A jumper cable clamp, seen from the front: two sleeved handles, a pin, and jaws with teeth. The pin lies at 0, 0, 0."""
    handle = prism([(-.010, -.010), (-.048, -.010), (-.096, .135), (-.046, .15)], 0.10, color="Surge")
    jaw = prism([(.0, .020), (-.044, .020), (-.085, -.05), (-.080, -.13), (-.016, -.18), (-.032, -.125), (-.014, -.095), (-.030, -.06), (.0, -.03)],
                0.075, color="Gunmetal Light")
    pin = lathe([(.040, -.02), (.040, .058), (.026, .070)], 6, "Gunmetal", axis="front", spin=30)
    return Group(handle.mirrored(), jaw.mirrored(), pin)


def upper_torso(p):
    jacket = loft([
        sec(2.44, 0.26, 0.18, 0, 0.02, front=0.0),
        sec(2.55, 0.40, 0.27, 0, 0.02, front=0.01),
        sec(2.63, 0.475, 0.325, 0, 0.01, front=0.02, tilt=-0.08),
        sec(2.74, 0.49, 0.335, 0, 0.01, front=0.02),
        sec(3.20, 0.53, 0.33, 0, -0.01, front=0.03),
        sec(3.42, 0.63, 0.335, 0, 0.0, front=0.03),
        sec(3.60, 0.66, 0.305, 0, 0.01, front=0.02),
        sec(3.71, 0.59, 0.265, 0, 0.02, front=0.01),
        sec(3.80, 0.32, 0.21, 0, 0.03, front=0.0),
        sec(3.85, 0.17, 0.15, 0, 0.03, front=0.0)], "Ink")
    p.add(jacket)
    p.add(box((1.38, 0.24, 0.20), at=(0, 0.01, SHOULDER[2] - 0.01), color="Ink"))                   # the arms turn around this
    # gathered hem
    p.add(strap(((2.505, 0.455, 0.305, 0, 0.012, -0.05), (2.62, 0.485, 0.335, 0, 0.012, -0.08)), "Graphite"))
    # the open front: a dark shirt, and skin above it
    p.add(sheet(jacket, [[(-w, z), (0, z - 0.012), (w, z)] for w, z in ((.02, 3.28), (.085, 3.40), (.140, 3.52), (.158, 3.575))], 0.030, "Hair Black Light"))
    p.add(sheet(jacket, [[(-w, z), (0, z - 0.012), (w, z)] for w, z in ((.140, 3.55), (.168, 3.68), (.150, 3.775))], 0.020, SKIN))
    p.add(loft([sec(3.68, 0.25, 0.265, 0, 0.0), sec(3.77, 0.225, 0.24, 0, 0.01, c=0.3), sec(3.86, 0.187, 0.190, 0, 0.02, c=0.35), sec(3.93, 0.155, 0.155, 0, 0.02)], SKIN))
    # an open collar that stands up around the neck
    def arc(z_front, z_back, rx, ry, y=0.03):
        out = []
        for k in range(9):
            a = math.radians(46 + (360 - 92) * k / 8)
            f = (1 - math.cos(a)) / 2
            out.append(Vector((rx * math.sin(a), y - ry * math.cos(a), z_front + (z_back - z_front) * f)))
        return out
    rows = [(3.60, 3.70, .28, .28), (3.70, 3.87, .315, .31), (3.755, 3.96, .33, .32)]
    inner = [(3.60, 3.70, .20, .20), (3.70, 3.87, .24, .24), (3.745, 3.95, .275, .27)]
    p.add(loft([arc(*a) + arc(*b)[::-1] for a, b in zip(rows, inner)], "Graphite"))
    for s in (1, -1):  # lapels
        p.add(sheet(jacket, [[(s * .008, 3.235), (s * .05, 3.245)], [(s * .080, 3.39), (s * .185, 3.43)], [(s * .130, 3.50), (s * .27, 3.56)],
                             [(s * .165, 3.66), (s * .30, 3.685)], [(s * .160, 3.750), (s * .28, 3.765)], [(s * .135, 3.800), (s * .24, 3.81)]], 0.048, "Graphite"))
    p.add(sheet(jacket, [[(-.02, z), (.02, z)] for z in (2.66, 2.74, 3.20, 3.26)], 0.022, "Gunmetal"))                       # zipper

    # two jumper cables, from the battery over the left shoulder and across the chest
    r = 0.043

    def on(x, z, side, lift=0.0):                     # a point on the jacket: in front (-1), at the back (1) or from above (0, z is then y)
        start, d = ((x, 2 * side, z), (0, -side, 0)) if side else ((x, z, 5), (0, 0, -1))
        q, n = surface(jacket, start, d)
        return q + n * (r * 0.75 + lift)
    for k, (end, pole) in enumerate((((-.185, 2.80), .10), ((-.365, 2.86), -.10))):
        up = Vector((-.707, .707)) * (0.055 if k else -0.055)
        line = [on(end[0], end[1] + .02, -1), on(end[0], end[1] + .13, -1)]
        for x, z, lift in ((-.12, 3.07, 0), (.08, 3.27, .035), (.24, 3.43, .045), (.33, 3.55, .035)):
            line.append(on(x + up.x, z + up.y, -1, lift))
        x = 0.395 + (-0.052 if k else 0.052)
        line += [on(x, -.16, 0), on(x, 0, 0), on(x - .005, .10, 0, .012), on(x - .03, 3.655 + .02 * k, 1, .025), on(x - .06, 3.59 + .05 * k, 1, .012), on((x + pole) / 2, 3.50 + .08 * k, 1), on(pole + .03, 3.46 + .04 * k, 1)]
        line.append(Vector((pole, .40, 3.425)))
        p.add(pipe(line, r, "Surge", 5))
        q, n = surface(jacket, (*[end[0]], -2, end[1]), (0, 1, 0))
        p.add(place(clamp(), q + n * 0.05, n, (0.10 if k else -0.05, 0, 1)))
        p.add(box((0.10, 0.11, 0.09), at=(pole, .425, 3.415), color="Gunmetal Light"))                   # grips the pole
    # a leather tab keeps the cables tight
    q0 = on(.08, 3.27, -1)
    p.add(place(box((0.26, 0.16, 0.075), color="Leather", bevel=0.014), q0, (0.05, -1, 0.05), (0.7, 0, 0.7)))

    # the battery, strapped to the back
    p.add(box((0.46, 0.20, 0.36), at=(0, 0.405, 3.14), color="Graphite"))
    p.add(box((0.49, 0.225, 0.10), at=(0, 0.405, 3.335), color="Surge", bevel=0.025))
    p.add(box((0.52, 0.250, 0.09), at=(0, 0.405, 3.10), color="Leather"))
    p.add(box((0.11, 0.05, 0.13), at=(0, 0.53, 3.10), color="Gunmetal"))


def lower_torso(p):
    hips = loft([
        sec(1.84, 0.13, 0.13, 0, 0.0),
        sec(1.92, 0.30, 0.17, 0, 0.0),
        sec(2.06, 0.41, 0.23, 0, 0.01),
        sec(2.22, 0.44, 0.295, 0, 0.015),
        sec(2.44, 0.41, 0.27, 0, 0.02),
        sec(2.60, 0.33, 0.22, 0, 0.02),
        sec(2.70, 0.19, 0.13, 0, 0.02)], "Graphite")
    p.add(hips)
    p.add(strap(((2.30, 0.472, 0.327, 0, 0.016, 0), (2.42, 0.462, 0.318, 0, 0.018, 0)), "Leather"))
    p.add(box((0.15, 0.07, 0.13), at=(0.05, -0.32, 2.36), color="Gunmetal", bevel=0.02, edge="Gunmetal Light"))
    p.add(box((0.07, 0.05, 0.055), at=(0.05, -0.345, 2.36), color="Ink"))
    # two flash canisters in leather loops
    for x, y, lean in ((-.170, -.375, 3), (-.335, -.345, 7)):
        can = lathe([(.066, -.13), (.066, -.05), (.070, .02), (.066, .078), (.040, .098), (.040, .14)], 8,
                    colors=["Gunmetal", "Surge", "Gunmetal", "Gunmetal Light", "Gunmetal Light"])
        loop = lathe([(.081, -.026), (.081, .026)], 8, "Leather").move(0, 0, 0.045)
        p.add(Group(can, loop).rotate(0, lean, 0).move(x, y, 2.345))


def arm(upper, lower, hand):
    """The left arm. The right arm is its mirror image."""
    sx, sy, sz = SHOULDER
    ex, ey, ez = ELBOW
    wx, wy, wz = WRIST
    # bare elbow
    upper.add(loft([*cap(ELBOW, 0.130, False), sec(ez, 0.130, 0.135, ex, ey), sec(3.08, 0.134, 0.145, 0.795, 0.035), sec(3.28, 0.12, 0.13, 0.76, 0.03)], SKIN))
    # a long sleeve: slim from the shoulder down, pushed up into two uneven folds above the elbow
    upper.add(loft([
        sec(3.14, 0.14, 0.15, 0.782, 0.037, tilt=-0.42),
        sec(3.155, 0.190, 0.200, 0.780, 0.037, tilt=-0.42),
        sec(3.205, 0.215, 0.232, 0.775, 0.035, tilt=-0.36),
        sec(3.255, 0.172, 0.190, 0.764, 0.032, tilt=-0.22),
        sec(3.305, 0.192, 0.212, 0.752, 0.026, tilt=0.02),
        sec(3.365, 0.158, 0.178, 0.735, 0.022, tilt=0.12),
        sec(3.46, 0.166, 0.186, 0.714, 0.015),
        sec(3.535, 0.180, 0.200, 0.692, 0.01),
        sec(3.605, 0.155, 0.185, 0.667, 0.01),
        sec(3.655, 0.112, 0.150, 0.632, 0.01),
        sec(3.695, 0.060, 0.100, 0.600, 0.01)], "Ink"))
    upper.add(strap(((3.085, 0.172, 0.182, 0.79, 0.038, -0.46), (3.165, 0.182, 0.195, 0.782, 0.038, -0.43)), "Graphite"))

    lower.add(loft([
        sec(wz - 0.06, 0.040, 0.05, wx, wy),
        sec(wz, 0.085, 0.092, wx, wy),
        sec(2.54, 0.092, 0.102, wx, wy + 0.005),
        sec(2.68, 0.122, 0.135, 0.832, 0.0),
        sec(2.80, 0.136, 0.15, 0.82, 0.02),
        sec(ez, 0.124, 0.13, ex, ey),
        *cap(ELBOW, 0.124, True)], SKIN))

    # fingerless glove. The hand closes around a bar that runs from front to back
    g = "Leather"
    hand.add(loft([sec(wz - 0.275, 0.040, 0.125, wx + 0.032, wy - 0.005), sec(wz - 0.245, 0.058, 0.158, wx + 0.032, wy - 0.005),
                   sec(wz - 0.13, 0.062, 0.160, wx + 0.028, wy - 0.005), sec(wz - 0.03, 0.068, 0.115, wx + 0.01, wy),
                   sec(wz + 0.045, 0.07, 0.08, wx, wy)], g))
    hand.add(strap(((wz - 0.035, 0.108, 0.118, wx, wy, 0), (wz + 0.045, 0.108, 0.118, wx, wy, 0)), g))
    # four fingers, from the little one at the back to the index finger
    for y, size, open_ in ((.120, .88, 0), (.041, 1.0, .004), (-.040, 1.04, .010), (-.120, .98, .024)):
        x0, z0, r = wx + 0.03, wz - 0.245, 0.038
        path = [(x0, 0, 0.0), (x0 + 0.004, 0, -0.062), (x0 - 0.022, 0, -0.130), (x0 - 0.120 + open_, 0, -0.164 - open_), (x0 - 0.245 + open_ * 1.5, 0, -0.092 - open_ * 2)]
        path = [(x0 + (x - x0) * size, wy + y, z0 + z * size) for x, _, z in path]
        hand.add(rod(path[1:], (r, r, r * 0.97, r * 0.76), [SKIN] * 3, 6))
        hand.add(rod([path[0], path[1], tuple(a + (b - a) * 0.6 for a, b in zip(path[1], path[2]))], (r * 1.32, r * 1.32, r * 1.30), g, 6))
    thumb = [(wx + 0.005, wy - 0.085, wz - 0.095), (wx - 0.025, wy - 0.165, wz - 0.080), (wx - 0.110, wy - 0.205, wz - 0.080), (wx - 0.200, wy - 0.200, wz - 0.135)]
    hand.add(rod(thumb, (.055, .050, .045, .034), [SKIN] * 3))
    hand.add(rod([(thumb[0][0] + 0.01, thumb[0][1] + 0.02, thumb[0][2]), thumb[1], tuple(a + (b - a) * 0.35 for a, b in zip(thumb[1], thumb[2]))], (.070, .061, .057), g))


def leg(upper, lower, foot):
    """The left leg. The right leg is its mirror image."""
    hx, hy, hz = HIP
    kx, ky, kz = KNEE
    ax, ay, az = ANKLE
    thigh = upper.add(loft([
        *cap(KNEE, 0.19, False),
        sec(kz, 0.19, 0.20, kx, ky),
        sec(1.31, 0.215, 0.232, 0.297, -0.015, tilt=-0.15),
        sec(1.38, 0.205, 0.222, 0.295, -0.01, tilt=-0.15),
        sec(1.66, 0.235, 0.258, 0.285, 0.0),
        sec(1.90, 0.255, 0.283, 0.275, 0.0),
        sec(hz + 0.03, 0.245, 0.275, hx, hy),
        *cap((hx, hy, hz + 0.03), 0.235, True)], "Graphite"))
    upper.add(sheet(thigh, [[(.17, 1.80), (.27, 1.765), (.38, 1.80)], [(.16, 1.98), (.27, 1.98), (.39, 1.98)]], 0.022, "Ink", toward=(0, -1, 0)))  # back pocket
    lower.add(loft([
        sec(0.84, 0.12, 0.13, 0.322, 0.035),
        sec(0.90, 0.180, 0.190, 0.318, 0.028),
        sec(1.00, 0.205, 0.220, 0.312, 0.012),
        sec(1.09, 0.185, 0.195, 0.305, 0.0),
        sec(kz, 0.186, 0.196, kx, ky),
        *cap(KNEE, 0.186, True)], "Graphite"))
    # a high boot over the end of the trousers, with a thick cuff
    lower.add(loft([*cap(ANKLE, 0.14, False), sec(az, 0.14, 0.145, ax, ay), sec(0.57, 0.165, 0.175, ax, ay - 0.005), sec(0.60, 0.196, 0.208, ax, ay - 0.008),
                    sec(0.74, 0.200, 0.215, 0.331, 0.050), sec(0.93, 0.222, 0.235, 0.318, 0.026)], "Leather"))
    lower.add(strap(((0.875, 0.250, 0.262, 0.320, 0.032, -0.10), (0.985, 0.262, 0.274, 0.314, 0.020, -0.10)), "Leather"))
    # one strap with a buckle on the outside
    lower.add(strap(((0.665, 0.222, 0.238, 0.333, 0.056, -0.12), (0.765, 0.226, 0.242, 0.329, 0.046, -0.12)), "Ink"))
    lower.add(box((0.07, 0.15, 0.135), at=(0.553, 0.050, 0.715), color="Gunmetal Light", bevel=0.014))
    lower.add(box((0.05, 0.075, 0.060), at=(0.578, 0.050, 0.715), color="Ink"))

    # the foot is built straight ahead and then turned out a little. The toes stand flat, the heel stands on a spring
    rows = [(-0.555, 0.11, 0.12, 0.25), (-0.47, 0.175, 0.12, 0.335), (-0.30, 0.205, 0.14, 0.40), (-0.14, 0.200, 0.21, 0.50), (0.0, 0.195, 0.36, 0.62),
            (0.20, 0.195, 0.40, 0.655), (0.31, 0.18, 0.40, 0.63), (0.38, 0.135, 0.41, 0.57)]
    shape = [loft([slab(y, w, lo, hi, c=0.5) for y, w, lo, hi in rows], "Leather")]
    shape.append(loft([slab(y, w, lo, hi, c=0.35) for y, w, lo, hi in (
        (-0.575, 0.125, 0.045, 0.165), (-0.48, 0.195, 0.045, 0.175), (-0.29, 0.230, 0.050, 0.195), (-0.15, 0.225, 0.095, 0.255), (0.01, 0.215, 0.335, 0.445),
        (0.31, 0.210, 0.365, 0.455), (0.41, 0.155, 0.375, 0.460))], "Surge"))
    shape.append(loft([slab(y, w, 0, h, c=0.3) for y, w, h in ((-0.565, 0.115, 0.075), (-0.46, 0.20, 0.085), (-0.24, 0.215, 0.085), (-0.12, 0.17, 0.055),
                                                               (0.0, 0.185, 0.055), (0.34, 0.195, 0.055), (0.42, 0.15, 0.055))], "Ink"))
    shape.append(coil((0, 0.205), 0.150, 0.050, 0.075, 0.375, 2.0, "Gunmetal Light"))
    # one wide strap across the instep
    shape.append(loft([[Vector((x, y0 + dy, z + dz)) for dy, dz in ((-.052, -.030), (-.046, .022), (.046, .072), (.052, .015))]
                       for x, y0, z in ((-.215, -.13, .28), (-.222, -.15, .38), (-.115, -.17, .490), (.115, -.17, .490), (.222, -.15, .38), (.215, -.13, .28))], "Ink"))
    foot.add(Group(*shape).move(ax, 0, 0).spin(6, "Z", (ax, ay, 0)))


def extras(parts):
    """What is on one side only."""
    # the rev meter on the left wrist
    wx, wy = WRIST[0], WRIST[1]
    p = parts["LeftLowerArm"]
    p.add(strap(((2.53, 0.108, 0.120, wx, wy + 0.006, 0), (2.64, 0.122, 0.136, wx - 0.004, wy + 0.018, 0)), "Leather"))
    at = (wx + 0.095, wy + 0.01, 2.585)
    p.add(lathe([(.108, -.03), (.122, .012), (.118, .036), (.100, .040), (.096, .022)], 12, axis="right", at=at,
                colors=["Gunmetal", "Gunmetal Light", "Gunmetal Light", "Ink"]).paint("Ink", lambda c, n: n.x > 0.99 and c.x < at[0] + 0.03))
    dial = lambda shape, turn=0: p.add(shape.spin(turn, "X").move(at[0] + 0.022, at[1], at[2]))
    turned = lambda r, a: (-r * math.sin(math.radians(a)), r * math.cos(math.radians(a)))
    zone = (-40, -65, -90, -115)
    dial(prism([turned(.092, a) for a in zone] + [turned(.056, a) for a in zone[::-1]], 0.05, "X", at=(-0.010, 0, 0), color="Surge"))
    for turn in (115, 65, 15):
        dial(box((0.05, 0.021, 0.034), at=(-0.010, 0, 0.074), color="Gunmetal Light"), turn)
    dial(prism([(-.015, -.026), (.015, -.026), (.0105, .080), (-.0105, .080)], 0.06, "X", color="Cream Light"), -28)
    # a cargo pocket on the left thigh
    thigh = parts["LeftUpperLeg"]
    thigh.add(box((0.11, 0.26, 0.27), at=(0.505, 0.02, 1.62), color="Graphite", bevel=0.022, rot=(0, 4, 0)))
    thigh.add(box((0.13, 0.285, 0.09), at=(0.510, 0.02, 1.745), color="Ink", rot=(0, 4, 0)))
    # a sweatband on the right wrist
    parts["RightLowerArm"].add(strap(((2.52, 0.108, 0.120, -wx, wy + 0.006, 0), (2.63, 0.122, 0.136, -wx + 0.004, wy + 0.016, 0)), "Surge"))


def build(m):
    parts = {n: m.body(n) for n in ("Head", "UpperTorso", "LowerTorso")}
    head(parts["Head"])
    upper_torso(parts["UpperTorso"])
    lower_torso(parts["LowerTorso"])
    for names, make in ((("UpperArm", "LowerArm", "Hand"), arm), (("UpperLeg", "LowerLeg", "Foot"), leg)):
        for side in ("Left", "Right"):
            limb = [m.body(side + n) for n in names]
            make(*limb)
            if side == "Right":
                for part in limb:
                    part.mirror("X")
            parts |= {part.name: part for part in limb}
    extras(parts)


run(MODEL, build)
