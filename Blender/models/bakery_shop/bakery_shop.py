"""bakery_shop: a closed little bakery as high cover, with a computer mouse made of bread in its window."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

MODEL = Model(
    name="bakery_shop",
    kind="landmark",
    size=None,
    max_triangles=0,
    colors=["Cream", "Clay", "Teal", "Hair Blonde", "Skin Tan", "Stone"],
    request="Blender/requests/007-bakery.md",
    origin="custom",
    kit=Kit([Item("", (-9, -4, 0, 9, 4, 14), 6000, dents=("front", "left"), top=0.25, exact=("back", "right"))],
            show=[
                Show("from 20 studs, as a player sees it", [("", (0, 0, 0), 0)], eye=((3, -24, 4.5), (0.5, -4, 6.5)), player=(-2, -7, 0)),
                Show("the west side from 20 studs", [("", (0, 0, 0), 0)], eye=((28, -12, 4.5), (9, -1, 6.5)), player=(12, -1, 0)),
                Show("close to the window, looking up", [("", (0, 0, 0), 0)], eye=((1, -12, 4.5), (2.3, -4, 8))),
                Show("from the corner, 45 studs", [("", (0, 0, 0), 0)], eye=((36, -32, 4.5), (2, -2, 6)), player=(12, -8, 0)),
            ]),
    closeups=[
        Closeup("bread mouse", at=(2.5, -4, 8.3), size=4.2, view=(0.15, -1, -0.1), piece=""),
        Closeup("shop window", at=(2.5, -4, 8.6), size=11.5, view=(-0.3, -1, -0.12), piece=""),
        Closeup("sign", at=(-6, -4, 9.8), size=4.6, view=(-0.3, -1, 0.05), piece=""),
        Closeup("door", at=(-6, -4, 3.4), size=7.4, view=(0.35, -1, 0.15), piece=""),
        Closeup("west window", at=(9, 0, 8.6), size=7.5, view=(1, -0.45, 0.05), piece=""),
        Closeup("corner and foot", at=(8.6, -3.8, 1.2), size=4.5, view=(0.9, -1, 0.4), piece=""),
        Closeup("roof edge", at=(8.4, -3.6, 12.8), size=5, view=(0.9, -1, 0.5), piece=""),
        Closeup("roof", at=(0, 0, 14), size=17, view=(-0.3, -0.6, 1), piece=""),
    ],
    notes=[
        "The front (−Y) belongs to the north and its own left (+X) to the west. The back and its own right side are plain and stand against the walls.",
    ],
    known_problems=[],
    rounds=3,
)


def build(m):
    # --- measurements ---
    W, D = 9.0, 4.0                         # half the width and half the depth of the box
    wall = 0.1                              # the walls lie this far behind the box, so trims can stand in front of them
    deck = 13.8                             # the roof between its edge
    plinth_h = 1.4
    door_x, door_w, door_h = -6.0, 1.7, 6.55        # middle, half the width and height of the opening in the surround
    win_x, win_w, win_z = 2.5, 3.4, 6.85            # middle, half the width and foot of the shop window
    shelf_top, shelf_in = 10.39, 1.4                # the slanted board behind the window ends here, this deep
    aw_z, aw_top, aw_in = 10.2, 12.0, 1.45          # the recess that the awning hangs in
    stripe, stripes = 1.2, 9
    side_x, side_stripe, side_stripes = -0.2, 0.8, 5

    shop = m.part()

    # Everything on a wall is built with the front of the box at y = 0. These put it on the north and the west side.
    north = lambda item: item.move(0, -D, 0)
    west = lambda item: item.rotate(z=90).move(W, 0, 0)

    def sweep(profile, color, start=-W):
        """An outline of (studs outside the box, height) along the front and around the corner to the back."""
        rings = [[(start, -D - o, z) for o, z in profile], [(W + o, -D - o, z) for o, z in profile],
                 [(W + o, D, z) for o, z in profile]]
        return loft(rings, color)

    # --- 1. the building ---
    body = box((2 * W - wall, 2 * D - wall, deck), base=(-wall / 2, wall / 2, 0), color="Cream Light")
    window = prism([(-1, win_z), (0.05, win_z), (shelf_in, shelf_top), (-1, shelf_top)], 2 * win_w, axis="X", at=(win_x, 0, 0), color="Teal Dark")
    body.cut(north(window))
    half = stripe * stripes / 2 + 0.04
    body.cut(north(box((2 * half, aw_in + 1, aw_top - aw_z), (win_x, (aw_in - 1) / 2, (aw_top + aw_z) / 2), "Cream Dark")))
    side_half = side_stripe * side_stripes / 2 + 0.04
    body.cut(west(box((2 * side_half, aw_in + 0.8, aw_top - aw_z), (side_x, (aw_in - 1) / 2 - 0.1, (aw_top + aw_z) / 2), "Cream Dark")))
    body.paint("Clay Dark", lambda c, n: n.z > 0.99 and c.z > deck - 0.01)
    shop.add(body)

    plinth = [(-0.6, 0), (0.1, 0), (0.1, plinth_h - 0.12), (-0.02, plinth_h), (-0.6, plinth_h)]
    edge = door_w + 0.4                     # outside of the door surround
    long = sweep(plinth, "Clay", door_x + edge - 0.05)
    short = prism([(-o, z) for o, z in plinth], W + door_x - edge + 0.05, axis="X", color="Clay").move((-W + door_x - edge + 0.05) / 2, 0, 0)
    for p in (long, north(short)):
        p.paint("Clay Light", lambda c, n: 0.3 < n.z < 0.95)
        shop.add(p)

    # a wainscot above the plinth
    boards = [(-0.45, 1.3), (0.0, 1.3), (0.0, 2.45), (-0.12, 2.57), (-0.45, 2.57)]
    for p in (sweep(boards, "Cream", door_x + edge - 0.1),
              north(prism([(-o, z) for o, z in boards], W + door_x - edge + 0.1, axis="X", color="Cream").move((-W + door_x - edge + 0.1) / 2, 0, 0))):
        p.paint("Cream Light", lambda c, n: 0.3 < n.z < 0.95)
        shop.add(p)

    # upright trims: one around the corner, and one where the shop meets the walls beside it
    post = box((1.0, 1.0, 10.8), base=(W + 0.08 - 0.5, -D - 0.08 + 0.5, 1.3), color="Cream")
    post.bevel(0.11, "Cream Light", where=lambda p: p.x > W and p.y < -D)
    shop.add(post, box((0.7, 0.5, 10.8), base=(-W + 0.35, -D + 0.2, 1.3), color="Cream"),
             box((0.5, 0.7, 10.8), base=(W - 0.2, D - 0.35, 1.3), color="Cream"))

    # --- 2. the roof edge: a band, a row of cooling ribs and a coping ---
    band = sweep([(-0.92, 11.92), (0.06, 11.92), (0.18, 12.04), (0.18, 12.4), (0.06, 12.52), (-0.92, 12.52)], "Clay")
    band.paint("Clay Light", lambda c, n: abs(n.z) > 0.3 and abs(n.z) < 0.95)
    frieze = sweep([(-0.7, 12.41), (-0.05, 12.41), (-0.05, 13.53), (-0.7, 13.53)], "Clay Dark")
    coping = sweep([(-0.85, 13.42), (0.12, 13.42), (0.24, 13.54), (0.24, 13.96), (0.12, 14.08), (-0.75, 14.08), (-0.85, 13.98)], "Clay")
    coping.paint("Clay Light", lambda c, n: abs(n.z) > 0.3 and abs(n.z) < 0.95)
    shop.add(band, frieze, coping)
    rib = box((0.62, 0.4, 1.05), base=(0, 0.07, 12.45), color="Clay")
    rib.bevel(0.07, "Clay Light", where=lambda p: p.y < 0 and 12.5 < p.z < 13.45)
    shop.add(north(rib.copy().move(-W + 0.6).array(15, (1.2, 0, 0))), west(rib.move(-D + 0.57).array(7, (8 / 7, 0, 0))))

    # the roof itself: a flat heat sink and a hatch
    fin = box((0.5, 5.2, 0.4), base=(-7.4, 0.5, deck - 0.05), color="Clay")
    fin.bevel(0.08, "Clay Light", where=lambda p: p.z > deck + 0.2)
    shop.add(fin.array(11, (1.0, 0, 0)))
    hatch = box((2.8, 2.8, 0.4), base=(5.6, 0.5, deck - 0.05), color="Cream", bevel=0.1, edge="Cream Light")
    hatch.panel("top", 0.4, 0.1, "Cream Dark", "Cream Dark")
    shop.add(hatch)

    # --- 3. parts used on both sides ---
    def bolt_at(x, z, out, r=0.18):
        return bolt((x, -out, z), r=r, h=0.08, color="Stone", top="Stone Light")

    def slats(w, h, count, x, out, z, frame, edge, dark, slat, rim=0.16):
        """A shallow frame with slats. Its back lies `out` studs in front of the box."""
        depth = 0.17
        f = box((w, depth, h), (0, -depth / 2, 0), frame, 0.035, edge)
        f.panel("front", rim, 0.11, dark, dark)
        step = (h - 2 * rim) / count
        tall = step * 0.68
        one = prism([(-0.03, 0), (-0.15, 0), (-0.09, tall), (-0.03, tall)], w - 2 * rim + 0.06, axis="X", color=slat)
        one.move(0, 0, -h / 2 + rim + (step - tall) / 2)
        return Group(f, one.array(count, (0, 0, step))).move(x, -out, z)

    shutter = lambda w, h, x, z: slats(w, h, 6, x, -0.13, z, "Teal", "Teal Light", "Teal Dark", "Teal Light")

    def awning(x, w, count):
        """Stripes that hang from the back of the recess, each with a flap in front."""
        parts, half = [], w / 2
        for i in range(count):
            color = "Clay" if i % 2 == 0 else "Cream Light"
            at = x + (i - (count - 1) / 2) * w
            parts.append(prism([(1.5, 11.94), (-0.1, 10.6), (-0.1, 10.36), (1.5, 11.70)], w, axis="X", at=(at, 0, 0), color=color))
            c = w * 0.22
            parts.append(prism([(-half, 10.63), (-half, 9.82 + c), (-half + c, 9.82), (half - c, 9.82), (half, 9.82 + c), (half, 10.63)],
                               0.2, at=(at, -0.13, 0), color=color))
        return Group(*parts)

    shop.add(north(awning(win_x, stripe, stripes)), west(awning(side_x, side_stripe, side_stripes)))

    # --- 4. the shop window ---
    front = []
    front.append(box((2 * win_w + 1.0, 0.7, 0.46), (win_x, 0.13, win_z - 0.2), "Clay", 0.08, "Clay Light"))
    for s in (-1, 1):
        front.append(box((0.4, 0.6, 3.7), base=(win_x + s * (win_w + 0.16), 0.18, win_z - 0.1), color="Cream", bevel=0.06, edge="Cream Light"))
        front.append(shutter(1.4, 3.2, win_x + s * (win_w + 1.14), 8.37))
    bar = 1.75
    for s in (-1, 1):
        front.append(box((0.26, 0.4, 3.5), base=(win_x + s * bar, 0.2, win_z - 0.1), color="Cream", bevel=0.04, edge="Cream Light"))
    front.append(box((2 * win_w + 0.2, 0.4, 0.4), (win_x, 0.25, 10.25), "Cream"))

    # the slanted board: s studs up along it, `off` studs in front of it
    slope = math.hypot(shelf_in - 0.05, shelf_top - win_z)
    uy, uz = (shelf_in - 0.05) / slope, (shelf_top - win_z) / slope
    facing = (0, -uz, uy)

    def lay(item, x, s, off=0.0):
        return place(item, (x, 0.05 + uy * s - uz * off, win_z + uz * s + uy * off), facing)

    def mouse():
        """A computer mouse of bread: a crust, and dough that puffed up as two buttons and a palm rest."""
        a, b, n = 0.9, 1.2, 18
        power = lambda v: math.copysign(abs(v) ** 0.8, v)
        rim = [(a * power(math.cos(t)), b * power(math.sin(t))) for t in (2 * math.pi * (i + 0.5) / n for i in range(n))]
        ring = lambda pts, k, y: [(x * k, y, z * k) for x, z in pts]
        crust = loft([ring(rim, 0.95, 0.06), ring(rim, 1.0, -0.22), ring(rim, 0.93, -0.36)], "Skin Tan")

        def keep(pts, inside):
            """The part of an outline where inside(x, z) >= 0. inside is a straight line."""
            out = []
            for p, q in zip(pts, pts[1:] + pts[:1]):
                f, g = inside(*p), inside(*q)
                if f >= 0:
                    out.append(p)
                if (f >= 0) != (g >= 0):
                    t = f / (f - g)
                    out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
            return out

        def puff(pts, color, top):
            cx, cz = (sum(p[i] for p in pts) / len(pts) for i in (0, 1))
            dome = lambda x, z: 0.35 * math.sqrt(max(0.0, 1 - (x / 1.08) ** 2 - (z / 1.4) ** 2))
            rings = []
            for k, low, share in ((1.0, 0.26, 0.0), (0.97, 0.34, 0.45), (0.84, 0.34, 0.85), (0.5, 0.36, 1.0)):
                pts_k = [(cx + (x - cx) * k, cz + (z - cz) * k) for x, z in pts]
                rings.append([(x, -low - share * dome(x, z), z) for x, z in pts_k])
            return loft(rings, [color, color, top, top])

        inner = [(x * 0.95, z * 0.95) for x, z in rim]
        gap = 0.09
        upper = keep(inner, lambda x, z: z - 0.1)
        parts = [crust, puff(keep(inner, lambda x, z: -0.06 - z), "Hair Blonde", "Hair Blonde Light"),
                 puff(keep(upper, lambda x, z: x - gap), "Hair Blonde", "Hair Blonde Light"),
                 puff(keep(upper, lambda x, z: -x - gap), "Hair Blonde", "Hair Blonde Light")]
        parts.append(cylinder(0.32, 0.27, (0, -0.63, 0.6), "Skin Tan Dark", 10, axis="X", bevel=0.05, edge="Skin Tan"))
        parts.append(pipe([(0, -0.14, 1.05), (0.04, -0.14, 1.33), (0.27, -0.14, 1.53), (0.62, -0.14, 1.5), (0.95, -0.14, 1.25), (1.1, -0.14, 0.9)],
                          0.14, "Skin Tan Light", 6))
        parts.append(box((0.36, 0.3, 0.42), (1.17, -0.15, 0.7), "Hair Blonde", 0.06, "Hair Blonde Light", rot=(0, -20, 0)))
        return Group(*parts)

    front.append(lay(mouse().rotate(x=4, y=-6), win_x - 0.15, 1.38, -0.09))

    def loaf(length, r, color="Hair Blonde", cuts=3, slash="Hair Blonde Light"):
        """A long loaf along X with its back at y = 0, and cuts across its front."""
        h = length / 2
        one = lathe([(r * 0.45, -h), (r * 0.88, -h + r * 0.45), (r, -h + r), (r, h - r), (r * 0.88, h - r * 0.45), (r * 0.45, h)],
                    8, color, axis="X", at=(0, -r * 0.85, 0))
        cut = box((0.11, 0.12, r * 1.15), (0, -r * 1.75, 0), slash, rot=(0, 28, 0))
        step = (length - 1.6 * r) / cuts
        return Group(one, cut.move(-step * (cuts - 1) / 2).array(cuts, (step, 0, 0)))

    # left of the mouse: a shelf with loaves
    left, right = win_x - (win_w + bar) / 2 - 0.05, win_x + (win_w + bar) / 2 + 0.05
    front.append(lay(loaf(1.4, 0.35), left, 0.42, -0.3))
    front.append(lay(loaf(1.25, 0.3, "Skin Tan", 2, "Skin Tan Light"), left, 1.04, -0.05))
    front.append(lay(box((1.5, 0.55, 0.13), (0, -0.23, 0), "Cream", 0.03, "Cream Light"), left, 1.5))
    boule = lathe([(0.62, 0.0), (0.68, 0.2), (0.5, 0.48), (0.2, 0.6)], 10, "Skin Tan", axis="front", colors=["Skin Tan", "Skin Tan", "Skin Tan Light"])
    cross = Group(*(box((0.12, 0.14, 0.72), (0, -0.57, 0), "Hair Blonde Light", rot=(0, t, 0)) for t in (42, -50)))
    front.append(lay(Group(boule, cross), left, 2.28))
    # right of it: baguettes in a basket
    for i, (dx, tall, tilt, color) in enumerate(((-0.4, 2.2, -7, "Hair Blonde"), (0.02, 2.5, 2, "Skin Tan"), (0.42, 2.1, 8, "Hair Blonde"))):
        stick = loaf(tall, 0.23, color, 4, "Hair Blonde Light").rotate(y=90 + tilt)
        front.append(lay(stick, right + dx, 0.5 + tall / 2, -0.04 if i == 1 else -0.13))
    basket = prism([(0.2, 0.03), (-0.23, 0.03), (-0.56, 0.98), (0.2, 0.98)], 1.36, axis="X", color="Clay")    # its front stands upright
    basket.bevel(0.06, "Clay Light", where=lambda p: p.y < 0)
    front.append(lay(basket, right, 0.0))
    front.append(lay(box((1.46, 0.87, 0.16), (0, -0.19, 0), "Clay Light", 0.04), right, 0.95))

    # --- 5. the door. Its surround is darker than the wall, so nobody takes it for a way through ---
    def port(half, height, cut):
        return [(-half, 0), (-half, height - cut), (-half + cut, height), (half - cut, height), (half, height - cut), (half, 0)]

    surround = prism(port(edge, door_h + 0.4, 0.45) + port(door_w, door_h, 0.28)[::-1], 0.5, at=(door_x, 0.13, 0), color="Clay")
    surround.bevel(0.07, "Clay Light", where=lambda p: p.y < -0.11 and p.z > 0.01)
    front.append(surround)
    front.append(box((2 * door_w + 0.1, 0.4, door_h + 0.05), base=(door_x, 0.25, 0), color="Clay Dark"))
    leaf_w, split = 2 * door_w - 0.16, 3.0
    for low, high in ((0.0, split), (split + 0.1, door_h - 0.08)):
        top = low > 0
        c = 0.25 if top else 0.001
        h = high - low
        outline = port(leaf_w / 2, h, c) if top else [(-leaf_w / 2, 0), (-leaf_w / 2, h), (leaf_w / 2, h), (leaf_w / 2, 0)]
        leaf = prism(outline, 0.3, at=(door_x, 0.14, low), color="Teal")
        leaf.bevel(0.05, "Teal Light", where=lambda p: p.y < 0)
        front.append(leaf)
        inside = box((leaf_w - 0.8, 0.12, h - 0.8), (door_x, 0.0, (low + high) / 2 + (0.05 if not top else 0)), "Teal Light", 0.05)
        front.append(inside)
        for z in (low + 0.7, high - 0.6):  # hinges
            front.append(box((0.8, 0.1, 0.24), (door_x - door_w + 0.42, -0.03, z), "Stone", 0.03, "Stone Light"))
            front.append(cylinder(0.12, 0.42, (door_x - door_w + 0.04, -0.06, z), "Stone", 6))
    front.append(box((leaf_w - 0.1, 0.1, 0.42), base=(door_x, -0.045, 0.0), color="Stone", bevel=0.03, edge="Stone Light"))
    front.append(box((0.3, 0.12, 0.95), (door_x + door_w - 0.36, -0.04, 3.75), "Stone", 0.03, "Stone Light"))
    front.append(cylinder(0.17, 0.12, (door_x + door_w - 0.36, -0.14, 3.95), "Stone Light", 8, axis="Y"))

    # --- 6. the sign: a painted croissant, hanging a little crooked ---
    sx, sz, tilt = door_x + 0.05, 9.45, 4.0
    sw, sh, sc = 3.7, 2.5, 0.4
    cutout = lambda w, h, c: [(-w, -h + c), (-w + c, -h), (w - c, -h), (w, -h + c), (w, h - c), (w - c, h), (-w + c, h), (-w, h - c)]
    board = prism(cutout(sw / 2, sh / 2, sc), 0.2, color="Teal", bevel=0.04, edge="Teal Light")
    face = prism(cutout(sw / 2 - 0.2, sh / 2 - 0.2, sc - 0.08), 0.1, at=(0, -0.09, 0), color="Cream Light")
    paint = []
    first, last, count = -18, 198, 5
    spine = lambda a: (1.0 * math.cos(math.radians(a)), 0.8 * math.sin(math.radians(a)) - 0.36)
    thick = lambda a: 0.09 + 0.4 * max(0.0, math.sin(math.pi * (a - first) / (last - first))) ** 0.8

    def crescent(angles, more, back, color, bulge=1.0):
        """A piece of a croissant between two angles, with an edge that bulges in the middle."""
        side = lambda a, way: tuple(p + way * (thick(a) * (bulge if way > 0 and a not in (angles[0], angles[-1]) else 1) + more) * f(math.radians(a))
                                    for p, f in zip(spine(a), (math.cos, math.sin)))
        points = [side(a, 1) for a in angles] + [side(a, -1) for a in reversed(angles)]
        return prism(points, 0.1, at=(0, back, 0), color=color)

    paint.append(crescent([first - 4 + (last - first + 8) * i / 10 for i in range(11)], 0.07, -0.12, "Skin Tan"))
    wide = (last - first) / count
    for i in range(count):
        a, b = first + wide * i + 3.5, first + wide * (i + 1) - 3.5
        paint.append(crescent([a, (a + b) / 2, b], 0, -0.155, "Hair Blonde" if i % 2 == 0 else "Hair Blonde Light", 1.12))
    paint = [p.rotate(y=-14) for p in paint]
    sign = Group(board, face, *paint).rotate(y=tilt).move(sx, 0.0, sz)
    front.append(sign)
    rod_z = 11.45
    front.append(cylinder(0.12, 3.5, (door_x, 0.0, rod_z), "Stone", 8, axis="X", bevel=0.04, edge="Stone Light"))
    for s in (-1, 1):
        x = sx + s * 1.3
        front.append(cylinder(0.08, rod_z - sz - sh / 2 + 0.35, (x, 0.0, (rod_z + sz + sh / 2 - 0.25 - s * 0.09) / 2), "Stone Dark", 6))
        front.append(box((0.3, 0.34, 0.5), (door_x + s * 1.75, 0.04, rod_z), "Stone", 0.05, "Stone Light"))

    # --- 7. the foot ---
    front.append(slats(2.8, 0.86, 2, win_x + 3.4, 0.07, 0.68, "Stone", "Stone Light", "Stone Dark", "Stone Light", 0.13))
    front += [bolt_at(-W + 0.35, 10.9, 0.05), bolt_at(W - 0.45, 10.9, 0.08)]
    for item in front:
        shop.add(north(item))

    # --- 8. the west side: a closed window, and the gas meter of the oven with its pipe to the roof ---
    side = [box((3.5, 0.7, 0.46), (side_x, 0.13, win_z - 0.2), "Clay", 0.08, "Clay Light"),
            box((3.2, 0.5, 3.5), base=(side_x, 0.22, win_z - 0.1), color="Cream", bevel=0.06, edge="Cream Light")]
    for s in (-1, 1):
        side.append(shutter(1.36, 3.0, side_x + s * 0.7, 8.44).move(0, -0.13, 0))
    mx = 2.6
    side.append(box((0.95, 0.5, 1.5), (mx, 0.08, 7.5), "Stone", 0.08, "Stone Light"))
    side.append(cylinder(0.3, 0.12, (mx, -0.17, 7.8), "Cream Light", 8, axis="Y"))
    side.append(box((0.5, 0.1, 0.14), (mx, -0.17, 7.15), "Stone Dark"))
    side.append(cylinder(0.24, 3.9, base=(mx, 0.08, 8.2), color="Stone", sides=8))
    side.append(cylinder(0.32, 0.26, (mx, 0.08, 10.2), "Stone Light", 8))
    side.append(slats(2.2, 0.86, 2, -1.2, 0.07, 0.68, "Stone", "Stone Light", "Stone Dark", "Stone Light", 0.13))
    side += [bolt_at(3.65, 10.9, 0.05), bolt_at(-3.55, 10.9, 0.08)]
    for item in side:
        shop.add(west(item))

    # Hidden sides against the walls: one color, so nothing flickers where parts end in the same plane.
    shop.paint("Cream Light", lambda c, n: (n.y > 0.99 and c.y > D - 0.005) or (n.x < -0.99 and c.x < -W + 0.005) or (n.z < -0.99 and c.z < 0.005))


run(MODEL, build)
