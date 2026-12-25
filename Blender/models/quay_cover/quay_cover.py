"""quay_cover: the cover of the Quay. A fish stall that is closed for the morning, and fish crates around a mooring bollard."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
import numpy as np
from mathutils import Vector
from oc import *

S, B = "fish_stall", "bollard_crates"
SUN = Vector((-0.4056, 0.4056, 0.8192))         # southeast, 55 degrees high, as in the game: +Y is south and -X is east


class Quay(Kit):
    """The kit, with a plain Quay around it for the pictures: floor, Sand wall in the east (-X) and Clay railing in the west (+X),
    in the sun of the game. Nothing of this is exported."""

    def examples(self, s):
        home = s.visible
        extra = [s._helper("oc_show_wall", [box((1, 150, 16), base=(-0.5, 0, 0), color="Sand")], (0, 0, 0)),
                 s._helper("oc_show_railing", [box((0.5, 150, 3), base=(0.25, 0, 0), color="Clay")], (0, 0, 0)),
                 s._helper("oc_show_floor", [box((14, 150, 0.3), base=(0, 0, -0.3), color="Sand Dark")], (0, 0, 0)),
                 s._helper("oc_show_end", [box((60, 1, 16), base=(0, 0.5, 0), color="Sand")], (0, 0, 0))]
        aim = s._aim

        def sunny(view):
            view = aim(view)
            s.sun.rotation_euler = SUN.to_track_quat("Z", "Y").to_euler()
            return view

        s._aim, s.visible = sunny, [*home, *extra]
        out, columns = super().examples(s)
        s.visible = home

        # the pixels of a 1080p screen from 60 studs, enlarged, in color and in gray
        made = []
        for name, at in ((S, (0, 0, 0)), (B, (-9, 0, 0)), ("show_wall", (-11, 0, 0)), ("show_railing", (3, 0, 0)), ("show_floor", (-4, 0, 0))):
            new = self.find([*home, *extra], name).copy()
            s.scene.collection.objects.link(new)
            new.location, new.hide_render = at, False
            made.append(new)
        for o in (*home, *extra):
            o.hide_render = True
        for way, label in ((-1, "north"), (1, "south")):
            s.show_dummy((-4.6, way * 1.5, 0))
            wide = s.eye((-4, way * 62, 4.5), (-4, 0, 4.5), 1650, 1080)
            far = wide[420:660, 641:1008].repeat(3, 0).repeat(3, 1)[:720, :1100]
            gray = (far @ np.array([0.2126, 0.7152, 0.0722])).round().astype(np.uint8)[..., None].repeat(3, 2)
            out += [(f"BOTH FROM 60 STUDS {label.upper()}, PIXELS OF A 1080P SCREEN, 3X", far), ("THE SAME, BLACK AND WHITE", gray)]
        s.show_dummy()
        for o in (*made, *extra):
            bpy.data.objects.remove(o)
        for o in home:
            o.hide_render = False
        s._aim = aim
        return out, columns


ALONG = [("show_wall", (-11, 0, 0), 0), ("show_railing", (3, 0, 0), 0), ("show_floor", (-4, 0, 0), 0)]       # around a stall at (0, 0)
BESIDE = [("show_wall", (-2, 0, 0), 0), ("show_railing", (12, 0, 0), 0), ("show_floor", (5, 0, 0), 0)]       # around crates at (0, 0)

MODEL = Model(
    name="quay_cover",
    kind="medium prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Cream", "Sage", "Mist", "Teal", "Stone", "Gunmetal"],
    request="Blender/requests/011-quay.md",
    kit=Quay([
        # tighter than asked on the sides of the edge that players look around
        Item(S, (-3, -4, 0, 3, 4, 8), 5000, dents=("front", "back", "left", "right"), top=0.25,
             out={"top": 0.25, "front": 0.1, "back": 0.1, "left": 0.25, "right": 0.1}),
        Item(B, (-2, -2, 0, 2, 2, 4), 1500, dents=("front", "back", "left"), top=0.1,
             out={"top": 0.1, "front": 0.1, "back": 0.1, "left": 0.1, "right": 0}, exact=("right",)),
    ], show=[
        Show("stall, customers (-X) and north (-Y), player beside it", [(S, (0, 0, 0), 0), *ALONG], eye=((-10, -11, 4.5), (-0.5, -0.5, 3.8)), player=(-1.2, -5, 0)),
        Show("stall, customers (-X) and south (+Y), player in front", [(S, (0, 0, 0), 0), *ALONG], eye=((-10, 11, 4.5), (-0.5, 0.5, 3.8)), player=(-4.2, 0.6, 0)),
        Show("stall, straight at the customers' side, 9 studs", [(S, (0, 0, 0), 0), *ALONG], eye=((-10.5, 0, 4.5), (0, 0, 4))),
        Show("stall, north side from 15 studs, player peeks", [(S, (0, 0, 0), 0), *ALONG], eye=((-3, -19, 4.5), (-0.8, 0, 4)), player=(-3.4, 4.8, 0)),
        Show("stall, south side from 15 studs, player peeks", [(S, (0, 0, 0), 0), *ALONG], eye=((-3, 19, 4.5), (-0.8, 0, 4)), player=(-3.4, -4.8, 0)),
        Show("stall from the west, over the railing", [(S, (0, 0, 0), 0), *ALONG], eye=((20, -9, 4.5), (0, 0, 4))),
        Show("crates, player beside them", [(B, (0, 0, 0), 0), *BESIDE], eye=((8, -7, 4.5), (0, -0.4, 2.2)), player=(0.2, -3.4, 0)),
        Show("crates, player behind them", [(B, (0, 0, 0), 0), *BESIDE], eye=((7, 9, 4.5), (0, 0, 2.2)), player=(0.4, -3.2, 0)),
        Show("crates, straight from 8 studs", [(B, (0, 0, 0), 0), *BESIDE], eye=((10, 0, 4.5), (0, 0, 2.4))),
        Show("crates, from the north, 15 studs", [(B, (0, 0, 0), 0), *BESIDE], eye=((4, -17, 4.5), (0.6, 0, 2.6)), player=(2.1, 2.9, 0)),
        Show("both, from the north", [(S, (0, 0, 0), 0), (B, (-9, 14, 0), 0), *ALONG], eye=((-3, -17, 4.5), (-3.5, 6, 3.4)), player=(-6, 3, 0)),
        Show("both, from the south", [(S, (0, 0, 0), 0), (B, (-9, 14, 0), 0), *ALONG], eye=((-2, 30, 4.5), (-4, 6, 3.2)), player=(-5.4, 9, 0)),
    ]),
    closeups=[
        Closeup("stall: boxes of fish", at=(-3, -1.2, 1.7), size=5.2, view=(-1, -0.25, 0.4), piece=S),
        Closeup("stall: awning", at=(-3, -2.2, 6.9), size=4.6, view=(-1, -0.5, 0.05), piece=S),
        Closeup("stall: face at -X", at=(-3, 0, 4), size=10, view=(-1, 0, 0), piece=S),
        Closeup("stall: face at -Y, north", at=(0, -4, 4), size=10, view=(0, -1, 0), piece=S),
        Closeup("stall: face at +Y, south", at=(0, 4, 4), size=10, view=(0, 1, 0), piece=S),
        Closeup("stall: face at +X, railing", at=(3, 0, 4), size=10, view=(1, 0, 0), piece=S),
        Closeup("stall: sign, north", at=(0, -4, 7), size=4.4, view=(-0.4, -1, 0), piece=S),
        Closeup("stall: boxes, north", at=(0, -4, 1.7), size=5.6, view=(-0.4, -1, 0.4), piece=S),
        Closeup("stall: corner that players look around", at=(-3, -4, 4), size=9.5, view=(-1, -0.9, 0.1), piece=S),
        Closeup("stall: top", at=(0, 0, 8), size=10.5, view=(-0.6, -1, 1.3), piece=S),
        Closeup("crates: bollard", at=(2, 0, 1.8), size=4.4, view=(1, -0.3, 0.2), piece=B),
        Closeup("crates: -Y side", at=(0, -2, 2), size=4.8, view=(0.3, -1, 0.15), piece=B),
        Closeup("crates: +Y side", at=(0, 2, 2), size=4.8, view=(0.3, 1, 0.15), piece=B),
        Closeup("crates: top", at=(0, 0, 4), size=5.8, view=(1, -0.6, 1.3), piece=B),
        Closeup("crates: wall side", at=(-2, 0, 2), size=5.6, view=(-1, -0.5, 0.4), piece=B),
    ],
    known_problems=[],
    notes=[
        "The pictures use a plain wall, floor and railing that are not part of the model, and the sun of the game.",
    ],
    rounds=6,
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


FISH = [(-0.5, -0.02), (-0.4, 0.22), (-0.16, 0.42), (0.1, 0.36), (0.31, 0.1), (0.5, 0.42), (0.43, 0), (0.5, -0.42), (0.31, -0.1), (0.1, -0.36), (-0.16, -0.42), (-0.4, -0.24)]


def fish(l, h, depth, color, light, eye="Gunmetal", bevel=0.05, gill=False):
    """A fish on a wall at y = 0, facing the front, its nose at -x. Its back lies 0.04 inside the wall."""
    body = prism([(x * l, z * h) for x, z in FISH], depth + 0.04, at=(0, (0.04 - depth) / 2, 0), color=color)
    if bevel:
        body.bevel(bevel, light, where=lambda p: p.y < 0.03 - depth)
    r = 0.055 * h + 0.03
    out = [body, cylinder(r, 0.07, (-0.33 * l, -depth - 0.005, 0.06 * h), eye, 6, axis="front")]
    if gill:
        out.append(prism([(x * l, z * h) for x, z in ((-0.235, 0.24), (-0.185, 0.24), (-0.14, 0), (-0.185, -0.24), (-0.235, -0.24), (-0.19, 0))],
                         0.07, at=(0, -depth, 0), color=light))
        out.append(prism([(x * l, z * h) for x, z in ((-0.06, 0.05), (0.13, 0.13), (0.16, -0.02), (0.1, -0.15))], 0.07, at=(0, -depth, 0), color=light))
    return Group(*out)


# --- the stall -------------------------------------------------------------------

FOOT, LOW, COUNTER, BELT = 0.42, 0.55, 2.68, 3.05       # heights: foot, lower recess, counter
CLOTH, RAIL = 6.7, 7.74                                 # the crease of the awning, and its top
POST = 0.5                                              # width of the corner posts
LIGHT = "Cream Light"


def fish_stall(p):
    HX, HY = 3.0, 4.0

    # 1. the big shape: one block with straight corners from the street to the top. Everything else lies inside its outline
    ring = lambda z, i=0: [(x, y, z) for x, y in octagon(2 * HX - 2 * i, 2 * HY - 2 * i, 0.16)]
    body = loft([ring(0), ring(FOOT), ring(7.88), ring(8.0, 0.12)], ["Sage Dark", LIGHT, LIGHT])

    sides = {"left": (HX, HY - POST), "right": (HX, HY - POST), "front": (HY, HX - POST), "back": (HY, HX - POST)}     # distance, half width
    for side, (d, w) in sides.items():
        body.cut(box((2 * w, 0.44, RAIL + 0.02 - BELT), (0, -d, (RAIL + 0.02 + BELT) / 2), "Cream").face(side))
        deep = {"left": 0.48, "front": 0.48, "back": 0.2, "right": 0.12}[side]
        body.cut(box((2 * w, 2 * deep, COUNTER - LOW), (0, -d, (COUNTER + LOW) / 2), "Cream").face(side))

    def leaf(x, w, d, z1=6.3):
        """A closed shutter, one large light plane."""
        h = z1 - BELT - 0.05
        s = box((w, 0.2, h), (x, -d + 0.25, BELT + 0.05 + h / 2), LIGHT, 0.04, LIGHT)
        return s.cut(stamp(w - 0.7, 2.3, 0.3, 0.05, "Cream", LIGHT, 0.04).move(x, -d + 0.15, 4.6))

    def awning(w, d, n):
        """Folded down flat: a cloth that slopes a little, its bar, and the flaps below."""
        step = 2 * w / n
        tones = ["Sage" if i % 2 == 0 else LIGHT for i in range(n)]
        profile = [(-d + 0.4, RAIL), (-d + 0.24, RAIL), (-d + 0.09, CLOTH), (-d + 0.4, CLOTH)]
        cloth = loft([[(-w + 0.02 + (2 * w - 0.04) * i / n, y, z) for y, z in profile] for i in range(n + 1)], tones)
        bar = cylinder(0.12, 2 * w - 0.12, (0, -d + 0.13, CLOTH - 0.03), "Stone", 6, axis="X")
        flap = [(-step / 2 + 0.03, 0.5), (step / 2 - 0.03, 0.5), (step / 2 - 0.03, 0.17), (step / 2 - 0.22, 0), (-step / 2 + 0.22, 0), (-step / 2 + 0.03, 0.17)]
        flaps = [prism(flap, 0.12, at=(-w + step * (i + 0.5), -d + 0.13, 6.16), color=c if c == "Sage" else "Cream") for i, c in enumerate(tones)]
        return Group(cloth, bar, *flaps)

    def tub(x, w, d, tones, turn):
        """A box of fish, tilted toward the customer: ice, and three large fish on it."""
        y0, y1, z0, z1 = -d + 0.1, -d + 0.42, 1.0, COUNTER - 0.1
        ice = prism([(-d + 0.55, 0.6), (y0, 0.6), (y0, z0), (y1, z1), (-d + 0.55, z1)], w - 0.1, axis="X", at=(x, 0, 0), color="Mist Light")
        front = box((w, 0.2, 0.66), (x, -d + 0.1, 0.55 + 0.33), "Mist", 0.04, "Mist Light")
        grip = plaque(0.62, 0.2, 0.08, 0.02, "Mist Dark", "Mist Dark", 0).move(x, -d, 0.9)
        lean = math.degrees(math.atan2(y1 - y0, z1 - z0))
        out = [ice, front, grip]
        for i, c in enumerate(tones):
            f = fish(1.42, 0.62, 0.1, c, f"{c.split()[0]} Light" if c != "Mist Dark" else "Mist", bevel=0.04).rotate(y=turn)
            out.append(f.rotate(x=-lean).move(x + (i - 1) * 0.56, (y0 + y1) / 2 + (0.0 if i == 1 else 0.04), 1.86))
        return Group(*out)

    # -X: the customers' side. Two shutters with a lock, a counter, and three boxes of fish below it
    d, w = sides["left"]
    counter = box((2 * w, 0.3, 0.3), (0, -d + 0.13, 2.85), "Sage", 0.06, "Sage Light")
    lock = Group(box((0.95, 0.14, 0.24), (0, -d + 0.1, 3.3), "Stone", 0.04, "Stone Light"), box((0.36, 0.14, 0.4), (0, -d + 0.03, 3.16), "Gunmetal Light", 0.05))
    tubs = [tub(x, 2.24, d, t, 58) for x, t in ((-2.33, ("Teal", "Mist Dark", "Teal")), (0, ("Mist Dark", "Teal", "Teal Dark")), (2.33, ("Teal Dark", "Teal", "Mist Dark")))]
    p.add(Group(counter, leaf(-1.75, 3.44, d), leaf(1.75, 3.44, d), awning(w, d, 7), lock, *tubs).face("left"))

    # -Y, north: the sign with the fish hangs high. Below: a box of fish and a stack of closed crates
    d, w = sides["front"]
    sign = plaque(2.9, 1.66, 0.36, 0.14, "Mist Light", "Mist", 0.05).move(0, -d + 0.12, 6.92)
    mark = fish(2.5, 1.06, 0.06, "Teal Dark", "Teal", bevel=0, gill=True).move(0, -d, 6.92)
    crates = []
    for i, c in enumerate(("Mist", "Mist Light", "Mist")):
        z = 0.55 + 0.69 * i
        crates.append(box((2.4, 0.5, 0.67), (1.25, -d + 0.27, z + 0.335), c, 0.05, "Mist Light").panel("front", 0.14, 0.06, side="Mist Dark"))
        crates.append(plaque(0.7, 0.2, 0.08, 0.02, "Mist Dark", "Mist Dark", 0).move(1.25, -d + 0.08, z + 0.34))
    p.add(Group(leaf(0, 4.96, d), awning(w, d, 7), sign, mark, tub(-1.25, 2.4, d, ("Teal", "Mist Dark", "Teal Dark"), 58), *crates))

    # +Y, south: the large painted fish is below
    d, w = sides["back"]
    board = plaque(4.7, 1.96, 0.36, 0.1, "Mist Light", "Mist", 0.05).move(0, -d + 0.2, 1.62)
    big = fish(4.0, 1.5, 0.07, "Teal Dark", "Teal", bevel=0, gill=True).move(0, -d + 0.1, 1.62)
    p.add(Group(leaf(0, 4.96, d), awning(w, d, 5), board, big).face("back"))

    # +X: against the railing. No awning, but a cooler with vents, and a fish for who looks over the water
    d, w = sides["right"]
    band = box((2 * w, 0.24, 1.42), (0, -d + 0.14, 7.0), "Sage", 0.05, "Sage Light")
    vent = louvers(1.5, 0.94, 0.2, 3, "Stone", "Stone Dark", 0.12, 0.04).move(0, -d + 0.05, 7.0)
    white = fish(3.0, 1.06, 0.09, LIGHT, "Cream", eye="Sage Dark", bevel=0, gill=True).move(0, -d + 0.02, 7.0)
    p.add(Group(leaf(-1.75, 3.44, d), leaf(1.75, 3.44, d), band, white, vent.copy().move(-2.6), vent.move(2.6)).face("right"))

    p.add(body)
    # the roof: a flat lid
    p.add(box((4.9, 6.9, 0.2), (0, 0, 8.0), "Cream", 0.06, LIGHT))
    p.add(box((4.9 - 0.8, 0.5, 0.1), (0, 0, 8.12), "Sage", 0.03, "Sage Light").move(0, -2).array(3, (0, 2, 0)))


# --- the crates ------------------------------------------------------------------

def bollard_crates(p):
    NICHE, DEEP = 1.02, 1.52                # half width of the niche with the bollard, and where its back lies
    TOP, H = 3.0, 1.0                       # the upper layer lies over the bollard. Height of a crate
    SINK = 0.1                              # how deep the sides lie between the corners and the rim

    # what lies behind and between the crates. At -X everything ends flat against the wall
    p.add(box((3.46, 2.4, 3.9), (DEEP - 1.73, 0, 1.96), "Mist Dark"))
    p.add(box((0.1, 3.96, 3.95), (-1.95, 0, 2.005), "Mist"))

    def crate(x0, y0, z0, x1, y1, color, faces, ribs=(), holes=(), end=0.6):
        """A flat fish crate: corners and a thick rim that lie in one line, sunk sides with ribs, and closed handholds.
        The ribs and holes count along the long side, seen from there."""
        z1, tone = z0 + H, color.split()[0]
        s = box((x1 - x0, y1 - y0, H), ((x0 + x1) / 2, (y0 + y1) / 2, z0 + H / 2), color)
        s.bevel(0.06, f"{tone} Light", where=lambda q: q.x > -1.95 and q.z > 0.01 and (abs(q.y) > 1.99 or q.x > 1.99))
        # the seams between the layers are dark, because this stands in the shade, where no shadow draws them
        s.paint(f"{tone} Dark", lambda _, n: -0.95 < n.z < -0.5)
        low, high = z0 + 0.13, z1 - 0.27
        def grip(x, w, side):
            tool = prism(octagon(w, 0.3, 0.13), 0.24, at=(x, -2, z0 + 0.6), color=f"{tone} Dark")
            s.cut(tool.face(side))

        for side in faces:
            if side == "right":
                grip((y0 + y1) / 2, end, side)
                continue
            for x in holes:
                grip(x, 0.8, side)
            if ribs:
                a, b = (x0, x1) if side == "front" else (-x1, -x0)
                s.cut(box((b - a - 0.4, 2 * SINK, high - low), ((a + b) / 2, -2, (low + high) / 2), "Mist" if tone == "Mist" else color).face(side))
                for x in ribs:
                    p.add(box((0.16, 0.12, high - low + 0.06), (x, SINK - 2.0, (low + high) / 2), f"{tone} Light").face(side))
        p.add(s)
        return s

    LIGHT_, long = "Mist Light", (-1.2, -0.4, 0.4, 1.2)
    F, K = ("front", "right"), ("back", "right")
    # long crates show ribs, and crates that stand the other way show the handhold in their short end
    # -Y, seen from the north. x counts to the west, so to the right
    crate(-1.96, -2, 0, 0.04, -NICHE, LIGHT_, ("front",), holes=(-0.93,))
    crate(0.06, -2, 0, 2, -NICHE, LIGHT_, F, holes=(1.03,))
    crate(-1.96, -2, 1, 2, -NICHE, "Teal", F, long)
    # the third one is open: fish on ice behind a low edge
    s = crate(-1.96, -2, 2, 2, -NICHE, LIGHT_, ("right",))
    s.cut(box((3.4, 0.9, 0.66), (0.05, -2, 2.47), "Mist Dark"))
    p.add(prism([(-1.86, 2.1), (-1.86, 2.2), (-1.66, 2.68), (-1.5, 2.68), (-1.5, 2.1)], 3.3, axis="X", at=(0.05, 0, 0), color="Mist Light"))
    for x, c in ((-0.77, "Teal Dark"), (0.87, "Teal")):
        p.add(fish(1.52, 0.6, 0.09, c, c, bevel=0).rotate(x=-22.6).move(x, -1.77, 2.45))
    # +Y, seen from the south
    crate(-1.96, NICHE, 0, 2, 2, LIGHT_, K, long)
    crate(-1.96, NICHE, 1, 0.04, 2, "Teal", ("back",), holes=(0.93,))
    crate(0.06, NICHE, 1, 2, 2, LIGHT_, K, holes=(-1.03,))
    crate(-1.96, NICHE, 2, 2, 2, LIGHT_, K, (-1.35, -0.8, 0.8, 1.35))
    p.add(fish(1.35, 0.56, 0.05, "Teal Dark", "Teal Dark", bevel=0).move(0, SINK - 2, 2.43).face("back"))
    # the upper layer: two crates with flat lids
    for y0, y1, faces in ((-2, -0.02, F), (0.02, 2, K)):
        crate(-1.96, y0, TOP, 2, y1, LIGHT_, faces, (-0.8, 0, 0.8), end=0.9).panel("top", 0.2, 0.07, side="Mist Dark")

    # the seams between two crates next to each other are closed just behind the surface
    for size, at in (((0.2, 0.8, 0.8), (0.05, -1.53, 0.5)), ((0.2, 0.8, 0.8), (0.05, 1.53, 1.5)), ((1.0, 0.2, 0.83), (1.43, 0, 3.515))):
        p.add(box(size, at, "Mist Dark"))

    # the bollard, with a mooring rope around it. Its rear lies behind the crates, so it is left out
    iron, rope = "Gunmetal", "Stone Light"
    p.add(lathe([(1.0, 0), (1.0, 0.28), (0.72, 0.46), (0.7, 0.84), (0.9, 0.93), (0.9, 1.1), (0.77, 1.17), (0.9, 1.24), (0.9, 1.41), (0.7, 1.5),
                 (0.68, 1.75), (0.98, 2.14), (0.98, 2.5), (0.6, 2.84)], 10, at=(1.0, 0, 0),
                colors=["Stone", "Stone Light", iron, rope, rope, rope, rope, rope, rope, iron, iron, iron, "Gunmetal Light"])
          .cut(box((2, 3, 4), (0.4, 0, 1.5), "Mist Dark")))

def build(m):
    fish_stall(m.part(S))
    bollard_crates(m.part(B))


run(MODEL, build)
