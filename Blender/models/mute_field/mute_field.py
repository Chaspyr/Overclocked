"""mute_field: the loose pieces of Banner's silent floor, two thick felt plates and one arc of the sewn border."""
import math
import os
import sys
from pathlib import Path

from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

# the plates
ACROSS = 2.4                        # between two flat sides
HIGH = 0.15                         # the top of the stitches
CORNER = ACROSS / math.sqrt(3)      # from the middle to a corner
TOP = 0.104                         # the felt itself
LAYER = 0.130                       # the second layer of felt on plate B
RINGS = [(0, 0), (0.010, 0.034), (0.066, 0.073), (0.165, TOP)]     # (inward from the flat side, height): a soft, thick edge
FELT, SECOND, WOOL = "Graphite", "Ink", "Gunmetal"                 # the plates, the cut edge of the second layer, the stitches

# the border
INNER, OUTER = 11.5, 12
EDGE_HIGH = 0.2                     # the top of the stitches
HALF = math.radians(7.5)
ROLL = [(12, 0), (11.965, 0.095), (11.85, 0.165), (11.65, 0.165), (11.535, 0.095), (11.5, 0)]   # (radius, height)
THREAD = [None, (11.978, 0.118), (11.865, EDGE_HIGH), (11.635, EDGE_HIGH), (11.522, 0.118), None]      # the same line on top of a stitch
STITCH_AT = (-HALF / 2, HALF / 2)   # two per piece, so 48 at even distances around the whole circle
STITCH_HALF = 0.14                  # half the width, along the circle
SLANT = 0.09                        # how far a stitch leans to one side at the outside, and to the other at the inside

# where the pieces lie on the sheet
A_X, B_X, EDGE_X = -3.2, 0, 3.4
EDGE_WIDE = 2 * OUTER * math.sin(HALF)

MODEL = Model(
    name="mute_field",
    kind="effect",
    size=(EDGE_X + EDGE_WIDE / 2 - A_X + CORNER, ACROSS, EDGE_HIGH),   # the three next to each other
    max_triangles=260,
    colors=["Graphite", "Banner", "Ink", "Gunmetal"],
    palette="agent",
    request="Blender/requests/023-loop-banner-objects.md",
    origin="custom",
    allow_floating=("plate_a", "plate_b", "edge"),
    game=Field(edge="edge", plates=("plate_a", "plate_b"), inner=INNER, outer=OUTER, edge_height=EDGE_HIGH,
               plate=ACROSS, plate_height=HIGH, step=2.5, most={"plate_a": 80, "plate_b": 80, "edge": 100}, beside="coolant_field"),
    closeups=[
        Closeup("plate A", at=(A_X, 0, 0.1), size=3.1, view=(-0.5, -1, 0.9)),
        Closeup("plate B", at=(B_X, 0, 0.1), size=3.1, view=(-0.5, -1, 0.9)),
        Closeup("plate A, from the other side", at=(A_X, 0, 0.1), size=3.1, view=(0.7, 1, 0.7)),
        Closeup("plate B, from another side", at=(B_X, 0, 0.1), size=3.1, view=(0.8, -0.6, 0.9)),
        Closeup("edge", at=(EDGE_X, 0, 0.1), size=3.4, view=(-0.4, -1, 0.7)),
        Closeup("cut end of the edge", at=(EDGE_X + EDGE_WIDE / 2 - 0.05, 0.05, 0.1), size=0.9, view=(1, -0.35, 0.45)),
    ],
    known_problems=["The rounded edge of the plates shows only as a slight difference in shade, because Graphite has no lighter tone and the plates are only 0.15 high. From further away the stitches say that it is cloth, not the edge."],
    notes=["The plates of felt are 0.104 high, the patch on plate B 0.130, and only the stitches reach 0.15.",
           "The stitches of the border lie 3.75 degrees from the middle of each piece, so all 48 are 7.5 degrees apart around the whole circle."],
    rounds=4,
)


def six(inward):
    """The corners of the hexagon, with its flat sides moved inward."""
    r = CORNER - inward * 2 / math.sqrt(3)
    return [(r * math.cos(k * math.pi / 3), r * math.sin(k * math.pi / 3)) for k in range(6)]


class Skin:
    """One closed surface, put together from flat areas and what rises from them. No point is made twice."""

    def __init__(self):
        self.v, self.f, self.c = [], [], []

    def at(self, p, z):
        new = (p[0], p[1], z)
        for i, v in enumerate(self.v):
            if math.dist(v, new) < 1e-6:
                return i
        self.v.append(new)
        return len(self.v) - 1

    def face(self, points, color):
        self.f.append([self.at(p, z) for p, z in points])
        self.c.append(color)

    def flat(self, outline, holes, z, color):
        """A level area with holes in it, cut into triangles that look up."""
        loops = [outline, *holes]
        flat, edges = [p for loop in loops for p in loop], []
        for loop in loops:
            start = len(edges)
            edges += [(start + i, start + (i + 1) % len(loop)) for i in range(len(loop))]
        out = delaunay_2d_cdt([Vector(p) for p in flat], edges, [], 1, 1e-7)      # 1: only what lies inside, holes too
        if len(out[0]) != len(flat):
            raise ValueError("Two stitches or edges touch each other")
        owner = [k for k, loop in enumerate(loops) for _ in loop]
        for t in out[2]:
            around = {owner[out[3][i][0]] for i in t}
            if len(around) == 1 and around != {0}:       # between the corners of one hole. Holes bulge outward everywhere
                continue
            a, b, c = (flat[out[3][i][0]] for i in t)
            turn = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
            self.face([(p, z) for p in ((a, b, c) if turn > 0 else (c, b, a))], color)

    def stitch(self, foot, z, color):
        """A thick thread on a level area: a low roof over the four corners of foot, with sloping ends."""
        a, b, c, d = foot                               # a to b and c to d are the long sides
        mix = lambda p, q, t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
        left, right = mix(a, d, 0.5), mix(b, c, 0.5)
        one, two = mix(left, right, 0.16), mix(left, right, 0.84)
        self.face([(a, z), (b, z), (two, HIGH), (one, HIGH)], color)
        self.face([(c, z), (d, z), (one, HIGH), (two, HIGH)], color)
        self.face([(b, z), (c, z), (two, HIGH)], color)
        self.face([(d, z), (a, z), (one, HIGH)], color)

    def body(self):
        """The bottom and the rounded edge of a plate, up to the level top."""
        self.face([(p, 0) for p in reversed(six(0))], "Graphite")
        for (i, y), (j, z) in zip(RINGS, RINGS[1:]):
            low, high = six(i), six(j)
            for k in range(6):
                n = (k + 1) % 6
                self.face([(low[k], y), (low[n], y), (high[n], z), (high[k], z)], "Graphite")

    def shell(self, x):
        return raw([(a + x, b, c) for a, b, c in self.v], self.f, self.c)


def bar(middle, length, width, angle):
    """Four corners of a stitch, counterclockwise. angle: degrees from the X axis."""
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    return [(middle[0] + c * u - s * w, middle[1] + s * u + c * w)
            for u, w in ((-length / 2, -width / 2), (length / 2, -width / 2), (length / 2, width / 2), (-length / 2, width / 2))]


def plate_a(x):
    """Three slanting stitches along one side, as if this piece is sewn to the next one."""
    skin = Skin()
    skin.body()
    feet = [bar((-0.37, -0.712), 0.60, 0.17, 65), bar((0.08, -0.736), 0.56, 0.17, 59), bar((0.51, -0.700), 0.63, 0.17, 63)]   # sewn by hand
    skin.flat(six(RINGS[-1][0]), feet, TOP, FELT)
    for foot in feet:
        skin.stitch(foot, TOP, WOOL)
    return skin.shell(x)


def plate_b(x):
    """A patch: a second layer of felt over one side, held by two long stitches."""
    skin = Skin()
    skin.body()
    top = six(RINGS[-1][0])
    foot = [top[1], top[2], (-1.00, -0.04), (1.03, 0.14)]
    high = [(0.555, 0.995), (-0.555, 0.995), (-0.945, 0.02), (0.975, 0.19)]
    feet = [bar((-0.30, 0.245), 0.74, 0.17, 5), bar((0.60, 0.545), 0.56, 0.17, 117)]     # around a corner: next to each other they look like two eyes
    skin.flat([top[0], foot[0], foot[3], foot[2], foot[1], *top[3:]], [], TOP, FELT)
    for k in range(4):
        n = (k + 1) % 4
        skin.face([(foot[k], TOP), (foot[n], TOP), (high[n], LAYER), (high[k], LAYER)], SECOND)
    skin.flat(high, feet, LAYER, FELT)
    for f in feet:
        skin.stitch(f, LAYER, WOOL)
    return skin.shell(x)


def border(x):
    """One closed arc of a thick rolled seam, its middle to -Y. Every corner is calculated from the middle of the circle."""
    back = (OUTER + INNER * math.cos(HALF)) / 2      # from the middle of the circle to the middle of the piece
    verts, faces, colors, n = [], [], [], len(ROLL)

    def line(angle, profile, lean=0.0):
        """The corners across the seam at this angle. lean: the slant of a stitch, along the circle."""
        out = []
        for p in profile:
            if p is None:
                out.append(None)
                continue
            r, z = p
            a = -math.pi / 2 + angle + lean * (r - (INNER + OUTER) / 2) / (OUTER - INNER) * 2 / r
            out.append(len(verts))
            verts.append((x + r * math.cos(a), back + r * math.sin(a), z))
        return out

    def add(corners, color):
        faces.append(corners)
        colors.append(color)

    def strip(a, b, color):
        for i in range(n - 1):
            add([a[i], b[i], b[i + 1], a[i + 1]], color)

    wide = STITCH_HALF / ((INNER + OUTER) / 2)
    sides = [(line(s - wide, ROLL, SLANT), line(s, THREAD, SLANT), line(s + wide, ROLL, SLANT)) for s in STITCH_AT]
    first, middle, last = line(-HALF, ROLL), line(0, ROLL), line(HALF, ROLL)
    strip(first, sides[0][0], "Banner")
    strip(sides[0][2], middle, "Banner")
    strip(middle, sides[1][0], "Banner")
    strip(sides[1][2], last, "Banner")
    for a, t, b in sides:
        for i in range(1, n - 2):
            add([a[i], t[i], t[i + 1], a[i + 1]], "Banner Dark")
            add([t[i], b[i], b[i + 1], t[i + 1]], "Banner Dark")
        for low, up in ((0, 1), (n - 1, n - 2)):     # the thread ends at the ground, on both sides
            add([a[low], b[low], t[up]][::1 if low == 0 else -1], "Banner Dark")
            add([a[low], t[up], a[up]][::1 if low == 0 else -1], "Banner Dark")
            add([b[low], b[up], t[up]][::1 if low == 0 else -1], "Banner Dark")
    across = [first, sides[0][0], sides[0][2], middle, sides[1][0], sides[1][2], last]
    for a, b in zip(across, across[1:]):
        add([a[n - 1], b[n - 1], b[0], a[0]], "Banner")
    for end, way in ((first, 1), (last, -1)):        # the two cut ends
        for quad in ([0, 1, 4, 5], [1, 2, 3, 4]):
            add([end[i] for i in quad][::way], "Banner")
    return raw(verts, faces, colors)


def build(m):
    m.part("plate_a", origin=(A_X, 0, HIGH / 2)).add(plate_a(A_X))
    m.part("plate_b", origin=(B_X, 0, HIGH / 2)).add(plate_b(B_X))
    m.part("edge", origin=(EDGE_X, 0, EDGE_HIGH / 2)).add(border(EDGE_X))


run(MODEL, build)
