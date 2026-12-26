"""incognito_dome: a proud striped tent that pops up like an umbrella, with three closed eyes. Nobody can look into it or out of it.

The design in short, for incognito_small: GORES flat panels run from the rim to a round cap in the accent, in turn Wine Light and
Wine. An eye lies in the middle of a Wine Light gore. Six narrow ribs in the accent, two beside each eye, run from the rim to the cap.
levels() gives the profile, eye_outline() the eye.
"""
import math
import os
import sys
from itertools import product
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

import bmesh
from mathutils import Matrix, Vector
from mathutils.geometry import delaunay_2d_cdt

INNER, OUTER, BOTTOM = 20.0, 20.6, -10.0    # from the request
GORES = 24                                  # flat panels around. A multiple of 3, so that the three eyes look the same
ROWS = 8                                    # flat pieces from the rim to the cap
CAP = 84.0                                  # degrees above the floor where the cap begins
SKIN = 20.52                                # the corners of the outside
RAISE = 1.0032                              # ribs, eyes and cap: this much further from the middle, about 0.065
RIB = 0.25                                  # width of a rib
RIBS = (2, 5, 10, 13, 18, 21)               # the ribs in the accent: rib i lies between gore i and gore i + 1. Gore 0 looks to -Y
EYE = 24.5                                  # how many times larger than the eye on her sign
EYE_AT = 12.70                              # the height of its zero point

MODEL = Model(
    name="incognito_dome",
    kind="effect",
    size=(40.7, 40.57, 30.59),
    max_triangles=4000,
    colors=["Wine", "Banner", "Cream"],
    request="Blender/requests/023-loop-banner-objects.md",
    origin="custom",
    palette="agent",
    game=Dome(),
    closeups=[
        Closeup("one eye, straight on", at=(0, -16.5, 12), size=15, view=(0, -1, 0.55)),
        Closeup("end of the eye and a rib", at=(6.5, -15.2, 12), size=6, view=(0.1, -1, 0.35)),
        Closeup("a seam between two panels, and a rib", at=(12.4, -16.2, 1.5), size=4, view=(0.2, -1, 0.35)),
        Closeup("the cap from above", at=(0, 0, 20.4), size=9, view=(-0.4, -1, 1.6)),
        Closeup("the rim at the bottom", at=(12.0, -13.2, -9.6), size=4, view=(0.9, -0.5, -0.8)),
        Closeup("the inside, from below", at=(0, 6, 4), size=38, view=(0, -0.7, -1)),
    ],
    rounds=3,
)


# --- the profile ------------------------------------------------------------------

def polar(radius, around, up):
    """around: degrees from the front (-Y), counterclockwise from above. up: degrees above the floor."""
    a, b = math.radians(around - 90), math.radians(up)
    return Vector((radius * math.cos(b) * math.cos(a), radius * math.cos(b) * math.sin(a), radius * math.sin(b)))


def rib_angle(i):
    return (i + 0.5) * 360 / GORES


def dip(radius, low, high):
    """How close a flat piece of a gore between two heights comes to the middle."""
    half = 180 / GORES
    a, b, c = polar(radius, -half, low), polar(radius, half, low), polar(radius, half, high)
    return abs((b - a).cross(c - a).normalized().dot(a))


def levels():
    """The corners of the inside lie on a sphere with this radius, and the rows end at these heights in degrees.
    Every piece dips equally deep, exactly to INNER: so there are as few rows as possible, and they get taller towards the top."""
    def climb(radius):
        ups = [math.degrees(math.asin(BOTTOM / radius))]
        for _ in range(ROWS):
            low, high = ups[-1], ups[-1] + 40
            for _ in range(60):
                mid = (low + high) / 2
                low, high = (mid, high) if dip(radius, ups[-1], mid) > INNER + 0.004 else (low, mid)
            ups.append(low)
        return ups
    small, large = INNER * 1.001 / math.cos(math.pi / GORES), INNER * 1.05
    for _ in range(60):
        mid = (small + large) / 2
        small, large = (small, mid) if climb(mid)[-1] > CAP else (mid, large)
    return large, climb(large)[:-1] + [CAP]


# --- the eye ----------------------------------------------------------------------

def inside_of(p, polygon):
    odd = False
    for (ax, ay), (bx, by) in zip(polygon, polygon[1:] + polygon[:1]):
        if (ay > p[1]) != (by > p[1]) and p[0] < ax + (p[1] - ay) * (bx - ax) / (by - ay):
            odd = not odd
    return odd


def eye_outline():
    """The closed eye of the sign on Banner's back, as one outline of (x, z) points, in the size of that sign:
    a thick line that hangs down, with five thick lashes. About 0.46 wide."""
    n, line = 6, []
    for i in range(n + 1):
        t = 2 * i / n - 1
        line.append(Vector((.150 * t, .058 - .092 * math.cos(t * math.pi / 2 * .92))))
    low, high = [], []
    for i, q in enumerate(line):
        d = (line[min(i + 1, n)] - line[max(i - 1, 0)]).normalized()
        up = Vector((-d.y, d.x)) * (.021 if 0 < i < n else .018)
        low.append(q - up)
        high.append(q + up)
    parts = [[low[i], low[i + 1], high[i + 1], high[i]] for i in range(n)]
    for i, a in ((0, 52), (1.5, 26), (3, 0), (4.5, -26), (6, -52)):
        q = line[int(i)].lerp(line[min(int(i) + 1, n)], i % 1)
        s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
        parts.append([q + Vector((x * c + z * s, z * c - x * s)) for x, z in ((-.018, 0), (-.018, -.088), (.018, -.088), (.018, 0))])
        if i in (0, 6):                                                 # fill the notch between the end of the line and its lash
            parts.append([q, high[i], parts[-1][3 if i else 0]])
    # melt the parts together: the outer edge of all triangles that lie in one of them
    points, edges = [], []
    for part in parts:
        k = len(points)
        points += part
        edges += [(k + j, k + (j + 1) % len(part)) for j in range(len(part))]
    v, _, faces, *_ = delaunay_2d_cdt(points, edges, [], 0, 1e-5)
    keep = [f for f in faces if any(inside_of(sum((v[i] for i in f), Vector((0, 0))) / 3, p) for p in parts)]
    sides = {(f[i], f[(i + 1) % 3]) for f in keep for i in range(3)}
    after = {a: b for a, b in sides if (b, a) not in sides}
    walk = [next(iter(sorted(after)))]
    while after[walk[-1]] != walk[0]:
        walk.append(after[walk[-1]])
    assert len(walk) == len(after), "the eye is not one outline"
    ring = [v[i] for i in walk]
    return [q for p, q, r in zip(ring[-1:] + ring, ring, ring[1:] + ring[:1]) if abs((q - p).normalized().cross((r - q).normalized())) > 1e-3]


# --- the skin ---------------------------------------------------------------------

class Skin:
    """Faces that share their corners."""

    def __init__(self):
        self.v, self.f, self.c, self.at = [], [], [], {}

    def point(self, p):
        keys = list(product(*({round(x - 2e-4, 3) + 0.0, round(x + 2e-4, 3) + 0.0} for x in p)))      # also just past the edge of a cell
        for key in keys:
            if key in self.at:
                return self.at[key]
        self.at.update((key, len(self.v)) for key in keys)
        self.v.append(Vector(p))
        return len(self.v) - 1

    def face(self, points, color):
        ids = [self.point(p) for p in points]
        self.f.append([i for k, i in enumerate(ids) if i != ids[k - 1]])
        self.c.append(color)

    def shell(self):
        """All faces turned to the outside."""
        shell = raw(self.v, self.f, self.c)
        bm, _ = shell._to_bm()
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return shell._from_bm(bm)._outward()


def raised(p):
    """The same point on top of a rib. At the rim it stays at the height of the rim."""
    if abs(p.z - BOTTOM) < 1e-6:
        return Vector((p.x * RAISE, p.y * RAISE, p.z))
    return p * RAISE


def draw_eye(skin, pieces, turn):
    """Flat pieces of the outside with an eye in them, that lies a little higher. Drawn as you see it from the front, so from -Y.
    pieces: (corners, color), around the front."""
    outline = [(x * EYE, z * EYE + EYE_AT) for x, z in eye_outline()]
    points, edges = [], []
    for poly in [[(p.x, p.z) for p in corners] for corners, _ in pieces] + [outline]:
        k = len(points)
        points += [Vector(p) for p in poly]
        edges += [(k + j, k + (j + 1) % len(poly)) for j in range(len(poly))]
    v, _, faces, *_ = delaunay_2d_cdt(points, edges, [], 0, 1e-5)
    found = []
    for f in faces:
        middle = sum((v[i] for i in f), Vector((0, 0))) / 3
        home = next(((q, color) for q, color in pieces if inside_of(middle, [(p.x, p.z) for p in q])), None)
        if home:
            found.append((f, *home, inside_of(middle, outline)))
    spot = {}
    for f, corners, _, _ in found:                                      # every corner back onto the flat piece it lies in
        a, n = corners[0], (corners[1] - corners[0]).cross(corners[2] - corners[0])
        for i in f:
            spot[i] = Vector((v[i].x, a.y - ((v[i].x - a.x) * n.x + (v[i].y - a.z) * n.z) / n.y, v[i].y))
    put = lambda p: Matrix.Rotation(math.radians(turn), 3, "Z") @ p
    sides = {(f[i], f[(i + 1) % 3]) for f, _, _, eye in found if eye for i in range(3)}
    for f, _, color, eye in found:
        skin.face([put(spot[i] * RAISE if eye else spot[i]) for i in f], "Cream Light" if eye else color)
    for a, b in sides:
        if (b, a) not in sides:
            skin.face([put(q) for q in (spot[a], spot[b], spot[b] * RAISE, spot[a] * RAISE)], "Cream Dark")


def build(m):
    radius, ups = levels()
    skin = Skin()
    color = lambda i: "Wine" if i % 2 else "Wine Light"

    def corners(i, row):
        """The two ends of the upper or lower edge of gore i. Beside a rib in the accent they leave room for it."""
        a, b = polar(SKIN, rib_angle(i - 1), ups[row]), polar(SKIN, rib_angle(i), ups[row])
        if row == 0:                                                    # exactly on the rim
            a, b = (Vector((*(p.xy.normalized() * math.sqrt(SKIN ** 2 - BOTTOM ** 2)), BOTTOM)) for p in (a, b))
        d = (b - a).normalized() * RIB / 2
        return a + d if (i - 1) % GORES in RIBS else a, b - d if i % GORES in RIBS else b

    def panel(i, row):
        (a, b), (d, c) = corners(i, row), corners(i, row + 1)
        return [a, b, c, d]

    # which flat pieces have an eye on them
    tall = [z * EYE + EYE_AT for _, z in eye_outline()]
    wide = max(x for x, _ in eye_outline()) * EYE
    rows = [r for r in range(ROWS) if corners(0, r + 1)[0].z > min(tall) - 0.01 and corners(0, r)[0].z < max(tall) + 0.01]
    reach = next(k for k in range(GORES) if corners(k, rows[-1] + 1)[1].x > wide + 0.1)
    seen = {((8 * k + i) % GORES, r) for k in range(3) for i in range(-reach, reach + 1) for r in rows}
    for k in range(3):
        draw_eye(skin, [(panel(i, r), color(i)) for i in range(-reach, reach + 1) for r in rows], 120 * k)

    # 1. the outside
    for i in range(GORES):
        for r in range(ROWS):
            if (i, r) not in seen:
                skin.face(panel(i, r), color(i))
    # 2. the ribs in the accent
    for i in RIBS:
        for r in range(ROWS):
            a, b, c, d = corners(i, r)[1], corners(i + 1, r)[0], corners(i + 1, r + 1)[0], corners(i, r + 1)[1]
            skin.face([a, raised(a), raised(d), d], "Banner Dark")
            skin.face([raised(a), raised(b), raised(c), raised(d)], "Banner")
            skin.face([raised(b), b, c, raised(c)], "Banner Dark")
    # 3. the cap, on which the ribs end
    edge = []
    for i in range(GORES):
        a, b = corners(i, ROWS)
        skin.face([a, b, raised(b), raised(a)], "Banner Dark")
        edge += [raised(p) for p in ((a,) if (i - 1) % GORES in RIBS else ()) + (b,)]
    ring = [Vector((p.x * 0.5, p.y * 0.5, 20.555)) for p in edge]
    for k, p in enumerate(edge):
        q = edge[k - 1]
        skin.face([q, p, ring[k], ring[k - 1]], "Banner")
        skin.face([ring[k - 1], ring[k], Vector((0, 0, 20.59))], "Banner Dark")
    # 4. the inside
    deep = lambda i, r: (Vector((*(polar(radius, rib_angle(i), 0).xy.normalized() * math.sqrt(radius ** 2 - BOTTOM ** 2)), BOTTOM))
                         if r == 0 else polar(radius, rib_angle(i), ups[r]))
    for i in range(GORES):
        for r in range(ROWS):
            skin.face([deep(i, r), deep(i, r + 1), deep(i - 1, r + 1), deep(i - 1, r)], "Wine Dark")
    skin.face([deep(i, ROWS) for i in range(GORES)], "Wine Dark")
    # 5. the ring at the bottom that joins both
    for i in range(GORES):
        a, b = corners(i, 0)
        skin.face([deep(i - 1, 0), a, b, deep(i, 0)], "Wine Dark")
        if i in RIBS:
            c = corners(i + 1, 0)[0]
            skin.face([deep(i, 0), b, raised(b), raised(c), c], "Banner Dark")
    m.part().add(skin.shell())
    print(f"oc> inside corners at {radius:.3f}, rows at {', '.join(f'{u:.1f}' for u in ups)} degrees, eye {2 * wide:.2f} wide")


if __name__ == "__main__":
    run(MODEL, build)
