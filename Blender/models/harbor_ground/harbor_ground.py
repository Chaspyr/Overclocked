"""harbor_ground: street tiles, a flat border, and the quay wall with its railing."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from mathutils import Vector

FLOOR = dict(out=0, top=0.1, exact=("left", "right", "front", "back", "top"))
QUAY = dict(out={"front": 0.1, "back": 0, "top": 0}, exact=("left", "right", "back", "top"))
RAIL = dict(out=0, dents=("front", "back"), dent=0.15, exact=("left", "right", "top"))


def quayside(x, y, turn, long=16):
    """Quay wall and railing at the same spot, for the examples."""
    return [(f"quay_{long}", (x, y, 0), turn), (f"railing_{long}", (x, y, 0), turn)]


FLOOR_2X2 = [("tile_a", (0, 0, 0), 0), ("tile_b", (16, 0, 0), 90), ("tile_b", (0, 16, 0), 0), ("tile_a", (16, 16, 0), 180),
             ("border_16", (0, -9, 0), 0), ("border_16", (16, -9, 0), 0), ("border_corner", (25, -9, 0), 0),
             ("border_16", (25, 0, 0), 90), ("border_16", (25, 16, 0), 90)]
# the quay looks at the water at -Y and +X, with an opening at its -X end
WATERSIDE = [*quayside(0, -10.25, 0), ("quay_corner", (8.25, -10.25, 0), 0), *quayside(8.25, -2, 90),
             ("quay_4", (-10, -10.25, 0), 0), ("railing_end", (-9.75, -10.25, 0), 0), *quayside(8.25, 8, 90, 4),
             ("border_16", (-2, -9, 0), 0), ("border_corner", (-11, -9, 0), 0), ("border_corner", (7, -9, 0), 0),
             ("border_16", (7, 0, 0), 90), ("tile_b", (-2, 0, 0), 0)]

MODEL = Model(
    name="harbor_ground",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Sand", "Clay", "Stone", "Cream"],
    request="Blender/requests/007-bakery.md",
    kit=Kit([
        Item("tile_a", (-8, -8, -0.5, 8, 8, 0), 1500, **FLOOR),
        Item("tile_b", (-8, -8, -0.5, 8, 8, 0), 1500, **FLOOR),
        Item("border_16", (-8, -1, -0.5, 8, 1, 0), 1500, **FLOOR),
        Item("border_corner", (-1, -1, -0.5, 1, 1, 0), 1500, **FLOOR),
        Item("quay_16", (-8, -0.25, -6.5, 8, 0.25, 0), 1500, **QUAY),
        Item("quay_4", (-2, -0.25, -6.5, 2, 0.25, 0), 1500, **QUAY),
        Item("quay_corner", (-0.25, -0.25, -6.5, 0.25, 0.25, 3), 1500, out=0),
        Item("railing_16", (-8, -0.25, 0, 8, 0.25, 3), 1500, **RAIL),
        Item("railing_4", (-2, -0.25, 0, 2, 0.25, 3), 1500, **RAIL),
        Item("railing_end", (-1.75, -0.25, 0, 1.75, 0.25, 3), 1500, **RAIL),
    ], show=[
        Show("floor of 2 x 2 tiles with border", FLOOR_2X2, view=(-0.5, -1, 1.1), player=(4, 4, 0)),
        Show("the same floor from a player's eyes", FLOOR_2X2, eye=((-5, -7, 4.5), (14, 14, 0.5)), player=(12, 11, 0)),
        Show("a larger floor, turned at random", [(n, (x * 16, y * 16, 0), t) for n, x, y, t in (
            ("tile_a", 0, 0, 0), ("tile_b", 1, 0, 180), ("tile_a", 2, 0, 90), ("tile_a", 3, 0, 0), ("tile_a", 0, 1, 90),
            ("tile_a", 1, 1, 0), ("tile_b", 2, 1, 0), ("tile_a", 3, 1, 270), ("tile_b", 0, 2, 270), ("tile_a", 1, 2, 180),
            ("tile_a", 2, 2, 0), ("tile_b", 3, 2, 90))], view=(-0.3, -1, 1.6), player=(24, 14, 0)),
        Show("the larger floor from a player's eyes", [(n, (x * 16, y * 16, 0), t) for n, x, y, t in (
            ("tile_a", 0, 0, 0), ("tile_b", 1, 0, 180), ("tile_a", 0, 1, 90), ("tile_a", 1, 1, 0), ("tile_b", 0, 2, 270),
            ("tile_a", 1, 2, 180))], eye=((6, -7, 4.5), (10, 30, 1)), player=(10, 22, 0)),
        Show("quay from the water", WATERSIDE, view=(-0.6, -1, 0.25), player=(-4, -6, 0)),
        Show("outer corner from the water", WATERSIDE, view=(0.9, -1, 0.35), player=(2, -5, 0)),
        Show("quay from a player's eyes", WATERSIDE, eye=((-6, 5, 4.5), (3, -10, 1.2)), player=(2, -6.5, 0)),
        Show("quay without a gap: 16 + 4 + 16", [*quayside(0, 0, 0), *quayside(10, 0, 0, 4), *quayside(20, 0, 0)],
             view=(-0.35, -1, 0.2)),
    ]),
    closeups=[
        Closeup("tile_a: corner and seams", piece="tile_a", at=(-6.5, -6.5, 0), size=5, view=(-0.5, -1, 1)),
        Closeup("tile_b: seams like a circuit", piece="tile_b", at=(-1, -1.5, 0), size=9, view=(-0.3, -1, 1.3)),
        Closeup("tile_b: pads", piece="tile_b", at=(-3, -3.6, 0), size=3, view=(-0.5, -1, 0.9)),
        Closeup("border: drain", piece="border_16", at=(0, 0, 0), size=5, view=(-0.4, -1, 0.9)),
        Closeup("quay: outlet and fenders", piece="quay_16", at=(-0.6, -0.3, -3), size=6.5, view=(-0.5, -1, 0.35)),
        Closeup("railing: plates and handrail", piece="railing_16", at=(-2, -0.2, 1.7), size=3.6, view=(-0.6, -1, 0.5)),
        Closeup("end post", piece="railing_end", at=(-0.5, -0.2, 1.6), size=3.8, view=(-0.8, -1, 0.5)),
        Closeup("foot at a joint", piece="quay_4", at=(1.6, -0.3, -5.2), size=2.4, view=(0.9, -1, 0.4)),
        Closeup("corner post", piece="quay_corner", at=(0, 0, 1.6), size=4, view=(-0.6, -1, 0.6)),
    ],
    known_problems=[],
    notes=["Tiles fit in every quarter turn. Use mostly tile_a, and only tile_a below the lines of the bomb site. "
           "tile_b has the lines of the circuit and one Clay stone, so about one in three or four keeps the floor calm.",
           "border_16, border_corner and quay_corner may be turned freely. The railing is the same on both sides, so "
           "railing_end turned by 180 degrees is the end at the other side of an opening.",
           "Posts and fenders stand 4 studs apart, also over the joints: quay_16 and quay_4 lined up with the railing on top "
           "of them keep one rhythm.",
           "The edge of the quay sticks out 0.1 toward the water, and quay_corner does not, so there is a step of 0.1 at an outer corner."],
    rounds=3,
)

# --- shared measurements ---
STREET, BORDER = "Sand Dark", "Clay Dark"
SEAM = "Stone Dark"
LINE = "Clay Dark"              # the lines of the circuit are quieter than the seams
HALF = 0.08                     # half of a seam, so two pieces make one of 0.16
DEEP = 0.09                     # the bottom of a seam between slabs
GROOVE = 0.065                  # the lines of the circuit are shallower
CORNER = 1.0                    # the Stone plates in the corners of a tile. Four of them make a diamond
PITCH = 4.0                     # from post to post, on the quay and the railing, over the joints too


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


def off_corners(points):
    """Leave room for the plates in the corners of the tile."""
    out = []
    for i, p in enumerate(points):
        if abs(p[0]) == 8 and abs(p[1]) == 8:
            for q in (points[i - 1], points[(i + 1) % len(points)]):
                out.append(tuple(Vector(p) + (Vector(q) - Vector(p)).normalized() * CORNER))
        else:
            out.append(p)
    return out


def bed(width, depth):
    """What lies under the slabs and shows in the seams. It ends exactly on the box."""
    return box((width, depth, 0.5 - DEEP), base=(0, 0, -0.5), color=SEAM)


def corner_plates():
    return paver([(-8, -8), (-8 + CORNER, -8), (-8, -8 + CORNER)], "Stone", cut=0).radial(4)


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


def build_tiles(m):
    # --- the calm one: four large stones around a smaller one, all in one color. A Clay stone in every tile
    #     would look like dots or a checker pattern on a large floor, so only tile_b has one ---
    a = m.part("tile_a")
    a.add(bed(16, 16), corner_plates())
    for stone in ((-8, -8, -3, 2.5), (-3, -8, 8, -2), (1.5, -2, 8, 8), (-8, 2.5, 1.5, 8), (-3, -2, 1.5, 2.5)):
        a.add(paver(off_corners(rect(*stone)), STREET))

    # --- the one with the circuit ---
    b = m.part("tile_b")
    b.add(bed(16, 16), corner_plates())
    # the seam between the two big stones already bends like a line on a circuit board
    big = paver(off_corners([(-8, -8), (4, -8), (4, 1), (0.5, 1), (-1.5, 3), (-8, 3)]), STREET)
    north = paver(off_corners([(-8, 3), (-1.5, 3), (0.5, 1), (4, 1), (4, 8), (-8, 8)]), STREET)
    for y0, y1, color in ((-8, -3.2, STREET), (-3.2, 2.2, BORDER), (2.2, 8, STREET)):
        b.add(paver(off_corners(rect(4, y0, 8, y1)), color))
    # three lines side by side leave the seam, bend together and end in pads
    lines = [(big, [(-5.4, 3.2), (-5.4, 0.2), (-4.2, -1.0), (-4.2, -4.6)]),
             (big, [(-4.5, 3.2), (-4.5, 0.57), (-3.3, -0.63), (-3.3, -3.6)]),
             (big, [(-3.6, 3.2), (-3.6, 0.94), (-2.4, -0.26), (-2.4, -2.6)]),
             (big, [(4.2, -5.6), (1.6, -5.6), (0.2, -4.2)]),
             (north, [(4.2, 5.6), (0.6, 5.6), (-0.6, 4.4)])]
    for stone, points in lines:
        hollow, plug = pad(points[-1])
        stone.cut(line(points)).cut(hollow)
        b.add(plug)
    b.add(big, north)


def build_border(m):
    p = m.part("border_16")
    p.add(bed(16, 2))
    for x0, x1 in ((-8, -4.6), (-4.6, -1.5), (1.5, 5.4), (5.4, 8)):
        p.add(paver(rect(x0, -1, x1, 1), BORDER))
    # a drain in the middle: a Stone frame with bars, flush with the street
    middle = paver(rect(-1.5, -1, 1.5, 1), "Stone")
    middle.cut(box((2.3, 1.1, 0.4), (0, 0, 0.2 - DEEP + 0.01), SEAM))
    p.add(middle)
    p.add(box((0.24, 1.14, 0.2), base=(-0.92, 0, -0.215), color="Stone").array(5, (0.46, 0, 0)))

    c = m.part("border_corner")
    c.add(bed(2, 2))
    stone = paver(rect(-1, -1, 1, 1), BORDER)
    stone.cut(prism([(-0.55, 0), (0, -0.55), (0.55, 0), (0, 0.55)], 0.4, axis="Z", at=(0, 0, 0.2 - DEEP + 0.01), color=SEAM))
    c.add(stone, prism([(-0.4, 0), (0, -0.4), (0.4, 0), (0, 0.4)], 0.25, axis="Z", at=(0, 0, -0.125), color="Stone"))


lip_z, foot_z, mid = -0.55, -5.2, -2.9   # heights on the quay wall: below the edge, top of the foot, the seam


def build_quay(m):
    face, lip, foot = 0.25, 0.35, 0.34      # how far the front lies from the middle
    # three outlines on top of each other, pushed along the whole piece, so every joint fits by itself
    under = lip_z - 0.1
    edge = [(0.25, 0), (-lip + 0.07, 0), (-lip, -0.07), (-lip, lip_z), (-face, under), (0.25, under)]
    stones = [(0.25, under), (-face, under), (-face, mid + 0.12), (-face + 0.06, mid + 0.06), (-face + 0.06, mid - 0.06),
              (-face, mid - 0.12), (-face, foot_z), (0.25, foot_z)]
    base = [(0.25, foot_z), (-face, foot_z), (-foot, foot_z - 0.09), (-foot, -6.5), (0.25, -6.5)]

    def wall(width):
        """The edge, the stones and the foot."""
        slope = lambda c, n: abs(n.x) < 0.5 and 0.3 < n.z < 0.95
        return (prism(stones, width, axis="X", color=STREET).paint(SEAM, lambda c, n: abs(n.x) < 0.5 and abs(c.z - mid) < 0.02),
                prism(edge, width, axis="X", color=BORDER).paint("Clay", slope),
                prism(base, width, axis="X", color="Stone Dark").paint("Stone", slope))
    def fender(x):
        """A thick upright strip that boats bump into, with two bolts."""
        out = 0.3
        strip = box((0.8, out - 0.1, lip_z - foot_z + 0.1), (x, -(out + 0.1) / 2, (lip_z + foot_z) / 2), BORDER, 0.05, "Clay")
        return Group(strip, *(bolt((x, -out, z), r=0.2, h=0.05, color="Stone", top="Stone Light") for z in (-1.2, -4.6)))

    q = m.part("quay_16")
    # the outlet of the street drains: a real hollow with slats
    w, h, z = 1.9, 1.0, -4.1
    long, *rest = wall(16)
    long.cut(box((w + 0.16, 0.6, h + 0.16), (0, -0.4, z), SEAM))
    frame = box((w + 0.4, 0.14, h + 0.4), (0, -0.27, z), "Stone", 0.04, "Stone Light")
    frame.cut(box((w, 0.6, h), (0, -0.3, z), "Stone"))
    slat = prism([(-0.12, 0), (-0.29, 0), (-0.2, 0.2), (-0.12, 0.2)], w + 0.06, axis="X", color="Stone")
    q.add(long, *rest, frame, slat.move(0, 0, z - h / 2 + 0.06).array(3, (0, 0, 0.34)))
    for i in range(4):
        q.add(fender(-6 + i * PITCH))
    q4 = m.part("quay_4")
    q4.add(*wall(4), fender(0))


def build_railing(m):
    rail, spine, plate, post = 0.25, 0.11, 0.17, 0.21     # half the thickness of each layer
    low, high = 0.24, 2.56
    step = rail - spine
    half = [(rail, 0), (rail, low), (spine, low + step), (spine, high - step), (rail, high), (rail, 2.92), (rail - 0.08, 3)]
    outline = half + [(-y, z) for y, z in half[::-1]]
    every = PITCH / 5                                     # one post and four cooling plates per bay

    def core(x0, x1):
        s = prism(outline, x1 - x0, axis="X", at=((x0 + x1) / 2, 0, 0), color="Clay")
        s.paint("Clay Dark", lambda c, n: abs(n.x) < 0.5 and low + 0.2 < c.z < high - 0.2)
        s.paint("Clay Light", lambda c, n: abs(n.x) < 0.5 and c.z > 2.93 and 0.3 < n.z)
        return s

    def fin(x):
        return box((0.58, plate * 2, high - low - 0.1), (x, 0, (low + high) / 2), "Clay").bevel(
            0.05, "Clay Light", where=lambda p: abs(p.z - (low + high) / 2) < 0.1)

    def upright(x):
        s = box((0.62, post * 2, high - low), (x, 0, (low + high) / 2), "Clay Dark").bevel(
            0.05, "Clay", where=lambda p: abs(p.z - (low + high) / 2) < 0.1)
        one = Group(*(bolt((x, -post, z), r=0.15, h=0.04, color="Stone", top="Stone Light") for z in (0.75, 2.05)))
        return Group(s, one, one.copy().mirror("Y"))

    for name, width in (("railing_16", 16), ("railing_4", 4)):
        r = m.part(name)
        r.add(core(-width / 2, width / 2))
        for i in range(int(width / PITCH)):
            x = -width / 2 + PITCH / 2 + i * PITCH
            r.add(upright(x), *(fin(x + k * every) for k in (-2, -1, 1, 2)))

    e = m.part("railing_end")
    e.add(core(-1.3, 1.75))
    e.add(*(fin(1.35 - k * every) for k in range(4)))
    e.add(box((0.5, 0.5, 3), base=(-1.5, 0, 0), color="Cream Light", bevel=0.05))

    # --- the post at an outer corner ---
    c = m.part("quay_corner")
    # the same bands as the wall, at the same heights
    for z0, z1, color in ((-6.5, foot_z, "Stone Dark"), (foot_z, lip_z - 0.1, STREET), (lip_z - 0.1, 0, BORDER)):
        c.add(box((0.5, 0.5, z1 - z0), base=(0, 0, z0), color=color))
    c.add(box((0.5, 0.5, 3), base=(0, 0, 0), color="Clay Dark", bevel=0.05, edge="Clay"))


def build(m):
    build_tiles(m)
    build_border(m)
    build_quay(m)
    build_railing(m)


run(MODEL, build)
