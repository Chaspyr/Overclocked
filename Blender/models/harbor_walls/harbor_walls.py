"""harbor_walls: loose wall and roof edge pieces, like the panels of a computer case, for every area of the harbor town."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

# The only colors to change for another area. The tones follow from them.
WALL = "Clay"
TRIM = "Cream"
POST = "Cream Light"                        # beside every opening, in every area

WALL_LIGHT, WALL_DARK = f"{WALL} Light", f"{WALL} Dark"
TRIM_LIGHT, TRIM_DARK = f"{TRIM} Light", f"{TRIM} Dark"

MOST = 2500
WALL_FIT = dict(out=0.15, dents=("front",), exact=("left", "right", "top", "back"))
POST_FIT = dict(out={"front": 0.25, "left": 0, "right": 0, "back": 0, "top": 0}, dents=("front", "left", "right"))
ROOF_FIT = dict(out={"front": 0.25, "back": 0, "top": 0}, exact=("left", "right", "back", "top"))


def street(x=0.0, y=0.0):
    """Wall 16 + 8 + 4 with an upright on one side and an end on the other."""
    out = [("end", (x - 8.5, y, 0), 0), ("upright", (x + 20.5, y, 0), 0)]
    for w, at in ((16, 0), (8, 12), (4, 18)):
        out += [(f"wall_{w}", (x + at, y, 0), 0), (f"roof_{w}", (x + at, y, 12), 0)]
    return out


OUTER = [("wall_16", (-6, 0, 0), 0), ("roof_16", (-6, 0, 12), 0), ("corner_out", (3.5, 1, 0), 0), ("roof_out", (3.5, 1, 12), 0),
         ("wall_8", (4.5, 6.5, 0), 90), ("roof_8", (4.5, 6.5, 12), 90)]
INNER = [("wall_8", (-5, 0.5, 0), 0), ("roof_8", (-5, 0.5, 12), 0), ("corner_in", (0, 0, 0), 0), ("roof_in", (0, 0, 12), 0),
         ("wall_16", (0.5, -9, 0), -90), ("roof_16", (0.5, -9, 12), -90)]
TWICE = [("wall_16", (-8, 0, 0), 0), ("wall_16", (8, 0, 0), 0), ("roof_16", (-8, 0, 12), 0), ("roof_16", (8, 0, 12), 0),
         ("ridge", (-8, 6, 15), 0), ("ridge", (0, 6, 15), 0), ("end", (16.5, 0, 0), 0)]
# an opening of 10 wide between two walls
OPENING = [("wall_16", (-14, 0, 0), 0), ("roof_16", (-14, 0, 12), 0), ("upright", (-5.5, 0, 0), 0),
           ("upright", (5.5, 0, 0), 0), ("wall_8", (10, 0, 0), 0), ("roof_8", (10, 0, 12), 0), ("end", (14.5, 0, 0), 0)]
ROOF = [("wall_16", (0, 0, 0), 0), ("roof_16", (0, 0, 12), 0), ("ridge", (-4, 1.2, 16), 0), ("ridge", (4, 1.2, 16), 0)]

MODEL = Model(
    name="harbor_walls",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=[WALL, TRIM],
    request="Blender/requests/007-bakery.md",
    kit=Kit([
        Item("wall_16", (-8, -0.5, 0, 8, 0.5, 12), MOST, **WALL_FIT),
        Item("wall_8", (-4, -0.5, 0, 4, 0.5, 12), MOST, **WALL_FIT),
        Item("wall_4", (-2, -0.5, 0, 2, 0.5, 12), MOST, **WALL_FIT),
        Item("corner_out", (-1.5, -1.5, 0, 1.5, 1.5, 12), MOST, out=0.15, dents=("front", "left"), exact=("right", "back", "top")),
        Item("corner_in", (-1, -1, 0, 1, 1, 12), MOST, out=0, exact=("left", "right", "front", "back", "top")),
        Item("end", (-0.5, -0.5, 0, 0.5, 0.5, 16), MOST, **POST_FIT),
        Item("upright", (-0.5, -0.5, 0, 0.5, 0.5, 16), MOST, **POST_FIT),
        Item("roof_16", (-8, -0.5, 0, 8, 0.5, 4), MOST, **ROOF_FIT),
        Item("roof_8", (-4, -0.5, 0, 4, 0.5, 4), MOST, **ROOF_FIT),
        Item("roof_4", (-2, -0.5, 0, 2, 0.5, 4), MOST, **ROOF_FIT),
        Item("roof_out", (-1.5, -1.5, 0, 1.5, 1.5, 4), MOST, out={"front": 0.25, "left": 0.25, "right": 0, "back": 0, "top": 0},
             exact=("right", "back", "top")),
        Item("roof_in", (-1, -1, 0, 1, 1, 4), MOST, out=0, exact=("left", "right", "front", "back", "top")),
        Item("ridge", (-4, -1.5, 0, 4, 1.5, 3.5), MOST, out=0),
    ], show=[
        Show("wall 16 + 8 + 4, end on the left, upright on the right", street(), view=(-0.3, -1, 0.2), player=(5, -3, 0)),
        Show("the same wall, as a player sees it", street(), eye=((2, -20, 4.5), (6, 0, 6.5)), player=(9, -4, 0)),
        Show("outer corner", OUTER, view=(0.75, -1, 0.3), player=(0, -3, 0)),
        Show("inner corner", INNER, view=(-1, -0.9, 0.4), player=(-4, -4, 0)),
        Show("two of wall 16, with ridges on the roof and an end", TWICE, view=(0.5, -1, 0.35), player=(0, -3, 0)),
        Show("close to the wall, as a player sees it", TWICE, eye=((-3, -9, 4.5), (3, 0, 6.5)), player=(3.5, -2.5, 0)),
        Show("an opening of 10 wide, from 60 studs", OPENING, eye=((4, -60, 4.5), (0, 0, 6)), player=(-10, -3, 0)),
        Show("the same opening, from 18 studs", OPENING, eye=((-3, -18, 4.5), (3, 0, 6.5)), player=(9, -3, 0)),
        Show("ridges on the roof at height 16, from 40 studs", ROOF, eye=((0, -40, 4.5), (0, 0, 12)), player=(5, -3, 0)),
    ]),
    closeups=[
        Closeup("vent panel", at=(-4, -0.5, 9.1), size=5.5, view=(-0.4, -1, -0.35), piece="wall_16"),
        Closeup("service hatch", at=(4, -0.5, 9.1), size=5.5, view=(0.4, -1, -0.3), piece="wall_16"),
        Closeup("intake at the foot", at=(-4, -0.5, 0.9), size=4.5, view=(-0.5, -1, 0.5), piece="wall_16"),
        Closeup("foot of the outer corner", at=(1.4, -1.4, 1.5), size=4.5, view=(0.8, -1, 0.4), piece="corner_out"),
        Closeup("roof edge", at=(0, -0.5, 2), size=6, view=(-0.5, -1, -0.3), piece="roof_8"),
        Closeup("roof corner", at=(1.4, -1.4, 2.2), size=5, view=(0.8, -1, 0.5), piece="roof_out"),
        Closeup("top of the upright", at=(0, -0.5, 13), size=7, view=(-0.6, -1, -0.2), piece="upright"),
        Closeup("ridge", at=(-2.7, -1, 1.9), size=5.5, view=(-0.8, -1, 0.5), piece="ridge"),
    ],
    notes=["The wall color is one setting at the top of the script, `WALL`. The trim is `TRIM`.",
           "The band at height 12 is one shape over two pieces: its lower half is on the wall, its upper half on the roof edge."],
    known_problems=[],
    rounds=5,
)

# --- the shared profiles, seen from the side: (d, z, color of the face up to the next point) ---
# d = studs in front of the collision box. The back lies at d = -1
FACE = -0.05                                # the calm wall itself
OUT = 0.1                                   # plinth and bands
FOOT, COURSE, BAND = 1.45, 6.4, 11.4        # heights: top of the plinth, lower edge of the narrow band, lower edge of the top band
WALL_PROFILE = [
    (OUT, 0, WALL_DARK), (OUT, FOOT - 0.15, WALL_LIGHT), (FACE, FOOT, WALL),
    (FACE, COURSE, TRIM_DARK), (OUT - 0.02, COURSE + 0.13, TRIM), (OUT - 0.02, COURSE + 0.4, TRIM_LIGHT), (FACE, COURSE + 0.53, WALL),
    (FACE, BAND, WALL_DARK), (OUT, BAND + 0.15, WALL_DARK), (OUT, 12, WALL), (-1, 12, WALL), (-1, 0, WALL_DARK)]
ROOF_PROFILE = [
    (OUT, 0, WALL_DARK), (OUT, 0.35, WALL_LIGHT), (FACE, 0.5, WALL),
    (FACE, 3.45, TRIM_DARK), (OUT, 3.6, TRIM_DARK), (0.24, 3.74, TRIM), (0.24, 3.87, TRIM_LIGHT), (0.11, 4, TRIM),
    (-1, 4, WALL), (-1, 0, WALL)]


def lighter(color):
    return color if color.endswith(" Light") else color[:-5] if color.endswith(" Dark") else f"{color} Light"


def sweep(profile, stations, edges=()):
    """Push a profile of (d, z, color) past stations: functions from d to (x, y). edges: bands that are a cut corner, in a lighter tone."""
    points, index, faces, colors = [], {}, [], []

    def corner(s, i):
        d, z, _ = profile[i % len(profile)]
        p = (*stations[s](d), z)
        key = tuple(round(v, 5) for v in p)
        if key not in index:
            index[key] = len(points)
            points.append(p)
        return index[key]

    def face(ids, color):
        ids = [a for a, b in zip(ids, ids[1:] + ids[:1]) if a != b]
        if len(ids) > 2:
            faces.append(tuple(ids))
            colors.append(color)

    n = len(profile)
    for s in range(len(stations) - 1):
        for i in range(n):
            color = profile[i][2]
            face([corner(s, i), corner(s + 1, i), corner(s + 1, i + 1), corner(s, i + 1)], lighter(color) if s in edges else color)
    face([corner(0, i) for i in range(n)], WALL)
    face([corner(len(stations) - 1, i) for i in reversed(range(n))], WALL)
    return raw(points, faces, colors)


def straight(w):
    return [lambda d: (-w / 2, -0.5 - d), lambda d: (w / 2, -0.5 - d)]


def around_out(a, b, cut=0.16):
    """Along the outer corner, from x = a on the front to y = b on the side, with a cut corner."""
    c = lambda d: cut if d > -0.9 else 0
    return [lambda d: (a, -1.5 - d), lambda d: (1.5 + d - c(d), -1.5 - d), lambda d: (1.5 + d, -1.5 - d + c(d)), lambda d: (1.5 + d, b)]


AROUND_IN = [lambda d: (-1, -d), lambda d: (-d, -d), lambda d: (-d, -1)]


def octagon(w, h, c):
    """A rectangle with cut corners around (0, 0)."""
    x, z = w / 2, h / 2
    return [(-x + c, -z), (x - c, -z), (x, -z + c), (x, z - c), (x - c, z), (-x + c, z), (-x, z - c), (-x, -z + c)]


def flat(points, x, z, back, front, color, edge=None, bevel=0.0):
    """An outline on the front of a straight piece, from d = back to d = front."""
    s = prism(points, front - back, at=(0, 0, 0), color=color)
    if bevel:
        s.bevel(bevel, edge, where=lambda p: p.y < -(front - back) / 2 + 1e-4)
    return s.move(x, -0.5 - (front + back) / 2, z)


def hole(points, x, z, floor, color=WALL_DARK):
    """A tool for cut(): sinks an outline to d = floor."""
    return flat(points, x, z, floor, 0.6, color)


def ring(w, h, c, rim, x, z, back, front, color, edge, bevel=0.05):
    """A flat frame with cut corners and an opening."""
    s = flat(octagon(w, h, c), x, z, back, front, color, edge, bevel)
    return s.cut(flat(octagon(w - 2 * rim, h - 2 * rim, c - rim * 0.586), x, z, back - 0.1, front + 0.1, color))


def screw(x, z, d, r=0.18, color=WALL_DARK, top=None, h=0.08):
    return bolt((x, -0.5 - d, z), r=r, h=h, color=color, top=top or color)


def corners(w, h, x, z, d, inset=0.45, r=0.17, h_bolt=0.08):
    return [screw(x + sx * (w / 2 - inset), z + sz * (h / 2 - inset), d, r, h=h_bolt) for sx in (-1, 1) for sz in (-1, 1)]


def slats(w, h, count, x, z, back, front, color, thick=0.3):
    """Slats that slope down to the outside, inside an opening of w x h."""
    step = h / count
    y = lambda d: -0.5 - d
    s = prism([(y(back), step * 0.95), (y(back), step * (0.98 - thick)), (y(front), step * 0.12), (y(front), step * (0.12 + thick))], w + 0.08, axis="X", color=color)
    s.paint(lighter(color), lambda _, n: n.y < -0.9)
    return s.move(x, 0, z - h / 2).array(count, (0, 0, step))


def trace(points, width=0.2, color=WALL_DARK):
    """A flat raised line with 45 degree bends, as on a circuit board. points: (x, z) from left to right."""
    k = width / 2
    up, down = [], []
    for i, (x, z) in enumerate(points):
        before = 0 if i == 0 else math.atan2(z - points[i - 1][1], x - points[i - 1][0])
        after = 0 if i + 1 == len(points) else math.atan2(points[i + 1][1] - z, points[i + 1][0] - x)
        if i == 0:
            before = after
        if i + 1 == len(points):
            after = before
        a = (before + after) / 2
        r = k / math.cos((after - before) / 2)
        up.append((x - math.sin(a) * r, z + math.cos(a) * r))
        down.append((x + math.sin(a) * r, z - math.cos(a) * r))
    return flat(down + up[::-1], 0, 0, FACE - 0.06, FACE + 0.05, color)


def wall(m, w):
    return m.part(f"wall_{w}"), sweep(WALL_PROFILE, straight(w))


def post(rows, colors, cut=0.12):
    """A square post with cut front edges. rows: (z, half width, d of the front)."""
    rings = []
    for z, x, d in rows:
        f = -0.5 - d
        rings.append([(-x, 0.5, z), (x, 0.5, z), (x, f + cut, z), (x - cut, f, z), (-x + cut, f, z), (-x, f + cut, z)])
    return loft(rings, lambda b, s: lighter(colors[b]) if s in (2, 4) else colors[b])


def build(m):
    # --- walls ---
    upper = (COURSE + 0.53 + BAND) / 2      # middle of the wall between the two bands
    deep = -0.32                            # floor of the vents

    part, shell = wall(m, 16)
    vx, vw, vh = -4, 3.9, 3.4               # the vent panel
    hx, hw, hh = 4, 3.5, 3.2                # the service hatch
    ow, oh = 2.3, 1.7                       # the opening of the vent
    shell = shell.cut(hole(octagon(ow, oh, 0.12), vx, upper, deep))
    shell = shell.cut(hole(octagon(hw - 0.36, hh - 0.36, 0.5), hx, upper, -0.2))
    shell = shell.cut(hole(octagon(2.9, 0.72, 0.1), vx, 0.74, -0.2))
    part.add(shell)
    # vent
    plate = flat(octagon(vw, vh, 0.5), vx, upper, FACE - 0.05, 0.03, WALL, WALL_LIGHT, 0.05)
    part.add(plate.cut(flat(octagon(ow, oh, 0.12), vx, upper, -0.5, 0.5, WALL_DARK)))
    part.add(ring(ow + 0.4, oh + 0.4, 0.24, 0.24, vx, upper, 0.0, 0.11, TRIM, TRIM_LIGHT, 0.04))
    part.add(slats(ow, oh, 4, vx, upper, deep - 0.03, 0.02, WALL))
    part.add(*corners(vw, vh, vx, upper, 0.03))
    # hatch
    part.add(ring(hw, hh, 0.55, 0.28, hx, upper, FACE - 0.05, 0.08, TRIM, TRIM_LIGHT))
    door = flat(octagon(hw - 0.68, hh - 0.68, 0.36), hx, upper, -0.25, 0.02, WALL, WALL_LIGHT, 0.05)
    door.panel("front", 0.38, 0.07, WALL, WALL_DARK)
    part.add(door)
    for dz in (-0.85, 0.85):                # hinges
        part.add(box((0.62, 0.3, 0.42), (hx - hw / 2 + 0.3, -0.5, upper + dz), WALL_DARK, 0.05, WALL))
    part.add(box((0.8, 0.3, 0.46), (hx + hw / 2 - 0.36, -0.5, upper), WALL_DARK, 0.05, WALL))      # clasp
    # traces from the vent to the hatch
    for z in (-0.24, 0.24):
        a, b, shift = upper + z - 0.75, upper + z, z * 0.414
        part.add(trace([(vx + vw / 2 - 0.1, a), (-0.3 - shift, a), (0.6 - shift, b), (hx - hw / 2 + 0.1, b)]))
    # intake
    part.add(slats(2.9, 0.72, 2, vx, 0.74, -0.23, 0.04, WALL, thick=0.42))
    part.add(ring(3.2, 1.02, 0.22, 0.16, vx, 0.74, 0.0, 0.14, WALL, WALL_LIGHT, 0.03))
    part.add(*(screw(x, 0.68, 0.07, top=WALL) for x in (1.2, 6.8)))

    part, shell = wall(m, 8)
    part.add(shell)
    part.add(flat(octagon(6.6, 3.4, 0.5), 0, upper, FACE - 0.05, 0.04, WALL, WALL_LIGHT, 0.08))
    part.add(*corners(6.6, 3.4, 0, upper, 0.04, h_bolt=0.06))
    part.add(*(screw(x, 0.68, 0.07, top=WALL) for x in (-2.8, 2.8)))

    part, shell = wall(m, 4)
    part.add(shell)
    part.add(flat(octagon(2.6, 3.4, 0.5), 0, upper, FACE - 0.05, 0.04, WALL, WALL_LIGHT, 0.08))
    part.add(*corners(2.6, 3.4, 0, upper, 0.04, h_bolt=0.06))

    part = m.part("corner_out")
    part.add(sweep(WALL_PROFILE, around_out(-1.5, 1.5), edges=(1,)))
    guard = [(0.14, 0.03, TRIM), (0.14, 2.1, TRIM_LIGHT), (0.08, 2.16, TRIM), (-0.3, 2.16, TRIM), (-0.3, 0.03, TRIM)]
    part.add(sweep(guard, around_out(0.1, -0.1, 0.2), edges=(1,)))

    part = m.part("corner_in")
    part.add(sweep(WALL_PROFILE, AROUND_IN))

    # --- posts ---
    part = m.part("end")
    s, f = 0.47, 0.13                       # half width and front of the shaft
    part.add(post([(0, 0.5, 0.22), (FOOT - 0.12, 0.5, 0.22), (FOOT, s, f), (COURSE, s, f), (COURSE + 0.13, 0.5, 0.2), (COURSE + 0.4, 0.5, 0.2),
                   (COURSE + 0.53, s, f), (BAND, s, f), (BAND + 0.15, 0.5, 0.2), (12.35, 0.5, 0.2), (12.5, s, f), (15.45, s, f),
                   (15.6, 0.5, 0.24), (15.87, 0.5, 0.24), (16, 0.4, 0.12)],
                  [WALL_DARK, WALL_LIGHT, WALL, TRIM_DARK, TRIM, TRIM_LIGHT, WALL, WALL_DARK, WALL_DARK, WALL_LIGHT, WALL, TRIM_DARK, TRIM, TRIM_LIGHT]))

    part = m.part("upright")
    shaft = post([(0, 0.5, 0.24), (FOOT - 0.1, 0.5, 0.24), (FOOT, 0.47, 0.15), (15.35, 0.47, 0.15), (15.45, 0.5, 0.24), (15.87, 0.5, 0.24), (16, 0.4, 0.12)],
                 [POST] * 6)
    part.add(shaft.cut(hole(octagon(0.56, 2.2, 0.12), 0, 13.2, -0.12, TRIM_DARK)))
    for i in range(3):                      # contacts, as in a port
        part.add(box((0.34, 0.24, 0.4), (0, -0.44, 12.6 + 0.6 * i), WALL, 0.04, WALL_LIGHT))
    part.add(*(screw(0, z, 0.15, color=TRIM_DARK) for z in (1.95, 11.6)))

    # --- roof edges: one sunk panel with cooling fins every 4 studs ---
    for w in (16, 8, 4):
        part = m.part(f"roof_{w}")
        shell = sweep(ROOF_PROFILE, straight(w))
        low, high = 0.85, 3.1
        for i in range(w // 4):
            x = -w / 2 + 2 + 4 * i
            shell = shell.cut(hole(octagon(3.0, high - low, 0.3), x, (low + high) / 2, -0.42))
            for dx in (-0.85, 0, 0.85):
                fin = box((0.44, 0.44, high - low + 0.1), (x + dx, -0.5 + 0.23, (low + high) / 2), WALL)
                part.add(fin.bevel(0.07, WALL_LIGHT, where=lambda p: p.y < -0.48))
        part.add(shell)

    part = m.part("roof_out")
    part.add(sweep(ROOF_PROFILE, around_out(-1.5, 1.5), edges=(1,)))
    part = m.part("roof_in")
    part.add(sweep(ROOF_PROFILE, AROUND_IN))

    # --- heat sink ridge ---
    part = m.part("ridge")
    part.add(box((8, 3, 0.55), base=(0, 0, 0), color=WALL_DARK, bevel=0.1, edge=WALL))
    core = box((8, 1.4, 2.65), base=(0, 0, 0.45), color=WALL_DARK)      # closed, so no sky shows between the fins, nor between two ridges
    for side in ("left", "right"):
        core.panel(side, 0.25, 0.1, WALL, WALL_DARK)
    part.add(core)
    fin = box((0.5, 2.7, 3.0), base=(-3.5, 0, 0.5), color=WALL, taper=(1, 0.86))
    fin.bevel(0.1, WALL_LIGHT, where=lambda p: p.z > 0.6)
    part.add(fin.array(8, (1, 0, 0)))


run(MODEL, build)
