"""patch: a warm old harbor repairman with a gray beard, a flat cap, a mended denim jacket and a rolled-up screen across his back."""
import math
import os
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Vector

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

SKIN, LIGHT, SHADE = "Skin Tan", "Skin Tan Light", "Skin Tan Dark"
HAIR, HAIR_L, HAIR_D = "Hair Gray", "Hair Gray Light", "Hair Gray Dark"
PINK, PINK_D = "Patch", "Patch Dark"
STITCH = "Cream Light"

TORSO = ("UpperTorso", "LowerTorso")
LEGS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperLeg", "LowerLeg", "Foot"))
ARMS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperArm", "LowerArm", "Hand"))

# --- gear, in studs ---
ROLL = Vector((0, 0.391, 2.860))         # the middle of the rolled-up screen
ROLL_R, ROLL_HALF, ROLL_END = 0.136, 0.596, 0.470
STRAP_X = 0.315
SPOOL = Vector((-0.325, -0.425, 2.236))
PANELS = Vector((0.330, -0.365, 2.270))

MODEL = Model(
    name="patch",
    kind="agent",
    size=(2.0, 1.2, 5.15),
    max_triangles=10000,
    colors=["Denim", "Cocoa", "Graphite", "Ink", "Leather", "Gunmetal", "Skin Tan", "Hair Gray", "Hair Blonde", "Cream", "Patch"],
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
        Limit("Head with beard, cap and pencil", ("Head",), width=1.2, depth=1.25, high=5.15),
        Limit("Torso without arms, roll, collar and straps", TORSO, width=1.5, depth=1.05, without=("back", "collar")),
        Limit("Torso with collar and straps, without roll", TORSO, width=1.5, depth=1.15, without=("back",)),
        Limit("Roll across the back", ("UpperTorso",), width=1.2, back=0.555, only=("back",)),
        Limit("Hips and both legs with belt gear and boots", ("LowerTorso", *LEGS), width=1.35, depth=1.05),
        Limit("Whole body with arms and hands", ("Head", *TORSO, *ARMS, *LEGS), width=2.0),
    ],
    closeups=[
        Closeup("left hand, from the front and inside", at=(0.76, -0.05, 2.22), size=0.8, view=(-0.55, -1, 0.15)),
        Closeup("right hand, from outside", at=(-0.78, -0.05, 2.25), size=0.8, view=(-1, -0.7, 0.2)),
        Closeup("left forearm and hand, as in first person", at=(0.85, -0.02, 2.62), size=1.1, view=(0.25, 0.8, 1)),
        Closeup("left arm from outside, with its patch", at=(0.85, 0.0, 3.10), size=1.5, view=(1, -0.45, 0.15)),
        Closeup("chest and mended jacket", at=(0, -0.3, 3.1), size=1.7, view=(-0.35, -1, 0.15)),
        Closeup("chest from his left", at=(0.1, -0.3, 3.1), size=1.7, view=(0.6, -1, 0.15)),
        Closeup("back with roll, straps and patch", at=(0, 0.35, 3.15), size=1.7, view=(0.5, 1, 0.35)),
        Closeup("end of the roll and strap from the side", at=(-0.4, 0.35, 3.1), size=1.4, view=(-1, 0.55, 0.3)),
        Closeup("belt on the right, spool", at=(-0.30, -0.3, 2.33), size=1.0, view=(-0.6, -1, 0.2)),
        Closeup("belt on the left, folded panels", at=(0.30, -0.3, 2.33), size=1.0, view=(0.6, -1, 0.2)),
        Closeup("cap and hair from behind and above", at=(0, 0.1, 4.75), size=1.6, view=(-0.55, 1, 0.75)),
        Closeup("cap from the front and above, as from the eyes of a taller player", at=(0, -0.2, 4.6), size=1.4, view=(-0.15, -1, 0.42)),
        Closeup("left ear with the pencil", at=(0.42, 0.05, 4.48), size=1.0, view=(1, -0.25, 0.15)),
        Closeup("right ear and beard", at=(-0.42, -0.05, 4.38), size=1.1, view=(-1, -0.45, 0.05)),
        Closeup("beard, mustache and mouth", at=(0, -0.42, 4.18), size=0.75, view=(0.25, -1, 0.0)),
        Closeup("right knee with its patch", at=(-0.3, -0.2, 1.33), size=0.9, view=(-0.4, -1, 0.15)),
        Closeup("turn-ups and boots", at=(0.2, -0.05, 0.42), size=1.5, view=(0.8, -1, 0.3)),
        Closeup("boots from behind", at=(0, 0.2, 0.5), size=1.6, view=(-0.4, 1, 0.3)),
    ],
    known_problems=[
        "In a black outline straight from behind, the roll sticks out only about 0.06 studs on each side of the jacket: it may not be wider than 1.2.",
        "To reach 10% accent, the accent ends cover most of the roll. Only the middle 0.25 studs between the straps are Gunmetal.",
    ],
    rounds=7,
    notes=[
        "Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.",
        "Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.",
        f"Tripwire: the spool on the lower torso stands around ({SPOOL.x:g}, {SPOOL.y:g}, {SPOOL.z:g}) in Blender, with its axis up. 0.35 wide and 0.43 high.",
        f"Barrier: the three folded panels on the lower torso lie around ({PANELS.x:g}, {PANELS.y:g}, {PANELS.z:g}) in Blender.",
        f"Firewall: the roll on the upper torso lies along X around ({ROLL.x:g}, {ROLL.y:g}, {ROLL.z:g}) in Blender. It is {2 * ROLL_HALF:g} long and {2 * ROLL_R:g} thick, and 0.302 at the accent ends.",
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


def plate(top, low, n, color):
    """A thick, bent plate between two grids of points with n points per row. color: one name, or color(row, column) for the top."""
    m, k = len(top) // n, len(top)
    pick = (lambda r, c: color) if isinstance(color, str) else color
    f, colors = [], []
    for r in range(m - 1):
        for c in range(n - 1):
            a, b = r * n + c, (r + 1) * n + c
            f += [(a, a + 1, b + 1), (a, b + 1, b), (k + b, k + b + 1, k + a + 1, k + a)]     # the top is split here, so its bend is certain
            colors += [pick(r, c)] * 3
    rim = ([c for c in range(n)] + [r * n + n - 1 for r in range(1, m)]
           + [(m - 1) * n + c for c in range(n - 2, -1, -1)] + [r * n for r in range(m - 2, 0, -1)])
    f += [(b, a, k + a, k + b) for a, b in zip(rim, rim[1:] + rim[:1])]
    return raw(top + low, f, colors + [pick(0, 0)] * len(rim))


def sheet(shape, rows, out, color, sink=0.05, toward=(0, 1, 0)):
    """A thick patch that follows a surface, such as a pocket or an eyebrow. rows: lists of (x, z) of the same length."""
    d = Vector(toward)
    top, low = [], []
    hits = [[surface(shape, Vector((x, 0, z)) - d * 2, d) for x, z in row] for row in rows]
    aways = [(sum((n for _, n in column), Vector()).normalized() - d * 0.6).normalized() for column in zip(*hits)]
    for r, row in enumerate(hits):
        rise = out[r] if isinstance(out, (tuple, list)) else out
        for (q, _), away in zip(row, aways):
            top.append(q + away * rise)
            low.append(q - away * sink)
    return plate(top, low, len(rows[0]), color)


def split(shell):
    """Cuts every bent face with four corners in two, so what is sewn on it lies on exactly the surface that is exported."""
    faces, colors = [], []
    for f, c in zip(shell.f, shell.c):
        parts = [(f[0], f[1], f[2]), (f[0], f[2], f[3])] if len(f) == 4 else [f]
        faces += parts
        colors += [c] * len(parts)
    return raw(shell.v, faces, colors)


class Cloth:
    """A place on a surface to sew on. a runs to the right and b up, as seen by someone who looks at it."""

    def __init__(self, shape, start, toward, turn=0):
        self.shape, self.start, self.d = shape, Vector(start), Vector(toward).normalized()
        self.a = self.d.cross(Vector((0, 0, 1))).normalized()
        self.b = self.a.cross(self.d)
        c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        self.a, self.b = self.a * c + self.b * s, self.b * c - self.a * s

    def hit(self, a, b, shape=None):
        return surface(shape or self.shape, self.start - self.d * 1.0 + self.a * a + self.b * b, self.d)

    def stitch(self, p, a, b, upright=False, shape=None, long=.090, wide=.025, rise=.013):
        """One straight stitch: a thin dash, flat on top, with its root in the cloth. 8 triangles."""
        q, n = self.hit(a, b, shape)
        t = self.b if upright else self.a
        t = (t - n * t.dot(n)).normalized()
        s, top = n.cross(t) * wide / 2, q + n * rise
        e = n * .0025                         # one long side lies a little deeper than the other
        v = [top - t * long / 2 - s - e, top + t * long / 2 - s - e, top + t * long / 2 + s + e, top - t * long / 2 + s + e, q - n * .06 - s, q - n * .06 + s]
        p.add(raw(v, [(0, 1, 2, 3), (1, 0, 4), (3, 2, 5), (0, 3, 5, 4), (2, 1, 4, 5)], STITCH))

    def rows(self, p, along, pitch=.080):
        """Two rows of dashes, one behind the other. along: where they lie, each on one flat side of the shape."""
        for b in (-pitch / 2, pitch / 2):
            for a in along:
                self.stitch(p, a, b)

    def patch(self, p, cols, lines, across, up, out=.038, long=.072):
        """A square patch with stitches along its edge: across on the upper and lower side, up on the left and right.
        cols, lines: where its points lie, seen from the start. Put them on the folds of the shape under it, so nothing pokes through."""
        top, low = [], []
        for b in lines:
            for a in cols:
                q, n = self.hit(a, b)
                away = (n - self.d * .8).normalized()
                top.append(q + away * out)
                low.append(q - away * .05)
        cloth = plate(top, low, len(cols), PINK)
        p.add(cloth)
        edge, a0, a1, b0, b1 = .031, cols[0], cols[-1], lines[0], lines[-1]
        for i in range(across):
            for b in (b0 + edge, b1 - edge):
                self.stitch(p, a0 + edge + (a1 - a0 - 2 * edge) * (i + .5) / across, b, False, cloth, long)
        for i in range(up):
            for a in (a0 + edge, a1 - edge):
                self.stitch(p, a, b0 + edge + (b1 - b0 - 2 * edge) * (i + .5) / up, True, cloth, long)


def between(table, z):
    """Straight lines between the rows (z, a, b, ...) of a table."""
    z = min(max(z, table[0][0]), table[-1][0])
    for low, high in zip(table, table[1:]):
        if z <= high[0]:
            t = (z - low[0]) / (high[0] - low[0])
            return [a + (b - a) * t for a, b in zip(low[1:], high[1:])]


# --- the head --------------------------------------------------------------------

EYE = Vector((0.192, -0.226, 4.432))     # the middle of the left eyeball
EYE_R = 0.165
MID = 0.04                               # where the ears sit, front to back
# height: half width, back, for the skull. The hair follows the same shape
SKULL = [(4.02, 0.32, 0.27), (4.20, 0.385, 0.34), (4.30, 0.415, 0.385), (4.45, 0.436, 0.43), (4.60, 0.440, 0.45),
         (4.72, 0.435, 0.445), (4.81, 0.40, 0.41), (4.90, 0.25, 0.25)]


def lid(x, z, out):
    """The depth of an eyelid that lies around the eyeball."""
    r = EYE_R + out
    return EYE.y - math.sqrt(max(r * r - (x - EYE.x) ** 2 - (z - EYE.z) ** 2, 0.0))


# Every row runs from the middle of the face to the ear. (front, half width, roundness, points (x, z, forward), height at ear, at back)
# forward: studs in front of the round base shape. A lid is written as ("lid", x, z, out).
# An old, strong face: a wide jaw, a broad and round nose, full cheeks pushed up by the smile, and a heavy brow
ROWS = {
    "under": (-0.15, 0.22, 2.0, [(0, 4.08, 0), (.022, 4.08, 0), (.048, 4.08, 0), (.075, 4.08, 0), (.10, 4.085, 0), (.125, 4.09, 0), (.150, 4.095, 0), (.175, 4.10, 0), (.200, 4.11, 0)], 4.12, 4.15),
    "jaw": (-0.385, 0.404, 2.2, [(0, 4.030, 0), (.05, 4.030, 0), (.10, 4.032, 0), (.150, 4.040, 0), (.205, 4.054, 0), (.260, 4.076, 0), (.312, 4.106, 0), (.355, 4.142, 0), (.386, 4.184, 0)], 4.20, 4.18),
    "chin": (-0.415, 0.420, 2.2, [(0, 4.078, .012), (.05, 4.078, .012), (.10, 4.082, .008), (.155, 4.088, .004), (.212, 4.102, 0), (.268, 4.120, 0), (.322, 4.148, 0), (.368, 4.180, 0), (.400, 4.215, 0)], 4.24, 4.23),
    "dip": (-0.424, 0.430, 2.2, [(0, 4.104, 0), (.05, 4.104, 0), (.10, 4.110, 0), (.160, 4.130, 0), (.216, 4.146, 0), (.272, 4.166, .003), (.328, 4.190, .003), (.376, 4.218, 0), (.410, 4.248, 0)], 4.275, 4.27),
    "lip_low": (-0.440, 0.436, 2.25, [(0, 4.122, .018), (.055, 4.125, .017), (.110, 4.146, .009), (.168, 4.186, 0), (.222, 4.186, 0), (.276, 4.200, 0), (.332, 4.222, 0), (.380, 4.246, 0), (.415, 4.272, 0)], 4.30, 4.30),
    "lip_in": (-0.446, 0.440, 2.3, [(0, 4.160, .026), (.055, 4.163, .024), (.112, 4.178, .014), (.172, 4.205, 0), (.236, 4.206, .010), (.280, 4.226, .008), (.336, 4.244, .004), (.384, 4.268, 0), (.419, 4.292, 0)], 4.315, 4.33),
    "lip_up": (-0.446, 0.442, 2.3, [(0, 4.179, .016), (.055, 4.182, .015), (.112, 4.196, .008), (.172, 4.209, 0), (.226, 4.230, .010), (.282, 4.246, .010), (.337, 4.264, 0), (.386, 4.284, 0), (.421, 4.307, 0)], 4.33, 4.35),
    "lip_top": (-0.446, 0.444, 2.35, [(0, 4.216, .010), (.040, 4.224, .011), (.105, 4.220, .006), (.172, 4.226, 0), (.228, 4.248, .014), (.284, 4.266, .014), (.340, 4.282, .004), (.389, 4.300, 0), (.424, 4.322, 0)], 4.35, 4.38),
    "nose_low": (-0.450, 0.447, 2.45, [(0, 4.264, .018), (.042, 4.264, .018), (.098, 4.272, .022), (.152, 4.296, .010), (.222, 4.292, .018), (.286, 4.304, .024), (.344, 4.318, .014), (.394, 4.332, .002), (.429, 4.352, 0)], 4.38, 4.42),
    "nose_tip": (-0.452, 0.449, 2.6, [(0, 4.314, .108), (.046, 4.312, .096), (.104, 4.304, .038), (.140, 4.322, .008), (.224, 4.330, .030), (.284, 4.356, .034), (.346, 4.356, .024), (.397, 4.374, .002), (.431, 4.392, 0)], 4.41, 4.47),
    "nose_mid": (-0.453, 0.449, 2.7, [(0, 4.366, .088), (.040, 4.364, .078), (.076, 4.354, .022), (.124, 4.368, -.002), (.202, 4.370, .016), (.278, 4.380, .022), (.344, 4.396, .012), (.399, 4.412, 0), (.432, 4.428, 0)], 4.445, 4.52),
    "eye_low": (-0.454, 0.448, 2.8, [(0, 4.408, .062), (.032, 4.408, .054), ("lid", .100, 4.420, .014), ("lid", .143, 4.409, .017), ("lid", .194, 4.405, .018), ("lid", .245, 4.410, .017), ("lid", .291, 4.426, .024), (.394, 4.442, 0), (.432, 4.457, 0)], 4.47, 4.57),
    "eye_mid": (-0.455, 0.447, 2.8, [(0, 4.442, .050), (.031, 4.442, .044), ("lid", .090, 4.434, .027), ("lid", .143, 4.442, .012), ("lid", .194, 4.442, .012), ("lid", .246, 4.442, .012), ("lid", .312, 4.444, .014), (.394, 4.472, 0), (.432, 4.492, 0)], 4.505, 4.62),
    "eye_top": (-0.457, 0.446, 2.8, [(0, 4.480, .040), (.033, 4.480, .034), ("lid", .100, 4.460, .016), ("lid", .144, 4.482, .020), ("lid", .195, 4.489, .021), ("lid", .248, 4.482, .020), ("lid", .305, 4.459, .016), (.394, 4.502, 0), (.431, 4.522, 0)], 4.535, 4.67),
    "lash": (-0.458, 0.445, 2.8, [(0, 4.504, .032), (.035, 4.504, .027), ("lid", .090, 4.468, .019), ("lid", .139, 4.502, .028), ("lid", .195, 4.511, .029), ("lid", .256, 4.503, .028), ("lid", .326, 4.472, .020), (.393, 4.527, 0), (.430, 4.547, 0)], 4.56, 4.70),
    "crease": (-0.460, 0.444, 2.8, [(0, 4.536, .026), (.038, 4.536, .021), (.082, 4.528, -.026), ("lid", .137, 4.545, .031), ("lid", .199, 4.553, .031), ("lid", .262, 4.543, .031), (.328, 4.516, -.006), (.393, 4.548, 0), (.429, 4.567, 0)], 4.585, 4.73),
    "fold": (-0.461, 0.443, 2.8, [(0, 4.552, .024), (.040, 4.552, .019), (.080, 4.542, -.010), (.134, 4.562, -.014), (.201, 4.569, -.010), (.268, 4.560, -.005), (.334, 4.534, .000), (.393, 4.558, 0), (.428, 4.577, 0)], 4.595, 4.745),
    "brow": (-0.462, 0.442, 2.7, [(0, 4.592, .016), (.042, 4.592, .016), (.090, 4.592, .012), (.145, 4.602, .012), (.208, 4.608, .012), (.272, 4.601, .010), (.335, 4.584, .006), (.392, 4.600, 0), (.427, 4.615, 0)], 4.635, 4.77),
    "brow_top": (-0.458, 0.440, 2.6, [(0, 4.655, 0), (.045, 4.655, 0), (.095, 4.657, 0), (.150, 4.659, 0), (.213, 4.661, 0), (.275, 4.659, 0), (.336, 4.652, 0), (.389, 4.648, 0), (.424, 4.645, 0)], 4.655, 4.79),
    "forehead": (-0.440, 0.430, 2.5, [(0, 4.742, 0), (.045, 4.742, 0), (.095, 4.742, 0), (.15, 4.742, 0), (.21, 4.742, 0), (.27, 4.740, 0), (.330, 4.738, 0), (.380, 4.736, 0), (.413, 4.736, 0)], 4.74, 4.815),
    "crown": (-0.2, 0.22, 2.0, [(0, 4.86, 0), (.03, 4.86, 0), (.06, 4.86, 0), (.09, 4.86, 0), (.12, 4.86, 0), (.15, 4.86, 0), (.175, 4.86, 0), (.195, 4.86, 0), (.21, 4.86, 0)], 4.86, 4.86),
}
NAMES = list(ROWS)
COLS = 12                                # cells from the front to the back of one half
# Which points stay. Everything under the beard and the cap can do with few of them, the rest makes a few large planes
MOUTH = dict.fromkeys(("lip_low", "lip_up", "lip_top"), "lip_in")
CHEEK = {**MOUTH, "brow": "brow_top"}
SIDE = {**MOUTH, "nose_low": "nose_tip", "nose_mid": "nose_tip", "chin": "jaw", "dip": "jaw", "eye_low": "eye_mid", "eye_top": "eye_mid", "lash": "eye_mid",
        "crease": "brow_top", "fold": "brow_top", "brow": "brow_top"}


def kept(name, c):
    """The point that takes the place of point c in this row. c counts from the middle of the face to the back of the head."""
    low = NAMES.index(name) <= NAMES.index("lip_top")
    if c < 2:
        return ({"dip": "chin", "eye_top": "eye_mid", "lash": "crease", "fold": "crease", "brow": "brow_top"}.get(name, name),
                0 if name in ("under", "jaw", "chin", "dip") else c)
    if c == 2:
        return {"dip": "chin", "brow": "brow_top"}.get(name, name), c
    if c == 3:
        if name in ("under", "jaw", "chin", "dip"):
            return {"dip": "chin"}.get(name, name), 4
        return {**MOUTH, "brow": "brow_top"}.get(name, name), c
    if c in (5, 7) and low:
        c = 4 if c == 5 else 8
    if c in (4, 5):
        return {**CHEEK, "dip": "chin"}.get(name, name), c
    if c == 6:
        return {**CHEEK, "chin": "jaw", "dip": "jaw"}.get(name, name), c
    if c == 7:
        return {"eye_low": "eye_mid", "eye_top": "eye_mid", "lash": "crease", "fold": "crease", "brow": "brow_top"}.get(name, name), c
    return SIDE.get(name, name), c


# The smile is a little wider on his left: how far each point of a row goes up there, counted from the middle
SMILE = {"lip_low": (0, .001, .004, .010, .006), "lip_in": (0, .001, .004, .013, .008), "lip_up": (0, .001, .004, .013, .008), "lip_top": (0, .001, .004, .012, .008)}


def plane_of(name, c):
    """The large plane of the face that a cell of skin belongs to. None: the cell keeps its own shape."""
    low = NAMES.index(name)
    is_in = lambda a, b: NAMES.index(a) <= low <= NAMES.index(b)
    if is_in("lip_low", "lip_top") and c > 2:
        return "cheek" if c < 6 else "cheek side" if c < 9 else None
    if is_in("nose_tip", "nose_mid") and c > 5:
        return "cheekbone side" if c < 9 else None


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
                       or at["nose_low"] <= v[0] <= last and column(v[1]) < (6 if v[0] < at["eye_low"] else 8))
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
                    if left:
                        up = SMILE.get(name, ())
                        z += up[c] if c < len(up) else 0
                    y = (lid(x, z, out) if is_lid
                         else MID - (MID - front) * max(1 - (x / wide) ** p, 0) ** (1 / p) - out)
                else:
                    back = between(SKULL, back_z)[1] if name not in ("under", "crown") else 0.2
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
        if c > 9 and r >= at["nose_tip"] or c == 9 and r >= at["eye_top"]:
            return HAIR
        if name in ("nose_tip", "nose_mid") and c == 0:
            return LIGHT
        if name == "nose_low" and c < 2:
            return SHADE
        if name == "lip_low" and c < 3:
            return LIGHT
        if name == "lip_up" and c < 3:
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
                    paint = color(r, i)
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
    iris, pupil = 0.063, 0.029
    for s in (1, -1):
        ball = lathe([(0.10, 0.02), (0.150, h(0.150)), (0.112, h(0.112)), (iris, h(iris)), (pupil, h(pupil))], 12, axis="front",
                     colors=["Cream Light", "Cream Light", "Cream Light", "Ink"])
        ball.paint("Ink", "front").paint("Leather", lambda c, n: c.y < -h(iris + 0.002) and c.z < -0.004 and n.y > -0.999)
        p.add(ball.move(EYE.x * s, EYE.y, EYE.z))
        # one light facet, on the same side in both eyes
        p.add(lathe([(0.0165, -0.05), (0.0165, 0.0)], 6, "Cream Light", axis="front",
                    at=(EYE.x * s + 0.023, EYE.y - EYE_R - 0.007, EYE.z + 0.022)))


def wrinkle(face, a, b, bend, deep=0.075, high=1.0):
    """A fine line on the skin from a to b, both (x, z): a wedge that rises out of it and thins out at both ends."""
    a, b = Vector((a[0], 0, a[1])), Vector((b[0], 0, b[1]))
    out = (surface(face, ((a.x + b.x) / 2, -2, (a.z + b.z) / 2), (0, 1, 0))[1] + Vector((0, -0.6, 0))).normalized()
    side = out.cross(b - a).normalized()
    rings = []
    for t, rise in ((0, -.003), (.25, .0075), (.5, .0090), (.75, .006), (1, -.004)):
        at = a.lerp(b, t) + Vector((0, 0, bend * 4 * t * (1 - t)))
        q, wide = surface(face, (at.x, -2, at.z), (0, 1, 0))[0], (deep + rise * high) * 0.55
        rings.append([q + out * rise * high, q - out * deep + side * wide, q - out * deep - side * wide])
    return loft(rings, SHADE)


def face_parts(p, face):
    # thick, soft eyebrows that stand out from the brow, higher in the middle than at both ends
    line = [(.080, 4.590, .025), (.118, 4.606, .032), (.158, 4.614, .030), (.205, 4.623, .034), (.252, 4.614, .028), (.298, 4.600, .027), (.342, 4.570, .016)]
    for s, up in ((1, .004), (-1, 0)):
        p.add(sheet(face, [[(x * s, z + h * k + up) for x, z, h in line] for k in (-1, .1, 1)], (.022, .056, .030), HAIR_L, 0.05))
    # laughing lines beside each eye
    for s in (1, -1):
        for (x0, z0), (x1, z1), bend in (((.345, 4.474), (.405, 4.506), -.004), ((.349, 4.448), (.413, 4.453), -.003), ((.343, 4.422), (.400, 4.400), .004)):
            p.add(wrinkle(face, (x0 * s, z0), (x1 * s, z1), bend, high=1.25))
        p.add(wrinkle(face, (.125 * s, 4.386), (.262 * s, 4.390), -.012, high=.9))            # the fold under the eye that a smile makes
    # ears: large, as with old men
    for s in (1, -1):
        ear = prism([(-.048, -.06), (-.030, -.120), (.018, -.145), (.056, -.105), (.104, .005), (.114, .08), (.076, .132), (.0, .126), (-.048, .06)],
                    0.090, "X", color=SKIN, bevel=0.017, edge=LIGHT)
        ear.panel("right", 0.024, 0.028, SHADE, SHADE)
        ear.spin(-24, "Z").spin(-6, "X").move(0.452, 0.070, 4.395)
        p.add(ear if s > 0 else ear.mirror("X"))
    # the neck leans forward
    p.add(loft([sec(3.76, 0.14, 0.14, 0, 0.03), sec(3.88, 0.180, 0.178, 0, 0.02), sec(4.02, 0.180, 0.184, 0, -0.002),
                sec(4.20, 0.18, 0.19, 0, -0.01)], [SKIN, SKIN, SHADE]))


def beard(p, face):
    """A short, full beard: one closed shape around the jaw from ear to ear, with a crisp upper edge. It is combed down, so it has soft
    ridges from top to bottom, and a lightly broken lower edge."""
    axis = Vector((0, -.02, 0))
    # angle from the front, height of the upper edge and of the lowest point, thickness above and below
    key = [(0, 4.118, 3.964, .034, .066), (11, 4.124, 3.968, .036, .062), (20, 4.166, 3.972, .040, .060), (27, 4.240, 3.984, .044, .056), (40, 4.262, 4.006, .042, .054),
           (54, 4.294, 4.046, .036, .046), (67, 4.350, 4.080, .032, .042), (78, 4.435, 4.132, .028, .034), (85, 4.560, 4.175, .024, .030), (88, 4.725, 4.190, .024, .028), (96, 4.725, 4.215, .024, .026)]
    half = [0, 6, 12, 18, 23, 28, 35, 42, 49, 56, 63, 70, 77, 83, 88, 96]
    angles = [-a for a in half[:0:-1]] + half
    rings = []
    for i, a in enumerate(angles):
        top, low, t1, t2 = between(key, abs(a))
        high = i % 2 and abs(a) < 80                     # every second one is a ridge
        t1, t2, low = t1 + .006 * high, t2 + .014 * high, low - .012 * high
        d = Vector((math.sin(math.radians(a)), -math.cos(math.radians(a)), 0))
        jaw = between([(0, 4.055), (40, 4.085), (67, 4.140), (88, 4.215), (100, 4.235)], abs(a))[0]
        skin = lambda z: (surface(face, axis + d * 2 + Vector((0, 0, max(z, jaw))), -d)[0] - axis).dot(d)
        put = lambda r, z: axis + d * r + Vector((0, 0, z))
        z1, z2 = top + (low - top) * .28, top + (low - top) * .72
        rings.append([put(skin(top) - .05, top - .004), put(skin(top) + .014, top), put(skin(z1) + t1, z1), put(skin(z2) + t2, z2),
                      put(skin(low) - .022 + t2 * .5, low), put(skin(low) * .60, low + .085)])

    def color(b, side):
        if side > 3:
            return HAIR_D
        front = abs(b + .5 - (len(angles) - 1) / 2)      # the chin has turned the lightest
        return HAIR_L if side == 2 and (front < 5 or (b // 2) % 4 == 1) or side == 1 and front < 2 else HAIR
    p.add(loft(rings, color))


def mustache(p, face):
    """Two thick, combed halves that part under the nose and lift at the ends, just as the mouth does."""
    for s in (1, -1):
        up = .006 if s > 0 else 0
        line = [(.004, 4.246, .020, .020), (.040, 4.243, .036, .050), (.095, 4.238, .040, .060), (.150, 4.238, .036, .056), (.205, 4.244, .028, .046), (.248, 4.260, .027, .044), (.280, 4.277, .024, .038)]
        rings = []
        for i, (x, z, h, out) in enumerate(line):
            z += up * x / .25
            spots = [surface(face, (x * s, -2, z + k * h), (0, 1, 0))[0] for k in (-1, 0, 1)]
            y = lambda k, o: Vector((x * s, spots[k].y - o, z + (k - 1) * h))
            rings.append([y(0, -.06), y(0, out * .55), y(1, out) + Vector((0, 0, -.2 * h)), y(2, out * .45), y(2, -.06)])
        p.add(loft(rings, lambda b, side: (HAIR_D, HAIR_L if b % 2 else HAIR, HAIR_L, HAIR, HAIR)[side]))


def hair(p):
    """Short at the sides and back: a thin, combed layer that gets thinner toward the clean neckline, at the height of the earlobes."""
    rings, half = [], 9
    for k, (z, start, grow, wave) in enumerate(((4.236, .190, .012, 0), (4.275, .182, .018, .002), (4.36, .174, .025, .005), (4.46, .168, .031, .006), (4.535, .080, .032, .005), (4.575, -.020, .030, .004), (4.70, -.040, .012, 0))):
        w, back = between(SKULL, z)
        reach = lambda y: back - MID if y > MID else MID + .45
        first = math.copysign(math.asin((abs(start - MID) / reach(start)) ** 1.25), start - MID)
        outer, inner = [], []
        for i in range(half):
            a = first + (math.pi / 2 - first) * i / (half - 1)
            x, y = w * abs(math.cos(a)) ** .8, MID + reach(MID + math.sin(a)) * math.copysign(abs(math.sin(a)) ** .8, math.sin(a))
            x = 0 if i == half - 1 else x
            out = Vector((x / w ** 2, (y - MID) / reach(y) ** 2, 0)).normalized()
            for line, g in ((outer, grow + wave * (1 if i % 2 else -1)), (inner, -.06)):
                q = Vector((x, y, z)) + out * g
                line.append(q)
        ring = outer + [Vector((-q.x, q.y, q.z)) for q in outer[-2::-1]]
        ring += [Vector((-q.x, q.y, q.z)) for q in inner[:-1]] + inner[::-1]
        rings.append(ring)
    p.add(loft(rings, lambda b, side: HAIR_D if side > 15 else HAIR_L if side in (3, 4, 8, 11, 12) and b > 1 else HAIR))


TILT = -0.050                            # the cap lies a little lower at the back


def oval(z, w, front, back, tilt=TILT, seam=0.0, count=24, power=2.35):
    """A ring of the cap. tilt: how much higher the back lies than the front, per stud. seam: how far every third point is
    pulled in, where two pieces of cloth meet."""
    out = []
    for i in range(count):
        a = 2 * math.pi * (i + .5) / count
        c, s = math.cos(a), math.sin(a)
        k = 1 - (seam if i % 3 == 1 else 0)
        y = (back if s > 0 else front) * abs(s) ** (2 / power) * k
        out.append(Vector((w * math.copysign(abs(c) ** (2 / power), c) * k, y, z + y * tilt)))
    return out


def cap_on_head(p):
    # a flat, soft cap: a narrow band, and a crown that is highest at the back and slopes down to the peak
    rings = [oval(4.664, .478, -.488, .500), oval(4.773, .484, -.494, .506), oval(4.789, .515, -.532, .530, tilt=-.010), oval(4.858, .548, -.572, .560, tilt=.035, seam=.02),
             oval(4.965, .532, -.500, .560, tilt=.085, seam=.03), oval(5.048, .430, -.330, .490, tilt=.070, seam=.03), oval(5.088, .220, -.110, .290, tilt=.030, seam=.03)]
    crown = loft(rings, [PINK, "Ink", "Graphite", "Graphite", "Graphite", "Graphite"])
    p.add(crown.paint("Ink", lambda c, n: n.z < -.9))
    # eight raised seams between the pieces of cloth, from the edge to the button
    for i in range(1, 24, 3):
        line = [ring[i] for ring in rings[3:]]
        line.append(Vector((line[-1].x * .2, .085 + (line[-1].y - .085) * .2, 5.080)))
        around = Vector((-line[0].y, line[0].x, 0)).normalized()
        out = [Vector((line[0].x, line[0].y, 0)).normalized() + Vector((0, 0, up)) for up in (0, .5, 1.6, 4, 9)]
        seam = [[q + n.normalized() * u + around * v for u, v in ((.016, -.012), (.021, .012), (-.050, .020), (-.050, -.020))] for q, n in zip(line, out)]
        p.add(loft(seam, "Ink"))
    p.add(lathe([(.066, 5.05), (.066, 5.124), (.044, 5.146)], 8, PINK, at=(0, .085, 0)))
    # a short peak
    rows = []
    for i in range(9):
        a = math.radians(-54 + 108 * i / 8)
        f = math.cos(a * 90 / 58)
        inner = Vector((.455 * math.sin(a), -.460 * math.cos(a) ** .55, 4.708 - .030 * (1 - f)))
        outer = Vector((.500 * math.sin(a), -.490 * math.cos(a) ** .55 - .150 * f ** .7, 4.698 - .034 * (1 - f)))
        rows.append([inner + Vector((0, 0, .022)), outer + Vector((0, 0, .012)), outer + Vector((0, .004, -.020)), inner + Vector((0, 0, -.022))])
    p.add(loft(rows, "Ink"))


def pencil(p):
    """Behind his left ear, tight against the hair. It points forward and a little up."""
    a, b = Vector((.462, .250, 4.500)), Vector((.496, -.190, 4.592))
    d = (b - a).normalized()
    p.add(rod([a, a + d * .045, a + d * .37, b, b + d * .028], (.029, .029, .029, .013, .011), ["Cream", "Hair Blonde", "Hair Blonde Light", "Ink"], 6))


def head(p):
    face = face_surface()
    p.add(face)
    eyes(p)
    face_parts(p, face)
    hair(p)
    beard(p, face)
    mustache(p, face)
    cap_on_head(p)
    pencil(p)


# --- the body --------------------------------------------------------------------

# the jacket: height, half width, half depth, front to back, half the width of the opening, how much lower the front lies
JACKET = [(2.462, .512, .352, .005, .150, 0), (2.560, .518, .358, .003, .146, 0), (2.572, .498, .338, .003, .146, 0), (2.850, .528, .362, -.010, .125, 0),
          (3.305, .588, .334, .0, .122, 0), (3.500, .620, .292, .008, .160, .02), (3.600, .605, .250, .015, .188, .12), (3.668, .530, .225, .018, .180, .19), (3.718, .370, .190, .022, .165, .25)]


def upper_torso(p):
    # the shirt: only the front, which shows in the opening
    shirt = []
    for z in (2.50, 2.85, 3.50, 3.64):
        _, d, y, _, t = between(JACKET, z)
        shirt.append([Vector((a, y + b, z + b * t)) for a, b in ((-.30, .015 - d), (.30, .015 - d), (.30, 0), (-.30, 0))])
    p.add(loft(shirt, "Graphite"))
    p.add(box((1.35, 0.20, 0.17), at=(0, 0.01, SHOULDER[2] - 0.04), color="Denim"))                  # the arms turn around this
    p.add(loft([sec(3.56, 0.166, 0.182, 0, -0.024), sec(3.66, 0.170, 0.172, 0, 0.005), sec(3.93, 0.150, 0.150, 0, 0.02)], SKIN))
    # the open jacket: one solid shape with a notch in front
    rings = []
    for z, w, d, y, half, t in JACKET:
        k = w - .40 if z < 3.4 else .40 * d            # one straight fold at x = 0.40 in front and at the back, so patches lie flat
        side = [(half, -d - .014), (half + .075, -d - .012), (w - k, -d), (w, -d + k), (w, d - k), (w - k, d)]
        outline = side + [(0, d + .012)] + [(-a, b) for a, b in reversed(side)] + [(-half + .01, -d + .10), (half - .01, -d + .10)]
        rings.append([Vector((a, y + b, z + b * t)) for a, b in outline])

    def color(b, side):
        if b == 0 or side in (0, 11):
            return "Denim Light"
        return "Denim Dark" if side in (12, 13, 14) or b == 1 else "Denim"
    jacket, jacket_rings = split(loft(rings, color)), rings
    p.add(jacket)
    front, back = lambda x, z, turn=0: Cloth(jacket, (x, 0, z), (0, 1, 0), turn), lambda x, z, turn=0: Cloth(jacket, (x, 0, z), (0, -1, 0), turn)

    # chest pocket on his left, with a flap
    p.add(sheet(jacket, [[(x, z) for x in (.212, .400, .462)] for z in (3.040, 3.250)], (.042, .030), "Denim Light", 0.08))
    p.add(sheet(jacket, [[(.202, 3.205), (.400, 3.190), (.472, 3.205)], [(.202, 3.290), (.400, 3.290), (.472, 3.290)]], (.066, .046), "Denim"))
    # patches and mending
    front(-.350, 2.800).patch(p, (-.148, -.050, .148), (-.190, .050, .312), 2, 3)
    back(.0, 3.300).patch(p, (-.257, 0, .257), (-.282, .005, .200, .298), 4, 4)
    front(0, 3.232).rows(p, (-.452, -.350, -.248))
    front(0, 2.760).rows(p, (.248, .350, .450))

    # the collar lies folded over around the neck and ends in two points
    rings = []
    for i in range(9):
        a = math.radians(24 + 312 * i / 8)
        s, c = math.sin(a), math.cos(a)
        f = (1 + c) / 2                       # 1 in front, 0 at the back
        tip = .055 if i in (0, 8) else 0
        put = lambda r, z: Vector((r * s, .022 - r * c * (1.0 if c > 0 else .96), z))
        rings.append([put(.212, 3.56), put(.232 + .02 * f, 3.845 - .135 * f), put(.272 + .02 * f, 3.848 - .140 * f), put(.372 - .015 * f, 3.665 - .080 * f - tip + .055 * s * s), put(.335 - .02 * f, 3.640 - .075 * f - tip + .055 * s * s)])
    p.add(loft(rings, lambda _, side: ("Denim Dark", "Denim Light", "Denim Light", "Denim Dark", "Denim")[side]), label="collar")

    # --- the rolled-up screen, lying across his lower back ---
    n, outline = 7, []
    for i in range(n + 1):                    # the loose edge of the roll makes a small step
        a = 2 * math.pi * i / n + math.radians(62)
        r = ROLL_R - .022 * (1 - i / n)
        outline.append((r * math.cos(a), r * math.sin(a)))
    long = 2 * (ROLL_HALF - ROLL_END) + .06
    roll = prism(outline, long, "X", at=ROLL, color="Gunmetal").paint("Gunmetal Light", lambda c, q: q.z > .55)
    p.add(roll, label="back")
    for s in (1, -1):
        end = lathe([(.151, 0), (.151, ROLL_END - .022), (.128, ROLL_END), (.048, ROLL_END - .014)], 10, PINK, axis="right").paint("Ink", lambda c, n: n.x > .9 and math.hypot(c.y, c.z) < .02).move(ROLL.x + ROLL_HALF - ROLL_END, ROLL.y, ROLL.z)
        p.add(end if s > 0 else end.mirror("X"), label="back")
    # two straps: from the buckle in front over the shoulder to the roll, without a gap. They bend wherever the jacket does
    def on_ring(z, x, behind):
        ring = [Vector(q) for q in rows[z]] if z in rows else None
        if ring is None:                      # between two rings
            low, high = max(k for k in rows if k < z), min(k for k in rows if k > z)
            a, b = on_ring(low, x, behind), on_ring(high, x, behind)
            return a.lerp(b, (z - low) / (high - low))
        line = ring[3:7] if behind else ring[:4]
        for a, b in zip(line, line[1:]):
            if min(a.x, b.x) <= x <= max(a.x, b.x) and a.x != b.x:
                return a.lerp(b, (x - a.x) / (b.x - a.x))
    rows = {row[0]: ring for row, ring in zip(JACKET, jacket_rings)}
    for s in (1, -1):
        path = [(3.400, 0), (3.500, 0), (3.600, 0), (3.668, 0), (3.718, 0), (3.718, 1), (3.668, 1), (3.600, 1), (3.500, 1), (3.305, 1), (2.960, 1)]
        sides = [[on_ring(z, STRAP_X + k, behind) for z, behind in path] for k in (.050, -.050)]
        middle, ring = [(a + b) / 2 for a, b in zip(*sides)], []
        for i, (a, b) in enumerate(zip(*sides)):
            d = (middle[min(i + 1, len(path) - 1)] - middle[max(i - 1, 0)]).normalized()
            u = Vector((1, 0, 0)).cross(d).normalized()
            u = u if u.dot(middle[i] - Vector((STRAP_X, 0, 3.3))) > 0 else -u
            ring.append([a - u * .035, a + u * .025, b + u * .032, b - u * .035])
        belt = loft(ring, "Leather")
        q, n = surface(jacket, (STRAP_X, -2, 3.400), (0, 1, 0))
        buckle = place(box((.135, .100, .075), color="Gunmetal Light"), q, n)
        loop = lathe([(.163, -.050), (.163, .050)], 10, "Leather", axis="right", at=(STRAP_X, ROLL.y, ROLL.z))
        for shape, label in ((belt, "collar"), (buckle, "collar"), (loop, "back")):
            p.add(shape if s > 0 else shape.mirror("X"), label=label)


def lower_torso(p):
    p.add(loft([
        sec(1.84, .13, .13, 0, 0),
        sec(1.92, .30, .18, 0, 0),
        sec(2.06, .425, .245, 0, .01),
        sec(2.20, .470, .305, 0, .015),
        sec(2.44, .44, .29, 0, .02),
        sec(2.68, .22, .15, 0, .02)], "Cocoa"))
    p.add(strap(((2.290, .490, .335, 0, .014, 0), (2.430, .482, .330, 0, .016, 0)), "Leather"))
    p.add(box((.165, .07, .145), at=(0, -.330, 2.362), color="Gunmetal Light", bevel=.018).panel("front", .034, .016, "Ink", "Gunmetal"))
    # Tripwire: a large spool of wire that hangs on a loop
    r = [(.176, -.217), (.176, -.187), (.147, -.183), (.161, -.092), (.147, 0), (.161, .092), (.147, .183), (.176, .187), (.176, .217)]
    p.add(lathe(r, 8, colors=["Ink", "Ink", PINK, PINK_D, PINK, PINK_D, "Ink", "Ink"], at=SPOOL))
    p.add(box((.075, .17, .075), at=(SPOOL.x, -.325, SPOOL.z + .205), color="Leather"))
    # Barrier: three panels, folded together and held by one band
    panels = []
    for i, (x, turned, c) in enumerate(((-.112, 14, "Gunmetal"), (0, -14, "Gunmetal Light"), (.112, 14, "Gunmetal"))):
        panels.append(prism([(-.052, -.160), (.052, -.160), (.052, .130), (.026, .165), (-.026, .165), (-.052, .130)], .085, color=c).rotate(0, 0, turned).move(x, 0, .030 if i == 1 else 0))
    panels.append(box((.376, .132, .200), at=(0, 0, -.008), color=PINK))
    p.add(Group(*panels).rotate(0, 0, 24).move(*PANELS))
    p.add(box((.16, .10, .06), at=(PANELS.x - .02, PANELS.y + .085, 2.385), color="Leather"))


def hand_of(hand):
    """A bare left hand, closed around a bar that runs from front to back. The same shape as Haze's."""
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
    """The left arm: a sleeve that is folded up to just below the elbow. The right arm is its mirror image. Returns the sleeve."""
    ex, ey, ez = ELBOW
    wx, wy, wz = WRIST
    sleeve = loft([*cap(ELBOW, .154, False), sec(ez, .154, .166, ex, ey), sec(3.045, .156, .172, .792, .038, tilt=-.20), sec(3.105, .178, .196, .782, .036, tilt=-.16),
                   sec(3.170, .164, .184, .771, .033, tilt=-.06), sec(3.300, .172, .194, .748, .026), sec(3.420, .176, .198, .720, .018), sec(3.530, .164, .192, .682, .012), sec(3.610, .130, .166, .640, .010),
                   sec(3.665, .085, .125, .600, .010), sec(3.690, .050, .085, .575, .010)], lambda b, _: "Denim Dark" if b == 3 else "Denim")
    sleeve = split(sleeve)
    upper.add(sleeve)
    lower.add(loft([
        sec(wz - .06, .040, .05, wx, wy),
        sec(wz, .080, .088, wx, wy),
        sec(2.54, .088, .100, wx, wy + .005),
        sec(2.66, .112, .128, .834, -.004),
        sec(2.80, .128, .142, .82, .018)], SKIN))
    lower.add(loft([sec(2.775, .120, .132, .822, .014), sec(2.850, .152, .164, .815, .026), sec(ez, .150, .162, ex, ey), *cap(ELBOW, .150, True)], "Denim"))
    lower.add(strap(((2.700, .148, .162, .832, .000, -.05), (2.845, .164, .178, .818, .022, -.05)), "Denim Light"))      # the cuff is folded over twice
    lower.add(strap(((2.815, .158, .172, .820, .018, -.05), (2.880, .162, .176, .812, .028, -.05)), "Denim Light"))
    hand_of(hand)
    return sleeve


def leg(upper, lower, foot):
    """The left leg. The right leg is its mirror image. Returns the thigh."""
    hx, hy, hz = HIP
    kx, ky, kz = KNEE
    ax, ay, az = ANKLE
    thigh = loft([
        *cap(KNEE, .206, False),
        sec(kz, .206, .220, kx, ky),
        sec(1.30, .216, .234, .300, -.016, tilt=-.10),
        sec(1.56, .244, .266, .296, -.004),
        sec(1.82, .270, .294, .288, 0),
        sec(hz + .03, .250, .282, hx, hy),
        *cap((hx, hy, hz + .03), .235, True)], "Cocoa")
    thigh = split(thigh)
    upper.add(thigh)
    lower.add(loft([
        sec(.660, .150, .160, .328, .055),
        sec(.730, .200, .214, .326, .050),
        sec(.800, .208, .224, .323, .040),
        sec(.862, .196, .210, .320, .030),
        sec(1.010, .206, .222, .311, .006),
        sec(kz, .202, .216, kx, ky),
        *cap(KNEE, .202, True)], lambda b, _: "Cocoa Dark" if b == 2 else "Cocoa"))
    # turned up at the ankle: a wide band with a second, narrow fold on top
    lower.add(strap(((.560, .226, .242, .333, .062, 0), (.725, .234, .250, .327, .051, 0)), "Cocoa Light"))
    lower.add(strap(((.705, .222, .238, .328, .053, 0), (.768, .226, .242, .325, .046, 0)), "Cocoa Light"))
    lower.add(loft([*cap(ANKLE, .14, False), sec(az, .14, .145, ax, ay), sec(.70, .160, .172, .330, .058)], "Leather"))

    # a sturdy work boot, built straight ahead and then turned out a little
    shape = [loft([slab(y, w, lo, hi, c=.55) for y, w, lo, hi in (
        (-.350, .194, .06, .325), (-.21, .190, .06, .385), (-.08, .184, .06, .465), (.10, .186, .06, .48), (.27, .184, .06, .44), (.365, .155, .06, .38), (.402, .100, .07, .28))], "Leather")]
    shape.append(loft([slab(y, w, lo, hi, c=.55) for y, w, lo, hi in ((-.562, .110, .07, .215), (-.512, .178, .06, .290), (-.42, .210, .06, .335), (-.325, .212, .06, .352), (-.295, .175, .08, .320))], "Leather"))
    shape.append(loft([sec(.30, .184, .200, 0, ay + .02), sec(.44, .186, .202, 0, ay + .010), sec(.62, .180, .192, 0, ay)], "Leather"))
    shape.append(loft([slab(y, w, 0, h, c=.25) for y, w, h in ((-.578, .115, .100), (-.525, .188, .105), (-.40, .228, .105), (-.20, .214, .100), (.02, .202, .100), (.28, .204, .105), (.385, .168, .105), (.418, .110, .100))], "Ink"))
    for y, z, w in ((-.255, .378, .175), (-.180, .414, .175), (-.108, .462, .170)):                        # laces
        shape.append(box((w, .036, .042), at=(0, y, z), color="Ink", rot=(28, 0, 0)))
    foot.add(Group(*shape).move(ax, 0, 0).spin(6, "Z", (ax, ay, 0)))
    return thigh


def build(m):
    head(m.body("Head"))
    upper_torso(m.body("UpperTorso"))
    lower_torso(m.body("LowerTorso"))
    base = {}
    for side in ("Left", "Right"):
        for names, make in ((("UpperArm", "LowerArm", "Hand"), arm), (("UpperLeg", "LowerLeg", "Foot"), leg)):
            limb = [m.body(side + n) for n in names]
            base[side + names[0]] = limb[0], make(*limb)
            if side == "Right":
                for part in limb:
                    part.mirror("X")
    # what is on one side only: a patch on the left sleeve and on the right knee, and mending on the right sleeve
    p, sleeve = base["LeftUpperArm"]
    Cloth(sleeve, (.76, .022, 3.325), (-1, 0, 0)).patch(p, (-.170, -.100, .100, .165), (-.134, -.025, .095, .222), 2, 3, long=.060)
    p, sleeve = base["RightUpperArm"]
    Cloth(sleeve, (-.76, .022, 3.360), (1, 0, 0)).rows(p, (-.136, 0, .136))
    p, thigh = base["RightUpperLeg"]
    Cloth(thigh, (-.300, 0, 1.385), (0, 1, 0)).patch(p, (-.201, -.103, .103, .201), (-.225, -.062, .175, .320), 3, 4)


run(MODEL, build)
