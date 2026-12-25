"""harbor_ground_cream: the street around the Basin and in both turns. The light brother of harbor_ground."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from mathutils import Vector

FLOOR = dict(out=0, top=0.1, exact=("left", "right", "front", "back", "top"))

# --- where the pieces lie in the map, for the examples. +Y is the wall behind the first strip, the basin lies at y < 0 ---
STRIP = [("street_16", (x, 4.5, 0), 0) for x in (24, 8, -8, -24)]
CORNER = [*STRIP[:2], ("side_11", (26.5, -6.5, 0), 0)]
SQUARE = [*STRIP, *(("street_16", (x, -42.5, 0), 180) for x in (24, 8, -8, -24)),
          *(("side_11", (26.5, y, 0), 0) for y in (-6.5, -31.5)), *(("side_11", (-26.5, y, 0), 180) for y in (-6.5, -31.5))]
TURN = [("turn_a", (0, 0, 0), 0), ("turn_b", (0, 9, 0), 0), ("turn_a", (0, 18, 0), 180), ("turn_a", (0, 27, 0), 0),
        ("turn_b", (0, 36, 0), 180)]
# the sill is 10 long and a tile 9, so it lies over the joint of two tiles, even with the end of the turn
DOOR = [("turn_a", (0, 0, 0), 180), ("turn_a", (0, 9, 0), 0), ("sill", (6, 8.5, 0), 0)]

MODEL = Model(
    name="harbor_ground_cream",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Cream", "Stone", "Sand"],
    request="Blender/requests/009-basin.md",
    kit=Kit([
        Item("street_16", (-8, -4.5, -0.5, 8, 4.5, 0), 1000, **FLOOR),
        Item("side_11", (-5.5, -6.5, -0.5, 5.5, 6.5, 0), 1000, **FLOOR),
        Item("turn_a", (-5, -4.5, -0.5, 5, 4.5, 0), 1000, **FLOOR),
        Item("turn_b", (-5, -4.5, -0.5, 5, 4.5, 0), 1000, **FLOOR),
        Item("sill", (-1, -5, -0.5, 1, 5, 0), 500, **FLOOR),
    ], show=[
        Show("corner of the square", CORNER, view=(-0.6, -1, 1.1), player=(22, 3, 0)),
        Show("the corner from a player's eyes", CORNER, eye=((3, 1.5, 4.5), (27, 3.5, 0.5)), player=(24, 0, 0)),
        Show("all street around the basin", SQUARE, view=(-0.3, -1, 1.7), player=(8, 3, 0)),
        Show("along the wall from a player's eyes", SQUARE, eye=((-29, 2, 4.5), (0, 5, 0.5)), player=(-10, 3, 0)),
        Show("a turn of five tiles: a, b, a 180, a, b 180", TURN, view=(-1, -0.35, 1.2), player=(1, 16, 0)),
        Show("the turn from a player's eyes", TURN, eye=((-1, -3.5, 4.5), (0.5, 20, 0)), player=(1.5, 16, 0)),
        Show("sill beside the turn", DOOR, view=(0.7, -1, 1.1), player=(1, 3, 0)),
        Show("the sill from a player's eyes", DOOR, eye=((-3.5, 0, 4.5), (6, 9, 0)), player=(5.8, 11.5, 0)),
    ]),
    closeups=[
        Closeup("street: gutter in the border", piece="street_16", at=(0.75, 3.8, 0), size=4.5, view=(-0.4, -1, 0.9)),
        Closeup("street: seams", piece="street_16", at=(-2, 2.5, 0), size=6, view=(-0.5, -1, 1)),
        Closeup("side: end of the border along the wall", piece="side_11", at=(4.6, 5, 0), size=4.5, view=(-0.6, -1, 1)),
        Closeup("turn_b: lines and pads", piece="turn_b", at=(-0.5, 0, 0), size=9, view=(-0.3, -1, 1.3)),
        Closeup("turn_b: a pad", piece="turn_b", at=(-1.6, -2.7, 0), size=2.6, view=(-0.5, -1, 0.9)),
        Closeup("sill: inlay", piece="sill", at=(0, -2.5, 0), size=5.5, view=(-0.8, -1, 1)),
    ],
    known_problems=[],
    notes=["street_16 has its wall at +Y, side_11 at +X, the turn tiles at both sides. All of them may be turned by 180 degrees.",
           "For a turn of five tiles, this order looks calm: turn_a, turn_b, turn_a turned 180, turn_a, turn_b turned 180. For seven, "
           "add turn_a and turn_a turned 180. Never two turn_b next to each other.",
           "side_11 is the same at both ends of its border, so the end that joins street_16 does not matter."],
    rounds=2,
)

# --- shared measurements, the same as harbor_ground ---
STREET, BORDER = "Cream Dark", "Sand Dark"
SEAM = "Stone Dark"
LINE = "Sand Dark"              # the lines of the circuit are quieter than the seams
HALF = 0.08                     # half of a seam, so two pieces make one of 0.16
DEEP = 0.09                     # the bottom of a seam between slabs
GROOVE = 0.065                  # the lines of the circuit are shallower
WIDE = 1.0                      # the border along a wall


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
    """A closed grating in the border: a Stone frame with bars, flush with the street."""
    x, y, bars = (x0 + x1) / 2, (y0 + y1) / 2, 5
    long, wide = x1 - x0 - 0.7, y1 - y0 - 0.5
    frame = paver(rect(x0, y0, x1, y1), "Stone", cut=0.12)
    frame.cut(box((long, wide, 0.4), (x, y, 0.2 - DEEP + 0.01), SEAM))
    pitch = long / (bars + 0.5)
    bar = box((pitch / 2, wide + 0.04, 0.2), base=(x - pitch * (bars - 1) / 2, y, -0.215), color="Stone")
    return Group(frame, bar.array(bars, (pitch, 0, 0)))


def build(m):
    # --- north and south in the square: four large slabs, the border along the wall at +Y ---
    s = m.part("street_16")
    s.add(bed(16, 9))
    wall = 4.5 - WIDE
    for slab in ((-8, -4.5, -2, wall), (-2, -4.5, 8, -0.75), (-2, -0.75, 3.5, wall), (3.5, -0.75, 8, wall)):
        s.add(paver(rect(*slab), STREET))
    for x0, x1 in ((-8, -0.5), (2, 8)):
        s.add(paver(rect(x0, wall, x1, 4.5), BORDER, cut=0.12))
    s.add(gutter(-0.5, 2, wall, 4.5))

    # --- west and east of the basin: the border along the wall at +X ---
    e = m.part("side_11")
    e.add(bed(11, 13))
    wall = 5.5 - WIDE
    for slab in ((-5.5, -6.5, wall, -1.75), (-5.5, -1.75, -0.5, 6.5), (-0.5, -1.75, wall, 6.5)):
        e.add(paver(rect(*slab), STREET))
    # it stops at the strips north and south, so both ends get a square stone with a diamond, as border_corner has
    for y0, y1 in ((-5.5, 1.1), (1.1, 5.5)):
        e.add(paver(rect(wall, y0, 5.5, y1), BORDER, cut=0.12))
    diamond = lambda r: [(r, 0), (0, r), (-r, 0), (0, -r)]
    for y in (-6, 6):
        stone = paver(rect(wall, y - 0.5, 5.5, y + 0.5), BORDER, cut=0.12)
        stone.cut(prism(diamond(0.31), 0.4, axis="Z", at=(5, y, 0.2 - DEEP + 0.01), color=SEAM))
        e.add(stone, prism(diamond(0.21), 0.25, axis="Z", at=(5, y, -0.125), color="Stone"))

    # --- the turns: a border along both walls. Its joints lie at other places than the seams beside them ---
    wall = 5 - WIDE

    def sides(part):
        for x0, y in ((-5, -0.8), (wall, 1.6)):
            for y0, y1 in ((-4.5, y), (y, 4.5)):
                part.add(paver(rect(x0, y0, x0 + WIDE, y1), BORDER, cut=0.12))

    a = m.part("turn_a")
    a.add(bed(10, 9))
    for slab in ((-wall, -4.5, 1.25, 0.5), (1.25, -4.5, wall, 0.5), (-wall, 0.5, wall, 4.5)):
        a.add(paver(rect(*slab), STREET))
    sides(a)

    b = m.part("turn_b")
    b.add(bed(10, 9))
    # the seam between the two slabs bends like a line on a circuit board
    south = paver([(-wall, -4.5), (wall, -4.5), (wall, 0), (1.5, 0), (0, 1.5), (-wall, 1.5)], STREET)
    north = paver([(-wall, 1.5), (0, 1.5), (1.5, 0), (wall, 0), (wall, 4.5), (-wall, 4.5)], STREET)
    for stone, points in ((south, [(-2.6, 1.7), (-2.6, 0.2), (-1.6, -0.8), (-1.6, -2.7)]),
                          (south, [(-1.6, 1.7), (-1.6, 0.61), (-0.6, -0.39), (-0.6, -1.5)]),
                          (north, [(2.7, -0.2), (2.7, 1.5), (1.7, 2.5)])):
        hollow, plug = pad(points[-1])
        stone.cut(line(points)).cut(hollow)
        b.add(plug)
    b.add(south, north)
    sides(b)

    # --- in the doors: two slabs with a Stone strip that says "here the next area begins" ---
    d = m.part("sill")
    d.add(bed(2, 10))
    for y in (-2.5, 2.5):
        slab = paver(rect(-1, y - 2.5, 1, y + 2.5), STREET)
        c, w, l = 0.1, 0.17, 2.15
        shape = lambda g: [(w + g, -l - g + c), (w + g, l + g - c), (w + g - c, l + g), (-w - g + c, l + g),
                           (-w - g, l + g - c), (-w - g, -l - g + c), (-w - g + c, -l - g), (w + g - c, -l - g)]
        slab.cut(prism(shape(0.08), 0.4, axis="Z", at=(0, y, 0.2 - DEEP + 0.01), color=SEAM))
        d.add(slab, prism(shape(0), 0.25, axis="Z", at=(0, y, -0.125), color="Stone"))


run(MODEL, build)
