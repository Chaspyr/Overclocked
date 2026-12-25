"""bakery_cover: the cover of the Bakery. A bread van, a flour silo, bread racks, flour sacks and half a crate."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

ALL = ("front", "back", "left", "right")
LOW = dict(dents=ALL, top=0.1, out={"top": 0.1, "front": 0.25, "back": 0.25, "left": 0.25, "right": 0.25})

MODEL = Model(
    name="bakery_cover",
    kind="medium prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Cream", "Sand", "Mist", "Teal", "Clay", "Stone", "Hair Blonde", "Skin Tan"],
    request="Blender/requests/007-bakery.md",
    kit=Kit([
        Item("bread_van", (-6, -3, 0, 6, 3, 8), 5000, dents=ALL, top=0.25),
        Item("flour_silo", (-4, -4, 0, 4, 4, 14), 4000, dents=ALL, top=0.25),
        Item("bread_racks", (-3, -5, 0, 3, 5, 8), 4000, dents=ALL, top=0.25, exact=("front",)),
        Item("flour_sacks", (-3, -2, 0, 3, 2, 4), 1500, **LOW),
        Item("crate_half", (-1, -2, 0, 1, 2, 4), 1000, exact=("left",), **LOW),
    ], show=[
        Show("van, nose, as a player sees it", [("bread_van", (0, 0, 0), 0)], eye=((12, -10, 4.5), (0.5, 0, 3.8)), player=(3, -5, 0)),
        Show("van, sales side and back", [("bread_van", (0, 0, 0), 0)], eye=((-12, 10, 4.5), (0, 0, 3.8)), player=(-4, 5, 0)),
        Show("silo, ladder and pipe", [("flour_silo", (0, 0, 0), 0)], eye=((12, -15, 4.5), (0, 0, 7)), player=(2, -6, 0)),
        Show("silo, gauge and vent", [("flour_silo", (0, 0, 0), 0)], eye=((-12, 15, 4.5), (0, 0, 7)), player=(-6, 1, 0)),
        Show("racks, +X", [("bread_racks", (0, 0, 0), 0)], eye=((12, 6, 4.5), (0, 0, 4)), player=(5, 1.5, 0)),
        Show("racks, -X", [("bread_racks", (0, 0, 0), 0)], eye=((-12, 6, 4.5), (0, 0, 4)), player=(-5, 1.5, 0)),
        Show("low cover, as a player sees it", [("flour_sacks", (0, 0, 0), 0), ("crate_half", (7, 0, 0), 0)],
             eye=((-2, -9, 4.5), (2.5, 0, 2)), player=(-0.5, 3.2, 0)),
        Show("everything", [("bread_van", (0, 0, 0), 0), ("flour_silo", (14, 6, 0), 0), ("bread_racks", (-13, 3, 0), 0),
                            ("flour_sacks", (3, -8, 0), 0), ("crate_half", (-4, -8, 0), 0)], view=(-0.35, -1, 0.45), player=(8, -6, 0)),
    ]),
    closeups=[
        Closeup("van: front wheel and door", at=(3.9, -3, 2.6), size=5.5, view=(-0.5, -1, 0.3), piece="bread_van"),
        Closeup("van: nose", at=(6, 0, 4), size=8.5, view=(1, -0.45, 0.25), piece="bread_van"),
        Closeup("van: emblem", at=(-1.7, -3, 6.7), size=4.5, view=(0.3, -1, 0.1), piece="bread_van"),
        Closeup("van: rear doors", at=(-6, 0, 4), size=8.5, view=(-1, 0.4, 0.25), piece="bread_van"),
        Closeup("van: sales hatch", at=(-1.5, 3, 5.2), size=7, view=(-0.4, 1, 0.1), piece="bread_van"),
        Closeup("van: roof", at=(0, 0, 8), size=12.5, view=(-0.4, -1, 1.3), piece="bread_van"),
        Closeup("silo: ladder and emblem", at=(0.4, -4, 10.5), size=8.5, view=(-0.4, -1, -0.15), piece="flour_silo"),
        Closeup("silo: foot of the pipe", at=(4, 0, 2.4), size=5.5, view=(1, -0.5, 0.35), piece="flour_silo"),
        Closeup("silo: gauge", at=(0, 4, 10), size=8.5, view=(0.4, 1, -0.1), piece="flour_silo"),
        Closeup("silo: top", at=(0, 0, 14), size=9.5, view=(-0.4, -1, 1.2), piece="flour_silo"),
        Closeup("racks: upper shelf", at=(3, 0, 6.7), size=8, view=(1, 0.3, 0.05), piece="bread_racks"),
        Closeup("racks: lower shelves", at=(3, 1, 1.7), size=6.5, view=(1, 0.3, 0.35), piece="bread_racks"),
        Closeup("racks: finished end", at=(0, 5, 4), size=9, view=(0.4, 1, 0.2), piece="bread_racks"),
        Closeup("sacks: corner", at=(-2, -2, 2.6), size=4.5, view=(-0.7, -1, 0.5), piece="flour_sacks"),
        Closeup("sacks: top", at=(0, 0, 4), size=6.8, view=(-0.4, -1, 1.3), piece="flour_sacks"),
        Closeup("crate: open side", at=(-1, 0, 2), size=4.8, view=(-1, -0.45, 0.35), piece="crate_half"),
        Closeup("crate: top and short side", at=(0, -1, 3.2), size=4.5, view=(-0.35, -1, 0.9), piece="crate_half"),
        Closeup("crate: side against the other crate", at=(1, 0, 2), size=4.8, view=(1, -0.5, 0.4), piece="crate_half"),
    ],
    known_problems=[],
    notes=[
        "The ladder of the silo begins at 6.8 studs, so nobody expects to climb it from the street.",
        "The racks have bread below 3 and above 6 studs. Between them are closed, light drawers, because heads appear there.",
        "crate_half touches the existing crate with its +X side. Its body is up to 0.12 fuller than that of crate, so it fills its box.",
    ],
    rounds=3,
)


# --- shared shapes ---------------------------------------------------------------

def octagon(w, h, cut):
    """A rectangle with cut corners, around (0, 0)."""
    x, y = w / 2, h / 2
    return [(-x + cut, -y), (x - cut, -y), (x, -y + cut), (x, y - cut),
            (x - cut, y), (-x + cut, y), (-x, y - cut), (-x, -y + cut)]


def stamp(w, h, cut, depth, side, back, slope=0.07):
    """A tool that presses a panel with sloping sides into a wall at y = 0, facing the front."""
    s = prism(octagon(w + 2 * slope, h + 2 * slope, cut + slope), 2 * depth, color=side)
    kx, kz = (w - 2 * slope) / (w + 2 * slope), (h - 2 * slope) / (h + 2 * slope)
    for p in s.v:
        if p.y > 0:
            p.x, p.z = p.x * kx, p.z * kz
    return s.paint(back, "back")


def plaque(w, h, cut, depth, color, edge, bevel=0.04):
    """A raised plate with cut corners. Its back lies 0.05 inside the wall at y = 0."""
    return prism(octagon(w, h, cut), depth + 0.05, at=(0, (0.05 - depth) / 2, 0), color=color, bevel=bevel, edge=edge)


def slab8(half_x, half_y, z0, z1, cut, color, edge=None, bevel=0.0):
    """A block with cut corners, seen from above."""
    s = prism(octagon(2 * half_x, 2 * half_y, cut), z1 - z0, axis="Z", color=color)
    if bevel:
        s.bevel(bevel, edge, angle=60)
    return s.move(0, 0, (z0 + z1) / 2)


def skirted(size, base, color, bevel, edge):
    """A box without a bevel along the floor, so nobody looks under it."""
    s = box(size, color=color).bevel(bevel, edge, where=lambda p: p.z > -size[2] / 2 + 0.01)
    return s.move(base[0], base[1], base[2] + size[2] / 2)


def dome(w, h):
    """The outline of a bread, seen from its end or its side. It lies on height 0."""
    return [(-0.42 * w, 0), (0.42 * w, 0), (0.5 * w, 0.42 * h), (0.3 * w, h), (-0.3 * w, h), (-0.5 * w, 0.42 * h)]


def loaf(length, h, depth, color="Hair Blonde", score="Hair Blonde Light", cuts=3):
    """A bread along X that lies on height 0, with cuts in its crust on the side of the player."""
    rings = []
    for x, k in ((-0.5, 0.55), (-0.36, 0.95), (0.36, 0.95), (0.5, 0.55)):
        rings.append([(x * length, y * k, 0.03 + (z - 0.03) * (0.72 if k < 0.9 else 1)) for y, z in dome(depth, h)])
    slope = math.degrees(math.atan2(0.2 * depth, 0.58 * h))
    slash = box((0.12, 0.1, 0.52 * h), color=score).rotate(y=24).rotate(x=-slope).move(0, -0.39 * depth, 0.71 * h)
    step = length * 0.62 / cuts
    crust = loft(rings, color)
    if color == "Skin Tan":                 # baked darker below
        crust.paint("Hair Blonde Dark", lambda _, n: n.z > 0.1)
    return Group(crust, slash.move((1 - cuts) / 2 * step).array(cuts, (step, 0, 0)))


def boule(r, h, color="Skin Tan", top="Hair Blonde", score="Hair Blonde Light"):
    """A round bread with a pale, floury top and two cuts."""
    s = lathe([(r * 0.78, 0), (r, 0.36 * h), (r * 0.52, h)], 8, colors=[color, top])
    slash = box((0.13, 0.12, h * 0.5), color=score).rotate(y=28).rotate(x=-34).move(0, -r * 0.73, h * 0.68)
    return Group(s, slash.move(-0.16).array(2, (0.32, 0, 0)))


def baguette(h, r=0.23, color="Hair Blonde"):
    s = lathe([(r * 0.8, 0), (r, 0.2), (r, h - 0.3), (r * 0.45, h)], 6, color)
    return Group(s, box((0.34, 0.1, 0.12), (0, -r * 0.86, h - 0.5), "Hair Blonde Light", rot=(0, 28, 0)))


def low_vent(w, h, depth=0.24, rim=0.14, count=3):
    """The vent of `crate`: short slats close to the front, so it still reads when players look down on it."""
    frame = box((w, depth, h), (0, -depth / 2, 0), "Teal", 0.05, "Teal Light")
    frame.panel("front", rim, depth * 0.7, color="Teal Dark", side="Teal Dark")
    pitch = (h - 2 * rim) / count
    slat = box((w - 2 * rim + 0.06, 0.08, pitch * 0.6), color="Teal").paint("Teal Light", "front")
    slat.rotate(x=-28).move(0, -depth + 0.1, (1 - count) / 2 * pitch)
    return Group(frame, slat.array(count, (0, 0, pitch)))

def grain(x, z, turn, color, d=0.12):
    return prism([(0, -0.3), (0.17, 0), (0, 0.34), (-0.17, 0)], d, color=color).rotate(y=turn).move(x, 0, z)


def wheat(color="Hair Blonde", stem="Hair Blonde Dark"):
    """A flat ear of wheat, about 2.4 high, its back 0.06 behind y = 0."""
    parts = [box((0.13, 0.1, 1.5), (0, 0, -0.55), stem), grain(0, 1.0, 0, color)]
    for z in (0.62, 0.24, -0.14):
        parts += [grain(-0.27, z, -28, color), grain(0.27, z, 28, color)]
    return Group(*parts)


# --- the pieces ------------------------------------------------------------------

def bread_van(p):
    HALF, SIDE, NOSE = 3.0, 2.9, 5.9        # half depth of the skirt, half depth of the upper body, half length of the upper body
    BELT = 2.85
    WHEELS, AXLE, TIRE = (-3.55, 3.95), 1.15, 1.05
    LIGHT = "Cream Light"

    # 1. the big shape: a skirt, a belt, and one large light box
    lower = box((12, 6, BELT - 0.15), base=(0, 0, 0.15), color="Teal", bevel=0.15, edge="Teal Light")
    upper = box((2 * NOSE, 2 * SIDE, 8.04 - BELT + 0.1), base=(0, 0, BELT - 0.1), color=LIGHT, bevel=0.17, edge=LIGHT)
    p.add(skirted((12.16, 6.16, 0.45), (0, 0, 0), "Stone", 0.08, "Stone Light"))
    p.add(box((12.12, 6.12, 0.28), (0, 0, BELT), "Clay", 0.07, "Clay Light"))

    # wheels: in an arch, behind the sill
    def arc(r, steps=8):
        return [(r * math.cos(math.pi * i / steps), AXLE + r * math.sin(math.pi * i / steps)) for i in range(steps + 1)]

    for x in WHEELS:
        for way in (-1, 1):
            lower.cut(prism(arc(1.27) + [(-1.27, -0.2), (1.27, -0.2)], 0.8, at=(x, way * HALF, 0), color="Teal Dark"))
        flare = prism([(1.47, 0.3), *arc(1.47), (-1.47, 0.3), (-1.24, 0.3), *arc(1.24)[::-1], (1.24, 0.3)], 0.2,
                      at=(x, -HALF - 0.02, 0), color="Teal Light")
        tire = cylinder(TIRE, 0.5, (x, -2.68, AXLE), "Stone Dark", 12, axis="front", bevel=0.1, edge="Stone")
        hub = cylinder(0.58, 0.4, (x, -2.8, AXLE), LIGHT, 10, axis="front", bevel=0.08, edge="Cream")
        cap = cylinder(0.22, 0.2, (x, -2.98, AXLE), "Stone", 6, axis="front")
        p.add(Group(flare, tire, hub, cap).mirrored("Y"))
    p.add(lower)

    def door(x):
        slab = box((2.55, 0.24, 4.35), (x, -SIDE - 0.02, 5.32), LIGHT, 0.05, "Cream")
        slab.cut(stamp(1.95, 1.95, 0.3, 0.1, "Cream Dark", "Teal Light", 0.03).move(x, -SIDE - 0.14, 6.2))
        return slab

    # 2. -Y: the driver's door, a calm wall, and the painted sign above it
    upper.cut(stamp(7.3, 2.6, 0.4, 0.09, "Cream", LIGHT).move(-1.75, -SIDE, 4.6))
    p.add(door(4.05), box((0.6, 0.16, 0.16), (3.2, -SIDE - 0.16, 4.65), "Stone", 0.04, "Stone Light"))
    p.add(box((7.5, 0.16, 0.95), (-1.75, -SIDE, 6.8), "Clay", 0.05, "Clay Light"))
    sign = plaque(3.3, 1.42, 0.3, 0.2, LIGHT, "Cream", 0.05).move(-1.75, -SIDE, 6.8)
    bread = prism([(-1.05, -0.36), (1.05, -0.36), (1.2, -0.05), (0.95, 0.32), (0.55, 0.46), (-0.55, 0.46), (-0.95, 0.32), (-1.2, -0.05)],
                  0.14, color="Hair Blonde", bevel=0.03, edge="Hair Blonde Dark").move(-1.75, -SIDE - 0.22, 6.76)
    p.add(sign, bread)
    for x in (-0.55, 0, 0.55):
        p.add(box((0.15, 0.08, 0.5), (-1.75 + x, -SIDE - 0.29, 6.84), "Hair Blonde Light", rot=(0, 28, 0)))
    # a charging flap between the wheels
    p.add(box((1.15, 0.14, 0.95), (0.3, -HALF - 0.02, 1.6), "Teal Light", 0.04, "Teal Light"))
    p.add(box((0.55, 0.1, 0.2), (0.3, -HALF - 0.08, 1.6), "Stone Dark", 0.02), bolt((0.3, -HALF - 0.09, 1.9), r=0.09, top="Stone Light"))

    # +Y: a closed sales hatch with its awning rolled up
    hatch = box((5.6, 0.2, 2.75), (1.55, -SIDE, 4.72), "Cream", 0.05, "Cream Light")
    hatch.panel("front", 0.2, 0.08, color=LIGHT, side="Cream Dark")
    shelf = box((5.8, 0.34, 0.2), (1.55, -SIDE - 0.02, 3.3), "Stone", 0.05, "Stone Light")
    n = 9
    roll = lathe([(0.36, -2.9 + 5.8 * i / n) for i in range(n + 1)], 8, axis="X", at=(1.55, -SIDE + 0.05, 6.62), spin=0,
                 colors=[("Clay", LIGHT)[i % 2] for i in range(n)])
    ends = Group(*(box((0.22, 0.4, 0.95), (1.55 + s * 2.98, -SIDE, 6.62), "Stone", 0.05, "Stone Light") for s in (-1, 1)))
    knobs = Group(*(box((0.5, 0.12, 0.2), (1.55 + s * 1.5, -SIDE - 0.06, 3.78), "Stone", 0.03, "Stone Light") for s in (-1, 1)))
    vent = low_vent(2.7, 1.1, 0.22).move(-0.2, -HALF + 0.03, 1.6)
    p.add(Group(door(-4.05), box((0.6, 0.16, 0.16), (-3.2, -SIDE - 0.16, 4.65), "Stone", 0.04, "Stone Light"),
                hatch, shelf, roll, ends, knobs, vent).face("back"))

    # 3. +X: the nose. A split windscreen below a sun visor, a grille like a heat sink, two big lamps
    screen = box((5.2, 0.34, 2.5), (0, -NOSE, 5.95), "Cream", 0.05, "Cream Light")
    for s in (-1, 1):
        screen.cut(stamp(2.24, 2.0, 0.28, 0.13, "Cream Dark", "Teal Light", 0.03).move(s * 1.22, -NOSE - 0.17, 5.95))
    visor = prism([(-6.2, 7.32), (-6.2, 7.55), (-6.0, 7.82), (-5.7, 7.82), (-5.7, 7.32)], 5.4, axis="X", color="Clay").bevel(0.05, "Clay Light")
    wiper = box((1.3, 0.1, 0.12), (0.95, -NOSE - 0.09, 5.18), "Stone Dark", rot=(0, -14, 0))
    grille = louvers(2.5, 1.3, 0.3, 4, "Stone", "Stone Dark", 0.14, 0.04).move(0, -NOSE, 3.72)
    lamp = Group(cylinder(0.56, 0.36, (2.05, -NOSE, 3.72), "Stone", 10, axis="front", bevel=0.07, edge="Stone Light"),
                 cylinder(0.4, 0.3, (2.05, -NOSE - 0.07, 3.72), "Cream", 10, axis="front", bevel=0.08, edge="Cream Light"))
    bumper = box((5.7, 0.4, 0.62), (0, -6.02, 1.0), "Stone", 0.1, "Stone Light")
    plate = box((1.5, 0.14, 0.55), (0, -6.02, 1.95), LIGHT, 0.04, "Cream Dark")
    p.add(Group(screen, visor, wiper, wiper.copy().move(-2.3), grille, lamp.mirrored("X"), bumper, plate).face("right"))

    # -X: two rear doors
    leaf = box((2.45, 0.28, 4.2), (1.27, -NOSE, 5.25), LIGHT, 0.05, "Cream")
    leaf.cut(stamp(1.5, 0.95, 0.22, 0.1, "Cream Dark", "Teal Light", 0.03).move(1.27, -NOSE - 0.14, 6.6))
    hinge = Group(*(box((0.55, 0.16, 0.26), (2.36, -NOSE - 0.13, z), "Stone", 0.04, "Stone Light") for z in (3.75, 6.6)))
    tail = Group(box((0.55, 0.16, 0.8), (2.45, -6.02, 1.95), "Stone", 0.04, "Stone Light"),
                 box((0.33, 0.12, 0.55), (2.45, -6.1, 1.95), "Clay", 0.03, "Clay Light"))
    p.add(Group(leaf, hinge, tail).mirrored("X").face("left"))
    p.add(Group(box((0.18, 0.2, 1.1), (0.3, -NOSE - 0.14, 4.6), "Stone", 0.05, "Stone Light"),
                box((5.7, 0.4, 0.55), (0, -6.02, 0.98), "Stone", 0.1, "Stone Light"),
                box((1.5, 0.14, 0.55), (0, -6.02, 1.95), LIGHT, 0.04, "Cream Dark")).face("left"))
    p.add(upper)

    # the roof: a few ribs and a hatch
    p.add(box((0.4, 4.6, 0.24), (-4.7, 0, 8.0), "Cream", 0.05, "Cream Light").array(4, (1.5, 0, 0)))
    lid = box((2.3, 2.8, 0.36), (2.6, 0, 8.02), "Teal", 0.08, "Teal Light")
    p.add(lid, box((0.3, 1.0, 0.12), (2.6, 0, 8.17), "Stone"))


def flour_silo(p):
    WALL, TANK = 3.88, 3.35                 # half width of the lower block, and of the tank above 8 studs
    LIGHT = "Cream Light"
    BAND, CORNER = 7.75, 1.25

    # 1. the big shape: a heavy block with a tank on top, between a foot, a band and a lid
    base = slab8(WALL, WALL, 0.6, BAND, 0.38, LIGHT)
    tank = slab8(TANK, TANK, BAND - 0.2, 13.2, CORNER, LIGHT)
    p.add(slab8(4.1, 4.1, 0, 0.95, 0.5, "Clay", "Clay Light", 0.12))
    p.add(slab8(4.08, 4.08, BAND - 0.35, BAND + 0.35, 0.48, "Clay", "Clay Light", 0.1))
    p.add(slab8(TANK + 0.14, TANK + 0.14, 9.3, 9.6, CORNER + 0.08, "Cream", LIGHT, 0.05))
    p.add(slab8(TANK + 0.14, TANK + 0.14, 11.75, 12.05, CORNER + 0.08, "Cream", LIGHT, 0.05))
    # sloping shoulders carry the tank, and the lid on top
    def slope(z0, w0, c0, z1, w1, c1, color):
        return loft([[(x, y, z) for x, y in octagon(2 * w, 2 * w, c)] for z, w, c in ((z0, w0, c0), (z1, w1, c1))], color)
    p.add(slope(BAND + 0.3, 3.9, 0.45, BAND + 1.15, TANK - 0.05, CORNER, "Cream"))
    p.add(slope(12.4, TANK - 0.05, CORNER, 13.25, 3.9, 0.45, "Cream"))
    p.add(slab8(4.12, 4.12, 13.2, 14, 0.45, "Clay", "Clay Light", 0.12))
    # the hatch on top
    p.add(slab8(1.5, 1.5, 13.9, 14.12, 0.45, "Stone", "Stone Light", 0.05), box((1.4, 0.3, 0.16), (0, 0, 14.15), "Stone Dark", 0.04, "Stone"))

    # -Y: a ladder that begins out of reach, and the sign of the mill
    x, front = 2.1, -4.12
    rail = Group(*(box((0.22, 0.3, 7.1), (x + s * 0.62, front + 0.05, 10.35), "Stone", 0.04, "Stone Light") for s in (-1, 1)))
    rungs = cylinder(0.11, 1.2, (x, front + 0.03, 7.3), "Stone Light", 6, axis="X").array(8, (0, 0, 0.85))
    feet = Group(*(box((0.26, 1.0, 0.24), (x + s * 0.62, front + 0.5, z), "Stone Dark") for s in (-1, 1) for z in (8.5, 10.6, 12.4)))
    p.add(rail, rungs, feet)
    p.add(plaque(2.9, 3.1, 0.5, 0.18, "Cream", LIGHT, 0.05).move(-0.65, -TANK - 0.16, 10.6))
    p.add(box((2.4, 0.3, 2.4), (-0.65, -TANK - 0.02, 10.6), "Cream"))
    p.add(wheat().move(-0.65, -TANK - 0.38, 10.55))

    # +X: the filling pipe, in a channel, with a coupling for the flour truck
    channel = Group(box((1.3, 1, 7.0), (0, -WALL - 0.12, 4.6), "Cream"))
    r = 0.4
    base.cut(channel.shells[0].face("right"))
    at = -3.82
    tubing = pipe([(0, at, 1.7), (0, at, 11.9), (0, at + 0.25, 12.35), (0, at + 0.95, 12.55)], r, "Mist", 8)
    clamp = lambda z: box((1.2, 0.6, 0.34), (0, at - 0.12, z), "Stone", 0.06, "Stone Light")
    coupling = Group(cylinder(0.5, 0.3, (0, at + 0.08, 2.9), "Stone", 8, bevel=0.05, edge="Stone Light"),
                     box((1.15, 0.62, 1.25), (0, at - 0.05, 1.75), "Teal", 0.1, "Teal Light"),
                     cylinder(0.42, 0.2, (0, at - 0.32, 1.75), "Stone", 8, axis="front", bevel=0.05, edge="Stone Light"))
    p.add(Group(tubing, clamp(6.6), clamp(10.4), coupling).face("right"))
    p.add(Group(*(bolt((s * 3.0, -4.08, BAND), r=0.18, h=0.1, top="Stone Light") for s in (-1, 1))).face("right"))

    # +Y: a gauge that shows how much flour is left, and the door where it comes out
    gauge = plaque(1.7, 3.9, 0.35, 0.3, "Teal", "Teal Light", 0.06).move(0, -TANK, 10.6)
    gauge.cut(box((0.85, 0.5, 3.0), (0, -TANK - 0.3, 10.6), "Teal Light"))
    level = box((0.95, 0.3, 1.7), (0, -TANK - 0.03, 9.9), LIGHT)
    marks = box((0.34, 0.14, 0.12), (0.62, -TANK - 0.3, 9.5), LIGHT).array(4, (0, 0, 0.72))
    base.cut(stamp(4.6, 3.2, 0.45, 0.09, "Cream", LIGHT).move(0, -WALL, 4.6).face("back"))
    outlet = box((3.0, 0.4, 1.5), (0, -WALL, 1.85), "Teal", 0.1, "Teal Light")
    outlet.panel("front", 0.22, 0.1, color="Teal Light", side="Teal Dark")
    bar = box((1.3, 0.16, 0.24), (0, -WALL - 0.17, 1.95), "Stone", 0.05, "Stone Light")
    p.add(Group(gauge, level, marks, outlet, bar).face("back"))

    # -X: a vent on the tank, and a service plate
    base.cut(stamp(4.6, 3.2, 0.45, 0.09, "Cream", LIGHT).move(0, -WALL, 4.6).face("left"))
    vent = louvers(3.0, 1.9, 0.34, 4, "Teal", "Teal Dark", 0.18, 0.05).move(0, -TANK + 0.02, 10.6)
    service = plaque(2.2, 1.3, 0.3, 0.16, "Mist", "Mist Light", 0.05).move(0.9, -WALL, 1.9)
    pins = Group(*(bolt((0.9 + s * 0.8, -WALL - 0.16, 1.9), r=0.12, top="Stone Light", h=0.06) for s in (-1, 1)))
    p.add(Group(vent, service, pins).face("left"))

    # bolts on the band, on the other three sides
    for side, places in (("front", (-3.0, -1.0)), ("back", (-3.0, 0, 3.0)), ("left", (-3.0, 0, 3.0))):
        p.add(Group(*(bolt((s, -4.08, BAND), r=0.18, h=0.1, top="Stone Light") for s in places)).face(side))
    base.cut(stamp(4.6, 3.2, 0.45, 0.09, "Cream", LIGHT).move(0, -WALL, 4.6))
    p.add(base, tank)


def bread_racks(p):
    BACK, EDGE = 2.54, 3.0                  # the solid back, and the front edge of the shelves
    LIGHT = "Cream Light"
    FOOT, MIDDLE, CABINET, SHOW, TOP = 0.45, 1.7, 2.95, 6.0, 7.5
    BAYS, WIDE = (-3.24, -0.02, 3.2), 2.92

    # 1. the big shape: a solid core, a wall plate, an end panel, a foot and a flat top
    p.add(box((2 * BACK, 9.6, 7.6), (0, 0, 3.95), "Cream Dark"))
    p.add(box((6, 0.3, 7.86), (0, -4.85, 3.97), LIGHT))
    p.add(skirted((6.16, 9.85, FOOT), (0, 0.02, 0), "Clay", 0.08, "Clay Light"))
    p.add(box((6.2, 9.98, 0.5), (0, 0.06, TOP + 0.25), "Clay", 0.1, "Clay Light"))
    end = box((6, 0.35, 7.5), (0, -4.825, 3.8), LIGHT, 0.08, "Cream")
    end.cut(stamp(4.6, 3.3, 0.45, 0.1, "Cream", LIGHT).move(0, -5, 4.45))
    handle = Group(box((3.0, 0.16, 0.26), (0, -5.15, 6.75), "Stone", 0.05, "Stone Light"),
                   *(box((0.3, 0.3, 0.42), (s * 1.3, -5.03, 6.75), "Stone Dark", 0.05, "Stone") for s in (-1, 1)))
    vent = low_vent(3.0, 1.4).move(0, -4.98, 1.5)
    p.add(Group(end, handle, vent).face("back"))
    p.add(box((5.5, 8.6, 0.12), (0, 0, 8.02), "Clay Light"))

    # 2. posts, shelves, and closed drawers for rising dough at the height of heads
    for y in (-1.63, 1.59):
        p.add(box((2 * EDGE - 0.08, 0.3, 7.3), (0, y, 3.95), LIGHT))
    p.add(box((2 * EDGE + 0.06, 9.5, 0.16), (0, 0, MIDDLE), "Cream", 0.04, "Cream Light"))
    p.add(box((2 * EDGE - 0.16, 9.46, SHOW - CABINET), (0, 0, (SHOW + CABINET) / 2), "Cream"))
    for z in (CABINET, SHOW):
        p.add(box((2 * EDGE + 0.06, 9.55, 0.16), (0, 0, z), "Cream", 0.04, "Cream Light"))

    def drawer(x):
        flap = box((2.6, 0.2, 2.62), (x, -EDGE + 0.02, 4.47), LIGHT, 0.05, "Cream Light")
        return Group(flap, box((1.1, 0.14, 0.18), (x, -EDGE - 0.12, 5.45), "Stone"))

    # 3. the bread
    LIE = -2.6

    def two(x, z, tones):
        return Group(*(loaf(1.36, 0.86, 0.78, c, s).move(x + k * 0.72, LIE, z) for k, (c, s) in zip((-1, 1), tones)))

    def rounds(x, z, h=0.84):
        return Group(*(boule(0.66, h).scale(1, 0.62, 1).move(x + k * 0.71, LIE + 0.03, z) for k in (-1, 1)))

    def basket(x, z):
        tub = box((2.5, 0.42, 0.6), (x, LIE - 0.13, z + 0.29), "Clay").paint("Clay Light", "top")
        lean = (-6, 4, -4, 6)
        sticks = [baguette(1.38 - 0.1 * (i % 2)).rotate(y=a).move(x - 0.9 + 0.6 * i, LIE - 0.1, z + 0.06) for i, a in enumerate(lean)]
        return Group(tub, *sticks)

    def pile(x, z):
        low = [loaf(1.36, 0.72, 0.78, "Skin Tan", "Hair Blonde Light").move(x + k * 0.72, LIE, z) for k in (-1, 1)]
        return Group(*low, loaf(1.5, 0.68, 0.72, "Hair Blonde", "Hair Blonde Light").move(x + 0.1, LIE, z + 0.66))

    gold, brown = ("Hair Blonde", "Hair Blonde Light"), ("Skin Tan", "Hair Blonde Light")
    for side, flip in (("right", 1), ("left", -1)):
        bays = [flip * y for y in BAYS]
        if flip < 0:
            bays = bays[1:] + bays[:1]
        z0, z1, z2 = FOOT - 0.03, MIDDLE + 0.05, SHOW + 0.05
        a, b, c = bays
        goods = [two(a, z0, (gold, brown)), two(b, z0, (brown, gold)), rounds(c, z0),
                 rounds(a, z1), two(b, z1, (gold, gold)), two(c, z1, (brown, gold)),
                 pile(a, z2), basket(b, z2), rounds(c, z2, 1.05)]
        p.add(Group(*goods, *(drawer(x) for x in bays)).face(side))


def sack(w, d, h, color, edge, belly=0.1, inset=0.19, seed=0):
    """A full sack on height 0: flat above and below, with a round belly and cut corners."""
    def ring(z, grow, cut):
        return [(x, y, z) for x, y in octagon(w + 2 * grow, d + 2 * grow, cut)]
    sag = 0.03 * (seed % 3)
    s = loft([ring(0, belly - inset, 0.2), ring(h * (0.22 + sag), belly, 0.3), ring(h * (0.66 + sag), belly, 0.3), ring(h, belly - inset, 0.2)],
             lambda b, i: edge if b == 2 else color)
    return s.paint(color, "top")


def flour_sacks(p):
    PALLET, H = 0.42, 1.2
    p.add(skirted((6.1, 4.1, PALLET), (0, 0, 0), "Clay", 0.07, "Clay Light"))
    for x in (-1.5, 1.5):
        p.add(box((1.0, 4.2, 0.18), (x, 0, 0.2), "Clay Dark"))
    # the dark gaps between the sacks, just below their tops, so the top stays flat
    p.add(slab8(2.81, 1.81, 0.32, 3.94, 0.45, "Sand Dark"))

    G = 0.04                                # half the gap between two sacks
    tones = (("Sand Light", "Sand Light"), ("Cream", "Cream Light"), ("Sand", "Sand Light"))
    k = 0
    for layer, xs in ((0, ((-1.5, 3), (1.5, 3))), (1, ((-2.25, 1.5), (0, 3), (2.25, 1.5))), (2, ((-1.5, 3), (1.5, 3)))):
        for x, w in xs:
            for y in (-1, 1):
                color, edge = tones[(0, 0, 1, 0, 2, 0, 0, 1, 0, 0, 0, 0, 1, 0)[k]]
                z = PALLET + layer * H - 0.02
                h = H + 0.02 if layer < 2 else 4.0 - z
                p.add(sack(w - 2 * G, 2 - 2 * G, h, color, edge, seed=k).move(x, y, z))
                if abs(x) + w / 2 > 2.9:        # the sewn end
                    p.add(box((0.24, 1.35, 0.12), (math.copysign(3.02, x), y, z + h * 0.48), edge))
                k += 1

    # two straps with a buckle hold it together
    for x in (-1.75, 1.75):
        for way in (-1, 1):
            p.add(box((0.42, 0.24, 3.75), (x, way * 2.07, 2.14), "Teal", 0.03, "Teal Light"))
        p.add(box((0.42, 4.3, 0.16), (x, 0, 3.99), "Teal", 0.03, "Teal Light"))
    # stamps on the middle sack of both long sides
    for side in ("front", "back"):
        ear = [grain(0, 0.75, 0, "Clay"), box((0.14, 0.1, 1.1), (0, 0, -0.75), "Clay")]
        ear += [grain(s * 0.27, z, s * 28, "Clay") for s in (-1, 1) for z in (0.36, -0.06)]
        p.add(Group(*ear).scale(0.56, 1, 0.75).rotate(y=90).move(0.1, -2.08, 2.2).face(side))


def corner_guard(gx, gy, gz):
    """The corner guard of `crate`, but as long as you like in every direction. Its outer corner lies at (0, 0, 0)."""
    c = 0.567
    v = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, c, 0), (c, 1, 0), (0, 1, c), (0, c, 1), (c, 0, 1), (1, 0, c)]
    f = [(0, 2, 5, 4, 1), (0, 1, 9, 8, 3), (0, 3, 7, 6, 2), (1, 4, 9), (2, 6, 5), (3, 8, 7), (4, 5, 6, 7, 8, 9)]
    s = raw([(x * gx, y * gy, z * gz) for x, y, z in v], f, "Mist")
    return s.bevel(0.12, "Mist Light", where=lambda q: sum(abs(x) < 1e-4 for x in q) == 2)


def crate_half(p):
    # a little fuller than `crate`, because it is measured against its box. At +X everything is flat, against the other crate
    BODY, LID, GUARD, FLAT, EXACT = 0.88, 0.92, 0.96, 0.95, 1.0
    BY, LY, GY, HEAD = 1.88, 1.92, 1.96, 0.08
    SEAM_LOW, SEAM_HIGH, LID_TOP = 2.80, 2.94, 3.97

    def half(x, y, z0, z1):
        """A box from -x to FLAT."""
        return box((x + FLAT, 2 * y, z1 - z0), ((FLAT - x) / 2, 0, (z0 + z1) / 2), "Sand", 0.13, "Sand Light")

    body, lid = half(BODY, BY, 0.1, SEAM_LOW), half(LID, LY, SEAM_HIGH, LID_TOP)
    p.add(box((1.55, 3.3, 0.3), base=(0.1, 0, 0.03), color="Mist Dark"))
    p.add(box((1.79, 3.72, 0.4), at=(0.035, 0, 2.87), color="Mist Dark"))
    body.cut(stamp(2.2, 1.0, 0.25, 0.09, "Sand Dark", "Sand Light", 0.09).move(0, -BODY, 1.45).face("left"))
    for side in ("front", "back"):
        body.cut(stamp(0.7, 1.0, 0.18, 0.09, "Sand Dark", "Sand Light", 0.07).move(0.04 if side == "front" else -0.04, -BY, 1.5).face(side))
    lid.cut(stamp(0.95, 2.4, 0.3, 0.06, "Sand Dark", "Sand Light", 0.09).face("top").move(0.04, 0, LID_TOP))
    p.add(body, lid, box((0.6, 0.24, 0.14), (0.04, -0.55, LID_TOP - 0.05), "Sand").array(3, (0, 0.55, 0)))

    outer = Group(corner_guard(0.68, 0.97, 0.97).move(-GUARD, -GY, 0),
                  bolt((-GUARD + 0.34, -GY, 0.44), "front", 0.12, HEAD, "Mist Dark", "Mist Light"),
                  bolt((-GUARD, -GY + 0.44, 0.44), "left", 0.12, HEAD, "Mist Dark", "Mist Light"))
    inner = corner_guard(0.6, 0.97, 0.97).mirror("X").move(EXACT, -GY, 0)
    p.add(Group(outer, inner).mirrored("Y").mirrored("Z", at=2))

    # the latch of `crate`, on the open side
    plate = box((1.05, 0.18, 0.5), at=(0, -LID, 3.36), color="Mist Dark", bevel=0.05, edge="Mist")
    bar = cylinder(0.14, 1.05, at=(0, -0.98, 2.4), color="Mist Dark", sides=8, axis="X")
    lever = prism([(-0.36, 2.2), (0.36, 2.2), (0.36, 3.24), (0.22, 3.4), (-0.22, 3.4), (-0.36, 3.24)], 0.24,
                  at=(0, -0.98, 0), color="Mist", bevel=0.05, edge="Mist Light")
    p.add(Group(plate, bar, lever).face("left"))


def build(m):
    bread_van(m.part("bread_van"))
    flour_silo(m.part("flour_silo"))
    bread_racks(m.part("bread_racks"))
    flour_sacks(m.part("flour_sacks"))
    crate_half(m.part("crate_half"))


run(MODEL, build)
