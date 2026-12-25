"""cold_hall_machine: a big ice machine built from cooling parts, with a giant ice cream cone on top that melts onto it a little."""
import math
import os
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from mathutils import Vector

from oc import *
from oc.body import loft
from oc.kit import Item, Kit, Show

TOP = 14                                         # the cone stands here
BOTH = [("machine", (0, 0, 0), 0), ("cone", (0, 0, TOP), 0)]
HALF = {"front": 6, "back": 6, "left": 5, "right": 5}   # from the middle to each side of the box

OPENINGS = (("B1", (19, 22, 4.5), 45), ("B2", (27, -1, 4.5), 45), ("B3", (27, -17, 4.5), 45), ("100 studs, south-west", (70, 71, 4.5), 20))


class Landmark(Kit):
    """A kit that also shows its black outline from the eyes of a player at the openings of the hall."""

    def examples(self, s):
        out, columns = super().examples(s)
        for label, eye, fov in OPENINGS:
            aim = (0, 0, TOP + 7 if fov > 30 else 17)
            out.append((f"FROM {label.upper()}, zoomed in", s.eye(eye, aim, 1100, 720, fov)))
            s.floor.hide_render = True
            layer = bpy.context.view_layer
            layer.material_override = s.black
            out.append((f"FROM {label.upper()}, black outline", s._render(1100, 720, (255, 255, 255))))
            layer.material_override = None
        return out, columns


MODEL = Model(
    name="cold_hall_machine",
    kind="landmark",
    size=None,
    max_triangles=0,
    colors=["Cream", "Mist", "Teal", "Stone", "Gunmetal", "Clay", "Hair Blonde", "Skin Tan"],
    request="Blender/requests/010-cold-hall.md",
    origin="custom",
    kit=Landmark([
        Item("machine", (-5, -6, 0, 5, 6, 14), 7500, dents=("front", "back", "left", "right"), top=0.25),
        Item("cone", (-5, -5, 0, 5, 5, 20), 4500, at=(0, 0, TOP), out=0),
    ], together=True, show=[
        Show("hatch side (-Y, north), as a player sees it", BOTH, player=(-2.6, -8.5, 0), eye=((-7, -27, 4.5), (0, 0, 14))),
        Show("compressor side (+X, west), as a player sees it", BOTH, player=(7.5, 2.6, 0), eye=((27, -7, 4.5), (0, 0, 14))),
        Show("pipe side (+Y, south), as a player sees it", BOTH, player=(2.4, 8.5, 0), eye=((7, 27, 4.5), (0, 0, 14))),
        Show("fan side (-X, east), as a player sees it", BOTH, player=(-7.5, -2.6, 0), eye=((-27, 7, 4.5), (0, 0, 14))),
        Show("from below, toward the cone", BOTH, player=(-3, -8.5, 0), eye=((-9, -14, 4.5), (0, 0, 21))),
        Show("from below, the other corner", BOTH, player=(3, 8.5, 0), eye=((10, 13, 4.5), (0, 0, 21))),
        Show("from 60 studs, hatch and fan side", BOTH, player=(-7, -8, 0), eye=((-37, -47, 4.5), (0, 0, 14))),
        Show("from 60 studs, compressor and pipe side", BOTH, player=(7, 8, 0), eye=((37, 47, 4.5), (0, 0, 14))),
    ]),
    closeups=[
        Closeup("ice hatch", at=(0, -6, 9.9), size=9, view=(-0.4, -1, 0.05)),
        Closeup("foot of the hatch side", at=(-2.6, -6, 2.3), size=6.5, view=(-0.5, -1, 0.3)),
        Closeup("compressor", at=(5, 0, 10.6), size=10, view=(1, -0.4, 0.1)),
        Closeup("gauges and fins", at=(5, -1, 4.4), size=9, view=(1, 0.4, 0.15)),
        Closeup("cooling coil", at=(0, 6, 10), size=9, view=(0.4, 1, 0.05)),
        Closeup("frosted caps", at=(0, 6, 3.4), size=8, view=(-0.4, 1, 0.2)),
        Closeup("fans", at=(-5, 0, 10.6), size=10, view=(-1, -0.4, 0.05)),
        Closeup("thermometer strip", at=(-5, 0, 6), size=9, view=(-1, 0.4, 0.15)),
        Closeup("holder of the cone", at=(0, 0, 17), size=11, view=(-0.7, -1, 0.2)),
        Closeup("scoops and drips", at=(0, 0, 25), size=14, view=(-0.5, -1, -0.15)),
        Closeup("wafer on top", at=(0, 0, 31), size=8, view=(-0.2, -1, 0.1)),
    ],
    known_problems=[
        "From the openings B1, B2 and B3 players look up at the rim at more than 30 degrees. The black outline has the V, two corners at the rim and separate balls, but the near side of the rim hides the foot of the scoops, and the ribs make small dents in the sides of the V. B1 is the weakest of the three: there the blade wafer partly runs into the highest scoop.",
    ],
    notes=[
        "The cone and its collar have eight sides on purpose, turned so that corners stand at the left and right edge as seen from B1, B2 and B3. A round rim turned into a ball in the outline from below. The last sheet of examples shows those outlines.",
        "The two meshes stand on each other: `cold_hall_machine_cone` has its origin in the middle of its underside, 14 studs above that of `cold_hall_machine_machine`.",
        "The sides, without rotation: -Y (north) the ice hatch, +X (west) the compressor, +Y (south) the cooling coil, -X (east) the two fans, which stand still.",
        "The scoops are Cream Light, Cream Dark and Skin Tan Dark. Clay Light, named in the request, looked pink next to the waffle, and plain Skin Tan looked orange. Each color is one word in `scoops` in the script.",
    ],
    rounds=9,
)


def octagon(hx, hy, cut):
    """The corner points of a rectangle with cut corners, from above."""
    return [(-hx + cut, -hy), (hx - cut, -hy), (hx, -hy + cut), (hx, hy - cut), (hx - cut, hy), (-hx + cut, hy), (-hx, hy - cut), (-hx, -hy + cut)]


def cut_rect(w, h, cut):
    return octagon(w / 2, h / 2, cut)


def slab(hx, hy, cut, low, high, color, bevel=0.0, edge=None, where=None):
    s = prism(octagon(hx, hy, cut), high - low, "Z", at=(0, 0, (low + high) / 2), color=color)
    return s.bevel(bevel, edge, where=where) if bevel else s


# Everything on a side is built facing the front, with y = 0 on the side of the collision box: below 0 sticks out, above 0 lies deeper.

def plate(w, h, cut, x, z, back, front, color, bevel=0.0, edge=None):
    s = prism(cut_rect(w, h, cut), back - front, "Y", at=(x, (front + back) / 2, z), color=color)
    return s.bevel(bevel, edge, where=lambda p: p.y < front + 0.01) if bevel else s


def vent(w, h, count, x, y, z, color="Stone"):
    """A shallow vent, as on wall_doorway and bakery_oven. y: the wall behind it."""
    rim, depth = 0.17, 0.2
    frame = box((w, depth, h), (0, -depth / 2, 0), color, 0.03, color + " Light")
    frame.panel("front", rim, 0.13, "Stone Dark", "Stone Dark")
    step = (h - 2 * rim) / count
    tall = step * 0.6
    slat = prism([(-0.03, 0), (-0.17, 0), (-0.1, tall), (-0.03, tall)], w - 2 * rim + 0.06, axis="X", color=color + " Light")
    slat.move(0, 0, -h / 2 + rim + (step - tall) / 2)
    return Group(frame, slat.array(count, (0, 0, step))).move(x, y, z)


def hoop(r, inner, back, front, color, edge, sides=12, cut=0.07):
    """A ring that stands on a side, with one cut edge at the front and a plain back."""
    return lathe([(inner, -back), (r, -back), (r, -front - cut), (r - cut, -front), (inner, -front)], sides, axis="front", ring=True,
                 colors=[color, color, edge, color, color])


def gauge(r, x, z, turn, back=0.2):
    """A round dial with a needle."""
    items = [hoop(r, r * 0.78, back, back - 0.36, "Stone", "Stone Light", 10),
             cylinder(r * 0.84, 0.17, (0, back - 0.115, 0), "Cream Light", 10, axis="front")]
    items += [box((0.09, 0.08, r * 0.2), (0, back - 0.22, r * 0.6), "Stone Dark").spin(-90 + 60 * k, "Y") for k in range(4)]
    items.append(box((0.12, 0.09, r * 0.75), (0, back - 0.235, r * 0.2), "Gunmetal").spin(turn, "Y"))
    return Group(*items).move(x, 0, z)


def frost(w, x, y, z, k=1.0):
    """A lump of frost around a pipe that runs along X."""
    n = w / 2
    return lathe([(0.2 * k, -n), (0.385 * k, -n * 0.75), (0.34 * k, -n * 0.1), (0.39 * k, n * 0.5), (0.22 * k, n)], 8, "Cream Light", axis="X").move(x, y, z)


def scoop(at, r, tall, skirt, color, lip, seed, sides=20):
    """A ball of ice cream on the ragged edge that a spoon leaves. at: height of its widest part. skirt: (radius, height of its lower edge)."""
    rng = random.Random(seed)
    s, low = skirt
    wave = [0.03 * math.sin(3 * 2 * math.pi * i / sides + seed) + rng.uniform(-0.02, 0.02) for i in range(sides)]
    hang = [rng.uniform(-0.13, 0.13) for _ in range(sides)]

    def ring(radius, z, ragged, uneven=0.0):
        out = []
        for i in range(sides):
            a = 2 * math.pi * (i + 0.5) / sides
            k = radius * (1 + wave[i] * ragged + rng.uniform(-uneven, uneven))
            out.append(Vector((k * math.cos(a), k * math.sin(a), z + hang[i] * ragged)))
        return out

    rings = [ring(s * 0.6, low + 0.2, 0), ring(s * 0.9, low, 1), ring(s, low + 0.3, 1), ring(s * 0.96, low + 0.62, 1)]
    start = math.degrees(math.asin((low + 0.8 - at) / tall))
    rings += [ring(r * math.cos(math.radians(t)), at + tall * math.sin(math.radians(t)), 0, 0.008) for t in (start + (85 - start) * k / 7 for k in range(8))]
    return loft(rings, lambda band, side: lip if band < 3 else color)


def clip(poly, shape):
    """The part of a polygon inside a convex shape, both counterclockwise."""
    for a, b in zip(shape, shape[1:] + shape[:1]):
        side = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
        out = []
        for p, q in zip(poly, poly[1:] + poly[:1]):
            sp, sq = side(p), side(q)
            if sp >= 0:
                out.append(p)
            if (sp > 0) != (sq > 0) and abs(sp - sq) > 1e-9:
                t = sp / (sp - sq)
                out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
        poly = out
        if len(poly) < 3:
            return []
    return poly


def build(m):
    build_machine(m.part("machine"))
    build_cone(m.part("cone"))


def build_machine(machine):
    # --- measurements ---
    wall, face = 0.15, 0.0                       # how deep the wall lies behind the box, and the panels on it
    foot_h, belt_low, belt_high, head_top = 1.0, 7.9, 8.45, 13.25
    wide = {"front": 7.9, "back": 7.9, "left": 9.9, "right": 9.9}   # between the corner posts
    calm_low, calm_high = 2.95, 6.2              # large, light and flat, because heads appear there
    mid = 10.85                                  # middle of the upper part

    def on(side, *items):
        for item in items:
            machine.add(item.move(0, -HALF[side], 0).face(side))

    # --- 1. big shapes: foot, cabinet, corner posts, lid ---
    machine.add(slab(5.15, 6.15, 0.75, 0, foot_h, "Stone", 0.13, "Stone Light", where=lambda p: p.z > 0.9))
    body = slab(5 - wall, 6 - wall, 0.3, foot_h - 0.1, head_top, "Mist Light")
    bays = {"front": (6.7, 6.5, 12.95, 0.8), "right": (9.2, 8.85, 12.85, 1.7), "back": (7.4, 8.8, 12.9, 0.95), "left": (9.1, 8.85, 12.85, 1.0)}
    for side, (w, z0, z1, deep) in bays.items():
        color = {"front": "Stone Dark", "right": "Gunmetal", "back": "Stone Dark", "left": "Gunmetal"}[side]
        tool = prism(cut_rect(w, z1 - z0, 0.9 if side == "front" else 0.3), deep + 1, "Y", at=(0, (deep - 1) / 2, (z0 + z1) / 2), color=color)
        body = body.cut(tool.move(0, -HALF[side], 0).face(side))
    machine.add(body)
    x0, x1, y0, y1, c = 4.0, 5.12, 5.0, 6.12, 0.65
    post = prism([(x0, -y1), (x1 - c, -y1), (x1, -y1 + c), (x1, -y0), (x0, -y0)], head_top - foot_h + 0.1, "Z",
                 at=(0, 0, (head_top + foot_h) / 2), color="Cream Light")
    post.paint("Cream", lambda p, n: n.x > 0.5 and n.y < -0.5)
    posts = post.mirrored("X")
    machine.add(posts, posts.copy().mirror("Y"))
    machine.add(slab(4.98, 5.98, 0.7, 13.15, 13.55, "Teal Dark"))
    machine.add(slab(5.2, 6.2, 0.7, 13.46, TOP, "Mist", 0.13, "Mist Light"))
    for side in HALF:
        for x in (-1, 1):
            on(side, bolt((x * (wide[side] / 2 + 0.38), -0.12, 1.45), r=0.17, h=0.08, top="Stone Light"))
        if side != "front":                      # the hatch stands in its place there
            on(side, box((wide[side] + 0.2, 0.4, belt_high - belt_low), (0, 0.14, (belt_low + belt_high) / 2), "Teal Dark", 0.08, "Teal"))

    def calm(side, count):
        w = (wide[side] - 0.3 - 0.2 * (count - 1)) / count
        for k in range(count):
            x = (k - (count - 1) / 2) * (w + 0.2)
            on(side, plate(w, calm_high - calm_low, 0.35, x, (calm_low + calm_high) / 2, wall + 0.05, face, "Cream Light", 0.06))

    calm("front", 1)
    calm("right", 1)
    calm("back", 1)
    calm("left", 2)

    # --- 2. the front (-Y): the ice hatch ---
    hz = 9.72
    frame = prism(cut_rect(7.5, 6.6, 0.9), 0.75, "Y", color="Teal").cut(prism(cut_rect(6.2, 5.3, 0.7), 2, "Y", color="Teal Dark"))
    on("front", frame.bevel(0.1, "Teal Light", where=lambda p: p.y < -0.3).move(0, 0.275, hz))
    on("front", plate(6.5, 5.6, 0.7, 0, hz, 0.85, 0.42, "Stone Dark"))
    on("front", plate(5.85, 4.95, 0.65, 0, hz, 0.6, 0.2, "Mist Light", 0.1))
    on("front", plate(4.5, 3.9, 0.5, -0.05, hz, 0.3, 0.06, "Cream Light", 0.08))
    r = 1.45                                     # a big ice cube
    six = [(r * math.cos(math.radians(30 + 60 * k)), r * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    for a, color in ((0, "Mist Light"), (2, "Teal"), (4, "Teal Dark")):
        rhomb = [(0, 0), six[a], six[a + 1], six[(a + 2) % 6]]
        cx, cz = (sum(p[k] for p in rhomb) / 4 for k in (0, 1))
        rhomb = [(cx + (x - cx) * 0.92, cz + (z - cz) * 0.92) for x, z in rhomb]
        on("front", prism(rhomb, 0.2, "Y", at=(-0.05, 0.04, hz), color=color).bevel(0.05, None, where=lambda p: p.y < 0))
    for z in (hz - 1.6, hz + 1.6):               # hinges
        on("front", box((1.35, 0.5, 0.62), (-2.75, 0.06, z), "Stone", 0.07, "Stone Light"),
           cylinder(0.22, 0.86, (-3.1, 0.0, z), "Gunmetal", 8))
    on("front", cylinder(0.19, 2.7, (2.72, -0.02, hz), "Gunmetal", 8, bevel=0.05, edge="Gunmetal Light"))   # the long latch
    for z in (hz - 0.85, hz + 0.85):
        on("front", box((0.85, 0.42, 0.42), (2.72, 0.06, z), "Stone", 0.06, "Stone Light"))
    on("front", vent(6.0, 1.35, 3, 0, wall, 2.0))
    # the ice cream that dripped from the lowest scoop, over the edge of the lid
    melt = [(-1.75, 14.2), (-1.9, 13.75), (-1.85, 12.75), (-1.62, 12.45), (-1.35, 12.45), (-1.12, 12.75), (-1.0, 13.3), (-0.75, 13.42), (-0.5, 13.3),
            (-0.4, 11.95), (-0.15, 11.6), (0.2, 11.6), (0.45, 11.95), (0.5, 13.2), (0.7, 13.36), (0.95, 13.25), (1.05, 13.0), (1.25, 12.85),
            (1.5, 12.95), (1.62, 13.25), (1.65, 13.8), (1.5, 14.2)]
    on("front", prism(melt[::-1], 0.65, "Y", at=(-1.2, 0.1, 0), color="Cream Light").bevel(0.08, None, where=lambda p: p.y < -0.2))
    pool = [(-1.75, 0.3), (1.5, 0.3), (1.75, 0.85), (1.2, 1.4), (0.3, 1.25), (-0.5, 1.65), (-1.5, 1.35), (-2.0, 0.8)]
    on("front", prism(pool, 0.4, "Z", at=(-1.2, 0, 14.0), color="Cream Light").bevel(0.08, None, where=lambda p: p.z > 14.1))

    # --- 3. its left side (+X): the compressor in its bay, gauges, a heat sink ---
    y, floor = 0.98, 8.85                        # the axis of the machinery, and the floor of the bay
    axis = floor + 1.45
    on("right", box((9.3, 1.4, 0.35), (0, 0.92, floor + 0.12), "Stone", 0.07, "Stone Light"))
    # the motor with its ribs
    on("right", cylinder(0.88, 2.9, (-2.75, y, axis), "Teal", 10, axis="X", bevel=0.12, edge="Teal Light"))
    on("right", *(cylinder(1.12, 0.2, (-3.65 + 0.6 * k, y, axis), "Teal Dark", 10, axis="X") for k in range(4)))
    for x in (-3.55, -1.95):
        on("right", box((0.5, 1.1, 0.8), (x, y, floor + 0.55), "Stone Dark"))
    on("right", box((0.95, 0.5, 0.6), (-2.75, 0.45, axis + 1.05), "Stone", 0.07, "Stone Light"))
    on("right", cylinder(0.3, 1.8, (-0.6, y, axis), "Stone Light", 8, axis="X"),
       cylinder(0.62, 0.42, (-0.62, y, axis), "Stone", 8, axis="X"))
    # the compressor block with two finned cylinders
    on("right", box((4.0, 1.3, 1.65), (2.25, y - 0.1, floor + 1.05), "Mist", 0.12, "Mist Light"))
    on("right", plate(2.9, 0.9, 0.2, 2.25, floor + 1.1, 0.4, 0.16, "Mist Light", 0.05))
    for x in (1.25, 3.25):
        on("right", cylinder(0.5, 1.6, (x, y - 0.05, floor + 2.5), "Stone Dark", 8))
        on("right", *(box((1.55, 1.3, 0.17), (x, y - 0.1, floor + 2.12 + 0.34 * k), "Stone Light") for k in range(4)))
        on("right", box((1.3, 1.15, 0.42), (x, y - 0.1, floor + 3.42), "Teal Dark", 0.08, "Teal"))
    pz = floor + 3.46                            # the pipe that takes the cold away
    on("right", pipe([(0.8, y - 0.1, pz), (-4.7, y - 0.1, pz)], 0.23, "Clay", 8), frost(1.7, -1.3, y - 0.1, pz, 0.8))
    on("right", pipe([(1.8, y - 0.1, pz), (2.7, y - 0.1, pz)], 0.23, "Clay", 8))
    # around the bay
    bay = prism(cut_rect(9.9, 4.6, 0.35), 0.3, "Y", color="Cream Light").cut(prism(cut_rect(9.0, 3.9, 0.5), 2, "Y", color="Mist Dark"))
    on("right", bay.bevel(0.07, None, where=lambda p: p.y < -0.1).move(0, 0.12, mid))
    on("right", gauge(0.66, -3.75, 7.05, -40), gauge(0.66, -2.15, 7.05, 25))
    on("right", plate(3.9, 1.0, 0.2, 2.4, 7.05, wall + 0.05, 0.0, "Mist", 0.05, "Mist Light"))
    for k in range(3):                           # switches
        on("right", box((0.5, 0.24, 0.62), (1.2 + 1.2 * k, -0.02, 7.05), "Teal Dark" if k < 2 else "Clay", 0.06, "Teal" if k < 2 else "Clay Light"))
    on("right", box((9.3, 0.3, 1.6), (0, 0.2, 2.0), "Stone Dark"))
    on("right", *(box((0.27, 0.45, 1.66), (-4.4 + 0.55 * k, 0.09, 2.0), "Stone Light") for k in range(17)))

    # --- 4. the back (+Y): the cooling coil with frost ---
    r, x, bend, pitch, top = 0.3, 2.95, 0.32, 1.0, 12.35
    on("back", *(box((0.16, 0.8, 4.2), (-2.4 + 0.8 * k, 0.6, mid), "Mist") for k in range(7)))
    points, way = [(-3.9, 0.1, top)], 1
    for k in range(3):
        z = top - pitch * k
        points += [(way * (x - bend), 0.1, z), (way * x, 0.1, z - bend), (way * x, 0.1, z - pitch + bend), (way * (x - bend), 0.1, z - pitch)]
        way = -way
    z = top - 3 * pitch
    points += [(way * (x - bend), 0.1, z), (way * x, 0.1, z - bend), (way * x, 0.1, 6.7)]
    on("back", pipe(points, r, "Clay", 8))
    low = way * x                                # where it comes down
    bay = prism(cut_rect(7.9, 4.6, 0.35), 0.3, "Y", color="Cream Light").cut(prism(cut_rect(7.1, 3.95, 0.5), 2, "Y", color="Mist Dark"))
    on("back", bay.bevel(0.07, None, where=lambda p: p.y < -0.1).move(0, 0.2, mid))
    rng = random.Random(4)
    for px, pz, w in ((-1.2, top, 1.5), (1.55, top - 1, 1.1), (0.1, top - 2, 1.7), (-1.75, top - 2, 1.0), (1.1, top - 3, 1.5)):
        on("back", frost(w, px, 0.12, pz))
        for q in (-0.4, 0.35):             # icicles
            h = rng.uniform(0.35, 0.62)
            on("back", lathe([(0.03, -h - 0.25), (0.15, -0.25), (0.13, 0)], 5, "Cream Light").move(px + q * w * 0.8, 0.05, pz - 0.08))
    on("back", cylinder(0.42, 0.32, (low, 0.1, 8.18), "Stone", 8, bevel=0.05, edge="Stone Light").scale(1, 0.78, 1, around=(low, 0.1, 0)))
    on("back", box((1.15, 0.46, 0.95), (low, 0.03, 6.85), "Stone", 0.09, "Stone Light"))
    on("back", pipe([(low, 0.08, 6.85), (1.1, 0.08, 6.85)], 0.24, "Clay", 8), box((0.4, 0.44, 0.8), (1.0, 0.12, 6.85), "Stone", 0.06, "Stone Light"))
    wheel = Group(hoop(0.6, 0.41, 0.085, -0.085, "Teal Dark", "Teal", 10, 0.05), box((1.0, 0.11, 0.17), color="Teal Dark"),
                  box((0.17, 0.1, 1.0), color="Teal Dark"), cylinder(0.17, 0.22, (0, 0.03, 0), "Stone", 6, axis="front"))
    on("back", wheel.spin(20, "Y").move((low + 1.0) / 2 - 0.1, -0.13, 6.85))
    on("back", gauge(0.66, 2.75, 7.05, -75))
    snow = [(0.76, 0), (0.7, 0.4), (0.42, 0.72), (0, 0.84), (-0.42, 0.72), (-0.7, 0.4), (-0.76, 0), (-0.6, -0.14), (-0.48, 0.22), (-0.25, 0.46),
            (-0.1, 0.2), (0.08, 0.2), (0.24, 0.48), (0.48, 0.28), (0.6, -0.02)]
    for px in (-2.35, 0, 2.35):                  # the capped pipes to the freezers, with frost on top
        on("back", plate(1.75, 1.5, 0.3, px, 1.95, wall + 0.05, 0.02, "Stone", 0.05, "Stone Light"))
        on("back", cylinder(0.6, 0.4, (px, 0.04, 1.95), "Clay", 8, axis="front", bevel=0.08, edge="Clay Light"))
        on("back", box((0.32, 0.12, 0.32), (px, -0.19, 1.86), "Stone Dark", rot=(0, 45, 0)))
        on("back", prism([(x * (1 if px else -1), z) for x, z in snow], 0.4, "Y", at=(px, -0.03, 1.98), color="Cream Light").bevel(0.07, None, where=lambda p: p.y < -0.2))
    # --- 5. its right side (-X): two big fans that stand still, as on a graphics card ---
    fan, cx = 2.03, 2.3
    cover = plate(9.9, 4.6, 0.35, 0, mid, 0.3, 0.0, "Cream Light", 0.07)
    for x in (-cx, cx):
        cover = cover.cut(cylinder(fan - 0.12, 3, (x, 0, mid), "Mist Dark", 12, axis="front"))
    on("left", cover)
    for x, spin in ((-cx, 8), (cx, 40)):
        items = [hoop(fan, fan - 0.32, 0.35, -0.2, "Teal Dark", "Teal", cut=0.1)]
        blade = prism([(-0.2, 0.3), (0.35, 0.3), (0.95, 0.9), (1.05, 1.32), (0.55, 1.62), (-0.1, 1.68), (-0.3, 1.0)], 0.14, "Y", color="Stone")
        items.append(blade.spin(-18, "Z").move(0, 0.55, 0).radial(5, "Y").spin(spin, "Y"))
        items.append(cylinder(0.52, 0.75, (0, 0.55, 0), "Stone", 10, axis="front"))
        items += [tube(1.16, 0.98, 0.14, (0, -0.1, 0), "Cream Light", 12, axis="front"),
                  box((3.7, 0.13, 0.17), (0, -0.09, 0), "Cream Light").spin(45, "Y"), box((3.7, 0.12, 0.17), (0, -0.09, 0), "Cream Light").spin(-45, "Y"),
                  cylinder(0.42, 0.24, (0, -0.1, 0), "Teal Dark", 8, axis="front", bevel=0.06, edge="Teal")]
        on("left", Group(*items).move(x, 0, mid))
        on("left", vent(4.3, 1.35, 3, x * 1.05, wall, 2.0, "Mist"))
    on("left", plate(9.3, 1.25, 0.25, 0, 7.05, wall + 0.05, 0.0, "Mist", 0.05, "Mist Light"))
    screen = plate(4.6, 0.86, 0.18, -2.0, 7.05, 0.1, -0.12, "Stone", 0.05, "Stone Light")
    on("left", screen.panel("front", 0.14, 0.08, "Gunmetal", "Stone Dark"))
    for k in range(8):                           # a thermometer that drops
        h = 0.5 - 0.05 * k
        on("left", box((0.32, 0.1, h), base=(-3.85 + 0.53 * k, -0.06, 6.8), color="Mist Light"))
    for k, turn in enumerate((-50, 10, 60)):
        knob = Group(cylinder(0.42, 0.3, (0, -0.05, 0), "Teal Dark", 10, axis="front", bevel=0.07, edge="Teal"), box((0.12, 0.08, 0.34), (0, -0.2, 0.16), "Cream Light"))
        on("left", knob.spin(turn, "Y").move(1.55 + 1.15 * k, 0, 7.05))


def build_cone(cone):
    """Read from below by its black outline: a straight V, two sharp corners at the rim, and separate balls that stay inside it."""
    parts = []
    # --- measurements, seen from the top of the machine. Directions: 0 is west (+X), 90 south, -90 north ---
    tip, tip_r, mouth, mouth_r, sides = 0.35, 0.8, 8.5, 4.62, 8
    rim_r, rim_h = 4.95, 0.66                   # the collar is the widest point of everything
    turn = 24.5                                  # puts corners at 47, 92, 137 degrees and opposite: the edges of the outline from B1, B2 and B3
    rim_top = mouth + rim_h - 0.06
    ring_z = 1.45
    # a pile of two and one: direction, distance, height of the widest part, radius, height of the dome, color
    scoops = [(-82, 2.2, 11.3, 2.05, 2.05, "Cream Light"), (98, 2.2, 11.3, 2.05, 2.05, "Cream Dark"), (0, 0.2, 14.3, 2.15, 2.1, "Skin Tan Dark")]
    drips = [(9, 1.5), (189, 1.0)]   # over the collar, never at the edge of the outline from B1, B2 or B3
    slope = (mouth_r - tip_r) / (mouth - tip)
    height = lambda radius: tip + (radius - tip_r) / slope
    place = lambda angle, far: (far * math.cos(math.radians(angle)), far * math.sin(math.radians(angle)))

    # --- 1. the holder: a foot plate, a cup for the tip, and a low ring on four legs ---
    parts.append(slab(2.9, 2.9, 0.8, 0, 0.4, "Stone", 0.12, "Stone Light", where=lambda p: p.z > 0.3))
    parts.append(cylinder(1.35, 0.5, (0, 0, 0.55), "Stone Dark", 8, r2=1.2, bevel=0.1, edge="Stone"))
    leg = prism([(2.1, 0.35), (2.75, 0.35), (2.05, 1.65), (1.45, 1.65)], 0.62, "Y", color="Teal Dark").bevel(0.09, "Teal")
    shoe = Group(box((1.1, 1.05, 0.32), (2.5, 0, 0.5), "Stone Dark", 0.08, "Stone"), bolt((2.88, 0, 0.66), "top", r=0.14, h=0.1, top="Stone Light"))
    parts.append(Group(leg, shoe).spin(45).radial(4))
    parts.append(tube(1.95, 1.15, 0.6, (0, 0, ring_z), "Teal Dark", 12, bevel=0.12, edge="Teal"))

    # --- 2. the waffle cone with its raised, crossed ribs, and the collar ---
    levels = [mouth_r]
    while levels[-1] / 1.27 > tip_r + 0.08:
        levels.append(levels[-1] / 1.27)
    levels = [tip_r] + levels[::-1]
    parts.append(lathe([(q, height(q)) for q in levels], sides, "Hair Blonde Dark").spin(turn))

    def at(k, i):
        a = math.radians(-67.5) + math.pi * i / sides  # even: a corner, odd: the middle of a face
        q = levels[k] * (math.cos(math.pi / sides) if i % 2 else 1)
        return Vector((q * math.cos(a), q * math.sin(a), height(levels[k]))), Vector((math.cos(a), math.sin(a), -slope)).normalized()

    for way in (1, -1):
        for start in range(0, 2 * sides, 2):
            path = [at(k, start + way * k) for k in range(1, len(levels))]
            rings = []
            for k, (p, n) in enumerate(path):
                a, b = path[max(k - 1, 0)][0], path[min(k + 1, len(path) - 1)][0]
                side = n.cross(b - a).normalized()
                w = 0.09 + 0.032 * levels[k + 1]  # half the width: ribs grow with the cone
                rings.append([p + side * w - n * 0.12, p - side * w - n * 0.12, p - side * w * 0.8 + n * 0.08, p + side * w * 0.8 + n * 0.08])
            parts.append(loft(rings, "Hair Blonde").spin(turn))
    parts.append(tube(rim_r, 3.6, rim_h, (0, 0, mouth + rim_h / 2 - 0.06), "Hair Blonde", sides, bevel=0.05, edge="Hair Blonde Light").spin(turn))

    # --- 3. a pile of three scoops, with drips over the collar and sauce over the highest one ---
    parts.append(lathe([(4.1, rim_top - 0.3), (4.2, rim_top + 0.1), (3.7, rim_top + 0.4), (2.0, rim_top + 0.6)], 16, "Cream Light"))
    for k, (angle, far, middle, r, tall, color) in enumerate(scoops):
        low = middle - tall * 0.86
        parts.append(scoop(middle, r, tall, (r * 0.86, low), color, color, 2 + 3 * k, 16).move(*place(angle, far)))
    for angle, length in drips:
        x, z = rim_r - 0.3, rim_top + 0.08
        run = pipe([(3.6, 0, z + 0.05), (x - 0.35, 0, z + 0.05), (x, 0, z - 0.3), (x - 0.12, 0, z - length)], 0.3, "Cream Light", 7)
        end = lathe([(0.12, -0.4), (0.33, -0.2), (0.36, 0.08), (0.2, 0.36)], 7, "Cream Light").move(x - 0.13, 0, z - length)
        parts.append(Group(run, end).spin(angle))
    angle, far, middle, r, tall, _ = scoops[2]
    n, lows = 24, []                             # degrees above the middle where the sauce ends
    for i in range(n):
        a = 2 * math.pi * (i + 0.5) / n
        s = math.sin(5 * a + 0.6)
        lows.append(37 - 15 * math.copysign(abs(s) ** 0.6, s) + 7 * math.sin(2 * a + 1))

    def cap(extra, off):
        out = []
        for i, d in enumerate(lows):
            t, a = math.radians(d + extra * (90 - d) / 90), 2 * math.pi * (i + 0.5) / n
            out.append(Vector(((r + off) * math.cos(t) * math.cos(a), (r + off) * math.cos(t) * math.sin(a), middle + (tall + off) * math.sin(t))))
        return out

    parts.append(loft([cap(0, -0.15), cap(1, 0.1), cap(9, 0.18), cap(38, 0.17), cap(64, 0.16), cap(84, 0.16)], "Cream").move(*place(angle, far)))

    # --- 4. on top: a big wafer in the shape of a fan blade, broad to the west, and a rolled wafer that leans out to the south-east ---
    blade = [(-0.4, 0), (0.45, 0), (1.95, 3.3), (1.45, 3.95), (0.6, 4.3), (-0.3, 4.25), (-1.05, 3.9), (-1.6, 3.15)]
    blade = [(x * 1.25, z * 1.45) for x, z in blade]
    items = [prism(blade, 0.55, "Y", color="Hair Blonde Dark").bevel(0.08, "Hair Blonde")]
    mid = tuple(sum(p[k] for p in blade) / len(blade) for k in (0, 1))
    inner = [(mid[0] + (x - mid[0]) * 0.93, mid[1] + (z - mid[1]) * 0.95) for x, z in blade]
    for way in (1, -1):
        ux, uz = math.cos(math.radians(50 * way)), math.sin(math.radians(50 * way))
        for k in (-1.5, -0.5, 0.5, 1.5):
            ox, oz = 0.2 - uz * k * 1.22, 3.8 + ux * k * 1.22
            strip = clip([(ox + ux * a - uz * b, oz + uz * a + ux * b) for a, b in ((-6, -0.14), (6, -0.14), (6, 0.14), (-6, 0.14))], inner)
            items.append(prism(strip, 0.8 + 0.04 * way, "Y", color="Hair Blonde"))
    parts.append(Group(*items).spin(-17, "Y").spin(95).move(0.5, -0.8, 13.45))
    roll = [cylinder(0.45, 7.4, (0, 0, 3.7), "Hair Blonde", 8, bevel=0.09, edge="Hair Blonde Light")]
    roll += [cylinder(0.52, 0.34, (0, 0, z), "Skin Tan Dark", 8) for z in (5.4, 6.3)]
    parts.append(Group(*roll).spin(33, "Y").spin(125).move(-0.3, 0.6, 11.9))
    for p in parts:
        cone.add(p.move(0, 0, TOP))


run(MODEL, build)
