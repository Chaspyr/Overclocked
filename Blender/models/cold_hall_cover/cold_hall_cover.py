"""cold_hall_cover: the loose cover of the Cold Hall. Tall freezers, stacked chest freezers, an ice cream shelf, cool boxes and the counter."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
import numpy as np
from oc import *

F, S, H, B, C = "freezer_row", "stacked_freezers", "shelf", "cool_boxes", "counter"
ALL = ("front", "back", "left", "right")
LOW = dict(dents=ALL, top=0.1, out={"top": 0.1, "front": 0.25, "back": 0.25, "left": 0.25, "right": 0.25})
HALF = {F: (3, 4), S: (3, 5), H: (3, 3), B: (3, 2), C: (2, 5)}


# --- pictures only ---------------------------------------------------------------

class Shown(Kit):
    """The kit, with a plain Teal wall for the pictures ("show_wall": its face is x = 0 and looks to -X) on a Stone floor, and all pieces
    from 40 studs with exactly the pixels a player gets, also in gray, in the shade and as an outline. Nothing of this is exported."""

    def examples(self, s):
        home, old = s.visible, s.floor
        wall = s._helper("oc_show_wall", [box((1, 60, 16), base=(0.5, 0, 0), color="Teal")], (0, 0, 0))
        s.floor = s._helper("oc_show_floor", [box((400, 400, 0.02), color="Stone")], (0, 0, s.floor_z - 0.012))
        s.visible = [*home, wall]
        out, _ = super().examples(s)
        s.visible = home
        for o in (*home, wall):
            o.hide_render = True
        layer = bpy.context.view_layer
        wall.location, wall.rotation_euler = (0, 9, 0), (0, 0, math.radians(90))
        # (label, [(piece, x, turn)]): the long sides, the ends, and the low ones
        rows = (("high, long sides", ((F, -9.6, -90), (S, 0.6, -90), (H, 9.8, -90))),
                ("high, ends", ((F, -9, 0), (S, 0, 180), (H, 9, 180))),
                ("low, both", ((B, -8.6, 0), (C, 1, 90), (C, 9.6, 0))))
        for label, row in rows:
            made = []
            for name, x, turn in row:
                new = self.find(home, name).copy()
                s.scene.collection.objects.link(new)
                new.location, new.rotation_euler, new.hide_render = (x, 0, 0), (0, 0, math.radians(turn)), False
                made.append(new)

            def far():
                wide = s.eye((0, -43, 4.5), (0, 0, 4.5), 1650, 1080)
                return wide[400:760, 550:1100].repeat(2, 0).repeat(2, 1)

            wall.hide_render = False
            color = far()
            gray = (color @ np.array([0.2126, 0.7152, 0.0722])).round().astype(np.uint8)[..., None].repeat(3, 2)
            s.sun.hide_render = True
            shade = far()
            s.sun.hide_render = False
            wall.hide_render = True
            layer.material_override = s.black
            s.floor.scale = (0.001, 0.001, 1)               # only the pieces, down to their feet
            black = far()
            layer.material_override = None
            s.floor.scale = (1, 1, 1)
            out += [(f"{label} from 40 studs, 2x".upper(), color), ("THE SAME, BLACK AND WHITE", gray),
                    ("THE SAME, IN THE SHADE", shade), ("THE SAME, OUTLINE ONLY", black)]
            for o in made:
                bpy.data.objects.remove(o)
        bpy.data.objects.remove(wall)
        bpy.data.objects.remove(s.floor)
        s.floor = old
        for o in home:
            o.hide_render = False
        return out, 4


def seen(name, side, at=-0.8, walls=()):
    """A piece from one side at eye height, with a player in front of that side and a Teal wall behind it."""
    d = {"-X": (-1, 0), "+X": (1, 0), "-Y": (0, -1), "+Y": (0, 1)}[side]
    t = (-d[1], d[0])                                       # along the side
    half = HALF[name][0 if d[0] else 1]
    far = HALF[name][1 if d[0] else 0]
    turn = {"-X": 0, "+X": 180, "-Y": 90, "+Y": -90}
    spot = lambda out, along, z: (d[0] * out + t[0] * along, d[1] * out + t[1] * along, z)
    high = name in (F, S, H)
    pieces = [(name, (0, 0, 0), 0)]
    if name != S or side != "+Y":
        pieces.append(("show_wall", spot(-half - 3, 0, 0), turn[side]))
    if name == S:
        pieces.append(("show_wall", (0, -5, 0), turn["+Y"]))
    return Show(f"{name} {side}", pieces, eye=(spot(half + (10 if high else 8), far * 0.4 + 2.5, 4.5), spot(half, 0, 3.8 if high else 2.4)),
                player=spot(half + 1.4, at if high else -far * 0.55, 0))


def close(label, piece, at, size, view):
    return Closeup(label, at=at, size=size, view=view, piece=piece)


MODEL = Model(
    name="cold_hall_cover",
    kind="medium prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Cream", "Mist", "Teal", "Clay", "Sage", "Stone", "Hair Blonde"],
    request="Blender/requests/010-cold-hall.md",
    kit=Shown([
        Item(F, (-3, -4, 0, 3, 4, 8), 4000, dents=ALL, top=0.25),
        Item(S, (-3, -5, 0, 3, 5, 8), 4000, dents=("back", "left", "right"), top=0.25, exact=("front",)),
        Item(H, (-3, -3, 0, 3, 3, 8), 4000, dents=ALL, top=0.25),
        Item(B, (-3, -2, 0, 3, 2, 4), 1500, **LOW),
        Item(C, (-2, -5, 0, 2, 5, 4), 2000, **LOW),
    ], show=[
        *(seen(F, d) for d in ("-X", "+X", "-Y", "+Y")),
        *(seen(S, d) for d in ("-X", "+X", "+Y")),
        *(seen(H, d) for d in ("-X", "+X", "-Y", "+Y")),
        *(seen(B, d) for d in ("-X", "+X", "-Y", "+Y")),
        *(seen(C, d) for d in ("-X", "+X", "-Y", "+Y")),
        Show("everything", [(F, (-9, 3, 0), 0), (S, (0, 5, 0), 0), (H, (9, 3, 0), 0), (B, (-5, -6, 0), 0), (C, (4, -6, 0), 90)],
             view=(-0.35, -1, 0.55), player=(-0.4, -5.5, 0)),
    ]),
    closeups=[
        close("freezers: doors", F, (3, 0, 4), 9.5, (1, 0, 0.05)),
        close("freezers: header", F, (3, 1.8, 6.9), 4.6, (1, 0.4, 0.15)),
        close("freezers: -Y end", F, (0, -4, 4), 9.5, (-0.3, -1, 0.1)),
        close("freezers: +Y end", F, (0, 4, 4), 9.5, (-0.3, 1, 0.1)),
        close("freezers: top", F, (0, 0, 8), 9.5, (-1, -0.5, 1.2)),
        close("freezers: foot", F, (-3, -2, 1.3), 5, (-1, -0.5, 0.35)),
        close("stack: +X", S, (3, 0, 4), 11.5, (1, 0, 0.05)),
        close("stack: corner", S, (3, 5, 3.6), 6, (1, 0.8, 0.3)),
        close("stack: +Y end", S, (0, 5, 4), 9.5, (0.3, 1, 0.1)),
        close("stack: top", S, (0, 0, 8), 11.5, (-1, 0.6, 1.2)),
        close("stack: wall side", S, (0, -5, 4), 11, (-0.5, -1, 0.3)),
        close("stack: lower layer", S, (-3, 1, 2), 7, (-1, 0.25, 0.2)),
        close("shelf: +X", H, (3, 0, 4), 9.5, (1, 0, 0.05)),
        close("shelf: -X", H, (-3, 0, 4), 9.5, (-1, 0, 0.05)),
        close("shelf: -Y", H, (0, -3, 4), 9.5, (0, -1, 0.05)),
        close("shelf: +Y", H, (0, 3, 4), 9.5, (0, 1, 0.05)),
        close("shelf: upper goods", H, (3, 0, 7), 6, (1, 0.4, 0.15)),
        close("shelf: top", H, (0, 0, 8), 8.6, (-1, -0.5, 1.2)),
        close("boxes: -Y", B, (0, -2, 2), 6.8, (0, -1, 0.1)),
        close("boxes: +Y", B, (0, 2, 2), 6.8, (0, 1, 0.1)),
        close("boxes: end", B, (3, 0, 2), 5.6, (1, 0.4, 0.3)),
        close("boxes: top", B, (0, 0, 4), 7.4, (-0.4, -1, 1.4)),
        close("counter: customers", C, (-2, 0, 2), 10, (-1, 0, 0.1)),
        close("counter: seller", C, (2, 0, 2), 10, (1, 0, 0.1)),
        close("counter: -Y end", C, (0, -5, 2), 5.4, (-0.4, -1, 0.25)),
        close("counter: +Y end", C, (0, 5, 2), 5.4, (0.4, 1, 0.25)),
        close("counter: top", C, (0, 0, 4), 11, (1, -0.3, 1.4)),
    ],
    known_problems=[],
    notes=[
        "The pictures use a plain Teal wall and a Stone floor that are not part of the model.",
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


def plate(w, h, depth, color, edge=None, bevel=0.04):
    """The same with square corners."""
    return box((w, depth + 0.05, h), (0, (0.05 - depth) / 2, 0), color, bevel, edge or color)


def block(low, high, color, bevel=0.0, edge=None, floor=False):
    """A box between two corners. floor: no bevel along the floor, so nobody looks under it."""
    s = box([b - a for a, b in zip(low, high)], [(a + b) / 2 for a, b in zip(low, high)], color)
    if bevel:
        s.bevel(bevel, edge, where=lambda p: not (floor and p.z < low[2] + 1e-3))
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


def spokes(count, w, depth, length, color):
    """Bars that cross in the middle. Each is a hair longer than the one before, because the check takes mirrored bars for doubles."""
    return Group(*(box((w, depth, length + 0.006 * i), color=color).rotate(y=180 * i / count) for i in range(count)))


def flake(r, depth, color):
    """A snowflake from three bars and six arrow points, its middle at y = 0."""
    k = r / 0.86
    bars = spokes(3, 0.17 * k, depth, 2 * r, color)
    tip = prism([(-0.3 * k, 0.66 * r), (-0.17 * k, 0.78 * r), (0, 0.6 * r), (0.17 * k, 0.78 * r), (0.3 * k, 0.66 * r), (0, 0.36 * r)], depth * 0.9, color=color)
    return Group(bars, tip.radial(6, "Y"))


def dial(r, needle=-40, rim="Stone"):
    """A thermometer. The wall is y = 0."""
    return Group(disc(r, 0.05, -0.12, rim, 10, 0.05, f"{rim} Light"), disc(r * 0.72, 0, -0.16, "Cream Light", 10),
                 box((0.09, 0.08, r * 0.62), (0, 0, r * 0.2), "Stone Dark").rotate(y=needle).move(0, -0.17, 0))


def handle(length, color="Stone", wide=0.26, out=0.14):
    """A long flat handle, upright. The wall is y = 0."""
    bar = box((wide, 0.1, length), (0, 0.05 - out, 0), color, 0.03, f"{color} Light")
    feet = [box((wide - 0.08, out, 0.24), (0, 0.03 - out / 2, z * (length / 2 - 0.3)), f"{color} Dark") for z in (-1, 1)]
    return Group(bar, *feet)


# --- the high ones ---------------------------------------------------------------

def freezer_row(p):
    X, Y, GAP = 2.87, 3.95, 0.1             # the body, and half the gap between two freezers
    TOP, FOOT = 8.2, 0.62
    LIGHT = "Cream Light"
    W, MID = Y - GAP, (Y + GAP) / 2         # width and middle of one freezer

    # 1. the big shape: two tall freezers with round shoulders, on one foot
    p.add(block((-2.6, -3.8, 0.3), (2.6, 3.8, 7.78), "Cream Dark"), block((-2.79, -0.3, 7.3), (2.79, 0.3, 7.87), "Cream Dark"))
    foot = block((-3.1, -4.1, 0), (3.1, 4.1, FOOT), "Stone", 0.09, "Stone Light", floor=True)
    h = W / 2
    shape = [(-h, FOOT - 0.1), (h, FOOT - 0.1), (h, TOP - 0.5), (h - 0.19, TOP - 0.19), (h - 0.62, TOP), (-h + 0.62, TOP), (-h + 0.19, TOP - 0.19), (-h, TOP - 0.5)]
    for way in (-1, 1):
        body = prism(shape, 2 * X, axis="X", color="Cream").bevel(0.1, LIGHT, angle=60).move(0, way * MID, 0)
        end = "front" if way < 0 else "back"
        body.paint(LIGHT, lambda _, n: abs(n.y) > 0.99)
        body.cut(box((0.18, 9, 0.24), (0, 0, TOP), "Cream Dark"))             # back to back
        body.cut(stamp(4.5, 3.1, 0.5, 0.09, "Cream Dark", LIGHT).move(0, -Y, 4.55).face(end))
        p.add(body)

    # 2. the doors, two on each side
    for side in ("right", "left"):
        for n, x in enumerate((-MID, MID)):
            door = plaque(3.62, 5.8, 0.32, 0.23, LIGHT, LIGHT, 0.07).move(0, 0, 3.65)
            door.cut(stamp(2.7, 1.15, 0.28, 0.08, "Cream Dark", "Cream").move(0, -0.23, 1.62))
            head = prism([(-1.81, 6.68), (1.81, 6.68), (1.81, 7.45), (1.4, 7.86), (-1.4, 7.86), (-1.81, 7.45)], 0.26, at=(0, -0.08, 0),
                         color="Teal", bevel=0.05, edge="Teal Light")
            grip = handle(2.7).move(-1.4, -0.23, 4.7)
            parts = [door, head, grip, flake(0.46, 0.12, LIGHT).move(-1.0, -0.24, 7.27), dial(0.36, (-40, 25)[n]).move(1.05, -0.2, 7.25).scale(1, 0.75, 1, around=(0, -0.2, 0))]
            if (n == 0) == (side == "right"):   # a note under a magnet
                parts += [box((0.62, 0.08, 0.74), (0, -0.24, 0), "Sage Light", rot=(0, 4, 0)).move(0.85, 0, 5.95),
                          disc(0.13, -0.22, -0.34, "Clay", 6, z=6.2, x=0.87)]
            p.add(Group(*parts).move(x, -X, 0).face(side))
            foot.cut(stamp(2.7, 0.2, 0.06, 0.12, "Stone Dark", "Stone Dark", 0.03).move(x, -3.1, 0.33).face(side))
    p.add(foot)

    # 3. the two ends
    p.add(low_vent(3.6, 1.35, 0.26, "Teal", 3).move(0, -Y + 0.02, 1.6).face("front"))
    panel = plaque(2.7, 1.0, 0.25, 0.12, "Mist", "Mist Light", 0.05)
    p.add(Group(panel, dial(0.34, 30).scale(1, 0.8, 1).move(-0.8, -0.1, 0), box((0.8, 0.1, 0.42), (0.15, -0.14, 0.08), "Teal Dark"),
                *(disc(0.12, -0.1, -0.2, c, 6, z=z, x=0.95) for c, z in (("Clay", 0.2), ("Sage", -0.18)))).move(0, -Y, 7.05).face("front"))
    house = plaque(2.5, 2.0, 0.6, 0.14, "Teal", "Teal Light", 0.05).cut(disc(0.82, 0.2, -0.4, "Teal Dark", 12))
    p.add(Group(house, disc(0.94, 0.1, -0.03, "Teal Dark", 12), spokes(4, 0.16, 0.12, 1.75, "Teal Light").move(0, -0.09, 0),
                disc(0.28, 0, -0.2, "Teal", 8, 0.05, "Teal Light")).move(0, -Y, 1.72).face("back"))
    sign = plaque(1.7, 1.2, 0.35, 0.12, "Teal", "Teal Light", 0.05)
    p.add(Group(sign, flake(0.46, 0.12, LIGHT).move(0, -0.14, 0)).move(0, -Y, 7.05).face("back"))


def lolly(color, light):
    """An ice lolly with a bite taken out of it, flat, 1.7 high. The wall is y = 0."""
    ice = prism([(-0.38, -0.45), (0.38, -0.45), (0.38, 0.28), (0.12, 0.34), (0.06, 0.58), (-0.2, 0.62), (-0.38, 0.42)], 0.18, at=(0, -0.04, 0), color=color, bevel=0.04, edge=light)
    return Group(ice, box((0.18, 0.12, 0.55), (0, -0.02, -0.68), "Hair Blonde"), *(box((0.09, 0.1, 0.55), (x, -0.11, -0.1), light) for x in (-0.15, 0.15)))


def stacked_freezers(p):
    """-Y stands against the wall."""
    X, Y, WALL = 2.9, 4.9, -4.97
    LIGHT = "Cream Light"
    p.add(block((-2.62, -4.9, 0.2), (2.62, 4.62, 7.88), "Mist Dark"))
    p.add(block((-2.88, -5, 0.03), (2.88, -4.85, 7.95), "Cream"))
    p.add(block((-3.1, WALL, 0), (3.1, 5.1, 0.4), "Stone", 0.08, "Stone Light", floor=True))

    p.add(block((-2.8, -1.25, 7.2), (2.8, -0.75, 7.9), "Sage Dark"))
    for z in (3.09, 7.25):                  # the seals below the lids
        p.add(block((-2.86, -4.94, z - 0.2), (2.86, 4.86, z + 0.15), "Mist Dark"))

    def lid(y0, y1, z0, z1, color):
        """A thick lid with a sloping rim, so it never makes a ledge."""
        rings = []
        for out, z in ((0.14, z0), (0.3, z0 + 0.12), (0.3, z1 - 0.3), (0.04, z1)):
            a = y0 if y0 < -4.9 else y0 + (0.3 - out) * 0.2
            b = Y + out if y1 > 4 else y1 - (0.3 - out) * 0.2
            rings.append([(-X - out, a, z), (X + out, a, z), (X + out, b, z), (-X - out, b, z)])
        return loft(rings, lambda b, i: color if b == 1 else f"{color} Light").paint(color, lambda c, n: n.z > 0.99)

    def chest(y0, y1, z0, z1, color):
        """One chest freezer: a tub and a lid. Returns both."""
        split = z1 - 0.84
        tub = block((-X, y0, z0), (X, Y if y1 > 4 else y1, split - 0.1), LIGHT, 0.12, LIGHT)
        return tub, lid(y0, y1, split, z1, color)

    G = 0.06
    low_a, low_b = chest(WALL, 1 - G, 0.36, 3.98, "Mist"), chest(1 + G, 5, 0.36, 3.98, "Mist")
    top_a, top_b = chest(WALL, -1 - G, 4.02, 8.14, "Sage"), chest(-1 + G, 5, 4.02, 8.14, "Sage")

    # calm panels at the height of heads
    for side, way in (("right", 1), ("left", -1)):
        for tub, y, w in ((top_a[0], -3.0, 2.7), (top_b[0], 1.95, 4.5)):
            tub.cut(stamp(w, 2.0, 0.4, 0.09, "Cream Dark", LIGHT).move(way * y, -X, 5.55).face(side))
        latch = Group(box((0.62, 0.34, 0.62), (0, -0.16, 0), "Stone", 0.05, "Stone Light"), disc(0.13, -0.28, -0.345, "Stone Dark", 6, z=-0.08))
        for y, z in ((-2.0, 3.1), (3.0, 3.1), (-3.0, 7.26), (1.95, 7.26)):
            p.add(latch.copy().move(way * y, -X, z).face(side))
        p.add(low_vent(2.2, 1.1, 0.24, "Teal", 3).move(way * -3.4, -X + 0.02, 1.35).face(side))
        p.add(dial(0.44, 30).move(way * 3.9, -X, 1.7).face(side))
        p.add(lolly("Teal", "Teal Light").scale(1.05, 1, 1.05).rotate(y=14).move(way * -0.6, -X, 1.72).face(side))
    # the free end
    top_b[0].cut(stamp(4.2, 2.0, 0.4, 0.09, "Cream Dark", LIGHT).move(0, -Y, 5.55).face("back"))
    p.add(Group(plaque(3.0, 1.9, 0.45, 0.1, "Sage", "Sage Light", 0.05), lolly(LIGHT, "Cream").scale(1.05, 1, 1.05).rotate(y=66).move(-0.1, -0.09, 0)).move(0, -Y, 1.68).face("back"))
    for lids in (top_a, top_b):
        y = -3.0 if lids is top_a else 1.95
        lids[1].cut(stamp(4.2, 2.4 if lids is top_a else 4.4, 0.4, 0.06, "Sage Dark", "Sage Light").face("top").move(0, y, 8.14))
    for pair in (low_a, low_b, top_a, top_b):
        p.add(*pair)


def tub(r, h, color, stripe, lid, deep=0.48):
    """The front half of an ice cream tub, standing on height 0. Its front lies at y = -deep."""
    rings = []
    for k, z in ((0.8, 0), (0.86, 0.24), (0.93, 0.6), (1.06, 0.7), (1.06, 0.93), (0.92, 1)):
        ring = [(r * k * math.cos(a), deep / 1.06 * k * math.sin(a) / math.cos(math.radians(18)), z * h) for a in (math.radians(180 + 36 * i) for i in range(6))]
        rings.append(ring)
    colors = (color, stripe, color, lid, f"{lid} Light")
    return loft(rings, lambda b, i: colors[b]).paint(lid, "top")


def carton(w, h, d=0.5, color="Cream Dark", edge="Cream", tape="Cream"):
    s = box((w, d, h), (0, -d / 2 + 0.05, h / 2), color, 0.05, edge)
    return Group(s, box((0.36, 0.1, h - 0.12), (0, 0.03 - d + 0.02, h / 2), tape), box((w * 0.3, 0.08, h * 0.26), (w * 0.3, 0.03 - d + 0.02, h * 0.3), "Cream Light"))


def cones(w, n):
    """Ice cream cones that stand in a tray."""
    tray = box((w, 0.44, 0.42), (0, -0.2, 0.2), "Clay", 0.05, "Clay Light")
    step = (w - 0.2) / n
    waffle = lathe([(0.18, 0.3), (0.32, 0.78)], 6, "Hair Blonde")

    def scoop(color):
        return lathe([(0.24, 0.72), (0.38, 0.86), (0.33, 1.1), (0.14, 1.27)], 6, color)
    return Group(tray, *(Group(waffle.copy(), scoop(("Cream Light", "Clay Light", "Sage Light")[i % 3])).scale(1, 0.68, 1).move((i - (n - 1) / 2) * step, -0.19, 0) for i in range(n)))


def shelf(p):
    CORE, FACE = 2.54, 2.9
    LIGHT = "Cream Light"
    BASE, LOWER, UPPER, DECK = 0.5, 2.95, 6.05, 7.6
    # 1. the big shape: four heavy posts that stick out above, around a solid core
    p.add(block((-CORE, -CORE, 0.3), (CORE, CORE, 7.8), "Clay Dark"))
    post = Group(block((2.46, 2.46, 0.03), (3.08, 3.08, 7.5), LIGHT, 0.09, LIGHT, floor=True), block((2.42, 2.42, 7.45), (3.12, 3.12, 8.22), "Clay", 0.09, "Clay Light"))
    pad = block((2.3, 2.3, 0), (3.24, 3.24, 0.24), "Stone", 0.06, "Stone Light", floor=True)
    p.add(Group(post, pad).mirrored("X").mirrored("Y"))
    p.add(block((-3.02, -3.02, 0.02), (3.02, 3.02, BASE), "Clay", 0.06, "Clay Light", floor=True))
    for z in (LOWER, UPPER):
        p.add(block((-3.02, -3.02, z - 0.13), (3.02, 3.02, z + 0.13), "Clay", 0.05, "Clay Light"))
    p.add(block((-3.02, -3.02, DECK), (3.02, 3.02, 7.86), "Clay", 0.06, "Clay Light"))
    p.add(block((-2.35, -2.35, 7.8), (2.35, 2.35, 7.94), "Clay Light", 0.05, "Clay Light"))

    # 2. closed fronts at the height of heads
    p.add(block((-FACE, -FACE, LOWER), (FACE, FACE, UPPER), "Cream"))
    z = (LOWER + UPPER) / 2
    for side in ("right", "left"):
        for x in (-1.22, 1.22):
            p.add(Group(plate(2.32, 2.66, 0.16, LIGHT, LIGHT, 0.05).move(x, -FACE, z),
                        box((1.0, 0.16, 0.2), (x, -FACE - 0.2, 5.5), "Stone", 0.04, "Stone Light")).face(side))
    for side in ("front", "back"):
        flap = plate(4.76, 2.66, 0.16, LIGHT, LIGHT, 0.05)
        flap.cut(stamp(3.9, 1.7, 0.35, 0.07, "Cream Dark", LIGHT).move(0, -0.16, -0.16))
        p.add(Group(flap, box((1.6, 0.16, 0.2), (0, -0.2, 1.0), "Stone", 0.04, "Stone Light")).move(0, -FACE, z).face(side))

    # 3. the goods. They stand against the core and fill the shelf
    BACK, LO, UP = -CORE + 0.04, BASE - 0.03, UPPER + 0.1
    vanilla, mint, straw = (LIGHT, "Teal", "Teal"), (LIGHT, "Sage", "Sage"), (LIGHT, "Clay", "Clay")

    def stand(x, kinds, r=0.56, h=1.17, z=LO):
        return Group(*(tub(r, h, *k).move(x, BACK + 0.03 * i, z + i * (h - 0.02)) for i, k in enumerate(kinds)))

    def place(shape, x, z):
        return shape.move(x, BACK, z)

    goods = {
        "right": [stand(-1.82, (mint, vanilla)), stand(-0.6, (straw, mint)), place(carton(2.3, 2.1), 1.25, LO),
                  stand(-1.8, (vanilla,), 0.58, 1.3, UP), stand(-0.55, (straw,), 0.58, 1.3, UP), place(cones(2.3, 3), 1.27, UP)],
        "left": [stand(-1.82, (vanilla, straw)), stand(-0.6, (vanilla, mint)), place(carton(2.3, 1.05), 1.25, LO), place(carton(2.1, 1.05, 0.46, "Teal", "Teal Light", "Teal Light"), 1.3, LO + 1.03),
                 place(cones(2.3, 3), -1.27, UP), stand(0.55, (mint,), 0.58, 1.3, UP), stand(1.8, (vanilla,), 0.58, 1.3, UP)],
        "front": [place(carton(2.6, 2.1), -1.1, LO), stand(0.82, (straw, vanilla), 0.53), stand(1.92, (mint, mint), 0.5),
                  *(stand(x, (k,), 0.56, 1.3, UP) for x, k in zip((-1.83, -0.61, 0.61, 1.83), (mint, vanilla, straw, vanilla)))],
        "back": [*(stand(x, k, 0.72) for x, k in zip((-1.62, 0, 1.62), ((straw, vanilla), (vanilla, mint), (mint, straw)))),
                 place(carton(2.5, 1.2), -1.15, UP), place(carton(2.1, 1.05, 0.46, "Teal", "Teal Light", "Teal Light"), 1.3, UP)],
    }
    for side, things in goods.items():
        p.add(Group(*things).face(side))


# --- the low ones ----------------------------------------------------------------

def cool_boxes(p):
    X, Y = 2.92, 1.92
    p.add(block((-2.87, -1.87, 0.2), (2.87, 1.87, 3.92), "Mist Dark"))
    p.add(block((-3.04, -2.04, 0), (3.04, 2.04, 0.34), "Stone", 0.07, "Stone Light", floor=True))

    def cooler(x0, x1, z0, z1, color, lid):
        """One cool box of `ice_boxes`: a tub, and a thick lid that sticks out a little."""
        split = z1 - 0.52
        a, b = (x if abs(x) < 2.9 else math.copysign(X, x) for x in (x0, x1))
        c, d = (x if abs(x) < 2.9 else math.copysign(X + 0.16, x) for x in (x0, x1))
        p.add(block((a, -Y, z0), (b, Y, split - 0.06), color, 0.1, "Mist Light"))
        return p.add(block((c, -Y - 0.16, split), (d, Y + 0.16, z1), lid, 0.1, f"{lid} Light"))

    def latch(x, z, side):
        p.add(box((0.5, 0.2, 0.62), (x if side == "front" else -x, -Y - 0.13, z), "Teal", 0.05, "Teal Light").face(side))

    G, LOWER, UPPER = 0.05, 0.9, -0.9       # where the two boxes of each layer meet
    cooler(-3, LOWER - G, 0.3, 1.98, "Mist Light", "Mist")
    cooler(LOWER + G, 3, 0.3, 1.98, "Mist", "Mist")
    a = cooler(-3, UPPER - G, 2.0, 4.0, "Mist Light", "Sage")
    b = cooler(UPPER + G, 3, 2.0, 4.0, "Mist Light", "Mist")
    a.cut(stamp(1.4, 2.5, 0.3, 0.05, "Sage Dark", "Sage Light").face("top").move(-1.98, 0, 4.0))
    b.cut(stamp(2.9, 2.5, 0.35, 0.05, "Mist Dark", "Mist Light").face("top").move(1.05, 0, 4.0))
    for side in ("front", "back"):
        for x, z in ((-1.05, 1.4), (1.95, 1.4), (-1.95, 3.42), (0.1, 3.42), (2.1, 3.42)):
            latch(x, z, side)

    # handles that lie flat, on the two ends
    bail = prism([(-0.95, 0.3), (-0.95, -0.12), (-0.75, -0.32), (0.75, -0.32), (0.95, -0.12), (0.95, 0.3), (0.67, 0.3), (0.67, -0.04), (-0.67, -0.04), (-0.67, 0.3)],
                 0.2, color="Teal").bevel(0.05, "Teal Light", where=lambda q: q.y < -0.09).move(0, -X - 0.08, 2.86)
    grip = Group(bail, *(bolt((s * 0.81, -X - 0.17, 3.0), r=0.12, h=0.07, top="Stone Light") for s in (-1, 1)))
    for side in ("left", "right"):
        p.add(grip.copy().face(side))
    p.add(flake(0.5, 0.12, "Teal").move(1.1, -Y - 0.03, 2.72).face("front"))
    p.add(flake(0.5, 0.12, "Teal").move(-1.1, -Y - 0.03, 2.72).face("back"))
    p.add(disc(0.2, -Y + 0.1, -Y - 0.16, "Stone", 8, z=0.8, x=-2.3).face("front"))


def counter(p):
    X, Y = 1.88, 4.88
    TOP = 3.42
    LIGHT = "Mist Light"
    body = block((-X, -Y, 0.3), (X, Y, TOP + 0.05), LIGHT, 0.08, LIGHT)
    p.add(block((-2.04, -5.04, 0), (2.04, 5.04, 0.42), "Stone", 0.08, "Stone Light", floor=True))
    slab = block((-2.2, -5.2, TOP), (2.2, 5.2, 4.0), LIGHT, 0.13, LIGHT)
    p.add(block((-1.95, -4.95, TOP - 0.18), (1.95, 4.95, TOP + 0.1), "Clay"))

    # the tubs, closed with flat lids in the worktop, on the side of the seller
    for y in (-3.45, -1.15, 1.15, 3.45):
        slab.cut(stamp(1.7, 1.9, 0.3, 0.07, "Mist Dark", "Mist Dark", 0.02).face("top").move(0.75, y, 4.0))
        p.add(prism(octagon(1.54, 1.74, 0.24), 0.2, axis="Z", at=(0.75, y, 3.88), color="Teal"), box((0.24, 0.8, 0.1), (0.75, y, 3.97), "Teal Light"))
    p.add(slab)

    # -X: the customers. A row of scallops, and a sign with an ice cream cone
    n, w = 10, 9.7 / 10
    for i in range(n):
        q = w / 2
        p.add(prism([(-q, 0.15), (-q, -0.28), (-q * 0.6, -0.6), (q * 0.6, -0.6), (q, -0.28), (q, 0.15)], 0.24, at=((i - (n - 1) / 2) * w, -X - 0.06, TOP - 0.1),
                    color=("Clay", "Cream Light")[i % 2]).face("left"))
    for x in (-3.15, 3.15):
        body.cut(stamp(2.7, 1.5, 0.35, 0.09, "Mist Dark", LIGHT).move(x, -X, 1.55).face("left"))
    sign = plaque(2.6, 2.1, 0.5, 0.16, "Teal", "Teal Light", 0.05)
    cone = prism([(-0.36, 0.05), (0.36, 0.05), (0.07, -0.85), (-0.07, -0.85)], 0.16, at=(0, -0.19, 0), color="Hair Blonde", bevel=0.03, edge="Hair Blonde Light")
    scoop = prism([(-0.5, 0.05), (-0.3, -0.05), (-0.12, 0.05), (0.08, -0.17), (0.28, 0.02), (0.5, 0.05), (0.5, 0.34), (0.24, 0.68), (-0.24, 0.68), (-0.5, 0.34)], 0.24,
                  at=(0, -0.2, 0), color="Cream Light", bevel=0.04, edge="Cream Light")
    p.add(Group(sign, cone, scoop).move(0, -X, 1.52).face("left"))

    # +X: the seller. Two doors, and drawers between them
    for x, way in ((-3.15, 1), (3.15, -1)):
        p.add(Group(plate(2.9, 2.5, 0.16, LIGHT, LIGHT, 0.05), handle(1.1).move(way * 1.1, -0.16, 0.3)).move(x, -X, 1.76).face("right"))
    for z in (0.9, 1.76, 2.62):
        p.add(Group(plate(3.1, 0.78, 0.16, LIGHT, LIGHT, 0.05), box((1.1, 0.16, 0.2), (0, -0.2, 0.12), "Stone", 0.04, "Stone Light")).move(0, -X, z).face("right"))

    # the ends: a scoop on its hook, and the vent of the cooling
    board = plaque(2.7, 2.1, 0.4, 0.12, "Teal", "Teal Light", 0.05)
    tool = Group(disc(0.46, -0.08, -0.32, "Stone", 10, 0.07, "Stone Light", x=-0.62), box((1.25, 0.18, 0.28), (0.42, -0.18, 0), "Clay", 0.05, "Clay Light"),
                 box((0.4, 0.14, 0.2), (-0.2, -0.17, 0), "Stone Dark")).rotate(y=-20)
    p.add(Group(board, tool).move(0, -Y, 1.8).face("front"))
    p.add(low_vent(2.6, 1.5, 0.26, "Teal", 4).move(0, -Y + 0.02, 1.7).face("back"))
    p.add(body)


def build(m):
    freezer_row(m.part(F))
    stacked_freezers(m.part(S))
    shelf(m.part(H))
    cool_boxes(m.part(B))
    counter(m.part(C))


run(MODEL, build)
