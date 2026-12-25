"""coolant_field: the loose pieces of Haze's slowing field, two flat ice plates and one arc of the white border."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

# the plates
ACROSS = 2.4                        # between two flat sides
HIGH = 0.15
RIM = 0.05                          # width of the bevel, seen from above
SIDE = 0.081                        # height of the straight sides, the same all around so neighbors look like one sheet
TIDY = 6                            # how many folds go down over the bevel. More would pass 60 triangles
CORNER = ACROSS / math.sqrt(3)      # from the middle to a corner

# the border
INNER, OUTER = 11.5, 12
EDGE_HIGH = 0.2
EDGE_BEVEL = 0.06
STEPS = 4                           # of 3.75 degrees
HALF = math.radians(7.5)

# where the pieces lie on the sheet
A_X, B_X, EDGE_X = -3.2, 0, 3.4
EDGE_WIDE = 2 * OUTER * math.sin(HALF)

# The top of a plate is one tilted plane, folded a few times. A plane is (slope along X, slope along Y, height), and
# every fold adds the highest ("valley") or the lowest ("ridge") of its planes. The slopes come from a search for the
# clearest folds that fit in the height. The heights are moved so that the highest corner lies at exactly HIGH.
PATTERN_A = ((0.1279, -0.1403, 0), [
    ("ridge", [(0, 0, 0), (0.1034, -0.1311, -0.0344), (0.0022, 0.1634, 0.1319)]),
    ("valley", [(0, 0, 0), (-0.1478, 0.2095, -0.0145)]),
    ("ridge", [(0, 0, 0), (-0.1254, 0.1205, -0.1359)]),
])
PATTERN_B = ((-0.2892, -0.0085, 0), [
    ("ridge", [(0, 0, 0), (0.3515, -0.0958, 0.0162)]),
    ("valley", [(0, 0, 0), (0.4930, -0.1342, -0.0663)]),
    ("ridge", [(0, 0, 0), (0.2214, -0.0597, -0.1285)]),
    ("ridge", [(0, 0, 0), (-0.2831, 0.1640, -0.3295)]),
])
MODEL = Model(
    name="coolant_field",
    kind="effect",
    size=(EDGE_X + EDGE_WIDE / 2 - A_X + CORNER, ACROSS, EDGE_HIGH),   # the three next to each other
    max_triangles=200,
    colors=["Cream"],
    request="Blender/requests/006-coolant-strobe.md",
    origin="custom",
    allow_reserved=("Slowing Field",),
    allow_floating=("plate_a", "plate_b", "edge"),
    game=Field(edge="edge", plates=("plate_a", "plate_b"), inner=INNER, outer=OUTER, edge_height=EDGE_HIGH,
               plate=ACROSS, plate_height=HIGH, step=2.5, most={"plate_a": 60, "plate_b": 60, "edge": 80}),
    closeups=[
        Closeup("plate A", at=(A_X, 0, 0.1), size=3.1, view=(-0.5, -1, 0.9)),
        Closeup("plate B", at=(B_X, 0, 0.1), size=3.1, view=(-0.5, -1, 0.9)),
        Closeup("plate A, from the other side", at=(A_X, 0, 0.1), size=3.1, view=(0.7, 1, 0.7)),
        Closeup("plate B, from another side", at=(B_X, 0, 0.1), size=3.1, view=(0.8, -0.6, 0.9)),
        Closeup("edge", at=(EDGE_X, 0, 0.1), size=3.4, view=(-0.4, -1, 0.7)),
        Closeup("cut end of the edge", at=(EDGE_X + EDGE_WIDE / 2 - 0.05, 0.05, 0.1), size=0.9, view=(1, -0.35, 0.45)),
    ],
    known_problems=["The facets show as slight differences in shade, because the plates are only 0.15 high. How clear they are in the game depends on the light in Studio."],
    rounds=5,
)


def height(plane, p):
    return plane[0] * p[0] + plane[1] * p[1] + plane[2]


def clip(outline, plane):
    """The part of a flat outline where the plane is above zero."""
    out = []
    for a, b in zip(outline, outline[1:] + outline[:1]):
        u, v = height(plane, a), height(plane, b)
        if u >= 0:
            out.append(a)
        if u * v < 0:
            t = u / (u - v)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def fold(outline, pattern):
    """The outline cut into facets: (corners, plane) for each."""
    base, folds = pattern
    pieces = [(outline, base)]
    for kind, planes in folds:
        way, new = 1 if kind == "valley" else -1, []
        for corners, plane in pieces:
            for p in planes:
                part = corners
                for q in planes:
                    if q is not p and part:
                        part = clip(part, tuple(way * (a - b) for a, b in zip(p, q)))
                if len(part) > 2:
                    new.append((part, tuple(a + b for a, b in zip(plane, p))))
        pieces = new
    return pieces


def along(a, b, pieces):
    """The points of all facets on the line from a to b, in order, with their heights."""
    length, found = math.dist(a, b), {}
    for corners, plane in pieces:
        for p in corners:
            far = ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / length
            off = ((p[0] - a[0]) * (b[1] - a[1]) - (p[1] - a[1]) * (b[0] - a[0])) / length
            if abs(off) < 1e-7:
                found[round(far, 6)] = (p, height(plane, p))
    return [found[k] for k in sorted(found)]


def plate(pattern, x):
    """One closed surface: a flat bottom, straight sides, a small bevel up to the facets, and the facets."""
    six = lambda r: [(r * math.cos(k * math.pi / 3), r * math.sin(k * math.pi / 3)) for k in range(6)]
    out, top = six(CORNER), six(CORNER - RIM * 2 / math.sqrt(3))
    facets = fold(top, pattern)
    up = HIGH - max(height(plane, p) for corners, plane in facets for p in corners)
    least = min(height(plane, p) for corners, plane in facets for p in corners) + up
    if least < SIDE + 0.003:
        raise ValueError(f"The facets go down to {least:.4f}, they must stay above the sides")

    verts, faces = [], []

    def at(p, z):
        new = (p[0], p[1], z)
        for i, v in enumerate(verts):
            if math.dist(v, new) < 1e-6:
                return i
        verts.append(new)
        return len(verts) - 1

    faces.append([at(p, 0) for p in reversed(out)])
    # The folds that end furthest from a corner of the plate get a point on the side too, so the bevel stays tidy there
    sides = [along(top[k], top[(k + 1) % 6], facets) for k in range(6)]
    ends = sorted((p for side in sides for p, _ in side[1:-1]), key=lambda p: -min(math.dist(p, c) for c in top))[:TIDY]
    for k in range(6):
        a, b = out[k], out[(k + 1) % 6]
        far = lambda p: ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / CORNER ** 2     # 0 at a, 1 at b
        rim = [(far(p), at(p, z + up)) for p, z in sides[k]]
        edge = [(0, at(a, SIDE)), *((far(p), at([a[i] + (b[i] - a[i]) * far(p) for i in (0, 1)], SIDE)) for p, _ in sides[k] if p in ends),
                (1, at(b, SIDE))]
        foot, foot_b = at(a, 0), at(b, 0)
        faces.append([foot, foot_b, edge[-1][1]])
        faces += [[foot, edge[i + 1][1], edge[i][1]] for i in range(len(edge) - 1)]
        i = j = 0
        while i + 1 < len(edge) or j + 1 < len(rim):     # the bevel: a strip of triangles between the two lines
            if j + 1 == len(rim) or (i + 1 < len(edge) and edge[i + 1][0] <= rim[j + 1][0] + 1e-6):
                faces.append([edge[i][1], edge[i + 1][1], rim[j][1]])
                i += 1
            else:
                faces.append([edge[i][1], rim[j + 1][1], rim[j][1]])
                j += 1
    faces += [[at(p, height(plane, p) + up) for p in corners] for corners, plane in facets]
    return raw([(vx + x, vy, vz) for vx, vy, vz in verts], faces, "Slowing Field")

def border(x):
    """One closed arc with its middle to -Y. Every corner is calculated from the middle of the circle."""
    b, h = EDGE_BEVEL, EDGE_HIGH
    profile = [(OUTER, 0), (OUTER, h - b), (OUTER - b, h), (INNER + b, h), (INNER, h - b), (INNER, 0)]
    n = len(profile)
    back = (OUTER + INNER * math.cos(HALF)) / 2      # from the middle of the circle to the middle of the piece
    verts, faces = [], []
    for k in range(STEPS + 1):
        a = -math.pi / 2 - HALF + 2 * HALF * k / STEPS
        verts += [(x + r * math.cos(a), back + r * math.sin(a), z) for r, z in profile]
    for k in range(STEPS):
        for i in range(n):
            j = (i + 1) % n
            faces.append([k * n + i, (k + 1) * n + i, (k + 1) * n + j, k * n + j])
    for start, way in ((0, 1), (STEPS * n, -1)):     # the two cut ends, each as an underside and a top
        for quad in ([0, 1, 4, 5], [1, 2, 3, 4]):
            faces.append([start + i for i in quad][::way])
    return raw(verts, faces, "Cream Light")


def build(m):
    m.part("plate_a", origin=(A_X, 0, HIGH / 2)).add(plate(PATTERN_A, A_X))
    m.part("plate_b", origin=(B_X, 0, HIGH / 2)).add(plate(PATTERN_B, B_X))
    m.part("edge", origin=(EDGE_X, 0, EDGE_HIGH / 2)).add(border(EDGE_X))


run(MODEL, build)
