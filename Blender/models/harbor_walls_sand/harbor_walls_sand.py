"""harbor_walls_sand: the walls of harbor_walls in Sand with Sand Dark and Cream trim, for the Quay and Nets, plus a closed shop front."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.recolor import recolored

BASE = recolored("harbor_walls", WALL="Sand")
KEEP = ("wall_16", "wall_8", "wall_4", "corner_out", "corner_in", "end", "upright")
WALL, WALL_LIGHT, WALL_DARK = BASE.WALL, BASE.WALL_LIGHT, BASE.WALL_DARK
TRIM, TRIM_LIGHT, TRIM_DARK = BASE.TRIM, BASE.TRIM_LIGHT, BASE.TRIM_DARK

SHUTTER = "Cream Dark"                      # as bright as the wall, only grayer: without it the shutter disappears in the shade, and Sand Light looks like an opening

# a piece of the east wall of the Quay, with the shop front at x = 0
ROW = [("wall_8", (-9, 0, 0), 0), ("end", (-4.5, 0, 0), 0), ("shop_8", (0, 0, 0), 0), ("wall_8", (8, 0, 0), 0),
       ("end", (12.5, 0, 0), 0), ("wall_8", (17, 0, 0), 0), ("upright", (21.5, 0, 0), 0)]
ALL = [("wall_16", (-9, 0, 0), 0), ("end", (-0.5, 0, 0), 0), ("wall_8", (4, 0, 0), 0), ("wall_4", (10, 0, 0), 0), ("upright", (12.5, 0, 0), 0)]
OUTER = [("wall_8", (-5.5, 0, 0), 0), ("corner_out", (0, 1, 0), 0), ("wall_8", (1, 6.5, 0), 90)]
INNER = [("wall_8", (-5, 0.5, 0), 0), ("corner_in", (0, 0, 0), 0), ("wall_8", (0.5, -5, 0), -90)]

MODEL = Model(
    name="harbor_walls_sand",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Sand", "Cream", "Teal"],
    request="Blender/requests/011-quay.md",
    kit=Kit([*(BASE.item(n) for n in KEEP),
             Item("shop_8", (-4, -0.5, 0, 4, 0.5, 12), BASE.MOST, **BASE.WALL_FIT)], show=[
        Show("wall 8, end, shop, wall 8, end, wall 8 and an upright, from the front", ROW, view=(0, -1, 0.08), player=(2, -3, 0)),
        Show("the same row, by a player from 20 studs", ROW, eye=((-3, -20, 4.5), (0.5, 0, 6)), player=(1.5, -3, 0)),
        Show("along the wall from 60 studs, in the shade as in the morning", ROW, eye=((60, -10, 4.5), (0, -2, 5)), player=(5, -1.5, 0)),
        Show("along the wall from 60 studs, in the sun", ROW, eye=((-60, -10, 4.5), (0, -2, 5)), player=(-5, -1.5, 0)),
        Show("along the wall from 20 studs, in the shade", ROW, eye=((20, -9, 4.5), (0, -1, 5.5)), player=(1.5, -1.5, 0)),
        Show("wall 16, end, wall 8, wall 4 and an upright", ALL, view=(-0.3, -1, 0.2), player=(5, -3, 0)),
        Show("outer corner", OUTER, view=(0.75, -1, 0.3), player=(-3, -3, 0)),
        Show("inner corner, one side in the shade", INNER, view=(-0.7, -1, 0.35), player=(-4, -4, 0)),
    ]),
    closeups=[
        Closeup("shop front, upper part", at=(0, -0.5, 9), size=9, view=(-0.35, -1, -0.25), piece="shop_8"),
        Closeup("bar and sill", at=(-2.6, -0.5, 1.8), size=4.5, view=(-0.5, -1, 0.4), piece="shop_8"),
        Closeup("end of the shop front, where the next wall joins", at=(3.4, -0.5, 6.6), size=4, view=(0.8, -1, 0.3), piece="shop_8"),
        Closeup("wall, upper part", at=(0, -0.5, 9), size=14, view=(-0.3, -1, -0.15), piece="wall_16"),
        Closeup("top of the upright", at=(0, -0.5, 13), size=7, view=(-0.6, -1, -0.2), piece="upright"),
    ],
    notes=["Seven pieces are made from the script of `harbor_walls` with another wall color, so the shapes are exactly the same. When `harbor_walls` changes, run this again.",
           "The roof edges and ridges that go with it are the Clay ones of `harbor_walls`.",
           "`shop_8`: between 6.95 and 8 the wall is flat. The housing of the shutter lies between 8 and 9.4, up to 0.13 in front of the box, and the shop board between 9.5 and 11.2, up to 0.13. An awning at 8.2 to 9.5 covers the housing. Seen from the street it also hides the lowest part of the board: about 0.25 from 20 studs away, more from closer by."],
    known_problems=[],
    rounds=3,
)


def shop_shell(half, slats, tone):
    """A wall_8 with a lowered shutter sunk between its plinth and its narrow band. One closed shell, with every band running through.
    half: half the width of the shutter. slats: its outline as (d, z), from the plinth up to the band. tone: its color."""
    profile = BASE.WALL_PROFILE
    k = next(i for i, (d, z, _) in enumerate(profile) if (d, z) == (BASE.FACE, BASE.FOOT))     # the calm wall runs from point k to k + 1
    middle = [p[:2] for p in profile[:k + 1]] + slats + [p[:2] for p in profile[k + 1:]]
    tones = [p[2] for p in profile[:k]] + [WALL] + [tone] * (len(slats) - 1) + [WALL] + [p[2] for p in profile[k + 1:]]
    points, index, faces, colors = [], {}, [], []

    def corner(x, d, z):
        key = (round(x, 5), round(d, 5), round(z, 5))
        if key not in index:
            index[key] = len(points)
            points.append((x, -0.5 - d, z))
        return index[key]

    def face(ids, color):
        faces.append(tuple(ids))
        colors.append(color)

    def strip(x0, x1, outline, tone):
        for (a, b), c in zip(zip(outline, outline[1:] + outline[:1]), tone):
            face([corner(x0, *a), corner(x1, *a), corner(x1, *b), corner(x0, *b)], c)

    side = [p[:2] for p in profile]
    strip(-4, -half, side, [p[2] for p in profile])
    strip(-half, half, middle, tones)
    strip(half, 4, side, [p[2] for p in profile])
    face([corner(-4, *p) for p in side], WALL)
    face([corner(4, *p) for p in reversed(side)], WALL)
    reveal = [side[k], side[k + 1], *reversed(slats)]
    face([corner(half, *p) for p in reveal], WALL)
    face([corner(-half, *p) for p in reversed(reveal)], WALL)
    return raw(points, faces, colors)


def shop(m):
    half = 3.1                              # half the width of the shutter
    front, back, count = -0.12, -0.17, 4    # each slat leans back by 0.05, so the shutter is one plane with three shallow steps
    low, high = BASE.FOOT, BASE.COURSE
    step = (high - low) / count
    outline = [(front, low)]
    for i in range(1, count):
        outline += [(back, low + i * step - 0.12), (front, low + i * step)]
    outline.append((back, high))

    part = m.part("shop_8")
    part.add(shop_shell(half, outline, SHUTTER))
    # the bar across the shutter, bolted to the wall on both sides
    part.add(BASE.flat(BASE.octagon(6.9, 0.46, 0.12), 0, 2.08, -0.24, 0.03, WALL_DARK, WALL, 0.04))
    part.add(*(BASE.screw(x, 2.08, 0.03, r=0.14, color=WALL_DARK, top=WALL, h=0.06) for x in (-3.26, 3.26)))
    # the housing of the shutter: a roller box with two end plates
    box_low, box_high = 8.08, 9.3
    roller = [(-0.1, box_low, WALL), (-0.02, box_low, WALL_DARK), (0.1, box_low + 0.2, WALL), (0.1, box_high - 0.2, WALL_LIGHT), (-0.02, box_high, WALL), (-0.1, box_high, WALL)]
    part.add(BASE.sweep(roller, BASE.straight(6.3)))
    for x in (-3.2, 3.2):
        part.add(BASE.flat(BASE.octagon(0.42, box_high - box_low + 0.16, 0.12), x, (box_low + box_high) / 2, -0.15, 0.13, WALL_DARK, WALL, 0.04))
    # the shop board with a painted fish
    z = 10.34
    part.add(BASE.flat(BASE.octagon(5.6, 1.66, 0.34), 0, z, -0.1, 0.06, TRIM, TRIM_LIGHT, 0.07))
    body = [(-1.7, 0), (-1.25, -0.34), (-0.4, -0.55), (0.45, -0.42), (1.1, -0.12), (1.75, -0.5), (1.55, 0), (1.75, 0.5), (1.1, 0.12), (0.45, 0.42), (-0.4, 0.55), (-1.25, 0.34)]
    part.add(BASE.flat(body, 0, z, 0.0, 0.1, "Teal"))
    part.add(BASE.flat([(-0.78, -0.42), (-0.62, -0.42), (-0.5, 0), (-0.62, 0.42), (-0.78, 0.42), (-0.68, 0)], 0, z, 0.05, 0.13, "Teal Dark"))
    part.add(BASE.flat(BASE.octagon(0.2, 0.2, 0.06), -1.12, z + 0.12, 0.05, 0.13, TRIM_LIGHT))


def build(m):
    BASE.build(m, KEEP)
    shop(m)


run(MODEL, build)
