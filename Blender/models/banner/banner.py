"""banner: a proud sign painter with a braid around her head like a crown, dungarees, and a sign with a closed eye on her back."""
import math

import bmesh
import numpy as np
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from oc import *
from oc.check import _overlap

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

SKIN, LIGHT, SHADE = "Skin Brown", "Skin Brown Light", "Skin Brown Dark"
HAIR, HAIR_L = "Hair Brown", "Hair Brown Light"

TORSO = ("UpperTorso", "LowerTorso")
LEGS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperLeg", "LowerLeg", "Foot"))
ARMS = tuple(f"{s}{b}" for s in ("Left", "Right") for b in ("UpperArm", "LowerArm", "Hand"))

# the sign on her back: its middle, and how far its corners lie from there
SIGN = Vector((0, 0, 3.10))
SIGN_R = 0.474

MODEL = Model(
    name="banner",
    kind="agent",
    size=(2.0, 1.2, 5.15),
    max_triangles=10000,
    colors=["Mustard", "Wine", "Graphite", "Ink", "Leather", "Gunmetal", "Skin Brown", "Hair Brown", "Hair Blonde", "Cream", "Banner"],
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
        Limit("Head with everything on it", ("Head",), width=1.2, depth=1.25, high=5.15),
        Limit("Torso without arms, sign, collar and straps", TORSO, width=1.5, depth=1.05, without=("back", "collar")),
        Limit("Torso with collar and straps, without sign", TORSO, width=1.5, depth=1.15, without=("back",)),
        Limit("Sign on the back", ("UpperTorso",), width=0.95, back=0.555, only=("back",)),
        Limit("Hips and both legs", ("LowerTorso", *LEGS), width=1.35, depth=1.05),
        Limit("Whole body", ("Head", *TORSO, *ARMS, *LEGS), width=2.0),
    ],
    closeups=[
        Closeup("left hand, from the front and inside", at=(0.76, -0.05, 2.22), size=0.8, view=(-0.55, -1, 0.15)),
        Closeup("right hand, from outside", at=(-0.78, -0.05, 2.25), size=0.8, view=(-1, -0.7, 0.2)),
        Closeup("left forearm and hand, as in first person", at=(0.85, -0.02, 2.62), size=1.1, view=(0.25, 0.8, 1)),
        Closeup("band around the left forearm", at=(0.84, -0.02, 2.62), size=0.7, view=(0.9, -0.8, 0.4)),
        Closeup("chest with dungarees, pocket and brushes", at=(0, -0.3, 3.2), size=1.7, view=(-0.35, -1, 0.15)),
        Closeup("pocket with brushes", at=(0, -0.35, 3.17), size=0.75, view=(0.3, -1, 0.35)),
        Closeup("back with sign and crossed straps", at=(0, 0.35, 3.15), size=1.7, view=(0.5, 1, 0.35)),
        Closeup("sign from the side", at=(0, 0.35, 3.15), size=1.5, view=(1, 0.35, 0.1)),
        Closeup("shoulder with collar and strap", at=(0.25, 0, 3.60), size=1.2, view=(0.7, -0.5, 0.9)),
        Closeup("the same shoulder from behind and above", at=(0.25, 0.1, 3.60), size=1.2, view=(0.55, 0.8, 0.9)),
        Closeup("belt on the right, stack of signs", at=(-0.28, -0.3, 2.35), size=1.1, view=(-0.6, -1, 0.2)),
        Closeup("belt on the left, felt disc", at=(0.30, -0.3, 2.30), size=1.1, view=(0.5, -1, 0.2)),
        Closeup("braid from behind and above", at=(0, 0.1, 4.75), size=1.5, view=(0.35, 1, 0.75)),
        Closeup("parting and braid from the front and above", at=(0, -0.1, 4.75), size=1.4, view=(-0.3, -1, 0.9)),
        Closeup("left ear with earring and brush", at=(0.42, 0.05, 4.55), size=1.15, view=(1, -0.3, 0.1)),
        Closeup("right ear with earring", at=(-0.42, 0.05, 4.55), size=1.15, view=(-1, -0.3, 0.1)),
        Closeup("paint on the left leg", at=(0.33, -0.1, 1.35), size=1.6, view=(0.5, -1, 0.15)),
        Closeup("boots and turn-ups", at=(0.2, -0.05, 0.42), size=1.5, view=(0.8, -1, 0.5)),
        Closeup("boots from behind", at=(0, 0.2, 0.5), size=1.6, view=(-0.4, 1, 0.3)),
    ],
    known_problems=[
        "The accent stays far below 10%. That is on purpose: the paint is a few flat splashes again, as in the sketch.",
        "In the outline from behind the sign hardly shows: her body has a normal width, so only the tips of the two side corners stick out. The top corner stays below the collar, because the braid would cut into it when the head looks up or turns.",
        "Hair Brown has two tones that lie close together. They take turns in the braid, but from 16 studs it still reads by its shape and its shadows more than by its colors.",
        "Seen from her right the paint brush in her hair points almost at the viewer, so only its two ends show there.",
        "When she aims a rifle, her right forearm sinks into the bib and covers the brushes in the pocket. The hold and the skeleton decide where that arm goes.",
        "Her age reads as thirties. There are no wrinkles: as thin shapes they looked like scratches.",
    ],
    rounds=10,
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


def tidy(bm, least, flat=.005):
    """Removes the slivers of a sheet: a point close to a fold moves onto that fold, so every face stays flat."""
    while True:
        bm.normal_update()
        found = None
        for e in bm.edges:
            if e.calc_length() < least:
                found = e.verts
                break
        for g in () if found else bm.faces:
            if len(g.verts) == 3:
                e = max(g.edges, key=lambda e: e.calc_length())
                if 2 * g.calc_area() / e.calc_length() < flat:
                    v = next(v for v in g.verts if v not in e.verts)
                    found = v, min(e.verts, key=lambda q: (q.co - v.co).length)
                    break
        if not found:
            return
        a, b = sorted(found, key=lambda v: -len(v.link_faces))
        to = a.co.copy() if len(a.link_faces) > len(b.link_faces) else (a.co + b.co) / 2
        bmesh.ops.pointmerge(bm, verts=[a, b], merge_co=to)
        bmesh.ops.delete(bm, geom=[e for e in bm.edges if not e.link_faces], context="EDGES")


def sound(splash_, solid):
    """Whether a splash is thick enough everywhere, and none of its faces nearly lies in the same plane as the cloth."""
    tree = BVHTree.FromPolygons(splash_.v, splash_.f)
    planes = []
    for shape in (splash_, solid):
        found = []
        for f in shape.f:
            a, b, c = (shape.v[i] for i in f[:3])
            n = (b - a).cross(c - a).normalized()
            corners = [np.array([shape.v[i][:] for i in (f[0], *k)]) for k in zip(f[1:], f[2:])]
            found.append((n, n.dot(a), sum((shape.v[i] for i in f), Vector()) / len(f), corners))
        planes.append(found)
    for n, far, middle, mine in planes[0]:
        hit = tree.ray_cast(middle - n * 1e-4, -n)
        if n.length < .5 or hit[0] is not None and hit[1].dot(n) < -.4 and hit[3] < .021:
            return False
        if any(n.dot(m) > .9997 and abs(far - other) < .009 and any(_overlap(s, t, np.array(n[:])) for s in mine for t in theirs) for m, other, _, theirs in planes[1]):
            return False
    return True


def drape(shape, at, toward, outline, color):
    """A splash of paint, turned by a few degrees or moved a little up or down if it would have a sliver somewhere."""
    solid = shape.finished()
    for up, turned, least in ((u, a, k) for u in (0, .015, -.015, .03, -.03, .045, -.045) for a in (0, 3, -3, 6, -6, 9, -9, 12, -12) for k in (.012, .006, .020)):
        s, c = math.sin(math.radians(turned)), math.cos(math.radians(turned))
        made = drape_once(solid, Vector(at) + Vector((0, 0, up)), toward, [(x * c - y * s, x * s + y * c) for x, y in outline], color, least).finished()
        if sound(made, solid):
            return made
    raise ValueError(f"No clean splash of {color} at {at}")


def drape_once(solid, at, toward, outline, color, least, out=0.014, root=0.07):
    """A flat splash that follows every fold of a shape. at: a point in front of its middle. toward: the direction from there to the shape.
    outline: (a, b) around the middle, seen by someone who looks at it: a to the right, b up. Every point must be in sight of the middle."""
    d, at = Vector(toward).normalized(), Vector(at)
    a = d.cross(Vector((0, 0, 1))).normalized()
    b = a.cross(d)
    pieces = []
    for face in solid.f:
        p = [solid.v[i] for i in face]
        n = sum(((q - p[0]).cross(r - p[0]) for q, r in zip(p[1:], p[2:])), Vector())
        if n.length < 1e-9 or n.normalized().dot(d) > -.12:
            continue
        n.normalize()
        flat = [((q - at).dot(a), (q - at).dot(b)) for q in p][::1]
        if sum(q[0] * r[1] - q[1] * r[0] for q, r in zip(flat, flat[1:] + flat[:1])) < 0:
            flat.reverse()
        for q, r in zip(outline, outline[1:] + outline[:1]):
            poly = [(0.0, 0.0), q, r]
            if q[0] * r[1] - q[1] * r[0] < 0:
                poly.reverse()
            for e, f in zip(flat, flat[1:] + flat[:1]):          # cut off what lies outside this face
                side = lambda t: (f[0] - e[0]) * (t[1] - e[1]) - (f[1] - e[1]) * (t[0] - e[0])
                kept_ = []
                for s, t in zip(poly, poly[1:] + poly[:1]):
                    u, v = side(s), side(t)
                    if u >= 0:
                        kept_.append(s)
                    if (u > 0 > v) or (u < 0 < v):
                        kept_.append((s[0] + (t[0] - s[0]) * u / (u - v), s[1] + (t[1] - s[1]) * u / (u - v)))
                poly = kept_
                if len(poly) < 3:
                    break
            size = abs(sum(s[0] * t[1] - s[1] * t[0] for s, t in zip(poly, poly[1:] + poly[:1]))) if len(poly) > 2 else 0
            if size > 1e-7:
                spots = [at + a * s + b * t for s, t in poly]
                pieces.append([q + d * ((p[0] - q).dot(n) / d.dot(n)) for q in spots])
    bm = bmesh.new()
    for piece in pieces:
        bm.faces.new([bm.verts.new(q) for q in piece])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=4e-4)
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(.05), verts=bm.verts, edges=bm.edges)
    tidy(bm, least)
    rim = [e for e in bm.edges if len(e.link_faces) == 1]
    top, low = {}, {}
    for v in bm.verts[:]:                    # every face of the splash lies equally far from the cloth, also around a fold
        ns = np.array([g.normal[:] for g in v.link_faces])
        ns *= -np.sign(ns @ np.array(d[:]))[:, None]
        away = Vector(np.linalg.lstsq(ns, np.ones(len(ns)), rcond=.05)[0])
        top[v], low[v] = v.co + away * out, bm.verts.new(v.co + d * root)
    for g in bm.faces[:]:
        bm.faces.new([low[v] for v in reversed(g.verts)])
    for e in rim:
        q, r = e.verts
        bm.faces.new((q, r, low[r], low[q]))
    for v, q in top.items():
        v.co = q
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.verts.index_update()
    v, f = [q.co.copy() for q in bm.verts], [tuple(q.index for q in g.verts) for g in bm.faces]
    bm.free()
    return raw(v, f, color)


# splashes of paint: (degrees, distance from the middle). The largest has a drip, the small ones are plain flat shapes
BLOT = ((2, 1.06), (38, .72), (74, 1.02), (112, .78), (150, 1.08), (190, .74), (222, .96), (248, .84), (260, 1.46), (281, 1.46), (293, .82), (328, .96))
FOUR = ((18, 1.0), (102, .84), (190, 1.06), (281, .92))
FIVE = ((8, 1.06), (76, .88), (148, 1.0), (214, .86), (292, 1.08))
SIX = ((0, 1.08), (55, .82), (112, 1.02), (176, .88), (236, 1.04), (300, .80))


def splash(kind, size, flip=1, turned=0):
    """The outline of a splash of paint. flip: -1 for its mirror image."""
    return [(size * r * math.cos(math.radians(a + turned)) * flip, size * r * math.sin(math.radians(a + turned))) for a, r in kind]


# --- the head --------------------------------------------------------------------

EYE = Vector((0.190, -0.226, 4.438))     # the middle of the left eyeball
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
    "under": (-0.15, 0.19, 2.0, [(0, 4.06, 0), (.02, 4.06, 0), (.045, 4.06, 0), (.07, 4.06, 0), (.095, 4.065, 0), (.12, 4.07, 0), (.14, 4.075, 0), (.16, 4.08, 0), (.178, 4.09, 0)], 4.10, 4.14),
    "jaw": (-0.404, 0.354, 1.85, [(0, 3.978, 0), (.044, 3.978, 0), (.088, 3.983, 0), (.132, 3.998, 0), (.180, 4.020, 0), (.230, 4.052, 0), (.277, 4.092, 0), (.315, 4.134, 0), (.341, 4.178, 0)], 4.20, 4.17),
    "chin": (-0.430, 0.380, 1.95, [(0, 4.034, .024), (.046, 4.034, .022), (.092, 4.040, .014), (.140, 4.054, .006), (.196, 4.078, .004), (.248, 4.106, .002), (.298, 4.138, 0), (.340, 4.172, 0), (.366, 4.212, 0)], 4.24, 4.22),
    "dip": (-0.430, 0.400, 2.0, [(0, 4.084, .002), (.046, 4.084, .002), (.092, 4.092, .002), (.142, 4.112, 0), (.200, 4.134, 0), (.256, 4.160, .003), (.310, 4.188, .003), (.352, 4.216, 0), (.384, 4.248, 0)], 4.27, 4.265),
    "lip_low": (-0.446, 0.414, 2.15, [(0, 4.110, .017), (.050, 4.113, .016), (.102, 4.136, .008), (.156, 4.196, 0), (.205, 4.180, 0), (.258, 4.198, .003), (.311, 4.220, 0), (.356, 4.245, 0), (.390, 4.272, 0)], 4.295, 4.30),
    "lip_in": (-0.449, 0.420, 2.2, [(0, 4.158, .024), (.050, 4.160, .022), (.102, 4.172, .012), (.156, 4.200, 0), (.215, 4.204, .007), (.262, 4.224, .006), (.314, 4.242, .004), (.362, 4.268, 0), (.396, 4.292, 0)], 4.315, 4.33),
    "lip_up": (-0.449, 0.424, 2.2, [(0, 4.172, .020), (.050, 4.174, .019), (.102, 4.184, .010), (.156, 4.203, 0), (.207, 4.222, .007), (.262, 4.242, .007), (.315, 4.262, 0), (.365, 4.284, 0), (.402, 4.307, 0)], 4.33, 4.35),
    "lip_top": (-0.449, 0.429, 2.25, [(0, 4.209, .014), (.034, 4.219, .016), (.096, 4.212, .007), (.156, 4.206, 0), (.209, 4.240, .010), (.264, 4.262, .010), (.318, 4.280, .003), (.367, 4.300, 0), (.407, 4.322, 0)], 4.35, 4.38),
    "nose_low": (-0.451, 0.436, 2.35, [(0, 4.268, .014), (.030, 4.268, .012), (.070, 4.274, .016), (.136, 4.296, .012), (.206, 4.290, .016), (.266, 4.302, .024), (.324, 4.318, .016), (.377, 4.334, .002), (.413, 4.354, 0)], 4.38, 4.42),
    "nose_tip": (-0.453, 0.446, 2.5, [(0, 4.310, .094), (.034, 4.308, .086), (.072, 4.300, .034), (.124, 4.322, .006), (.210, 4.322, .026), (.266, 4.356, .030), (.330, 4.354, .026), (.385, 4.376, .005), (.426, 4.394, 0)], 4.41, 4.47),
    "nose_mid": (-0.453, 0.446, 2.6, [(0, 4.362, .086), (.028, 4.362, .080), (.062, 4.356, .024), (.116, 4.370, -.006), (.192, 4.366, .004), (.266, 4.375, .014), (.330, 4.394, .012), (.387, 4.412, 0), (.426, 4.428, 0)], 4.445, 4.52),
    "eye_low": (-0.453, 0.442, 2.7, [(0, 4.404, .064), (.025, 4.404, .058), ("lid", .098, 4.418, .013), ("lid", .140, 4.402, .015), ("lid", .190, 4.397, .016), ("lid", .243, 4.406, .015), ("lid", .291, 4.432, .024), (.383, 4.447, 0), (.423, 4.462, 0)], 4.475, 4.57),
    "eye_mid": (-0.454, 0.440, 2.7, [(0, 4.445, .048), (.025, 4.445, .043), ("lid", .087, 4.432, .027), ("lid", .140, 4.442, .012), ("lid", .190, 4.444, .012), ("lid", .243, 4.448, .012), ("lid", .310, 4.464, .014), (.386, 4.477, 0), (.421, 4.497, 0)], 4.51, 4.62),
    "eye_top": (-0.454, 0.437, 2.7, [(0, 4.490, .034), (.026, 4.490, .029), ("lid", .096, 4.459, .016), ("lid", .141, 4.482, .020), ("lid", .193, 4.491, .021), ("lid", .247, 4.491, .020), ("lid", .304, 4.476, .016), (.385, 4.510, 0), (.419, 4.530, 0)], 4.54, 4.67),
    "lash": (-0.454, 0.435, 2.7, [(0, 4.515, .026), (.027, 4.515, .022), ("lid", .085, 4.469, .019), ("lid", .135, 4.503, .029), ("lid", .193, 4.516, .031), ("lid", .254, 4.519, .031), ("lid", .328, 4.503, .028), (.385, 4.535, 0), (.418, 4.555, 0)], 4.565, 4.70),
    "crease": (-0.455, 0.433, 2.7, [(0, 4.546, .018), (.030, 4.546, .015), (.079, 4.534, -.024), (.133, 4.548, -.016), (.198, 4.560, -.008), (.264, 4.558, -.004), (.332, 4.544, -.008), (.386, 4.562, 0), (.417, 4.582, 0)], 4.59, 4.73),
    "brow": (-0.457, 0.431, 2.6, [(0, 4.595, .012), (.035, 4.595, .012), (.086, 4.595, .004), (.142, 4.602, .003), (.205, 4.608, .003), (.268, 4.607, .003), (.330, 4.598, .002), (.385, 4.602, 0), (.415, 4.617, 0)], 4.635, 4.77),
    "brow_top": (-0.452, 0.427, 2.5, [(0, 4.664, .002), (.042, 4.664, .002), (.092, 4.666, .002), (.148, 4.668, .002), (.21, 4.670, .002), (.272, 4.668, 0), (.332, 4.656, 0), (.381, 4.645, 0), (.411, 4.640, 0)], 4.65, 4.79),
    "forehead": (-0.396, 0.410, 2.4, [(0, 4.758, 0), (.045, 4.759, 0), (.095, 4.759, 0), (.15, 4.755, 0), (.21, 4.742, .006), (.27, 4.722, .018), (.325, 4.695, .025), (.368, 4.674, .012), (.398, 4.670, 0)], 4.69, 4.815),
    "top": (-0.330, 0.34, 2.2, [(0, 4.795, 0), (.045, 4.795, 0), (.09, 4.795, 0), (.14, 4.795, 0), (.19, 4.792, 0), (.24, 4.787, 0), (.285, 4.780, 0), (.31, 4.775, 0), (.33, 4.775, 0)], 4.785, 4.82),
    "crown": (-0.2, 0.22, 2.0, [(0, 4.825, 0), (.03, 4.825, 0), (.06, 4.825, 0), (.09, 4.825, 0), (.12, 4.825, 0), (.15, 4.825, 0), (.175, 4.825, 0), (.195, 4.825, 0), (.21, 4.825, 0)], 4.825, 4.825),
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
# The smile sits on her left: how far each point of a row goes up there, counted from the middle
SMILE = {"lip_low": (0, .003, .013, .038, .024, .011), "lip_in": (0, .004, .017, .046, .030, .014), "lip_up": (0, .004, .017, .047, .032, .015),
         "lip_top": (0, .003, .016, .045, .032, .015), "nose_low": (0, 0, .002, .012, .016, .010), "nose_tip": (0, 0, 0, 0, .012, .010, .008, .005, .002),
         "eye_low": (0, 0, 0, .003, .005, .004, 0)}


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
        if name in ("nose_tip", "nose_mid", "eye_low", "eye_mid", "eye_top", "lash") and c == 0:
            return LIGHT
        if name == "nose_low" and c < 2:
            return SHADE
        if name == "dip" and c < 2:
            return SHADE
        if name in ("lip_low", "lip_in", "lip_up") and c < 3:
            return {"lip_low": "Wine Light", "lip_in": "Wine Dark", "lip_up": "Wine Light"}[name]
        if name == "nose_mid" and c == 5:
            return LIGHT
        if name == "eye_top" and 2 <= c < 6:
            return "Ink"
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
    colors += [SHADE, HAIR]
    used = sorted({v for f in faces for v in f}, key=repr)
    index = {v: i for i, v in enumerate(used)}
    return raw([pts[v] for v in used], [tuple(index[v] for v in f) for f in faces], colors)


def eyes(p):
    h = lambda r: math.sqrt(EYE_R ** 2 - r * r)
    iris, pupil = 0.069, 0.032
    for s in (1, -1):
        ball = lathe([(0.10, 0.02), (0.150, h(0.150)), (0.112, h(0.112)), (iris, h(iris)), (pupil, h(pupil))], 12, axis="front",
                     colors=["Cream Light", "Cream Light", "Cream Light", "Ink"])
        ball.paint("Ink", "front").paint(HAIR_L, lambda c, n: c.y < -h(iris + 0.002) and c.z < -0.010 and n.y > -0.999)
        p.add(ball.move(EYE.x * s, EYE.y, EYE.z))
        # one light facet, on the same side in both eyes
        p.add(lathe([(0.0185, -0.05), (0.0185, 0.0)], 6, "Cream Light", axis="front",
                    at=(EYE.x * s + 0.024, EYE.y - EYE_R - 0.007, EYE.z + 0.020)))


def on_skin(face, line, color, sink=.05, away=None):
    """A strip that follows the skin, for eyebrows and eyeliner. line: (x, height, half its width, how far it stands out).
    away: one direction for the whole strip, where the skin has too many folds."""
    rings = []
    for x, z, h, out in line:
        (q0, n0), (q1, n1) = (surface(face, (x, -2, z + k), (0, 1, 0)) for k in (-h, h))
        n = Vector(away).normalized() if away else (n0 + n1).normalized()
        rings.append([q0 + n * out, q1 + n * out, q1 - n * sink, q0 - n * sink])
    return loft(rings, color)


def face_parts(p, face):
    # strong, arched eyebrows. The one above the smile lies a little higher
    line = [(.078, 4.616, .018, .018), (.136, 4.640, .024, .025), (.206, 4.666, .024, .025), (.270, 4.664, .018, .018), (.336, 4.620, .010, .012)]
    for s, up in ((1, (.002, .010, .016, .014, .006)), (-1, (0, 0, 0, 0, 0))):
        p.add(on_skin(face, [(x * s, z + u, h, out) for (x, z, h, out), u in zip(line, up)], HAIR, .06))
    # the dark line on the lid ends in a small point
    for s in (1, -1):
        p.add(on_skin(face, [(.302 * s, 4.496, .014, .012), (.332 * s, 4.506, .0145, .012), (.364 * s, 4.528, .0085, .010)], "Ink", .06, (.5 * s, -.85, 0)))
    # ears with a round earring close to the lobe
    for s in (1, -1):
        ear = prism([(-.045, -.055), (-.026, -.108), (.018, -.122), (.052, -.087), (.094, .008), (.102, .070), (.068, .116), (.0, .112), (-.045, .056)],
                    0.085, "X", color=SKIN, bevel=0.016, edge=LIGHT)
        ear.panel("right", 0.022, 0.028, SHADE, SHADE)
        ring = lathe([(.044, -.03), (.056, .002), (.056, .016), (.034, .030)], 8, "Banner", axis="right", at=(.036, .000, -.110))
        ear = Group(ear, ring).spin(-24, "Z").spin(-6, "X").move(0.436, 0.065, 4.420)
        p.add(ear if s > 0 else ear.mirror("X"))
    # the neck leans forward
    p.add(loft([sec(3.76, 0.13, 0.13, 0, 0.03), sec(3.88, 0.162, 0.162, 0, 0.02), sec(4.02, 0.160, 0.170, 0, -0.002),
                sec(4.20, 0.165, 0.175, 0, -0.01)], [SKIN, SKIN, SHADE]))


# --- hair, braid and brush ---
# The hair lies on a rounded shape around the skull. Each half is combed from the parting and the hairline to the side, under the braid
CENTER = Vector((0, 0.02, 4.45))
HAIR_SIZE = dict(side=0.450, front=0.49, back=0.455, up=0.46, down=0.36, power=2.6)
SIDE_POLE = Vector((0.50, 0.15, 0.27)).normalized()
POLE = Vector((0, 0.25, 0.75)).normalized()
BRAID_TOP, BRAID_BACK = Vector((0, -.120, 4.89)), Vector((0, .460, 4.50))        # the braid lies in a slanted ring through these two


def on_hair(d, lift=0.0):
    """The point of the hair in direction d from the middle of the head."""
    k = HAIR_SIZE
    d = d.normalized()
    size = (k["side"], k["front"] if d.y < 0 else k["back"], k["up"] if d.z > 0 else k["down"])
    r = sum((abs(a) / b) ** k["power"] for a, b in zip(d, size)) ** (-1 / k["power"])
    return CENTER + d * (r + lift)


def off_hair(d):
    """The direction away from the hair at the point in direction d."""
    k, q = HAIR_SIZE, on_hair(d) - CENTER
    size = (k["side"], k["front"] if d.y < 0 else k["back"], k["up"] if d.z > 0 else k["down"])
    return Vector([math.copysign((abs(a) / b) ** (k["power"] - 1) / b, a) for a, b in zip(q, size)]).normalized()


def turn(a, b, t):
    """The direction a part t of the way from a to b."""
    return a.normalized().slerp(b.normalized(), t)


# where the hair begins, on her left side: from the middle of the forehead, past the temple and the ear, to the neck
HAIRLINE = [(.013, -.40, 4.782), (.12, -.395, 4.780), (.235, -.355, 4.752), (.325, -.285, 4.698), (.385, -.19, 4.606), (.424, -.10, 4.490),
            (.430, .045, 4.548), (.412, .18, 4.425), (.325, .295, 4.310), (.195, .352, 4.222), (.013, .375, 4.185)]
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


def hair(p):
    line = [Vector(q) - CENTER for q in HAIRLINE + PARTING]
    fine = []
    for a, b in zip(line, line[1:] + line[:1]):
        fine += [a, turn(a, b, .5) * ((a.length + b.length) / 2)]
    parted = len(HAIRLINE) * 2 - 2           # from here on the points lie along the parting
    rows = ((0, -.034, 0), (.07, .004, .3), (.22, .008, .3), (.42, .010, .7), (.62, .010, 1), (.80, .004, .6))
    rings = []
    for t, lift, rib in rows:
        ring = []
        for i, q in enumerate(fine):
            up = lift + rib * (.008 if i % 2 else -.006)
            if t == 0 and i >= parted:
                up = -.026
            v = on_hair(turn(q, SIDE_POLE, t), up)
            v.x = max(v.x, -.006 if v.y > .25 and v.z < 4.56 else .012)      # below the braid both halves meet, without a parting
            ring.append(v)
        rings.append(ring)
    half = loft(rings, lambda _, side: HAIR_L if side // 2 % 5 == 1 else HAIR)
    p.add(half, half.copy().mirror("X"))
    # the scalp that shows in the parting
    way = [Vector((0, *q[1:])) - CENTER for q in [*PARTING[1:], HAIRLINE[0]]]
    way = [d for a, b in zip(way, way[1:]) for d in (a, turn(a, b, .5))] + way[-1:]
    scalp = []
    for d in way:
        q, n = on_hair(d, -.008), d.normalized()
        scalp.append([q + Vector((.022, 0, 0)), q + Vector((-.022, 0, 0)), q + Vector((-.022, 0, 0)) - n * .05, q + Vector((.022, 0, 0)) - n * .05])
    p.add(loft(scalp, SKIN))


def braid_line(count):
    """Points along the middle of the braid, evenly spread: where they lie on the hair, and the direction away from it."""
    middle, along = (BRAID_TOP + BRAID_BACK) / 2, (BRAID_TOP - BRAID_BACK) / 2
    put = lambda a: middle + along * math.cos(a) + Vector((.5 * math.sin(a), 0, 0)) - CENTER
    fine = [put(2 * math.pi * i / 720) for i in range(720)]
    spots = [on_hair(d, .05) for d in fine]
    total, far = 0, []
    for a, b in zip(spots, spots[1:] + spots[:1]):
        far.append(total)
        total += (b - a).length
    out, k = [], 0
    for i in range(count):
        while k < 719 and far[k + 1] <= total * i / count:
            k += 1
        out.append((on_hair(fine[k]), off_hair(fine[k])))
    return out


def braid(p):
    """One thick braid: every strand comes from the edge, crosses over the middle and dives under the next one from the other side."""
    pairs, fine = 14, 8                      # strands that come from each side, and points per pair to measure with
    count = pairs * fine
    line = braid_line(count)
    step = sum((b[0] - a[0]).length for a, b in zip(line, line[1:] + line[:1])) / pairs

    def put(u, v, h, raised=1):
        """u: pairs along the braid. v: to the side. h: above the hair. raised: 0 for what stays on the hair where the braid rises."""
        i = u * fine
        k, f = math.floor(i), i - math.floor(i)
        a, b = line[k % count], line[(k + 1) % count]
        n = a[1].lerp(b[1], f).normalized()
        d = (line[(k + 2) % count][0] - line[(k - 1) % count][0]).normalized()
        full = max(0, math.cos(2 * math.pi * u / pairs)) ** .8              # higher and fuller on top, like a crown
        return a[0].lerp(b[0], f) + d.cross(n).normalized() * v * (1 + .10 * full) + n * (h + .080 * full * raised)

    # a solid core, so nothing shines through between the strands
    p.add(hoop([[put(i / 2, v, h, up) for v, h, up in ((.132, -.045, 0), (.112, .060, 1), (-.112, .060, 1), (-.132, -.045, 0))] for i in range(pairs * 2)], lambda *_: HAIR))
    # along, to the side, height and half width of a strand
    way = [(-.36, .108, .016, .042), (.10, .112, .084, .064), (.44, .064, .112, .074), (.78, -.004, .098, .066), (1.10, -.056, .046, .040)]
    for i in range(pairs * 2):
        s, rings = 1 if i % 2 else -1, []
        for k, (u, v, h, w) in enumerate(way):
            a, b = way[max(k - 1, 0)], way[min(k + 1, len(way) - 1)]
            d = Vector(((b[0] - a[0]) * step, b[1] - a[1])).normalized()
            rings.append([put(i / 2 + u - d.y * w * x / step, (v + d.x * w * x) * s, h + up) for x, up in ((1, -.052), (.60, .028), (-.60, .028), (-1, -.052))])
        p.add(loft(rings, HAIR_L if i // 2 % 2 else HAIR))      # the two tones take turns, pair by pair


def brush(p):
    """A paint brush, stuck slantwise through the crown: in above her forehead, out on her left side."""
    tail, tip = Vector((.055, -.355, 4.862)), Vector((.548, .310, 5.092))
    d = (tip - tail).normalized()
    long = (tip - tail).length
    at = lambda t: tail + d * (long * t)
    p.add(rod([at(t) for t in (0, .030, .30, .72, .725, .80, .805, .87, .94, 1)], (.016, .026, .027, .021, .030, .033, .036, .045, .036, .010),
              ["Hair Blonde Dark", "Hair Blonde", "Hair Blonde", "Gunmetal Light", "Gunmetal Light", "Gunmetal Light", "Banner", "Banner", "Banner"], 6))


def head(p):
    face = face_surface()
    p.add(face)
    eyes(p)
    face_parts(p, face)
    hair(p)
    braid(p)
    brush(p)


# --- the body --------------------------------------------------------------------

# the shirt: height, half width, half depth, front to back, how far the middle of the front sticks out, how much lower the front lies
SHIRT = [(2.475, .440, .285, .02, .01, 0), (2.62, .434, .295, .015, .015, 0), (2.80, .436, .300, .01, .025, 0), (3.05, .446, .312, .0, .035, 0),
         (3.30, .528, .312, .0, .035, 0), (3.50, .580, .285, .01, .02, 0), (3.635, .545, .215, .015, .01, .12), (3.705, .29, .15, .030, .005, .42)]


def upper_torso(p):
    shirt = loft([sec(z, w, d, 0, y, c=.42, front=f, back=.01, tilt=t) for z, w, d, y, f, t in [(2.70, .30, .22, .01, .02, 0), *SHIRT[2:]]], "Mustard")
    p.add(shirt)
    p.add(box((1.35, 0.20, 0.17), at=(0, 0.01, SHOULDER[2] - 0.04), color="Mustard"))               # the arms turn around this
    p.add(loft([sec(3.56, 0.150, 0.165, 0, -0.020), sec(3.67, 0.156, 0.158, 0, 0.008), sec(3.93, 0.140, 0.140, 0, 0.02)], SKIN))
    p.add(sheet(shirt, [[(-w, z), (0, z - .012), (w, z)] for w, z in ((.018, 3.435), (.075, 3.50), (.140, 3.598))], .036, SKIN, .036))

    # the dungarees: high around the waist, and a bib in front
    rows = [(2.470, .034, 0), (2.790, .034, .02), (2.794, .054, .02), (2.868, .052, .06), (2.880, .000, .06)]
    trousers = []
    for z, grow, tilt in rows:
        w, d, y, f, _ = between(SHIRT, z)
        trousers.append(sec(z, w + grow, d + grow, 0, y, c=.42, front=f, back=.01, tilt=tilt))
    waist = loft(trousers, ["Wine", "Wine", "Wine Light", "Wine Light", "Wine Light"])
    p.add(waist)
    edge = [(2.800, .255), (3.050, .242), (3.300, .222), (3.395, .212)]
    bib = p.add(sheet(shirt, [[(-w, z), (0, z), (w, z)] for z, w in edge], .032, "Wine"))
    p.add(sheet(shirt, [[(-w, z), (0, z), (w, z)] for z, w in ((3.345, .226), (3.425, .220))], .052, "Wine Light", .080))
    # the pocket with three brushes
    p.add(sheet(bib, [[(-.118, 2.908), (0, 2.880), (.118, 2.908)], [(-.122, 2.965), (0, 2.965), (.122, 2.965)], [(-.128, 3.078), (0, 3.078), (.128, 3.078)]], .022, "Wine Light"))
    for x, lean, top, color in ((-.074, -7, 3.184, "Cream"), (.002, 2, 3.186, "Banner"), (.076, 9, 3.176, "Hair Blonde")):
        q = surface(bib, (x, -2, 3.06), (0, 1, 0))[0] + Vector((0, .007, 0))
        long = top - 3.000
        tool = rod([(0, 0, 0), (0, 0, long * .38), (0, 0, long * .40), (0, 0, long * .72), (0, 0, long)], (.022, .022, .028, .033, .014),
                   ["Hair Blonde Light" if color != "Hair Blonde" else "Gunmetal Light", "Gunmetal Light", color, color], 5)
        p.add(tool.rotate(0, lean, 0).transform(Matrix.Diagonal((1, .66, 1, 1))).move(q.x, q.y, 3.000))      # flat, so the forearm covers them when she aims
    p.add(drape(waist, (.235, -1, 2.690), (0, 1, 0), splash(FIVE, .066, 1, 12), "Banner"))
    p.add(drape(waist, (-.215, -1, 2.660), (0, 1, 0), splash(FOUR, .046, 1, 20), "Cream"))

    straps(p, Together(shirt, waist, bib))
    collar(p)
    sign(p)


def simpler(path, off):
    """Leaves out the points of a path (point, normal) that lie within off of the line without them."""
    a, b = path[0][0], path[-1][0]
    along = (b - a).normalized()
    far, k = max(((q - a - along * (q - a).dot(along)).length, k) for k, (q, _) in enumerate(path))
    return simpler(path[:k + 1], off)[:-1] + simpler(path[k:], off) if far > off else [path[0], path[-1]]


def straps(p, cloth):
    """Two wide straps, from the bib over the shoulders. They cross on the back, behind the sign, and end on the other side of the waist."""
    top, end = (.350, 3.62), (-.290, 2.700)  # (x, height) where a strap goes over the shoulder, and where it ends at the back
    slant = lambda z: top[0] + (end[0] - top[0]) * (top[1] - min(z, top[1])) / (top[1] - end[1])
    way = []
    for z in np.linspace(end[1], 3.42, 48):  # the back, from low to high
        way.append(surface(cloth, (slant(z), 2, z), (0, -1, 0)))
    for deg in range(40, 141):               # over the shoulder
        a = math.radians(deg)
        ray = lambda x: surface(cloth, (x, 2 * math.cos(a), 3.2 + 2 * math.sin(a)), (0, -math.cos(a), -math.sin(a)))
        x = top[0]
        if deg < 90:
            for _ in range(4):
                x = slant(ray(x)[0].z)
        else:
            x = top[0] - .155 * ((deg - 90) / 60) ** 1.4
        way.append(ray(x))
    q = way[-1][0]
    for z in np.linspace(q.z, 3.300, 14)[1:]:                        # down to the bib
        way.append(surface(cloth, (.190 + (q.x - .190) * (z - 3.300) / (q.z - 3.300), -2, z), (0, 1, 0)))
    way = simpler(way, .012)
    rings = []
    for i, (q, n) in enumerate(way):
        before, after = ((way[k][0] - q).normalized() for k in (max(i - 1, 0), min(i + 1, len(way) - 1)))
        d = (after - before).normalized()
        near = [way[k][1] for k in (max(i - 1, 0), i, min(i + 1, len(way) - 1))]
        n = (near[0] + near[1] * 2 + near[2]).normalized()
        s = d.cross(n).normalized()
        n = s.cross(d)
        high = .040 if i < len(way) - 2 else .030
        rings.append([q + s * .054 - n * .035, q + s * .049 + n * high, q - s * .049 + n * high, q - s * .054 - n * .035])
    strap_ = loft(rings, "Wine Light")
    p.add(strap_, strap_.copy().mirror("X"), label="collar")
    for start, toward in (((.190, -2, 3.365), (0, 1, 0)), ((slant(2.750), 2, 2.750), (0, -1, 0))):      # a button at both ends
        q, n = surface(strap_, start, toward)
        button = place(lathe([(.044, -.04), (.044, .014), (.030, .026)], 6, "Gunmetal Light", axis="front"), q, n)
        p.add(button, button.copy().mirror("X"), label="collar")


def collar(p):
    """The collar of the shirt lies folded over around the neck, open in front, and ends in two points."""
    rings = []
    for i in range(9):
        a = math.radians(26 + 308 * i / 8)
        s, c = math.sin(a), math.cos(a)
        f = (1 + c) / 2                       # 1 in front, 0 at the back
        tip = .070 if i in (0, 8) else 0
        put = lambda r, z: Vector((r * s, .022 - r * c * (1.0 if c > 0 else .96), z))
        rings.append([put(.190, 3.56), put(.205 + .02 * f, 3.835 - .130 * f), put(.245 + .02 * f, 3.838 - .135 * f), put(.335 + .01 * f, 3.665 - .085 * f - tip + .055 * s * s), put(.300 + .01 * f, 3.640 - .080 * f - tip + .055 * s * s)])
    p.add(loft(rings, lambda _, side: ("Mustard Dark", "Mustard Light", "Mustard Light", "Mustard Dark", "Mustard")[side]), label="collar")


def sign(p):
    """A square sign that stands on its point: an Ink edge, a border in the accent and a Graphite middle with a closed eye."""
    r = SIGN_R
    plate = lathe([(r - .016, .368), (r - .016, .432), (r, .432), (r, .490), (r - .020, .506), (r - .052, .506), (r - .056, .520), (r - .206, .520), (r - .216, .496), (r - .32, .496)], 4, axis="back", at=SIGN, spin=45,
                  colors=["Ink", "Ink", "Ink", "Ink", "Ink", "Banner Dark", "Banner", "Banner Dark", "Graphite"]).paint("Ink", "front")
    parts = [plate, box((.24, .16, .24), at=(0, .335, SIGN.z), color="Ink")]
    # the closed eye: one curved line with five short lashes
    n, line = 6, []
    for i in range(n + 1):
        t = 2 * i / n - 1
        line.append(Vector((.150 * t, 0, .058 - .092 * math.cos(t * math.pi / 2 * .92))))
    y0, y1, rings = .468, .528, []
    for i, q in enumerate(line):
        d = (line[min(i + 1, n)] - line[max(i - 1, 0)]).normalized()
        up, h = Vector((-d.z, 0, d.x)), .021 if 0 < i < n else .015
        rings.append([SIGN + q + up * k * h + Vector((0, y, 0)) for k, y in ((-1, y0), (1, y0), (1, y1), (-1, y1))])
    parts.append(loft(rings, "Cream Light"))
    for i, a in ((0, 52), (1.5, 26), (3, 0), (4.5, -26), (6, -52)):
        q = line[int(i)].lerp(line[min(int(i) + 1, n)], i % 1)
        lash = box((.034, y1 - y0 - .004, .092), at=(0, 0, -.041), color="Cream Light").rotate(0, a, 0)
        parts.append(lash.move(*(SIGN + q + Vector((0, (y0 + y1) / 2 - .002, 0)))))
    p.add(*parts, label="back")


def lower_torso(p):
    hips = p.add(loft([
        sec(1.84, .13, .13, 0, 0),
        sec(1.92, .30, .18, 0, 0),
        sec(2.06, .430, .245, 0, .01),
        sec(2.20, .480, .305, 0, .015),
        sec(2.44, .435, .285, 0, .02),
        sec(2.68, .22, .15, 0, .02)], "Wine"))
    belt = p.add(strap(((2.290, .488, .335, 0, .016, 0), (2.425, .474, .328, 0, .018, 0)), "Leather"))
    p.add(box((.165, .07, .145), at=(0, -.325, 2.358), color="Gunmetal Light", bevel=.018).panel("front", .034, .016, "Ink", "Gunmetal"))
    # Pop-up: a stack of three small signs on her right
    q, n = surface(belt, (-.285, -2, 2.36), (0, 1, 0))
    front = [box((.226, .050, .300), color="Ink"), box((.186, .040, .260), at=(0, -.018, 0), color="Banner")]
    for turned in (45, -45):
        front.append(box((.078, .030, .021), at=(.048, -.032, .082), color="Cream Light", rot=(0, turned, 0)))
    stack = [Group(*front).rotate(0, 3, 0).move(.014, -.112, -.020),
             box((.226, .046, .300), color="Gunmetal Light").rotate(0, -5, 0).move(-.014, -.064, .008),
             box((.226, .046, .300), color="Gunmetal").rotate(0, -13, 0).move(-.034, -.018, .030)]
    p.add(place(Group(*stack).move(0, 0, -.050), q, (n.x - .22, n.y, 0)))
    # Mute: a round disc of felt with one line across it, on her left
    q, n = surface(belt, (.285, -2, 2.36), (0, 1, 0))
    disc = lathe([(.130, -.050), (.164, -.018), (.164, .030), (.146, .048), (.134, .048), (.130, .066), (.112, .076)], 12, axis="front",
                 colors=["Gunmetal", "Gunmetal", "Gunmetal Light", "Gunmetal Light", "Banner Dark", "Banner"]).paint("Banner", "front")
    line = box((.044, .050, .232), at=(0, -.066, 0), color="Ink", rot=(0, 45, 0))
    p.add(place(Group(disc, line).move(0, -.030, -.040), q, (n.x + .25, n.y, 0)))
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
    """The left arm: a sleeve that is rolled up to just below the elbow, and a bare forearm. The right arm is its mirror image."""
    ex, ey, ez = ELBOW
    wx, wy, wz = WRIST
    upper.add(loft([*cap(ELBOW, .142, False), sec(ez, .142, .152, ex, ey), sec(3.09, .152, .170, .786, .037, tilt=-.14), sec(3.18, .166, .186, .770, .033, tilt=-.10),
                    sec(3.30, .154, .176, .748, .026), sec(3.51, .160, .186, .684, .012), sec(3.59, .130, .164, .643, .010),
                    sec(3.645, .090, .130, .603, .010), sec(3.675, .050, .085, .575, .010)], "Mustard"))
    lower.add(loft([sec(wz - .06, .040, .05, wx, wy), sec(wz, .076, .084, wx, wy), sec(2.56, .088, .100, .838, -.022), sec(2.80, .112, .124, .825, .012)], SKIN))
    lower.add(loft([sec(2.795, .118, .128, .824, .014), sec(2.86, .144, .156, .815, .026), sec(ez, .138, .148, ex, ey), *cap(ELBOW, .138, True)], "Mustard"))
    # the cuff is rolled up twice: a wide fold with a narrow one on top
    lower.add(loft([sec(2.738, .118, .130, .828, .006, tilt=.08), sec(2.746, .158, .172, .828, .006, tilt=.08), sec(2.836, .172, .188, .820, .020, tilt=.08),
                    sec(2.848, .156, .170, .818, .022, tilt=.08), sec(2.860, .164, .178, .816, .025, tilt=.08), sec(2.890, .160, .173, .813, .029, tilt=.08),
                    sec(2.898, .120, .132, .812, .030, tilt=.08)], lambda b, _: "Mustard Dark" if b in (0, 3) else "Mustard Light"))
    hand_of(hand)


def armband(lower):
    """A wide band of cloth in her accent around the left forearm, with a hem at both edges. She sees it in first person."""
    at = lambda z: between([(2.43, .076, .084, .840, -.030), (2.56, .088, .100, .838, -.022), (2.78, .114, .127, .826, .010)], z)
    rings = []
    for z, grow in ((2.480, -.02), (2.482, .034), (2.510, .039), (2.514, .029), (2.680, .018), (2.684, .028), (2.712, .024), (2.714, -.02)):
        w, d, x, y = at(z)
        rings.append(sec(z, w + grow, d + grow, x, y))
    lower.add(loft(rings, ["Banner Dark", "Banner Dark", "Banner Dark", "Banner", "Banner Dark", "Banner Dark", "Banner Dark"]))


def leg(upper, lower, foot):
    """The left leg. The right leg is its mirror image. Returns the thigh and the shin."""
    hx, hy, hz = HIP
    kx, ky, kz = KNEE
    ax, ay, az = ANKLE
    thigh = upper.add(loft([
        *cap(KNEE, .216, False),
        sec(kz, .216, .230, kx, ky),
        sec(1.33, .228, .248, .301, -.014, tilt=-.10),
        sec(1.58, .252, .278, .297, -.003),
        sec(1.82, .272, .298, .288, 0),
        sec(hz + .03, .250, .282, hx, hy),
        *cap((hx, hy, hz + .03), .235, True)], "Wine"))
    upper.add(sheet(thigh, [[(.180, 1.700), (.270, 1.665), (.360, 1.700)], [(.172, 1.900), (.270, 1.900), (.368, 1.900)]], .026, "Wine Light", toward=(0, -1, 0)))  # a pocket at the back
    rows = [(.690, .150, .160, .333, .058), (.720, .224, .240, .332, .056), (.830, .218, .234, .327, .042), (.900, .230, .248, .322, .030),
            (.985, .214, .230, .315, .012), (1.080, .222, .236, .308, -.006), (kz, .212, .226, kx, ky)]
    shin = lower.add(loft([*(sec(*row) for row in rows), *cap(KNEE, .212, True)], lambda b, _: "Wine Dark" if b == 2 else "Wine"))
    # turned up at the ankle: a wide band with real thickness
    lower.add(loft([sec(.578, .180, .192, .334, .062), sec(.586, .242, .258, .334, .062), sec(.735, .250, .266, .330, .050), sec(.750, .236, .252, .330, .050), sec(.752, .16, .17, .330, .050)], "Wine Light"))
    lower.add(loft([*cap(ANKLE, .150, False), sec(az, .150, .158, ax, ay), sec(.70, .172, .186, .332, .058)], "Leather"))

    # a sturdy work boot, built straight ahead and then turned out a little
    shape = [loft([slab(y, w, lo, hi, c=.58) for y, w, lo, hi in (
        (-.350, .190, .07, .320), (-.24, .186, .07, .380), (-.12, .180, .07, .470), (.0, .180, .07, .530), (.20, .184, .07, .535), (.31, .174, .07, .505), (.385, .115, .08, .39))], "Leather")]
    shape.append(loft([slab(y, w, lo, hi, c=.62) for y, w, lo, hi in ((-.562, .105, .07, .210), (-.514, .172, .07, .285), (-.42, .210, .07, .335), (-.330, .214, .07, .352), (-.305, .178, .08, .320))], "Leather"))
    shape.append(loft([slab(y, w, 0, h, c=.28) for y, w, h in ((-.576, .110, .105), (-.523, .186, .112), (-.40, .228, .112), (-.20, .214, .105), (.02, .202, .105), (.28, .206, .112), (.378, .168, .112), (.416, .110, .105))], "Ink"))
    for y, z, w in ((-.262, .384, .185), (-.186, .428, .182), (-.112, .484, .178)):                        # laces
        shape.append(box((w, .044, .044), at=(0, y, z), color="Ink", rot=(32, 0, 0)))
    foot.add(Group(*shape).move(ax, -.018, 0).spin(6, "Z", (ax, ay, 0)))
    return thigh, shin


def paint_on_legs(legs):
    """A few flat splashes of paint on the trousers, spread unevenly: most of them on her left leg."""
    (lu, thigh, ll, shin), (ru, thigh2, rl, shin2) = legs["Left"], legs["Right"]
    front, back = (0, 1, 0), (0, -1, 0)
    at = lambda x, y, z, d: Vector((x, y, z)) - Vector(d).normalized()
    corner, out, out2 = (-.45, 1, 0), (-1, -.15, 0), (1, .35, 0)
    lu.add(drape(thigh, at(.330, 0, 1.640, corner), corner, splash(BLOT, .134), "Banner"))
    lu.add(drape(thigh, at(.350, 0, 1.385, front), front, splash(FOUR, .044, 1, 30), "Banner"))
    lu.add(drape(thigh, at(.215, 0, 1.440, front), front, splash(FIVE, .040), "Cream"))
    lu.add(drape(thigh, at(.330, 0, 1.480, back), back, splash(SIX, .078), "Banner"))
    ll.add(drape(shin, at(.320, .02, .960, out), out, splash(FIVE, .062, -1), "Banner"))
    ru.add(drape(thigh2, at(-.300, 0, 1.520, out2), out2, splash(SIX, .088, -1, 25), "Banner"))
    ru.add(drape(thigh2, at(-.200, 0, 1.560, back), back, splash(FOUR, .042, -1), "Cream"))
    rl.add(drape(shin2, at(-.290, 0, .960, front), front, splash(FOUR, .048, -1, 10), "Banner"))
    rl.add(drape(shin2, at(-.350, 0, .990, back), back, splash(FIVE, .052, -1, 40), "Banner"))


def build(m):
    head(m.body("Head"))
    upper_torso(m.body("UpperTorso"))
    lower_torso(m.body("LowerTorso"))
    legs = {}
    for names, make in ((("UpperArm", "LowerArm", "Hand"), arm), (("UpperLeg", "LowerLeg", "Foot"), leg)):
        for side in ("Left", "Right"):
            limb = [m.body(side + n) for n in names]
            made = make(*limb)
            if side == "Right":
                for part in limb:
                    part.mirror("X")
            elif make is arm:
                armband(limb[1])
            if make is leg:
                legs[side] = limb[0], made[0], limb[1], made[1]
    paint_on_legs(legs)


run(MODEL, build)
