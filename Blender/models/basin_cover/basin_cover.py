"""basin_cover: the cover of the Basin. Two valve blocks that are told apart by their outline, and a stack of cool boxes."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
import numpy as np
from oc import *

WEST, EAST = ("pipe_valve_west", (-5, 0, 0), 90), ("pipe_valve_east", (5, 0, 0), -90)      # both with their wheel to the front


class Shown(Kit):
    """The kit, with a plain wall for the pictures ("show_wall": it fills x 0 to 1, so its face is x = 0), and the two valves
    from 40 studs with exactly the pixels a player gets, also in gray and as a black outline. Nothing of this is exported."""

    def examples(self, s):
        home = s.visible
        wall = s._helper("oc_show_wall", [box((1, 60, 16), base=(0.5, 0, 0), color="Cream")], (0, 0, 0))
        s.visible = [*home, wall]
        out, columns = super().examples(s)
        s.visible = home
        for o in (*home, wall):
            o.hide_render = True
        made = []
        for name, at, turn in (WEST, EAST):
            new = self.find(home, name).copy()
            s.scene.collection.objects.link(new)
            new.location, new.rotation_euler, new.hide_render = at, (0, 0, math.radians(turn)), False
            made.append(new)
        layer = bpy.context.view_layer

        def far(dx):
            wide = s.eye((dx, -42, 4.5), (0, 0, 4.5), 1650, 1080)
            return wide[405:645, 641:1008].repeat(3, 0).repeat(3, 1)[:720, :1100]

        color = far(0)
        gray = (color @ np.array([0.2126, 0.7152, 0.0722])).round().astype(np.uint8)[..., None].repeat(3, 2)
        side = far(-28)
        layer.material_override = s.black
        black = far(0)
        layer.material_override = None
        out += [("west and east from 40 studs, the pixels of a 1080p screen, 3x".upper(), color), ("THE SAME, BLACK AND WHITE", gray),
                ("THE SAME, OUTLINE ONLY", black), ("FROM 50 STUDS AT AN ANGLE", side)]
        for o in (*made, wall):
            bpy.data.objects.remove(o)
        for o in home:
            o.hide_render = False
        return out, columns


W, E, I = "pipe_valve_west", "pipe_valve_east", "ice_boxes"
VALVE, LOW = (-2, -3, 0, 2, 3, 8), (-2, -3, 0, 2, 3, 4)

MODEL = Model(
    name="basin_cover",
    kind="medium prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Teal", "Clay", "Mist", "Cream", "Stone", "Gunmetal"],
    request="Blender/requests/009-basin.md",
    kit=Shown([
        Item(W, VALVE, 4000, dents=("front", "back", "right"), top=0.25, exact=("left",)),
        Item(E, VALVE, 4000, dents=("front", "back", "left"), top=0.25, exact=("right",)),
        Item(I, LOW, 1500, dents=("front", "back", "right"), top=0.1, out={"top": 0.1, "front": 0.25, "back": 0.25, "right": 0.25}, exact=("left",)),
    ], show=[
        Show("west, against its wall, player beside it", [(W, (0, 0, 0), 0), ("show_wall", (2, 0, 0), 0)], eye=((-13, -9, 4.5), (0, -0.6, 4)), player=(-0.4, -5, 0)),
        Show("east, against its wall, player beside it", [(E, (0, 0, 0), 0), ("show_wall", (-2, 0, 0), 180)], eye=((13, -9, 4.5), (0, -0.6, 4)), player=(0.4, -5, 0)),
        Show("west from 12 studs, player in front", [(W, (0, 0, 0), 0), ("show_wall", (2, 0, 0), 0)], eye=((-12, 6, 4.5), (-1, 0, 4)), player=(-3.6, 0.6, 0)),
        Show("east from 12 studs, player in front", [(E, (0, 0, 0), 0), ("show_wall", (-2, 0, 0), 180)], eye=((12, 6, 4.5), (1, 0, 4)), player=(3.6, 0.6, 0)),
        Show("west, straight from 12 studs", [(W, (0, 0, 0), 0), ("show_wall", (2, 0, 0), 0)], eye=((-14, 0, 4.5), (0, 0, 4.2))),
        Show("east, straight from 12 studs", [(E, (0, 0, 0), 0), ("show_wall", (-2, 0, 0), 180)], eye=((14, 0, 4.5), (0, 0, 4.2))),
        Show("boxes against a wall, player beside them", [(I, (0, 0, 0), 0), ("show_wall", (2, 0, 0), 0)], eye=((-10, -7, 4.5), (0, -0.6, 2.4)), player=(-0.4, -4.8, 0)),
        Show("boxes from 12 studs", [(I, (0, 0, 0), 0), ("show_wall", (2, 0, 0), 0)], eye=((-10.5, 5.5, 4.5), (0, 0, 2.2))),
    ]),
    closeups=[
        Closeup("west: wheel", at=(-2, 0, 5.9), size=5.6, view=(-1, -0.45, 0.15), piece=W),
        Closeup("west: face", at=(-2, 0, 4), size=9.5, view=(-1, 0, 0), piece=W),
        Closeup("west: -Y side", at=(0, -3, 4), size=9.2, view=(-0.35, -1, 0.1), piece=W),
        Closeup("west: +Y side", at=(0, 3, 4), size=9.2, view=(-0.35, 1, 0.1), piece=W),
        Closeup("west: top", at=(0, 0, 8), size=8, view=(-1, -0.5, 1.3), piece=W),
        Closeup("west: wall side", at=(2, 0, 4), size=10, view=(1, -0.4, 0.3), piece=W),
        Closeup("east: wheel", at=(2, 0, 2.1), size=5.6, view=(1, -0.45, 0.25), piece=E),
        Closeup("east: face", at=(2, 0, 4), size=9.5, view=(1, 0, 0), piece=E),
        Closeup("east: -Y side", at=(0, -3, 4), size=9.2, view=(0.35, -1, 0.1), piece=E),
        Closeup("east: +Y side", at=(0, 3, 4), size=9.2, view=(0.35, 1, 0.1), piece=E),
        Closeup("east: rings and frost", at=(2, -3, 6.9), size=4.6, view=(1, -0.8, 0.35), piece=E),
        Closeup("east: wall side", at=(-2, 0, 4), size=10, view=(-1, -0.4, 0.3), piece=E),
        Closeup("boxes: face", at=(-2, 0, 2), size=6.8, view=(-1, 0, 0.1), piece=I),
        Closeup("boxes: corner", at=(-2, -3, 2.2), size=5, view=(-0.9, -1, 0.5), piece=I),
        Closeup("boxes: +Y side", at=(0, 3, 2), size=5.4, view=(-0.4, 1, 0.2), piece=I),
        Closeup("boxes: top", at=(0, 0, 4), size=7.4, view=(-1, -0.4, 1.4), piece=I),
        Closeup("boxes: wall side", at=(2, 0, 2), size=7, view=(1, -0.5, 0.4), piece=I),
    ],
    known_problems=[],
    notes=[
        "West: a square block with one wide, dark Clay cap, and the wheel high (middle at 5.92). East: cut corners, a sloping white top, "
        "two pipe rings below it, and the wheel low (middle at 2.05).",
        "The pictures use a plain Cream wall that is not part of the model.",
    ],
    rounds=5,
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


def block(low, high, color, bevel=0.0, edge=None, wall=0, floor=False):
    """A box between two corners. No bevel along the wall (x = wall) or the floor."""
    s = box([b - a for a, b in zip(low, high)], [(a + b) / 2 for a, b in zip(low, high)], color)
    if bevel:
        s.bevel(bevel, edge, where=lambda p: not (wall and abs(p.x - wall) < 1e-3) and not (floor and p.z < low[2] + 1e-3))
    return s


def low_vent(w, h, depth, color, count=3, rim=0.14):
    """The vent of `crate`: short slats close to the front."""
    frame = box((w, depth, h), (0, -depth / 2, 0), color, 0.05, f"{color} Light")
    frame.panel("front", rim, depth * 0.7, color=f"{color} Dark", side=f"{color} Dark")
    pitch = (h - 2 * rim) / count
    slat = box((w - 2 * rim + 0.06, 0.08, pitch * 0.6), color=color).paint(f"{color} Light", "front")
    slat.rotate(x=-28).move(0, -depth + 0.1, (1 - count) / 2 * pitch)
    return Group(frame, slat.array(count, (0, 0, pitch)))


def disc(r, y0, y1, color, sides=10, bevel=0.0, edge=None, z=0.0, x=0.0):
    """A round plate that faces the front, from depth y0 out to y1 (y1 < y0)."""
    return cylinder(r, y0 - y1, (x, (y0 + y1) / 2, z), color, sides, axis="front", bevel=bevel, edge=edge)


def drop(h, depth, color, edge):
    """A drop of water, flat, h high."""
    p = [(0, 0.5), (0.16, 0.2), (0.33, -0.06), (0.33, -0.28), (0.17, -0.46), (-0.17, -0.46), (-0.33, -0.28), (-0.33, -0.06), (-0.16, 0.2)]
    return prism([(x * h, z * h) for x, z in p], depth, color=color, bevel=0.03, edge=edge)


def snowflake(r, depth, color):
    """Six arms with an arrow point, in one shape."""
    arm = [(-0.10, 0.30), (-0.10, 0.52), (-0.30, 0.70), (-0.20, 0.82), (-0.10, 0.74), (0, 1.0),
           (0.10, 0.74), (0.20, 0.82), (0.30, 0.70), (0.10, 0.52), (0.10, 0.30)]
    pts = []
    for i in range(6):
        a = -math.radians(60 * i)
        pts += [((x * math.cos(a) - z * math.sin(a)) * r, (x * math.sin(a) + z * math.cos(a)) * r) for x, z in arm]
    return prism(pts, depth, color=color)


# --- the wheel, shared by both valves ----------------------------------------------

FACE, FLOOR = 1.9, 1.54                 # the face of the block, and the bottom of the hollow behind the wheel
WHEEL, HOLLOW = 1.68, 1.9               # radius of both


def hollow(z, side, back):
    """The tool for the round hollow. It faces the front."""
    return disc(HOLLOW, -FLOOR, -2.6, side, 16, z=z).paint(back, "back")


def wheel(z, spokes, spin, rim, light, arm, hub):
    """A hand wheel with thick finger grips. Its front lies at 2.24."""
    o, i, a, b, c = WHEEL, WHEEL - 0.46, 1.74, 2.2, 0.12
    ring = lathe([(i, a + c), (i + c, a), (o - c, a), (o, a + c), (o, b - c), (o - c, b), (i + c, b), (i, b - c)], 16, axis="front", ring=True,
                 colors=[rim, rim, rim, rim, light, rim, light, rim])
    bar = box((0.44, 0.34, i + 0.1), (0, -1.93, (i + 0.1) / 2), arm, 0.06, light, taper=(0.8, 1))
    arms = Group(*(bar.copy().rotate(y=spin + 360 / spokes * k) for k in range(spokes)))
    grip = box((0.62, 0.36, 0.42), (0, -2.05, WHEEL - 0.2), rim, 0.07, light)
    grips = Group(*(grip.copy().rotate(y=spin + 360 / spokes * (k + 0.5)) for k in range(spokes)))
    middle = Group(disc(0.56, -1.5, -2.14, hub, 10, 0.09, light), bolt((0, -2.14, 0), r=0.24, h=0.1, color="Stone Dark", top="Stone Light"))
    return Group(ring, arms, grips, middle).move(0, 0, z)


def flange(r, face, z, color, count=6):
    """The end of the pipe through the block, closed with a bolted lid."""
    lid = disc(r, face + 0.1, face - 0.16, color, 12, 0.07, f"{color} Light", z)
    boss = disc(r * 0.52, face, face - 0.3, f"{color} Light", 12, 0.07, f"{color} Light", z)
    bolts = [bolt((r * 0.76 * math.sin(a), face - 0.16, z + r * 0.76 * math.cos(a)), r=0.12, h=0.08, top="Stone Light")
             for a in (math.radians(360 / count * (k + 0.5)) for k in range(count))]
    return Group(lid, boss, *bolts)


NEAR = 1.975                        # trims end here, so only one color lies in the plane of the wall


# --- the pieces ------------------------------------------------------------------

def valve_west(p):
    """The wall is x = +2, the face looks to -X."""
    SIDE, OUT = 2.88, 3.22              # half the block, and half the cap and the foot
    CAP, FOOT = 7.28, 0.8
    Z = 5.92                            # middle of the wheel
    LIGHT = "Teal Light"

    # 1. the big shape: a square block between a wide foot and a wide cap. The cap ends below 8.06, where the trim of the wall has an edge
    body = block((-FACE, -SIDE, 0.03), (2, SIDE, 8.0), LIGHT, 0.13, LIGHT, wall=2)     # the only part that reaches the wall itself
    cap = block((-2.13, -OUT, CAP), (NEAR, OUT, 8.04), "Clay", 0.13, "Clay Light", wall=NEAR)
    p.add(block((-2.13, -OUT, 0), (NEAR, OUT, FOOT), "Clay", 0.13, "Clay Light", wall=NEAR, floor=True))
    seal = p.add(block((-1.96, -2.92, CAP - 0.16), (1.9, 2.92, CAP + 0.1), "Stone"))

    # 2. the face: the house of the wheel bites into the cap
    house = prism(octagon(4.3, 4.16, 1.15), 0.36, at=(0, -2.02, Z), color=LIGHT, bevel=0.09, edge=LIGHT)
    tool = hollow(Z, "Teal", "Teal")
    house.cut(tool)
    house.face("left")
    tool.face("left")
    body.cut(tool)
    cap.cut(tool)
    seal.cut(tool)
    p.add(house, wheel(Z, 4, 45, "Clay", "Clay Light", "Clay", "Clay").face("left"))
    sign = plaque(3.4, 1.7, 0.4, 0.16, "Clay", "Clay Light", 0.05).move(0, -FACE, 2.2)
    mark = drop(1.2, 0.14, "Mist Light", "Mist Light").move(0, -FACE - 0.18, 2.2)
    p.add(Group(sign, mark, *(bolt((s * 1.32, -FACE - 0.16, 2.2), r=0.12, top="Stone Light") for s in (-1, 1))).face("left"))

    # 3. the two sides: calm in the middle, a closed pipe below, something small above
    for side in ("front", "back"):
        body.cut(stamp(2.7, 2.3, 0.4, 0.09, "Teal", LIGHT).move(0, -SIDE, 4.55).face(side))
        p.add(flange(1.02, -SIDE, 1.95, "Clay").face(side))
    # both lie nearly flat, so the outline keeps one clean step below the cap
    gauge = Group(disc(0.58, -SIDE + 0.1, -SIDE - 0.1, "Stone", 12, 0.07, "Stone Light", 6.4),
                  disc(0.42, -SIDE, -SIDE - 0.14, "Cream Light", 12, z=6.4),
                  box((0.1, 0.1, 0.36), (0, 0, 0.13), "Gunmetal").rotate(y=-40).move(0, -SIDE - 0.14, 6.4))
    p.add(gauge.face("front"))
    body.cut(box((2.2, 0.36, 0.76), (0, -SIDE, 6.4), "Teal Dark").face("back"))
    p.add(low_vent(2.3, 0.86, 0.26, "Teal", 2, 0.12).move(0, -SIDE + 0.16, 6.4).face("back"))
    for side in ("front", "back"):
        p.add(Group(*(bolt((s * 1.35, -OUT + 0.06, 7.66), r=0.17, h=0.07, top="Stone Light") for s in (-1, 1))).face(side))
    p.add(Group(*(bolt((s * 2.6, -2.13, 7.66), r=0.17, h=0.08, top="Stone Light") for s in (-1, 1))).face("left"))

    # the top: a lid
    p.add(block((-1.2, -1.7, 7.9), (1.4, 1.7, 8.2), "Clay Light", 0.08, "Clay Light"))
    p.add(body, cap)


def plan(front, side, cut, back=-NEAR):
    """The block of the east valve from above: cut corners at +X, straight against the wall."""
    return [(back, -side), (front - cut, -side), (front, -side + cut), (front, side - cut), (front - cut, side), (back, side)]


def valve_east(p):
    """The wall is x = -2, the face looks to +X."""
    SIDE, CUT = 2.9, 0.44
    SHOULDER, LIP, TOP = 7.5, 7.88, 8.23
    Z = 2.05                            # middle of the wheel
    RINGS, PIPE = (6.2, 7.08), 0.37
    LIGHT, ICE = "Teal Light", "Mist Light"

    def level(shape, z):
        return [(x, y, z) for x, y in shape]

    # 1. the big shape: a block with cut corners and a sloping, frosted top
    body = loft([level(plan(FACE, SIDE, CUT, -2), z) for z in (0.03, SHOULDER + 0.1)] + [level(plan(FACE - 0.6, SIDE - 0.6, CUT - 0.1, -2), TOP - 0.04)], LIGHT)
    foot = loft([level(plan(2.1, 3.1, CUT + 0.05), 0), level(plan(2.1, 3.1, CUT + 0.05), 0.5), level(plan(1.98, 2.98, CUT + 0.02), 0.62)],
                lambda b, i: "Teal" if b == 0 else LIGHT)
    top = loft([level(plan(FACE + 0.08 - i, SIDE + 0.08 - i, c), z) for i, c, z in ((0, 0.36, SHOULDER), (0, 0.36, LIP), (0.75, 0.25, TOP))], ICE)
    p.add(foot, top)

    # 2. two thick pipe rings around it
    X, Y = FACE - 0.03, SIDE - 0.03
    for z in RINGS:
        p.add(pipe([(-NEAR, -Y, z), (X - CUT, -Y, z), (X, -Y + CUT, z), (X, Y - CUT, z), (X - CUT, Y, z), (-NEAR, Y, z)], PIPE, "Teal", 8))

    # frost on the rings, as caps that follow them around a corner. start and end: how far along each side it reaches
    f, k = (PIPE + 0.03) * math.cos(math.pi / 8), (PIPE + 0.03) * math.sin(math.pi / 8)

    def cap(z, start, end, low, high=None, flip=False):
        """From x = start on the -Y side, around the corner, to y = end on the face. Without start: only on the face, from end[0] to end[1].
        low: how far it hangs down. high: it is one with the frost above it."""
        section = [(-0.25, 0.05), (-0.25, high - z), (0.1, high - z), (f, k), (f, -low)] if high else [(-f, 0.05), (-f, k), (-k, f), (k, f), (f, k), (f, -low)]
        section.append((0.1, -low))
        pull = lambda h: 0.22 if h < 0 else 0        # the ends are cut below, like a drop
        rings = []
        if start is not None:
            rings.append([(start + pull(h), -Y - d, z + h) for d, h in section])
            rings.append([(X - CUT + 0.414 * d, -Y - d, z + h) for d, h in section])
            rings.append([(X + d, -Y + CUT - 0.414 * d, z + h) for d, h in section])
        else:
            rings.append([(X + d, end[0] + pull(h), z + h) for d, h in section])
            end = end[1]
        rings.append([(X + d, end - pull(h), z + h) for d, h in section])
        s = loft(rings, ICE)
        p.add(s.mirror("Y") if flip else s)

    low, high = RINGS
    cap(high, 0.5, -1.35, 0.16, SHOULDER + 0.1)
    cap(high, None, (-0.7, 0.35), 0.02, SHOULDER + 0.1)
    cap(high, -0.3, -1.75, 0.02, SHOULDER + 0.1, flip=True)
    cap(low, 0.95, -0.9, 0.02, flip=True)
    cap(low, None, (-1.9, -0.95), 0.1)
    # 3. the face: the wheel in its house on the street
    c = 1.15
    house = prism([(-2.15, 0.02), (2.15, 0.02), (2.15, 4.14 - c), (2.15 - c, 4.14), (-2.15 + c, 4.14), (-2.15, 4.14 - c)], 0.36, at=(0, -2.02, 0), color=LIGHT)
    house.bevel(0.09, LIGHT, where=lambda q: q.z > 0.03)
    tool = hollow(Z, "Teal Dark", "Teal Dark")
    house.cut(tool)
    house.face("right")
    tool.face("right")
    body.cut(tool)
    foot.cut(tool)
    p.add(house, wheel(Z, 3, 0, "Teal", LIGHT, "Teal", "Teal").face("right"))
    # frost on its upper edge
    p.add(prism([(-1.05, 4.2), (1.05, 4.2), (1.5, 3.76), (1.2, 3.72), (0.95, 3.94), (0.35, 3.94), (0.2, 3.8), (-0.35, 3.8), (-0.5, 3.96), (-0.95, 3.96), (-1.3, 3.66), (-1.6, 3.66)],
                0.36, at=(0, -2.06, 0), color=ICE).face("right"))

    # the two sides: calm in the middle, a closed pipe or a sign below
    for side in ("front", "back"):
        body.cut(stamp(2.4, 2.1, 0.4, 0.09, "Teal", LIGHT).move(0.15 if side == "front" else -0.15, -SIDE, 4.5).face(side))
    p.add(flange(1.02, -SIDE, 1.9, "Teal").move(-0.1).face("front"))
    sign = plaque(2.2, 2.2, 0.55, 0.16, "Teal", LIGHT, 0.05).move(0.1, -SIDE, 1.9)
    p.add(Group(sign, snowflake(0.86, 0.14, ICE).move(0.1, -SIDE - 0.18, 1.9)).face("back"))
    p.add(body)


def ice_boxes(p):
    """The wall is x = +2, the face looks to -X."""
    FRONT, SIDE = 1.92, 2.92
    MIDDLE = 0.55                       # the joint between the two upper boxes
    GAP = 0.05

    # what lies between the boxes, just inside
    p.add(block((-1.86, -2.86, 0.2), (1.9, 2.86, 3.94), "Mist Dark"))
    p.add(block((-2.04, -3.04, 0), (NEAR, 3.04, 0.34), "Stone", 0.07, "Stone Light", wall=NEAR, floor=True))

    def cooler(y0, y1, z0, z1, color, lid, latches):
        """One cool box: a tub, a thick lid that sticks out a little, and latches in Teal."""
        split = z1 - 0.52
        a, b = (y if abs(y) < 2.9 else math.copysign(SIDE, y) for y in (y0, y1))
        c, d = (y if abs(y) < 2.9 else math.copysign(SIDE + 0.16, y) for y in (y0, y1))
        p.add(block((-FRONT, a, z0), (2, b, split - 0.06), color, 0.1, "Mist Light", wall=2))
        top = block((-FRONT - 0.16, c, split), (2, d, z1), lid, 0.1, f"{lid.split()[0]} Light", wall=2)
        p.add(top)
        for y in latches:
            p.add(Group(box((0.5, 0.2, 0.62), (0, -FRONT - 0.13, split - 0.06), "Teal", 0.05, "Teal Light")).move(-y).face("left"))
        return top

    cooler(-3, 3, 0.3, 1.98, "Mist Light", "Mist", (-1.9, 1.9))
    a = cooler(-3, MIDDLE - GAP, 2.0, 4.0, "Mist Light", "Mist", (-2.1, -0.35))
    b = cooler(MIDDLE + GAP, 3, 2.0, 4.0, "Mist", "Teal", (1.8,))
    a.cut(stamp(2.6, 2.4, 0.35, 0.05, "Mist Dark", "Mist Light").face("top").move(-0.05, -1.25, 4.0))
    b.cut(stamp(2.6, 1.5, 0.3, 0.05, "Teal Dark", "Teal Light").face("top").move(-0.05, 1.8, 4.0))

    # handles that lie flat, on the two ends
    def handle(z):
        bail = prism([(-0.95, 0.3), (-0.95, -0.12), (-0.75, -0.32), (0.75, -0.32), (0.95, -0.12), (0.95, 0.3), (0.67, 0.3), (0.67, -0.04), (-0.67, -0.04), (-0.67, 0.3)],
                     0.2, color="Teal").bevel(0.05, "Teal Light", where=lambda q: q.y < -0.09).move(0, -SIDE - 0.08, z)
        return Group(bail, *(bolt((s * 0.81, -SIDE - 0.17, z + 0.14), r=0.12, h=0.1, top="Stone Light") for s in (-1, 1)))
    for side in ("front", "back"):
        p.add(handle(0.92).face(side), handle(2.86).face(side))    # corner blocks
    for y in (-1, 1):
        for z in (0.56, 2.24):
            p.add(box((0.6, 0.6, 0.5), (-FRONT + 0.24, y * (SIDE - 0.24), z), "Mist Dark", 0.07, "Mist"))
    # a snowflake, and a plug to let the water out
    p.add(snowflake(0.56, 0.12, "Teal").move(1.22, -FRONT - 0.03, 2.74).face("left"))
    p.add(disc(0.2, -FRONT + 0.1, -FRONT - 0.16, "Stone", 8, z=0.85).face("left"))


def build(m):
    valve_west(m.part(W))
    valve_east(m.part(E))
    ice_boxes(m.part(I))


run(MODEL, build)
