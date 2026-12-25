"""harbor_basin: the drained cooling basin, 4 studs below the street: floor, drains, ramp and the edge around it."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from mathutils import Matrix, Vector

FLOOR = dict(out=0, top=0.1, exact=("left", "right", "front", "back", "top"))
EDGE = dict(out=0, top=0.1, dents=("front",), dent=0.1, exact=("left", "right", "front", "back", "top"))
LOW = -4                                                    # the floor of the basin, seen from the rim

# --- examples, at the places they have to each other in the map. The basin is 40 x 36 inside, its middle is (0, 0) ---
TILES = [("floor", (x, y, LOW), t) for x, y, t in (
    (-15, 12, 0), (-5, 12, 180), (5, 12, 0), (15, 12, 180), (-15, 0, 180), (-5, 0, 0), (5, 0, 180), (15, 0, 0),
    (-15, -12, 0), (-5, -12, 180), (5, -12, 180), (15, -12, 180))]
INNER = [("edge_post", (-20.5, 18.5, 0), 0),
         ("edge_8", (-16, 18.5, 0), 0), ("edge_4", (-10, 18.5, 0), 0), ("edge_8", (-4, 18.5, 0), 0),
         ("edge_8", (-20.5, 14, 0), 90), ("edge_4", (-20.5, 8, 0), 90), ("edge_8", (-20.5, 2, 0), 90),
         *(t for t in TILES if t[1][0] < 0 and t[1][1] >= 0)]
DRAIN = [*(("edge_8", (x, y, 0), t) for x in (25, 33, 41) for y, t in ((5.5, 0), (-5.5, 180))),
         ("edge_post", (20.5, 5.5, 0), 0), ("edge_post", (20.5, -5.5, 0), 0),
         ("edge_8", (20.5, 10, 0), 270), ("edge_4", (20.5, 16, 0), 270), ("edge_8", (20.5, -10, 0), 270), ("edge_4", (20.5, -16, 0), 270),
         ("grate", (26, 0, LOW), 0), ("grate", (38, 0, LOW), 0)]
CORNER = [*DRAIN, *(t for t in TILES if t[1][0] > 0)]
RAMP = [*DRAIN, ("ramp", (48, 0, 0), 0), ("edge_8", (49, 5.5, 0), 0), ("edge_8", (49, -5.5, 0), 180)]
BASIN = [*TILES, *CORNER[:len(DRAIN)], ("edge_post", (-20.5, 18.5, 0), 0), ("edge_post", (20.5, 18.5, 0), 0),
         *(("edge_8", (x, 18.5, 0), 0) for x in (-16, -8, 0, 8, 16)),
         *(("edge_8", (-20.5, y, 0), 90) for y in (14, 6, -2, -10)), ("edge_4", (-20.5, -16, 0), 90)]

MODEL = Model(
    name="harbor_basin",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Clay", "Sand", "Stone", "Mist", "Gunmetal"],
    request="Blender/requests/009-basin.md",
    kit=Kit([
        Item("floor", (-5, -6, -0.5, 5, 6, 0), 1000, **FLOOR),
        Item("grate", (-6, -5, -0.5, 6, 5, 0), 1500, **FLOOR),
        Item("ramp", (-4, -5, -4.5, 4, 5, 0), 1000, out=0, exact=("left", "right", "front", "back", "bottom")),
        Item("edge_8", (-4, -0.5, -4.5, 4, 0.5, 0), 600, **EDGE),
        Item("edge_4", (-2, -0.5, -4.5, 2, 0.5, 0), 350, **EDGE),
        Item("edge_post", (-0.5, -0.5, -4.5, 0.5, 0.5, 0), 150, out=0, top=0.1, dents=("front", "back", "left", "right"), dent=0.1,
             exact=("left", "right", "front", "back", "top")),
    ], show=[
        Show("inner corner: 8 + 4 + 8 on both sides", INNER, view=(0.75, -1, 0.75), player=(-13, 11, LOW)),
        Show("outer corners, where a drain opens into the basin", CORNER, view=(-1, -0.55, 0.75), player=(17, -8, LOW)),
        Show("from a player's eyes in the basin", BASIN, eye=((-3, -6, LOW + 4.5), (-15, 18, -1.6)), player=(-12, 13, LOW)),
        Show("from the rim looking down", BASIN, eye=((-19, 20.3, 4.5), (-3, 2, LOW)), player=(-8, 9, LOW)),
        Show("ramp from the bottom of the drain", RAMP, eye=((30, -2, LOW + 4.5), (48, 0.6, -1.4)), player=(46.5, 1.5, -2.75)),
        Show("ramp from the top looking down", RAMP, eye=((53.5, 1.5, 4.5), (38, -0.5, LOW)), player=(39, 2.5, LOW)),
        Show("ramp and drain from the side", [p for p in RAMP if p[1][1] != -5.5 and p[1][0] > 30], view=(-0.6, -1, 0.6), player=(39, 1, LOW)),
        Show("the whole floor with one drain", BASIN, view=(-0.35, -1, 1.5), player=(4, 4, LOW)),
    ]),
    closeups=[
        Closeup("floor: bent seam and pads", piece="floor", at=(-0.8, -2.4, 0), size=8, view=(-0.4, -1, 1.2)),
        Closeup("grate: bars in a frame", piece="grate", at=(-1, 0, 0), size=6, view=(-0.5, -1, 0.9)),
        Closeup("ramp: ribs, seen from below", piece="ramp", at=(-1.5, -2.5, -2.75), size=6.5, view=(-1, -0.7, 0.5)),
        Closeup("edge_8: rim", piece="edge_8", at=(-2, -0.5, -0.3), size=2.2, view=(-0.6, -1, 0.7)),
        Closeup("edge_8: waterline and foot", piece="edge_8", at=(3, -0.5, -2.9), size=4, view=(0.6, -1, 0.3)),
        Closeup("edge_post", piece="edge_post", at=(0, 0, -1.1), size=3.4, view=(-0.8, -1, 0.6)),
    ],
    known_problems=[],
    notes=["All numbers of the edge are heights below the rim: Mist Light down to -0.4, a shadow line at -0.48, a narrow "
           "waterline at -1.9 and a wider one at -2.4 (Stone, 0.06 deep), and Mist Dark below the lower one.",
           "The two lines on `floor` cross the middle of its -Y edge, so they run on into a neighbor that is turned by 180 degrees.",
           "`grate` looks the same when it is turned by 180 degrees."],
    rounds=4,
)

# --- shared measurements. The seams are those of harbor_ground ---
SLAB, FEW = "Clay Dark", "Sand Dark"
SEAM = "Stone Dark"
DARK = "Gunmetal Light"         # the bottom of the channel, only between the bars
HALF = 0.08                     # half of a seam, so two pieces make one of 0.16
DEEP = 0.09                     # the bottom of a seam between slabs
GROOVE = 0.065                  # the lines of the circuit are shallower


# --- helpers from harbor_ground ---
def inset(points, d):
    """An outline (counterclockwise) made smaller by d on every side."""
    out = []
    for i, p in enumerate(points):
        p = Vector(p)
        a, b = (p - Vector(points[i - 1])).normalized(), (Vector(points[(i + 1) % len(points)]) - p).normalized()
        n, m = Vector((-a.y, a.x)), Vector((-b.y, b.x))
        out.append(p + (n + m) * (d / (1 + n.dot(m))))
    return out


def paver(points, color=SLAB, cut=0.2):
    """A flat stone with its top at 0. points: the outline up to the middle of the seams, counterclockwise."""
    pts, out = inset(points, HALF), []
    for i, p in enumerate(pts):
        a, b = pts[i - 1] - p, pts[(i + 1) % len(pts)] - p
        square = abs(a.normalized().dot(b.normalized())) < 0.1
        out += [p + a.normalized() * cut, p + b.normalized() * cut] if cut and square else [p]
    s = prism([tuple(p) for p in out], 0.3, axis="Z", at=(0, 0, -0.15), color=color)
    return s.bevel(0.035, where=lambda p: p.z > -0.01)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def bed(width, depth):
    """What lies under the slabs and shows in the seams. It ends exactly on the box."""
    return box((width, depth, 0.5 - DEEP), base=(0, 0, -0.5), color=SEAM)


def line(points, w=0.15):
    """The tool for one line of the circuit: narrow, with corners of 45 degrees."""
    p = [Vector(q) for q in points]
    left, right = [], []
    for i, q in enumerate(p):
        dirs = [(b - a).normalized() for a, b in zip(p, p[1:])]
        a, b = dirs[max(i - 1, 0)], dirs[min(i, len(dirs) - 1)]
        n, m = Vector((-a.y, a.x)), Vector((-b.y, b.x))
        side = (n + m) * (w / 2 / (1 + n.dot(m)))
        left.append(tuple(q + side))
        right.append(tuple(q - side))
    return prism(right + left[::-1], 0.3, axis="Z", at=(0, 0, 0.15 - GROOVE), color=SEAM)


def pad(at):
    """Where a line ends: the tool for a round hollow, and the Stone plug in it."""
    x, y = at
    return (cylinder(0.42, 0.3, (x, y, 0.15 - DEEP + 0.01), SEAM, 8),
            cylinder(0.25, 0.25, base=(x, y, -0.25), color="Stone", sides=8))


def build_floor(m):
    f = m.part("floor")
    f.add(bed(10, 12))
    # one large stone with the circuit, its seam bends like a line on a circuit board
    big = paver([(-5, -6), (5, -6), (5, -1.5), (1, -1.5), (-1, 0.5), (-5, 0.5)])
    for points in ([(-0.45, -6.2), (-0.45, -4.5), (-1.55, -3.4), (-3.3, -3.4)],
                   [(0.45, -6.2), (0.45, -4.13), (-1.18, -2.5), (-2.2, -2.5)]):
        hollow, plug = pad(points[-1])
        big.cut(line(points)).cut(hollow)
        f.add(plug)
    f.add(big,
          paver([(-5, 0.5), (-1, 0.5), (1, -1.5), (2, -1.5), (2, 6), (-5, 6)]),
          paver(rect(2, -1.5, 5, 2.5)),
          paver(rect(2, 2.5, 5, 6)))


def build_grate(m):
    g = m.part("grate")
    g.add(bed(12, 10))
    side = 1.75                                 # half the width of the channel with its frame
    for x in (-3, 3):
        frame = paver(rect(x - 3, -side, x + 3, side), "Stone")
        frame.cut(box((5.04, 2.5, 0.4), (x, 0, 0.2 - DEEP + 0.01), DARK))
        g.add(frame, box((0.55, 2.54, 0.2), base=(x - 1.995, 0, -0.205), color="Stone").array(6, (0.798, 0, 0)))
    for turn in (0, 180):
        g.add(paver(rect(-6, side, -2, 5)).spin(turn), paver(rect(-2, side, 6, 5)).spin(turn))


def build_ramp(m):
    r = m.part("ramp")
    # everything is made flat first. The shear then lowers it to z = (x - 4) / 2, so depths stay the same measured straight down
    slope = Matrix(((1, 0, 0, 0), (0, 1, 0, 0), (0.5, 0, 1, -2), (0, 0, 0, 1)))
    r.add(prism([(-4, -4.5), (4, -4.5), (4, -DEEP), (-4, -4 - DEEP)], 10, axis="Y", color=SEAM))
    strip = 3.8                                 # flat strips along both sides, so the ribs never look like steps
    middle = paver(rect(-4, -strip, 4, strip))
    middle.cut(box((0.2, 6.4, 0.3), (-3.15, 0, 0.15 - GROOVE), SEAM).array(8, (0.9, 0, 0)))
    for s in (middle, paver(rect(-4, strip, 4, 5), FEW), paver(rect(-4, -5, 4, -strip), FEW)):
        r.add(s.transform(slope))


# --- the edge: one profile from the rim down, as (how far in, height, color of the band above this point) ---
RIM, WALL, WET, MARK = "Mist Light", "Mist", "Mist Dark", "Stone"
GO_IN = 0.06                                    # how deep the level lines are


def level_line(z, above, below, half=0.07):
    """A line around the whole basin at height z: a groove with both sides at 45 degrees."""
    return [(0, z + half + GO_IN, above), (GO_IN, z + half, above), (GO_IN, z - half, MARK), (0, z - half - GO_IN, below)]


PROFILE = [(0.03, 0, RIM), (0, -0.03, RIM), (0, -0.4, RIM), (GO_IN, -0.4 - GO_IN, WALL), (GO_IN, -0.5, MARK), (0, -0.5 - GO_IN, WALL),
           *level_line(-1.9, WALL, WALL, 0.03), *level_line(-2.4, WALL, WET), (0, -4.5, WET)]


def build_edge(m):
    front = [(-0.5 + d, z) for d, z, _ in PROFILE]
    for name, width in (("edge_8", 8), ("edge_4", 4)):
        s = prism([(0.5, 0), *front, (0.5, -4.5)], width, axis="X", color=RIM)
        s.paint(WET, lambda c, n: abs(n.x) > 0.5 or n.y > 0.5 or n.z < -0.99)
        for (_, z0, _), (_, z1, color) in zip(PROFILE, PROFILE[1:]):
            s.paint(color, lambda c, n: abs(n.x) < 0.5 and n.y < -0.1 and z1 < c.z < z0)
        # narrow joints in the top of the rim, 4 studs apart, over the joints of the pieces too. The wall below stays calm
        for x in ((-2, 2) if width == 8 else (0,)):
            s.cut(box((0.1, 1.2, 0.2), (x, 0, 0.1 - 0.045), WALL))
        m.part(name).add(s)
    # the same profile around a square
    m.part("edge_post").add(lathe([((0.5 - d) * math.sqrt(2), z) for d, z, _ in PROFILE[::-1]], sides=4,
                                  colors=[c for _, _, c in PROFILE[1:]][::-1]).paint(RIM, "top"))


def build(m):
    build_floor(m)
    build_grate(m)
    build_ramp(m)
    build_edge(m)


run(MODEL, build)
