"""harbor_details: small things on the walls, on the roofs and in the water of the harbor town."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.plan import letter
from mathutils import Vector

FAR = ("lamp_post", (0, -90, 6.5), 0)     # behind the camera

MODEL = Model(
    name="harbor_details",
    kind="small prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Stone", "Mist", "Clay", "Cream", "Teal", "Sage", "Gunmetal", "Ink"],
    request="Blender/requests/007-bakery.md",
    kit=Kit([
        Item("lamp_post", (-1.2, -1.2, -6.5, 1.2, 1.2, 12), 1000, out=0),
        Item("cable", (-8, -0.6, -2, 8, 0.6, 0.5), 500, out=0),
        Item("vent", (-1.5, -0.6, -1.1, 1.5, 0, 1.1), 500, out=0),
        Item("pipe", (-2, -0.9, -0.35, 2, 0, 0.35), 500, out=0, exact=("left", "right")),
        Item("pipe_corner", (-0.35, -0.9, -1, 1, 0, 0.35), 500, out=0),
        Item("plant_box", (-1.5, -1, 0, 1.5, 0, 2.2), 500, out=0),
        Item("sign", (-0.4, -2.6, -2.6, 0.4, 0, 0.4), 500, out=0),
        Item("letter_a", (-2.4, -0.25, 0, 2.4, 0, 6), 500, out=0, exact=("back", "front", "top")),
    ], show=[                  # FAR puts the floor of the picture at the height of the street
        Show("lamp post beside a player on the street", [("lamp_post", (0, 0, 0), 0)], view=(-0.7, -1, 0.1), player=(3, -2, 0)),
        Show("lamp post from a player's eyes", [("lamp_post", (0, 0, 0), 0)], eye=((-4, -11, 4.5), (0, 0, 7.5))),
        Show("two cables in a row, from below", [FAR, ("cable", (-8, 0, 16), 0), ("cable", (8, 0, 16), 0)], eye=((-5, -15, 4.5), (0, 0, 12.5))),
        Show("pipes on a wall, from below", [FAR, ("pipe_corner", (0, 0, 9), 0), ("pipe", (3, 0, 9), 0), ("pipe", (7, 0, 9), 0)],
             eye=((1.5, -6, 4.5), (4, 0, 8.6))),
        Show("vent, plant box and sign, from below", [FAR, ("vent", (-5, 0, 9), 0), ("plant_box", (0, 0, 7), 0), ("sign", (4.5, 0, 10), 0)],
             eye=((-3, -8, 4.5), (0, 0, 8.2))),
        Show("letter A", [FAR, ("letter_a", (0, 0, 9.5), 0)], eye=((-3, -10, 4.5), (0, 0, 11.5))),
    ]),
    closeups=[
        Closeup("the lamp", piece="lamp_post", at=(0.45, -0.4, 10.6), size=3.6, view=(-1, -0.7, 0.05)),
        Closeup("junction box behind the lamp", piece="lamp_post", at=(0.4, 0.2, 9.4), size=4.2, view=(-0.9, 1, 0.2)),
        Closeup("head of the pile", piece="lamp_post", at=(0, 0, -0.3), size=3.6, view=(-0.6, -1, 0.5)),
        Closeup("cable bracket", piece="cable", at=(-7.2, 0, -0.3), size=2.6, view=(0.8, -1, 0.2)),
        Closeup("cable ties", piece="cable", at=(0, 0, -1.6), size=3.6, view=(-0.4, -1, -0.4)),
        Closeup("fan of the vent", piece="vent", at=(0, -0.3, 0), size=3.4, view=(-0.5, -1, -0.4)),
        Closeup("pipe clamp and coupling", piece="pipe", at=(0.3, -0.45, 0), size=2.8, view=(-0.5, -1, -0.4)),
        Closeup("bend", piece="pipe_corner", at=(0.3, -0.45, -0.3), size=2.2, view=(-0.5, -1, -0.4)),
        Closeup("plants", piece="plant_box", at=(0, -0.5, 1.1), size=3.6, view=(-0.4, -1, 0.35)),
        Closeup("sign", piece="sign", at=(0, -1.3, -1.1), size=3.8, view=(-1, -0.6, -0.2)),
    ],
    known_problems=[],
    notes=["lamp_post: the lamp hangs at its front (-Y), and the pole leans 2.5 degrees toward +X. Turn its front to the street.",
           "cable: the ends are plates that stand against a wall or against the next cable. It hangs down to 1.92 below its origin, "
           "so over the playable part the origin lies at 16 or higher.",
           "pipe and pipe_corner fit each other in every quarter turn around Y. The bend looks from +X to -Z, so the four turns make all four "
           "bends. A pipe next to a bend has its origin 3 studs away.",
           "pipe: the coupling is on the +X half, 1.2 from the middle. Turn the pipe by 180 degrees around Y to have it on the other side.",
           "sign: the board looks to +X and -X. Seen straight from the front it is only an edge. Its outer end hangs lower.",
           "letter_a: the outline of the block version. Its back is flat at the front of the wall box, like the block version "
           "without the 0.03 that was sunk in."],
    rounds=4,
)

SMALL = 0.05                    # bevel on medium parts
BOLT = dict(color="Stone", top="Stone Light")

# the pipe. All pieces use the same eight-sided section, with flat sides to the wall, to the front, up and down
PIPE_R, PIPE_Y = 0.3, -0.45
WIDER = 0.378                   # corners of a collar with its flat sides at 0.35


def octagon(w, h, c):
    """A rectangle with cut corners around (0, 0)."""
    x, z = w / 2, h / 2
    return [(-x + c, -z), (x - c, -z), (x, -z + c), (x, z - c), (x - c, z), (-x + c, z), (-x, z - c), (-x, -z + c)]


def front_bevel(shape, width, edge):
    """Cut only the edges around the front."""
    y = min(p.y for p in shape.v) + 1e-4
    return shape.bevel(width, edge, where=lambda p: p.y < y)


def leaf(base, middle, tip, width, color, flat=0.45):
    """A thick pointed leaf that bends in the middle."""
    a, m, b = Vector(base), Vector(middle), Vector(tip)
    points = [a]
    for at, along, wide in ((a.lerp(m, 0.75), m - a, width), (m.lerp(b, 0.35), b - m, width * 0.8)):
        d = along.normalized()
        u = d.cross(Vector((0, 1, 0))).normalized()
        w = u.cross(d)
        points += [at + u * wide / 2, at + w * wide * flat / 2, at - u * wide / 2, at - w * wide * flat / 2]
    points.append(b)
    ring = [(i, (i + 1) % 4) for i in range(4)]
    faces = [(0, 1 + j, 1 + i) for i, j in ring] + [(1 + i, 1 + j, 5 + j, 5 + i) for i, j in ring] + [(9, 5 + i, 5 + j) for i, j in ring]
    return raw(points, faces, color)


def build_lamp(m):
    lean = 2.5
    pole_r = 0.24
    crook = [(0, 0, 10.75), (0, -0.1, 11.22), (0, -0.34, 11.52), (0, -0.6, 11.46), (0, -0.72, 11.18)]
    p = m.part("lamp_post")
    # the pile in the water, with two iron bands
    post = [lathe([(0.42, -6.46), (0.42, -0.42), (0.34, -0.3)], 8, colors=["Clay Dark", "Clay"])]
    for z in (-1.0, -4.6):
        post.append(cylinder(0.48, 0.36, (0, 0, z), "Stone", 8, bevel=0.05, edge="Stone Light"))
    # the pole ends in a hook
    post.append(cylinder(0.34, 0.8, base=(0, 0, -0.35), color="Teal Dark", sides=8, bevel=0.07, edge="Teal"))
    post.append(cylinder(pole_r, 11.1, base=(0, 0, -0.3), color="Teal", sides=8))
    post.append(pipe(crook, 0.17, "Teal", 8))
    post.append(cylinder(0.32, 0.4, (0, 0, 10.75), "Teal Dark", 8, bevel=0.06, edge="Teal"))
    # junction box at the back, with a cable to the lamp
    post.append(box((0.62, 0.46, 0.95), (0, 0.38, 8.5), "Mist", SMALL, "Mist Light"))
    post.append(box((0.4, 0.1, 0.5), (0, 0.62, 8.5), "Stone"))
    post.append(cylinder(0.32, 0.3, (0, 0, 8.5), "Stone", 8))
    post.append(pipe([(0, 0.42, 8.9), (0, 0.42, 10.0), (0, 0.2, 10.6)], 0.09, "Stone Dark", 6))
    p.add(Group(*post).rotate(y=lean))
    # the lamp hangs straight down: a hood like a stack of cooling fins above a glass
    end = Group(box((0.1, 0.1, 0.1), crook[-1])).rotate(y=lean).bounds()
    x, y, z = (end[0] + end[1]) / 2
    hood = [(0.46, -0.78), (0.46, -0.64), (0.25, -0.54), (0.25, -0.47), (0.38, -0.47), (0.38, -0.36), (0.22, -0.36), (0.22, -0.28),
            (0.31, -0.28), (0.31, -0.17), (0.16, -0.08), (0.16, 0.06)]
    p.add(lathe(hood, 8, at=(x, y, z), colors=["Teal", "Teal Light", "Teal Dark", "Teal Dark", "Teal", "Teal Light", "Teal Dark", "Teal Dark",
                                               "Teal", "Teal Light", "Teal Dark"]))
    p.add(lathe([(0.28, -1.34), (0.34, -0.72)], 8, "Cream Light", at=(x, y, z)))
    p.add(cylinder(0.33, 0.18, (x, y, z - 1.38), "Teal Dark", 8, bevel=0.05, edge="Teal"))
    bar = box((0.1, 0.1, 0.72), (0, -0.33, -1.03), "Teal Dark")
    p.add(bar.radial(4).move(x, y, z))


def build_cable(m):
    p = m.part("cable")
    # thickness, color, where it leaves the bracket (y, z), sag
    lines = [(0.17, "Stone Dark", 0.0, 0.1, 1.5), (0.13, "Teal Dark", -0.17, -0.12, 1.55), (0.13, "Clay Dark", 0.17, -0.12, 1.7)]
    reach = 7.7
    for r, color, y, z, sag in lines:
        p.add(cable((-reach, y, z), (reach, y, z), sag, r, color, segments=7, sides=6))
    for x in (-3.3, 3.3):                       # ties, square to the bundle
        t = (x + reach) / (2 * reach)
        drop = 1.55 * 4 * t * (1 - t)
        slope = math.degrees(math.atan(1.55 * 4 * (1 - 2 * t) / (2 * reach)))
        p.add(box((0.3, 0.72, 0.62), (x, 0, -0.06 - drop), "Cream").rotate(y=slope, around=(x, 0, -0.06 - drop)))
    for side in (-1, 1):
        plate = prism(octagon(1.0, 0.95, 0.2), 0.14, axis="X", at=(side * 7.93, 0, 0), color="Stone")
        block = box((0.55, 0.78, 0.66), (side * 7.62, 0, -0.02), "Stone Dark", 0.07, "Stone")
        p.add(plate, block)


def build_vent(m):
    p = m.part("vent")
    w, low, high, deep = 2.8, -1.1, 0.92, 0.42
    cz, r = -0.1, 0.74                          # the opening
    k = 1 / math.cos(math.pi / 8)
    case = prism(octagon(w, high - low, 0.3), deep, color="Mist").move(0, -deep / 2, (high + low) / 2)
    front_bevel(case, 0.08, "Mist Light")
    case.cut(cylinder((r + 0.05) * k, 0.6, (0, -0.4, cz), "Gunmetal", 8, axis="front"))
    p.add(case)
    p.add(tube((r + 0.12) * k, r * k, 0.14, (0, -deep - 0.02, cz), "Cream", 8, axis="front"))
    blade = box((0.52, 0.08, 0.56), (0, 0, 0), "Teal").rotate(z=32).move(0, -0.26, 0.42)
    p.add(blade.radial(5, axis="Y").move(0, 0, cz))
    p.add(cylinder(0.25, 0.4, (0, -0.28, cz), "Teal Dark", 8, axis="front", bevel=0.06, edge="Teal"))
    for x in (-1.1, 1.1):
        for z in (-0.78, 0.58):
            p.add(bolt((x, -deep, z), r=0.13, h=0.07, **BOLT))
    hood = [(-0.03, 0.8), (-0.6, 0.8), (-0.6, 0.92), (-0.5, 1.02), (-0.03, 1.1)]
    p.add(prism(hood, 3.0, axis="X", color="Mist Dark").paint("Mist", lambda c, n: n.z > 0.5))


def collar(x, long=0.3, color="Stone"):
    """A ring around a pipe that runs along X, with its middle on (x, 0, 0)."""
    return cylinder(WIDER, long, (x, 0, 0), color, 8, axis="X", bevel=0.05, edge=f"{color} Light")


def build_pipes(m):
    p = m.part("pipe")
    p.add(cylinder(PIPE_R, 4, (0, PIPE_Y, 0), "Mist", 8, axis="X"))
    # clamp in the middle, bolted to the wall
    p.add(prism([(0, -0.35), (-0.64, -0.35), (-0.81, -0.17), (-0.81, 0.17), (-0.64, 0.35), (0, 0.35)], 0.5, axis="X", color="Stone Dark"))
    p.add(box((1.0, 0.12, 0.7), (0, -0.06, 0), "Stone Dark"))
    p.add(bolt((0, -0.81, 0), r=0.13, h=0.07, **BOLT))
    # a coupling
    p.add(collar(1.02, 0.18).move(0, PIPE_Y), collar(1.42, 0.18).move(0, PIPE_Y))
    p.add(cylinder(0.335, 0.4, (1.22, PIPE_Y, 0), "Mist Dark", 8, axis="X"))

    c = m.part("pipe_corner")
    c.add(pipe([(1, PIPE_Y, 0), (0.36, PIPE_Y, 0), (0, PIPE_Y, -0.36), (0, PIPE_Y, -1)], PIPE_R, "Mist", 8))
    c.add(collar(0.62, 0.24).move(0, PIPE_Y))
    c.add(collar(0, 0.24).rotate(y=90).move(0, PIPE_Y, -0.62))
    c.add(prism(octagon(0.6, 0.6, 0.15), 0.3, color="Stone Dark").move(0.05, -0.15, -0.05))


def build_plants(m):
    p = m.part("plant_box")
    for x in (-0.95, 0.95):                     # brackets on the wall
        p.add(prism([(0, 0), (-0.2, 0), (-0.66, 0.3), (0, 0.3)], 0.26, axis="X", at=(x, 0, 0), color="Stone Dark"))
    top = 0.88                                  # of the box, so more than half of the height is for the plants
    p.add(box((2.7, 0.72, 0.5), base=(0, -0.38, 0.24), color="Cream"))
    rim = box((3.0, 0.9, 0.24), base=(0, -0.45, top - 0.24), color="Cream", bevel=0.06, edge="Cream Light")
    p.add(rim.panel("top", 0.1, 0.08, color="Clay Dark", side="Cream Dark"))
    p.add(box((0.26, 0.12, 0.38), (-1.08, -0.76, 0.48), "Cream Dark").array(5, (0.54, 0, 0)))
    # bushes, with pointed leaves between them
    for i, (x, y, z, s, color) in enumerate((
            (-1.0, -0.46, 1.06, 0.76, "Sage Dark"), (-0.42, -0.5, 1.12, 0.84, "Sage"), (0.42, -0.46, 1.1, 0.88, "Sage Dark"),
            (1.02, -0.5, 1.06, 0.76, "Sage"))):
        p.add(blob((s * 1.05, 0.7, s), (x, y, z), color, detail=1, uneven=0.08, seed=i + 2))
    for x, y, lean, tip, w in ((-0.95, -0.35, -0.42, 1.78, 0.38), (-0.72, -0.4, -0.12, 2.12, 0.46), (-0.5, -0.35, 0.3, 1.85, 0.38),
                               (0.2, -0.35, -0.3, 1.95, 0.4), (0.4, -0.4, 0.1, 2.16, 0.46), (0.62, -0.35, 0.42, 1.8, 0.38)):
        p.add(leaf((x, y, 0.85), (x + lean * 0.3, y, 0.85 + (tip - 0.85) * 0.65), (x + lean, y - 0.12, tip), w, "Sage Light"))
    # shoots hang over the edge
    for x, low, wide in ((-0.16, 0.24, 0.72), (0.08, 0.46, 0.6), (0.76, 0.34, 0.72)):
        side = [(-0.45, top - 0.02, 0.2), (-0.45, top + 0.16, 0.2), (-0.86, top + 0.12, 0.38), (-0.99, top - 0.04, 0.42), (-0.96, low, 0.08), (-0.85, top - 0.28, 0.3)]
        shoot = prism([(y, z) for y, z, _ in side], 1, axis="X", color="Sage")
        shoot.v = [Vector((x + q.x * wide * side[i % 6][2], q.y, q.z)) for i, q in enumerate(shoot.v)]     # wide over the edge, narrow at the tip
        p.add(shoot)
    for x, y, z, s in ((-0.52, -0.8, 1.34, 0.3), (1.06, -0.78, 1.24, 0.28), (0.34, -0.78, 1.32, 0.32)):
        p.add(blob((s, 0.2, s), (x, y, z), "Clay Light", detail=1))

def build_sign(m):
    p = m.part("sign")
    crooked = 4
    y, z = -1.45, -1.47                         # the middle of the board
    w, h = 1.9, 1.6
    p.add(prism(octagon(0.76, 0.98, 0.14), 0.16, color="Stone Dark").move(0, -0.08, -0.1))
    p.add(box((0.26, 2.42, 0.26), (0, -1.27, 0.02), "Stone", SMALL, "Stone Light"))
    p.add(prism([(-0.1, -0.05), (-0.1, -0.5), (-0.2, -0.5), (-0.6, -0.05)], 0.2, axis="X", color="Stone"))
    for x in (-0.25, 0.25):
        p.add(bolt((x, -0.16, -0.38), r=0.1, h=0.06, **BOLT), bolt((x, -0.16, 0.2), r=0.1, h=0.06, **BOLT))
    board = prism(octagon(w, h, 0.28), 0.3, axis="X", color="Teal")
    board.panel("left", 0.17, 0.06, "Cream Light", "Teal Dark").panel("right", 0.17, 0.06, "Cream Light", "Teal Dark")
    hang = Group(board, *(box((0.4, 0.28, 0.24), (0, dy, h / 2 - 0.02), "Stone Dark") for dy in (-0.6, 0.6)))
    p.add(hang.rotate(x=crooked).move(0, y, z))
    for dy in (-0.6, 0.6):
        p.add(box((0.14, 0.2, 0.7), (0, y + dy, -0.4), "Stone Dark"))
        p.add(box((0.36, 0.28, 0.36), (0, y + dy, 0.02), "Stone Dark"))


def build_letter(m):
    a = letter("A", 6, 0.25, "Ink").move(0, -0.125, 0)
    m.part("letter_a").add(front_bevel(a, 0.05, "Ink"))


def build(m):
    build_lamp(m)
    build_cable(m)
    build_vent(m)
    build_pipes(m)
    build_plants(m)
    build_sign(m)
    build_letter(m)


run(MODEL, build)
