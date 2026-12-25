"""post_parcels: three parcels in a crooked stack on the roof of the sorting kiosk, with a television antenna on top."""
import json
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from mathutils import Matrix, Vector

from oc import *
from oc.kit import Item, Kit, Show
from oc.render import _enlarge

ROOF = 12                                        # it stands on the sorting kiosk, this high
STANDS = [("", (0, 0, ROOF), 0)]
MIDDLE = (-4, -76.5)                             # the place of the origin in the plan
PLAN = Path(__file__).resolve().parents[3] / "Docs/maps/boardwalk.json"

# Where players stand, seen from the origin, from pieces.md
EYES = (("the start of the defenders", (0, -18)), ("the yard, west", (18, -20)), ("the yard, southeast", (-24, 14)), ("the square, in line", (4, 64)),
        ("the square, further south", (6, 96)), ("Steps", (-12, 116)), ("the Bakery, through A3", (96, 2)), ("the Bakery, far", (108, 16)),
        ("the Cold Hall, through B3", (-92, 0)), ("the Cold Hall, far", (-114, 10)), ("the street to the Cold Hall", (-59, 0)))


def town():
    """Everything in the plan that is not a street, 16 high, and all cover with its own height."""
    plan = json.loads(PLAN.read_text(encoding="utf-8-sig"))
    free = [a["rect"] for a in plan["areas"]]
    xs = sorted({-130, 130} | {v for r in free for v in (r[0], r[2])})
    zs = sorted({-116, 112} | {v for r in free for v in (r[1], r[3])})
    out = []

    def add(x0, z0, x1, z1, high, color, cap):
        at, size = (MIDDLE[0] - (x0 + x1) / 2, (z0 + z1) / 2 - MIDDLE[1]), (x1 - x0, z1 - z0)
        out.append(box((*size, high - 2), base=(*at, 0), color=color))
        out.append(box((*size, 2), base=(*at, high - 2), color=cap))

    for z0, z1 in zip(zs, zs[1:]):
        start = None
        for x0, x1 in zip(xs, xs[1:]):
            solid = not any(r[0] < x1 and r[2] > x0 and r[1] < z1 and r[3] > z0 for r in free)
            if solid and start is None:
                start = x0
            if not solid and start is not None:
                add(start, z0, x0, z1, 16, "Mist", "Cream")
                start = None
        if start is not None:
            add(start, z0, xs[-1], z1, 16, "Mist", "Cream")
    for c in plan["cover"]:
        add(*c["rect"], c["height"], "Cream Light", "Cream Light")
    return out


class Landmark(Kit):
    """A kit that shows its piece on the kiosk, among the buildings of the plan, and its black outline from the eyes of players."""

    def examples(self, s):
        home = s.visible[0]
        rest, floor = home.matrix_basis.copy(), s.floor.location.z
        home.matrix_basis = Matrix.Translation((0, 0, ROOF))
        s.floor.location.z = -0.012
        around = s._helper("oc_town", town(), (0, 0, 0))
        plain, paint, gray = home.data.materials[0], around.data.materials[0], s._flat("oc_gray", (0.72, 0.72, 0.72))
        out = []

        def look(eye, aim, fov, w=900, h=700, sky=(191, 224, 242)):
            eye, aim = Vector(eye), Vector(aim)
            s._aim(eye - aim)
            s.sun.rotation_euler = Vector((-0.8, 0.75, 1.15)).to_track_quat("Z", "Y").to_euler()      # southeast, as in the game
            s.cam.location = eye
            s.cam.data.type, s.cam.data.sensor_fit, s.cam.data.angle = "PERSP", "VERTICAL", math.radians(fov)
            return s._render(w, h, sky)

        around.hide_render = False
        for one in self.show:
            s.floor.hide_render = False
            s.show_dummy(one.player)
            s.dummy.location.z = 0
            out.append((one.label.upper(), look(*one.eye, 70)))
        s.show_dummy()
        for label, p in EYES:
            eye, aim = Vector((*p, 4.5)), Vector((0, 0, ROOF + 10.4))
            fov = 2 * math.degrees(math.atan(12.4 / (aim - eye).length))
            s.floor.hide_render, around.hide_render = False, False
            out.append((f"from {label}, zoomed in".upper(), look(eye, aim, fov)))
            s.floor.hide_render = True
            home.data.materials[0], around.data.materials[0] = s.black, gray
            out.append((f"from {label}, black".upper(), look(eye, aim, fov, sky=(255, 255, 255))))
            home.data.materials[0], around.data.materials[0] = plain, paint
        around.hide_render = True
        far = 1080 / (2 * 100 * math.tan(math.radians(35)))
        for label, view in (("north", (0, -1, -0.12)), ("west", (1, 0, -0.12)), ("south", (0, 1, -0.12)), ("east", (-1, 0, -0.12))):
            out.append((f"FROM 100 STUDS IN THE {label.upper()}, as many pixels as on a 1080p screen",
                        _enlarge(s.fit(view, 0, 0, per_stud=far, background=(191, 224, 242)), 900, 700)))
        bpy.data.objects.remove(around)
        home.matrix_basis, s.floor.location.z = rest, floor
        return out, 4


MODEL = Model(
    name="post_parcels",
    kind="landmark",
    size=None,
    max_triangles=0,
    colors=["Sand", "Clay", "Cream", "Teal", "Stone", "Gunmetal"],
    request="Blender/requests/014-ferry-post-office.md",
    origin="custom",
    kit=Landmark([Item("", (-8.3, -7.5, 0, 8.3, 7.5, 23), 5000, out=0)], together=True, show=[
        Show("a player's view from the start", STANDS, player=(3, -14, 0), eye=((0, -20.5, 4.5), (0, 0, 20))),
        Show("a player's view from the yard, west", STANDS, player=(15, -13, 0), eye=((18, -20, 4.5), (2, 0, 17))),
        Show("a player's view from the square", STANDS, player=(3, 45, 0), eye=((4, 64, 4.5), (0, 0, 14))),
        Show("a player's view from the Bakery", STANDS, player=(76, 3, 0), eye=((96, 2, 4.5), (0, 0, 14))),
    ]),
    closeups=[
        Closeup("bow and antenna, from the southeast", at=(-1, 0, 16), size=13, piece="", view=(-0.9, 0.8, 0.25)),
        Closeup("the open end, from the southwest", at=(5, 1, 8.5), size=9, piece="", view=(1, 0.6, -0.3)),
        Closeup("the north side", at=(0, -3, 7), size=16, piece="", view=(-0.25, -1, -0.1)),
        Closeup("the dented corner", at=(5.8, -5, 5), size=6.5, piece="", view=(0.7, -1, 0.35)),
        Closeup("the east side", at=(-4, 0, 7), size=15, piece="", view=(-1, -0.1, -0.1)),
        Closeup("the south side", at=(0, 3, 7), size=16, piece="", view=(0.1, 1, -0.1)),
    ],
    known_problems=[
        "From the southeast of the yard (-24, 14) the top parcel and the bow hide most of the antenna: only its highest crossbar shows above the bow. Parcels and bow are clear there.",
        "From the start of the defenders (0, -18) players look up at about 50 degrees, so the three crossbars lie close together and slant.",
        "Through B3 (-92, 0) only the upper part of the antenna shows, and from Steps (-12, 116) only the bow with a corner of the top parcel: buildings hide the rest.",
    ],
    notes=[
        "Middle of each parcel's underside: the lowest at (0, 0, 0), the middle one at (0.51, -0.32, 6.22), the top one at (-1.24, 0.31, 10.42). The top of the highest parcel lies at 14.2 in its middle.",
        "The top of every parcel slopes 3 to 6 degrees, so the next one lies flat on it and leans. Only the tape and the string, 0.14 and 0.26 thick, sink into the parcel above or below.",
        "The black pictures use the buildings and the cover of Docs/maps/boardwalk.json. The windmill tower counts there as a full block of 8 x 8 studs and 30 high, so the picture from Steps may hide more than the finished windmill does. That was not compared.",
    ],
    rounds=5,
)


def build(m):
    # --- measurements: size, place on the one below, turn, and how far the top slopes along x and y in degrees ---
    low = ((13.0, 11.2, 6.2), (0, 0), 9, (3.5, 1.5))
    mid = ((10.8, 8.8, 4.1), (0.45, -0.4), -30, (-5.5, 2.5))
    top = ((8.2, 6.4, 3.8), (-1.7, 0.2), -14, (4.0, 0))
    tape, tape_t = 2.6, 0.14                     # width and thickness of the tape
    cord, cord_t = 0.62, 0.26                    # the same for the string
    height = 22.2                                # the top of the antenna

    p = m.part()

    class Parcel:
        """A box whose top slopes a little, so the next one leans. Everything on it slopes along."""

        def __init__(self, under, size, at, turn, slope):
            self.w, self.d, self.h = size
            self.ax, self.ay = (math.tan(math.radians(t)) for t in slope)
            self.at = under @ Matrix.Translation((*at, 0)) @ Matrix.Rotation(math.radians(turn), 4, "Z")
            up = Vector((-self.ax, -self.ay, 1)).normalized()
            self.lid = Matrix.Translation((0, 0, self.h)) @ Vector((0, 0, 1)).rotation_difference(up).to_matrix().to_4x4()
            self.top = self.at @ self.lid

        def add(self, *items):
            for one in items:
                for s in one.shells:
                    s.v = [Vector((q.x, q.y, q.z + q.z / self.h * (q.x * self.ax + q.y * self.ay))) for q in s.v]
                    p.add(s.transform(self.at))

        def on(self, *items):
            """On its top, with (0, 0, 0) in the middle of it."""
            for one in items:
                p.add(one.transform(self.top))

        def side(self, side, x, z, one):
            """Something flat that faces the front, against a side. x: from the middle, z: height of its middle."""
            reach = self.d if side in ("front", "back") else self.w
            self.add(one.move(x, -reach / 2, z).face(side))

        def band(self, wide, thick, x=0, along="y", color="Cream Light", edge=None, bevel=0.05):
            """Around the parcel: over the top and down both sides."""
            size = (wide, self.d + 2 * thick, self.h + thick - 0.08) if along == "y" else (self.w + 2 * thick, wide, self.h + thick - 0.08)
            self.add(box(size, base=(x, 0, 0.08) if along == "y" else (0, x, 0.08), color=color, bevel=bevel, edge=edge))

    def dent(body, corner, along, deep):
        """A corner that got a knock. along: how far the dent runs along the three edges, deep: how far the point is pushed in."""
        c = Vector(corner)
        way = Vector([-1 if v > 0 else 1 for v in c])
        point = c + Vector([a * b for a, b in zip(way, deep)])
        ends = [c + Vector([way[k] * along[k] if i == k else 0 for i in range(3)]) for k in range(3)]
        return body.cut(raw([point] + [point + (q - point) * 6 for q in ends], [(0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 3, 2)], "Clay"))

    # --- small things on the parcels ---
    def stamp(size, tilt=0, tower=False):
        """A square stamp with its toothed edge, and a small boat or lighthouse on it."""
        n, r = 4, size / 2
        step = size / n
        one = []                                 # one side: from the lower left corner to the right, with n - 1 bites and half a bite at each corner
        for i in range(n):
            a = -r + step * i
            one += [(a + step * 0.24, -r), (a + step * 0.76, -r), (a + step, -r + step * 0.3)]
        one[-1] = (r - step * 0.12, -r + step * 0.12)
        pts = [(x * c - z * s, x * s + z * c) for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1)) for x, z in one]
        k = size * 0.36
        picture = [((-0.42, -0.72), (0.42, -0.72), (0.24, 0.2), (-0.24, 0.2)), ((-0.4, 0.3), (0.4, 0.3), (0.4, 0.42), (0, 0.8), (-0.4, 0.42))] if tower else \
            [((-0.62, -0.3), (-0.38, -0.66), (0.38, -0.66), (0.62, -0.3)), ((-0.08, -0.16), (0.55, -0.16), (-0.08, 0.72))]
        items = [prism(pts, 0.2, "Y", (0, -0.02, 0), "Cream Light"), box((2 * k, 0.2, 2 * k), (0, -0.08, 0), "Teal"),
                 *[prism([(a * k, b * k) for a, b in q], 0.2, "Y", (0, -0.14, 0), "Cream Light") for q in picture]]
        return Group(*items).rotate(y=tilt)

    def label(w, h, tilt=0):
        """An address without words."""
        items = [box((w, 0.2, h), (0, -0.02, 0), "Cream Light")]
        for z, l in ((0.26, 0.74), (0, 0.56), (-0.26, 0.66)):
            items.append(box((w * l, 0.2, h * 0.12), (-w * (0.82 - l) / 2, -0.07, z * h), "Stone Dark"))
        return Group(*items).rotate(y=tilt)

    def arrows(h):
        """This side up."""
        one = [(-0.16, 0), (0.16, 0), (0.16, 0.5), (0.42, 0.5), (0, 1), (-0.42, 0.5), (-0.16, 0.5)]
        items = [prism([((x + k) * h, (z - 0.5) * h) for x, z in one], 0.2, "Y", (0, -0.02, 0), "Teal Dark") for k in (-0.52, 0.52)]
        return Group(*items, box((2.0 * h, 0.2, 0.16 * h), (0, -0.02, -0.72 * h), "Teal Dark"))

    def glass(h):
        """Careful, this breaks: a glass with a crack."""
        cup = [(-0.27, 0.5), (-0.3, 0.12), (-0.18, -0.06), (-0.06, -0.12), (-0.06, -0.38), (-0.24, -0.42), (-0.24, -0.5),
               (0.24, -0.5), (0.24, -0.42), (0.06, -0.38), (0.06, -0.12), (0.18, -0.06), (0.3, 0.12), (0.27, 0.5),
               (0.12, 0.5), (0.01, 0.32), (0.12, 0.22), (0.0, 0.04), (0.03, 0.24), (-0.09, 0.32), (0.02, 0.5)]
        return prism([(x * h, z * h) for x, z in cup], 0.2, "Y", (0, -0.02, 0), "Teal Dark")

    # --- 1. the lowest and largest: tape over the middle, one corner dented ---
    one = Parcel(Matrix.Identity(4), *low)
    body = box(low[0], base=(0, 0, 0), color="Clay Dark", bevel=0.15, edge="Clay")
    dent(body, (one.w / 2, -one.d / 2, one.h), (2.5, 2.2, 2.1), (1.15, 1.05, 0.95))
    one.add(body)
    one.band(tape, tape_t)
    one.side("front", 3.9, 3.6, stamp(2.7, 4))
    one.side("back", -4.0, 3.7, stamp(2.7, -5, True))
    one.side("back", 3.9, 3.6, label(4.0, 2.7, 3))
    one.side("right", 2.6, 3.4, glass(3.2))
    one.side("left", 2.6, 3.7, stamp(2.9, 5))

    # --- 2. the one in the middle: both ends came open ---
    two = Parcel(one.top, *mid)
    body = box(mid[0], base=(0, 0, 0), color="Sand Dark", bevel=0.13, edge="Sand")
    for s in ("left", "right"):
        body.panel(s, 0.32, 0.45, "Clay Dark", "Sand Dark")
    two.add(body)
    for s, way in (("right", 1), ("left", -1)):
        for k in (-1, 1):                        # the inner flaps, not quite closed
            wide = two.d / 2 - 0.75
            two.add(box((0.3, wide, two.h - 1.0), (way * (two.w / 2 - 0.36), k * (wide / 2 + 0.28), two.h / 2), "Sand"))
    two.side("front", -2.6, 2.2, label(4.2, 2.5, 3))
    two.side("front", 3.4, 2.4, stamp(2.3, -4, True))
    two.side("back", 2.9, 2.35, stamp(2.5, 4))
    two.side("back", -2.7, 2.2, arrows(1.9))
    for way, angle, long in ((1, 30, 1.9), (-1, -38, 2.1)):
        flap = Group(box((two.d - 0.5, long, 0.4), (0, -long / 2 + 0.2, -0.2), "Sand Dark", 0.08, "Sand").paint("Sand", "bottom"),
                     box((1.7, long + 0.5, 0.5), (0.3, -long / 2 - 0.02, -0.17), "Cream Light", 0.05))
        two.on(flap.rotate(x=-angle).rotate(z=90 * way).move(way * (two.w / 2 - 0.08), 0, 0.02))

    # --- 3. the smallest: string with a bow, and the antenna ---
    three = Parcel(two.top, *top)
    body = box(top[0], base=(0, 0, 0), color="Clay", bevel=0.13, edge="Clay Light")
    three.add(dent(body, (three.w / 2, three.d / 2, three.h), (1.7, 1.5, 1.5), (0.8, 0.7, 0.65)))
    tie = -2.7                                   # where the string crosses, along its length
    three.band(cord, cord_t, tie, "y", "Cream Dark", "Cream", 0.08)
    three.band(cord, cord_t - 0.03, 0, "x", "Cream Dark", "Cream", 0.08)
    three.side("front", 1.6, 1.95, stamp(2.3, 5))
    three.side("back", -1.3, 1.95, stamp(2.2, -4, True))
    three.side("right", -1.7, 2.05, label(2.3, 1.7, 3))

    knot = []
    for way in (-1, 1):
        loop = [(0, 0.4), (0.95, 1.75), (1.9, 2.55), (2.75, 2.5), (3.0, 1.7), (2.4, 0.95), (1.3, 0.5), (0.2, 0.42)]
        knot.append(pipe([(0, way * a, b) for a, b in loop], 0.34, "Cream Dark", 6))
        knot.append(pipe([(0.1, way * 0.2, 0.55), (0.9, way * 0.75, 0.62), (1.7, way * 1.35, 0.42)], 0.28, "Cream Dark", 6))
    knot.append(box((1.15, 1.15, 1.1), (0, 0, 0.62), "Cream", 0.2, "Cream Light"))
    three.on(Group(*knot).move(tie, 0, 0))

    foot = three.top @ Vector((1.75, -1.1, 0))
    lean, turn = (-4, 2), -61                    # it leans away from the start of the defenders, and its bars show from all four sides
    tall = height - foot.z
    antenna = [box((1.7, 1.7, 0.45), base=(0, 0, -0.1), color="Gunmetal", bevel=0.1, edge="Gunmetal Light"),
               cylinder(0.55, 0.9, base=(0, 0, 0.2), color="Gunmetal", sides=8, bevel=0.08, edge="Gunmetal Light"),
               cylinder(0.34, tall, base=(0, 0, 0), color="Gunmetal", sides=8)]
    for down, long, off in ((0.7, 5.2, 0.3), (2.15, 4.0, -0.25), (3.6, 2.7, 0.15)):
        antenna.append(box((0.6, long, 0.6), (0, off, tall - down), "Gunmetal", 0.1, "Gunmetal Light"))
    p.add(Group(*antenna).rotate(z=turn).rotate(x=lean[0], y=lean[1]).move(*foot))


run(MODEL, build)
