"""harbor_ground_cool: the market hall floor of the Cold Hall. The gray brother of harbor_ground."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from mathutils import Vector

FLOOR = dict(out=0, top=0.1, exact=("left", "right", "front", "back", "top"))

# --- the hall for the examples, 48 x 44 around (0, 0): 4 x 4 tiles, and a border all around ---
COLUMNS, ROWS = (-16.5, -5.5, 5.5, 16.5), (-15, -5, 5, 15)
# one string per row, from y = -15 up, and from x = -16.5 up. a and b: as built, A and B: turned by 180 degrees
ORDER = ("BAaA", "AaAa", "aAab", "AaAa")


def tiles(order=ORDER):
    return [(f"tile_{t.lower()}", (x, y, 0), 0 if t.islower() else 180)
            for y, row in zip(ROWS, order) for x, t in zip(COLUMNS, row)]


EDGE = [*(("border_11", (x, 21, 0), 0) for x in COLUMNS), *(("border_11", (x, -21, 0), 180) for x in COLUMNS),
        *(("border_10", (23, y, 0), -90) for y in ROWS), *(("border_10", (-23, y, 0), 90) for y in ROWS),
        *(("border_corner", (x, y, 0), 0) for x in (-23, 23) for y in (-21, 21))]
HALL = [*tiles(), *EDGE]
CORNER = [p for p in HALL if p[1][0] > 0 and p[1][1] > 0]
# every way in which two borders and a corner can meet
JOINTS = [("border_corner", (0, 0, 0), 0), ("border_11", (-6.5, 0, 0), 0), ("border_10", (0, -6, 0), -90),
          ("border_11", (6.5, 0, 0), 180), ("border_10", (0, 6, 0), 90),
          ("border_11", (-17.5, 0, 0), 180), ("border_10", (0, -16, 0), 90)]

MODEL = Model(
    name="harbor_ground_cool",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Stone", "Teal"],
    request="Blender/requests/010-cold-hall.md",
    kit=Kit([
        Item("tile_a", (-5.5, -5, -0.5, 5.5, 5, 0), 1000, **FLOOR),
        Item("tile_b", (-5.5, -5, -0.5, 5.5, 5, 0), 1500, **FLOOR),
        Item("border_11", (-5.5, -1, -0.5, 5.5, 1, 0), 1000, **FLOOR),
        Item("border_10", (-5, -1, -0.5, 5, 1, 0), 1000, **FLOOR),
        Item("border_corner", (-1, -1, -0.5, 1, 1, 0), 500, **FLOOR),
    ], show=[
        Show("the whole floor from above", HALL, view=(0, -0.02, 1), player=(4, 3, 0)),
        Show("the whole floor", HALL, view=(-0.5, -1, 1.1), player=(4, 3, 0)),
        Show("a corner of the hall", CORNER, view=(-0.7, -1, 1), player=(9, 12, 0)),
        Show("the corner from a player's eyes", HALL, eye=((9, 8, 4.5), (22, 20, 0.5)), player=(18, 17.5, 0)),
        Show("over the whole floor from a player's eyes", HALL, eye=((-22, -20, 4.5), (6, 6, 1)), player=(2, 0, 0)),
        Show("from the middle of the west side, as from B2", HALL, eye=((22, 1, 4.5), (0, -1, 1.5)), player=(3, -4, 0)),
        Show("borders and a corner, joined in every way", JOINTS, view=(-0.6, -1, 1.2), player=(-6, -4, 0)),
        Show("the same joints from a player's eyes", JOINTS, eye=((-6, -5, 4.5), (0.5, 0.5, 0)), player=(3, 4, 0)),
    ]),
    closeups=[
        Closeup("tile_a: where the slabs meet", piece="tile_a", at=(0, -0.5, 0), size=7, view=(-0.5, -1, 1)),
        Closeup("tile_b: the lines", piece="tile_b", at=(-1, -0.5, 0), size=9, view=(-0.3, -1, 1.3)),
        Closeup("tile_b: a pad", piece="tile_b", at=(-1.6, -2.4, 0), size=2.6, view=(-0.5, -1, 0.9)),
        Closeup("tile_b: the dark slab in its rim", piece="tile_b", at=(4, -3, 0), size=5.5, view=(0.5, -1, 1)),
        Closeup("border_11: the gutter", piece="border_11", at=(0, 0, 0), size=4.5, view=(-0.4, -1, 0.9)),
        Closeup("border_10: joint", piece="border_10", at=(-1.7, 0, 0), size=4.5, view=(-0.5, -1, 1)),
        Closeup("border_corner", piece="border_corner", at=(0, 0, 0), size=3, view=(-0.6, -1, 1)),
    ],
    known_problems=[],
    notes=["Order of the 4 x 4 tiles that looks best, seen in Blender with the wall of x = 24 at the right (a, b: as built, A, B: turned by "
           "180 degrees), from y = 15 down: A a A a / a A a b / A a A a / B A a A. So every tile is turned the other way than its "
           "neighbors, except next to a tile_b.",
           "In the hall, x = 88 - plan x and y = plan z + 58. The tile_b at (16.5, 5) then covers plan x 66 to 77, z -58 to -48, and the "
           "one at (-16.5, -15) plan x 99 to 110, z -78 to -68. That second one overlaps the corner of the plant area by 1 x 2 studs, "
           "but has only plain slab there.",
           "The borders have their wall at +Y. They may be turned by 180 degrees, and border_corner in every way."],
    rounds=3,
)

# --- shared measurements, the same as harbor_ground and harbor_ground_cream ---
SLAB, OTHER, BORDER = "Stone", "Stone Dark", "Teal Dark"
SEAM = "Stone Dark"
LINE = "Stone Dark"
HALF = 0.08                     # half of a seam, so two pieces make one of 0.16
DEEP = 0.09                     # the bottom of a seam between slabs
GROOVE = 0.065                  # the lines of the circuit are shallower


def inset(points, d):
    """An outline (counterclockwise) made smaller by d on every side. Negative: larger."""
    out = []
    for i, p in enumerate(points):
        p = Vector(p)
        a, b = (p - Vector(points[i - 1])).normalized(), (Vector(points[(i + 1) % len(points)]) - p).normalized()
        n, m = Vector((-a.y, a.x)), Vector((-b.y, b.x))
        out.append(p + (n + m) * (d / (1 + n.dot(m))))
    return out


def paver(points, color, cut=0.2):
    """A flat stone with its top at 0. points: the outline up to the middle of the seams, counterclockwise.
    cut: the corners that are cut off."""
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
    return prism(right + left[::-1], 0.3, axis="Z", at=(0, 0, 0.15 - GROOVE), color=LINE)


def pad(at):
    """Where a line ends: the tool for a round hollow, and the Stone plug in it."""
    x, y = at
    return (cylinder(0.42, 0.3, (x, y, 0.15 - DEEP + 0.01), LINE, 8),
            cylinder(0.25, 0.25, base=(x, y, -0.25), color="Stone", sides=8))


def gutter(x0, x1, y0, y1):
    """A closed grating in the border: a Stone frame with bars, flush with the floor."""
    x, y, bars = (x0 + x1) / 2, (y0 + y1) / 2, 4
    long, wide = x1 - x0 - 0.7, y1 - y0 - 0.7
    frame = paver(rect(x0, y0, x1, y1), "Stone", cut=0.12)
    frame.cut(box((long, wide, 0.4), (x, y, 0.2 - DEEP + 0.01), SEAM))
    pitch = long / (bars + 0.5)
    bar = box((pitch / 2, wide + 0.04, 0.2), base=(x - pitch * (bars - 1) / 2, y, -0.215), color="Stone")
    return Group(frame, bar.array(bars, (pitch, 0, 0)))


def build(m):
    # Where a seam ends at an edge, it either meets a seam of the next tile exactly or stays at least a stud away from it,
    # also when one of the two is turned. UP is as wide as the gutter in the border, so those line up as well.
    UP, SIDE, SMALL = -1.0, -0.9, 2.6   # SMALL: only in tile_b

    # --- the calm one: three large slabs of different sizes, all in one color. A dark slab here would come back
    #     14 times and look like a pattern, so only tile_b has one ---
    a = m.part("tile_a")
    a.add(bed(11, 10))
    for slab in ((-5.5, -5, UP, 5), (UP, -5, 5.5, SIDE), (UP, SIDE, 5.5, 5)):
        a.add(paver(rect(*slab), SLAB))

    # --- the one with a few lines of a circuit, that leave the seam and end in pads ---
    b = m.part("tile_b")
    b.add(bed(11, 10))
    top = 2.2
    big = paver(rect(-5.5, -5, SMALL, top), SLAB)
    for points in ([(-2.6, top + 0.2), (-2.6, 0.2), (-1.6, -0.8), (-1.6, -2.4)],
                   [(-1.6, top + 0.2), (-1.6, 0.61), (-0.6, -0.39), (-0.6, -1.4)]):
        hollow, plug = pad(points[-1])
        big.cut(line(points)).cut(hollow)
        b.add(plug)
    # the one dark slab lies in a rim of the light stone. Without it, it would melt into the seams and look like a shadow
    dark, r, c = paver(rect(SMALL, -5, 5.5, SIDE), SLAB), 0.42, 0.2
    x0, y0, x1, y1 = SMALL + r, -5 + r, 5.5 - r, SIDE - r
    dark.cut(prism([(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)],
                   0.4, axis="Z", at=(0, 0, 0.2 - 0.05), color=OTHER))
    b.add(big, dark, paver(rect(-5.5, top, SMALL, 5), SLAB), paver(rect(SMALL, SIDE, 5.5, 5), SLAB))

    # --- along the walls ---
    p = m.part("border_11")
    p.add(bed(11, 2), gutter(-1, 1, -1, 1))
    for x0, x1 in ((-5.5, -1), (1, 5.5)):
        p.add(paver(rect(x0, -1, x1, 1), BORDER, cut=0.12))

    q = m.part("border_10")
    q.add(bed(10, 2))
    for x0, x1 in ((-5, -1.7), (-1.7, 5)):
        q.add(paver(rect(x0, -1, x1, 1), BORDER, cut=0.12))

    c = m.part("border_corner")
    c.add(bed(2, 2))
    diamond = lambda r: [(r, 0), (0, r), (-r, 0), (0, -r)]
    stone = paver(rect(-1, -1, 1, 1), BORDER, cut=0.12)
    stone.cut(prism(diamond(0.55), 0.4, axis="Z", at=(0, 0, 0.2 - DEEP + 0.01), color=SEAM))
    c.add(stone, prism(diamond(0.4), 0.25, axis="Z", at=(0, 0, -0.125), color="Stone"))


run(MODEL, build)
