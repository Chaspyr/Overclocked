"""laundry_line: washing that dries on two wide ribbon cables between three posts, over the street."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bmesh
import bpy
from mathutils import Matrix, Vector

from oc import *
from oc.body import loft
from oc.kit import Item, Kit, Show

ROOF = 16                                        # it stands on two roofs this high
STANDS = [("", (0, 0, ROOF), 0)]
LOW = 2.2                                        # below this there is nothing but posts

# The feet of the posts, and the area each may use: x from, y from, x to, y to
A, B, C = (-11.4, -12.0), (10.0, -12.0), (11.3, 11.9)
AREAS = {"A": (-12.8, -13.5, 12.8, -8.5), "B": (-12.8, -13.5, 12.8, -8.5), "C": (5.5, 6, 12.8, 13.5)}

# Where players stand, seen from the origin, from pieces.md
EYES = (("the yard, southeast corner", (-30, 28)), ("the yard, beside the machines", (-4, 20)), ("the street, west end", (41, 0.7)),
        ("the street, east end", (17, 0.7)), ("Ferry, at the barrier", (-1, 40)), ("Ferry, on the road", (-3, 48)))

# The buildings around it, from laundry_area.py, 16 high: x from, y from, x to, y to
HOUSES = ((-23, -45, 5, -8.3), (5, -45, 47, -4.3), (5, 5.7, 47, 31.7), (5, 31.7, 47, 75), (-45, -45, -35, 45), (-35, 31.7, -7, 75))


class Landmark(Kit):
    """A kit that shows its piece on the real buildings around it, its black outline from the eyes of players, and that measures the
    rules of pieces.md for the washing and the posts."""

    def examples(self, s):
        home = s.visible[0]
        rest, floor = home.matrix_basis.copy(), s.floor.location.z
        home.matrix_basis = Matrix.Translation((0, 0, ROOF))
        s.floor.location.z = -0.012
        walls = []
        for x0, y0, x1, y1 in HOUSES:
            size, mid = (x1 - x0, y1 - y0), ((x0 + x1) / 2, (y0 + y1) / 2)
            walls += [box((*size, 12), base=(*mid, 0), color="Sage"), box((*size, ROOF - 12), base=(*mid, 12), color="Teal")]
        house = s._helper("oc_house", walls, (0, 0, 0))
        gray = s._flat("oc_gray", (0.72, 0.72, 0.72))
        paint, plain = house.data.materials[0], home.data.materials[0]
        points = [home.matrix_basis @ v.co for v in home.data.vertices]
        out = []

        def look(eye, aim, fov, w=900, h=700, sky=(191, 224, 242)):
            eye, aim = Vector(eye), Vector(aim)
            s._aim(eye - aim)
            s.sun.rotation_euler = Vector((-0.8, 0.75, 1.15)).to_track_quat("Z", "Y").to_euler()      # southeast, as in the game
            s.cam.location = eye
            s.cam.data.type, s.cam.data.sensor_fit, s.cam.data.angle = "PERSP", "VERTICAL", math.radians(fov)
            return s._render(w, h, sky)

        def framed(eye):
            """Where to look, and how far to zoom in, to see all of it."""
            aim = sum(((p - eye).normalized() for p in points), Vector()).normalized()
            for _ in range(6):
                right = aim.cross(Vector((0, 0, 1))).normalized()
                up = right.cross(aim)
                a = [((p - eye).dot(right) / (p - eye).dot(aim), (p - eye).dot(up) / (p - eye).dot(aim)) for p in points if (p - eye).dot(aim) > 0.1]
                (x0, x1), (y0, y1) = ((min(q[k] for q in a), max(q[k] for q in a)) for k in (0, 1))
                aim = (aim + right * (x0 + x1) / 2 + up * (y0 + y1) / 2).normalized()
            return eye + aim, 2 * math.degrees(math.atan(max((y1 - y0) / 2, (x1 - x0) / 2 * 7 / 9) * 1.08))

        house.hide_render = False
        for one in self.show:
            s.floor.hide_render = False
            s.show_dummy(one.player)
            s.dummy.location.z = 0
            out.append((one.label.upper(), look(*one.eye, 70)))
        s.show_dummy()
        for label, p in EYES:
            eye = Vector((*p, 4.5))
            aim, fov = framed(eye)
            s.floor.hide_render = house.hide_render = False
            out.append((f"FROM {label.upper()}, zoomed in", look(eye, aim, fov)))
            s.floor.hide_render = True
            home.data.materials[0], house.data.materials[0] = s.black, gray
            out.append((f"FROM {label.upper()}, black, behind the roofs", look(eye, aim, fov, sky=(255, 255, 255))))
            house.hide_render = True
            out.append((f"FROM {label.upper()}, black, whole", look(eye, aim, fov, sky=(255, 255, 255))))
            home.data.materials[0], house.data.materials[0] = plain, paint
        bpy.data.objects.remove(house)
        home.matrix_basis, s.floor.location.z = rest, floor
        return out, 3

    def verify(self, objects, r):
        super().verify(objects, r)
        bm = bmesh.new()
        bm.from_mesh(objects[0].data)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
        spots, todo, shells = {"A": A, "B": B, "C": C}, set(bm.verts), []
        while todo:                              # the closed shapes it is made of
            stack, found = [todo.pop()], []
            while stack:
                v = stack.pop()
                found.append(v.co.copy())
                for e in v.link_edges:
                    w = e.other_vert(v)
                    if w in todo:
                        todo.discard(w)
                        stack.append(w)
            shells.append(found)
        feet, hangs, near, yard, top = {}, math.inf, math.inf, 0, max(v.co.z for v in bm.verts)
        for pts in shells:
            low = min(p.z for p in pts)
            owner = next((k for k, (x, y) in spots.items() if all(abs(p.x - x) < 1.9 and abs(p.y - y) < 1.9 for p in pts)), None)
            if low < LOW and owner:
                feet.setdefault(owner, []).extend(pts)
            else:                                # everything that doesn't start at a foot: braces, plugs, ribbon and washing
                hangs = min(hangs, low)
                if low < 11 and not owner:       # washing and its pegs
                    near = min([near] + [p.x for p in pts if p.y < -8])
        for f in bm.faces:                       # faces are flat, so also look between their corners
            c = [v.co for v in f.verts]
            for a, b in zip(c, c[1:] + c[:1]):
                yard += any(q.x < 5 and q.y > -8.3 for q in (a.lerp(b, i / 8) for i in range(9)))
        bm.free()
        area = {k: (min(p.x for p in v), min(p.y for p in v), max(p.x for p in v), max(p.y for p in v)) for k, v in sorted(feet.items())}
        if sorted(area) != ["A", "B", "C"]:
            r.error(f"Below {LOW} stand the posts {sorted(area)}, it must be A, B and C")
        for k, (x0, y0, x1, y1) in area.items():
            a = AREAS[k]
            if x0 < a[0] or y0 < a[1] or x1 > a[2] or y1 > a[3]:
                r.error(f"Post {k} leaves its area: {x0:.2f}, {y0:.2f} to {x1:.2f}, {y1:.2f}")
        if hangs < LOW:
            r.error(f"Something that isn't a post hangs at {hangs:.2f}, the least is {LOW}")
        if yard:
            r.error(f"{yard} edges lie above the yard, where x < 5 and y > -8.3")
        if not 12.2 <= top <= 15.8:
            r.error(f"The top is {top:.2f}, it must lie between 12.2 and 15.8")
        r.facts["line"] = [f"Top: {top:.2f}, so {top + ROOF:.2f} above the street", f"Lowest point of everything that isn't a post: {hangs:.2f}, so {hangs + ROOF:.2f} above the street",
                           f"Edges above the yard, where x < 5 and y > -8.3: {yard}",
                           f"Washing on line A-B begins at x {near:.2f}, so {near - A[0]:.2f} from the middle of the foot of post A"]
        r.facts["line"] += [f"Post {k}, its foot and its whole pole, the only things below {LOW} there: x {x0:.2f} to {x1:.2f}, y {y0:.2f} to {y1:.2f}" for k, (x0, y0, x1, y1) in area.items()]
        for text in r.facts["line"]:
            print("oc> MEASURED", text)

    def report(self, facts):
        return super().report(facts) + ["", "## Rules for the line", ""] + [f"- {t}" for t in facts.get("line", ())]


MODEL = Model(
    name="laundry_line",
    kind="landmark",
    size=None,
    max_triangles=0,
    colors=["Teal", "Cream", "Clay", "Stone", "Sand", "Mist", "Gunmetal"],
    request="Blender/requests/013-laundry-alley.md",
    origin="custom",
    kit=Landmark([Item("", (-12.8, -13.5, 0, 12.8, 13.5, 16), 6000, out=0)], together=True, show=[
        Show("a player's view from the yard, southeast corner", STANDS, player=(-22, 19, 0), eye=((-30, 28, 4.5), (0, -4, 15))),
        Show("a player's view from the street, west end", STANDS, player=(30, 2, 0), eye=((41, 0.7, 4.5), (0, 0, 14))),
        Show("a player's view from Ferry, on the road", STANDS, player=(-2, 34, 0), eye=((-3, 48, 4.5), (0, 0, 14))),
    ]),
    closeups=[
        Closeup("post B, where the lines meet", at=(10, -11.5, 12.5), size=7, piece="", view=(-0.7, 1, -0.35)),
        Closeup("shirt and pillowcase, from the yard", at=(-3.5, -12, 9.3), size=11, piece="", view=(-0.15, 1, -0.6)),
        Closeup("line B-C, from the street", at=(10.8, 0, 9), size=22, piece="", view=(1, 0, -0.55)),
        Closeup("line B-C, from the yard", at=(10.8, 0, 9), size=22, piece="", view=(-1, 0.6, -0.5)),
        Closeup("socks and pegs", at=(10.8, 0, 10), size=7, piece="", view=(1, 0.35, -0.3)),
        Closeup("ribbon and plug at post A", at=(-10.2, -12, 13), size=5, piece="", view=(0.2, 1, 0.5)),
        Closeup("foot of a post", at=(11.3, 11.9, 1), size=5, piece="", view=(1, 0.8, 0.5)),
        Closeup("line A-B, from behind", at=(0, -12, 9.5), size=22, piece="", view=(0.2, -1, 0.3)),
    ],
    known_problems=[
        "From the east end of the street (17, 0.7) players look up at 75 degrees. The washing looks low and wide there, so the ribbon, the socks and the pegs have to say what it is.",
        "From both places at the Ferry the roof hides most of line B-C, and what is left of it is seen along its length. Line A-B does the work there.",
    ],
    notes=["Mist Light is only on the socks. In the washing and at the posts nothing moves, and nothing glows."],
    rounds=4,
)

UP = Vector((0, 0, 1))
EDGE = 0.8                                       # half the width of the ribbon
WIRES = ("Teal Dark", "Cream Light", "Stone Dark", "Cream Light", "Clay", "Teal Dark")


class Line:
    """A ribbon that hangs between two points. Measured in studs along it, seen from above."""

    def __init__(self, start, end, sag, tilt, seen_from):
        self.a, self.b, self.sag, self.tilt = Vector(start), Vector(end), sag, tilt
        flat = Vector((self.b.x - self.a.x, self.b.y - self.a.y, 0))
        self.length, self.e = flat.length, flat.normalized()
        f = UP.cross(self.e)
        self.f = f if f.dot(Vector(seen_from)) > 0 else -f      # toward the players who look at it most

    def at(self, d):
        t = d / self.length
        return self.a.lerp(self.b, t) - UP * (4 * self.sag * t * (1 - t))

    def across(self, d):
        """The direction across the ribbon. Its front edge is higher, so players below see all of its underside."""
        k = min(1, max(0, (min(d, self.length - d) - 0.6) / 2.6))
        a = math.radians(self.tilt * k * k * (3 - 2 * k))
        return self.f * math.cos(a) + UP * math.sin(a)

    def point(self, d, y, z):
        """d along the line, y toward the front, z up, seen from the middle of the ribbon."""
        return self.at(d) + self.f * y + UP * z

    def edge(self, d, side):
        """The place of an edge of the ribbon as (y, z). side 1: the front, high one. -1: the back, low one."""
        k = self.across(d) * EDGE * side
        return k.dot(self.f), k.z

    def ribbon(self, steps):
        n, rings = len(WIRES), []
        w = 2 * EDGE / n
        for i in range(steps + 1):
            d = self.length * i / steps
            p, k = self.at(d), self.across(d)
            up = k.cross(self.e)
            up = up if up.z > 0 else -up
            ring = []
            for side in (1, -1):                 # the top from the back edge to the front one, and the underside back
                for j in range(n):
                    x = -EDGE + w * j
                    for u, h in ((0, 0.07), (0.3, 0.15), (0.7, 0.15)):
                        ring.append((side * (x + w * u), side * h) if j or u else (side * -EDGE, side * 0.07))
            rings.append([p + k * x + up * h for x, h in ring])
        return loft(rings, lambda band, s: (WIRES + WIRES[::-1])[s // 3])

    def put(self, shape, d, y=0.0, z=0.0, turn=0.0):
        """Place something built around (0, 0, 0): its x along the line, its -y toward the front. turn: how crooked it hangs."""
        s = (self.at(d + 0.5) - self.at(d - 0.5)).z
        shape.spin(-math.degrees(math.atan(s)) * 0.6 + turn, "Y")
        m = Matrix((self.e, -self.f, UP)).transposed().to_4x4()
        return shape.transform(Matrix.Translation(self.point(d, y, z)) @ m)


def cloth(rows, thick, colors):
    """A closed piece of cloth over a grid of points. colors: one name per band between two rows."""
    n, m = len(rows), len(rows[0])
    v = []
    for side in (1, -1):
        for i in range(n):
            for j in range(m):
                a = rows[min(i + 1, n - 1)][j] - rows[max(i - 1, 0)][j]
                b = rows[i][min(j + 1, m - 1)] - rows[i][max(j - 1, 0)]
                v.append(rows[i][j] + a.cross(b).normalized() * side * thick / 2)
    at = lambda side, i, j: side * n * m + i * m + j
    f, c = [], []
    for i in range(n - 1):
        for j in range(m - 1):
            f += [(at(0, i, j), at(0, i + 1, j), at(0, i + 1, j + 1), at(0, i, j + 1)), (at(1, i, j), at(1, i, j + 1), at(1, i + 1, j + 1), at(1, i + 1, j))]
            c += [colors[i]] * 2
        f += [(at(0, i, 0), at(1, i, 0), at(1, i + 1, 0), at(0, i + 1, 0)), (at(0, i, m - 1), at(0, i + 1, m - 1), at(1, i + 1, m - 1), at(1, i, m - 1))]
        c += [colors[i]] * 2
    for j in range(m - 1):
        f += [(at(0, 0, j), at(0, 0, j + 1), at(1, 0, j + 1), at(1, 0, j)), (at(0, n - 1, j), at(1, n - 1, j), at(1, n - 1, j + 1), at(0, n - 1, j + 1))]
        c += [colors[0], colors[-1]]
    return raw(v, f, c)


def folded(line, d0, d1, front, back, waves, color, slant=(0.0, 0.0), shift=(0.0, 0.0), amp=0.25, thick=0.32):
    """Cloth over the ribbon. front, back: [(part of the length, color of the band above it)], after the length of that layer.
    slant: how much longer a layer is at the far end. shift: how far its lower edge has slipped along the line."""
    rows, n = [], len(waves) - 1
    over = 0.15 + thick / 2 - 0.05

    def layer(side, length, bands, sl, sh):
        out = []
        for q, _ in bands:
            row = []
            for i, w in enumerate(waves):
                u = i / n
                d = d0 + (d1 - d0) * u
                y, z = line.edge(d, side)
                y = y * (1 - 0.5 * q) + side * (over + 0.02) + amp * w * q ** 0.7
                row.append(line.point(d + sh * q + (u - 0.5) * 0.3 * q, y, z - 0.05 - (length + sl * (u - 0.5)) * q))
            out.append(row)
        return out

    f, b = layer(1, front[0], front[1], slant[0], shift[0]), layer(-1, back[0], back[1], slant[1], shift[1])
    tops = []
    for side in (1, -1):
        row = []
        for i in range(n + 1):
            d = d0 + (d1 - d0) * i / n
            y, z = line.edge(d, side)
            row.append(line.point(d, y - side * 0.12, z + over))
        tops.append(row)
    rows = f[::-1] + tops + b
    colors = [c for _, c in front[1][:0:-1]] + [color] * 3 + [c for _, c in back[1][1:]]
    return cloth(rows, thick, colors)


def pegged(line, d0, d1, side, tops, length, waves, bands, slant=0.0, y=(0.0, 0.0), amp=0.25, thick=0.3, flare=0.2, sides=None):
    """Cloth that hangs from one edge of the ribbon. tops: how far each column starts above that edge, so it sags between the pegs.
    y: how far it stands out, at the top and at the bottom."""
    n, rows = len(waves) - 1, []
    for q, _ in bands:
        row = []
        for i, (w, top) in enumerate(zip(waves, tops)):
            u = i / n if sides is None else sides[i]
            d = d0 + (d1 - d0) * u
            ey, ez = line.edge(d, side)
            low = -length - slant * (u - 0.5)
            row.append(line.point(d + (u - 0.5) * flare * q, ey + side * 0.1 + y[0] + (y[1] - y[0]) * q + amp * w * q ** 0.7, ez + top + (low - top) * q))
        rows.append(row)
    return cloth(rows, thick, [c for _, c in bands[1:]])


def peg(line, d, side, drop=0.1, turn=0.0, color="Sand Dark", out=0.1):
    """A chunky clothes peg over an edge of the ribbon."""
    s = Group(prism([(-0.27, -0.8), (-0.05, -0.8), (0, -0.3), (0.05, -0.8), (0.27, -0.8), (0.3, 0.3), (0.2, 0.75), (-0.2, 0.75), (-0.3, 0.3)], 0.8, "Y", color=color),
              box((0.7, 0.92, 0.2), (0, 0, 0.12), "Stone Dark"))
    y, z = line.edge(d, side)
    return line.put(s, d, y + side * out, z - drop, turn)


def build(m):
    # --- measurements ---
    head, lean = 13.45, 0.45                     # height of the crossbars, and how far the posts lean outward at the top
    arm = 1.28                                   # half the length of a crossbar
    out = 1.45                                   # where a ribbon leaves its plug, from the middle of the post
    p = m.part()

    tops = {"A": Vector((A[0] - lean, A[1], head)), "B": Vector((B[0] + lean, B[1], head)), "C": Vector((C[0], C[1] + lean, head))}

    def between(a, b, drop=0.0):
        e = (tops[b] - tops[a]).normalized()
        return tops[a] + e * out, tops[b] - e * out

    ab = Line(*between("A", "B"), sag=1.35, tilt=38, seen_from=(0, 1, 0))
    bc = Line(*between("B", "C"), sag=1.35, tilt=2, seen_from=(1, 0, 0))

    # --- 1. three posts: a wide foot, a thick pole, and a braced crossbar under every plug ---
    def post(k, foot, lines):
        x, y = foot
        top = tops[k]
        p.add(box((2.4, 2.4, 0.45), base=(x, y, 0), color="Stone", bevel=0.14, edge="Stone Light"))
        p.add(box((1.5, 1.5, 0.5), base=(x, y, 0.4), color="Stone Dark", bevel=0.12, edge="Stone"))
        for a in (-1, 1):
            for b in (-1, 1):
                p.add(bolt((x + a * 0.9, y + b * 0.9, 0.45), "top", 0.17, 0.13, "Stone Dark", "Stone Light"))
        square = lambda c, h: [c + Vector((a * h, b * h, 0)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        p.add(loft([square(Vector((x, y, 0.8)), 0.46), square(top + UP * 0.1, 0.38)], "Clay Dark").bevel(0.09, "Clay"))
        p.add(box((1.02, 1.02, 0.34), Vector((x, y, 0.8)).lerp(top, 0.8), "Stone", 0.06, "Stone Light"))
        both = len(lines) > 1
        if both:                                 # where two crossbars meet, one solid bracket carries them
            down = (Vector((x, y, 0.8)) - top).normalized()
            p.add(loft([square(top + down * 2.2, 0.36), square(top - UP * 0.3, 0.98)], "Clay Dark").bevel(0.09, "Clay"))
        for i, (line, way) in enumerate(lines):
            e, f = line.e * way, line.f
            z = -0.06 * i                        # two crossbars on one post don't share a plane
            turn = Matrix((f, e, UP)).transposed().to_4x4()
            place = lambda s: s.transform(Matrix.Translation(top + UP * z) @ turn)
            p.add(place(prism([(-arm, 0.12), (-arm + 0.25, 0.4), (arm - 0.25, 0.4), (arm, 0.12), (arm, -0.2), (arm - 0.2, -0.4), (-arm + 0.2, -0.4), (-arm, -0.2)], 0.8 - 0.06 * i, "Y",
                              color="Clay Dark", bevel=0.07, edge="Clay")))
            for s in () if both else (-1, 1):    # the braces
                p.add(place(prism([(s * 0.2, -2.25), (s * 0.2, -1.7), (s * 0.72, -0.3), (s * 1.12, -0.3)], 0.42, "Y", color="Clay Dark")))
            # the long flat plug of the ribbon
            p.add(place(box((2.05, 1.15, 0.66), (0, 0.9, 0.02), "Gunmetal Light", 0.08)))
            p.add(place(box((2.2, 0.34, 0.86), (0, 1.38, 0.02), "Stone", 0.07, "Stone Light")))
            p.add(place(box((0.5, 0.6, 0.2), (0, 0.85, 0.42), "Gunmetal Light")))

    post("A", A, [(ab, 1)])
    post("B", B, [(ab, -1), (bc, 1)])
    post("C", C, [(bc, -1)])

    # --- 2. the ribbons ---
    p.add(ab.ribbon(12), bc.ribbon(12))

    # --- 3. the washing on A-B, from B to A. The last 3 studs beside A stay free ---
    on = lambda x: x - ab.a.x
    # a sheet over the line, its back layer longer and slipped to the side
    p.add(folded(ab, on(2.0), on(7.5), (5.6, [(0, ""), (0.45, "Teal"), (0.85, "Teal"), (1, "Teal Light")]), (7.6, [(0, ""), (0.5, "Teal"), (0.88, "Teal"), (1, "Teal Light")]),
                 [0.2, -0.8, 0.9, -0.6, 1, -0.7, 0.3], "Teal", slant=(0.9, -1.1), shift=(0.25, -0.5)))
    for d in (on(2.7), on(6.8)):
        p.add(peg(ab, d, 1, -0.15))

    # one shirt with short sleeves: a front, a back that shows in the wide neck, and two limp sleeves
    d, w = on(-1.4), 1.65
    sides = [0, 0.18, 0.31, 0.5, 0.69, 0.82, 1]
    p.add(pegged(ab, d - w, d + w, -1, [-0.42, 0.0, 0.12, -0.85, 0.12, 0.0, -0.42], 4.7, [0, 0.9, 0.1, -0.7, 0.5, -0.5, 0.2], [(0, ""), (0.2, "Cream Light"), (0.6, "Cream Light"), (0.92, "Cream Light"), (1, "Teal")],
                 slant=0.5, y=(0.16, 0.36), sides=sides))
    p.add(pegged(ab, d - w, d + w, -1, [-0.42, 0.0, 0.16, -0.12, 0.16, 0.0, -0.42], 4.9, [0, 0.3, -0.2, 0.3, -0.3, 0.3, 0], [(0, ""), (0.25, "Cream Dark"), (1, "Cream")],
                 slant=0.3, y=(-0.14, -0.3), sides=sides))
    for s in (-1, 1):
        way = Vector((s * 0.72, 0, -0.7)).normalized()
        across = Vector((-way.z, 0, way.x)) * s
        ring = lambda c, a, b: [c + across * x * a + Vector((0, y * b, 0)) for x, y in ((-1, -0.4), (-0.6, -1), (0.6, -1), (1, -0.4), (1, 0.4), (0.6, 1), (-0.6, 1), (-1, 0.4))]
        c = Vector((s * 1.3, 0, -1.2))
        sleeve = loft([ring(c, 0.66, 0.3), ring(c + way * 1.35, 0.74, 0.4), ring(c + way * 1.65, 0.76, 0.42), ring(c + way * 1.65, 0.55, 0.24), ring(c + way * 1.4, 0.5, 0.2)],
                      ["Cream Light", "Teal", "Teal", "Cream Dark"])
        y, z = ab.edge(d, -1)
        p.add(ab.put(sleeve, d, y - 0.08, z, 0))
        p.add(peg(ab, d + s * 0.72, -1))

    # a pillowcase, open at the bottom
    d, w = on(-6.4), 1.5
    p.add(pegged(ab, d - w, d + w, -1, [0.3, -0.3, -0.5, -0.3, 0.3], 4.3, [0, 0.5, 1, 0.5, 0], [(0, ""), (0.4, "Clay Light"), (0.76, "Clay Light"), (1, "Cream Light")], slant=-0.5, y=(0.1, 0.14), amp=0.5, flare=0.05))
    p.add(pegged(ab, d - w, d + w, -1, [0.28, -0.35, -0.55, -0.35, 0.28], 4.15, [0, -0.5, -1, -0.5, 0], [(0, ""), (0.5, "Clay"), (1, "Clay")], slant=-0.5, y=(-0.1, -0.14), amp=0.4, flare=0.05))
    for s in (-1, 1):
        p.add(peg(ab, d + s * (w - 0.3), -1))

    # --- 4. the washing on B-C, from B to C ---
    # a long towel over the line, with stripes and tassels
    d0, d1 = 3.2, 5.9
    stripes = [(0, ""), (0.62, "Sand"), (0.7, "Teal Dark"), (0.77, "Sand"), (0.85, "Teal Dark"), (1, "Sand")]
    p.add(folded(bc, d0, d1, (7.2, stripes), (4.6, stripes), [0.3, -0.5, 0.6, -0.4], "Sand", slant=(-0.3, 0.3), shift=(0.2, 0.0), amp=0.2))
    p.add(peg(bc, (d0 + d1) / 2, 1, -0.15))
    y, z = bc.edge((d0 + d1) / 2, 1)
    for i in range(4):
        u = i / 3 - 0.5
        p.add(bc.put(box((0.36, 0.26, 0.85), (0, 0, 0), "Cream Light", taper=0.7), (d0 + d1) / 2 + 0.2 + u * 2.5, y * 0.5 + 0.35 + (0.06, -0.1, 0.12, -0.08)[i], z - 7.5 + 0.3 * u))

    # two socks of one pair
    def sock(turn_heel, long):
        path = [(0, 0.15, 270, 0.6), (0, -0.55, 270, 0.6), (0, -0.62, 270, 0.52), (0, -1.0, 270, 0.52), (0, -1.4, 270, 0.52), (0, -long, 272, 0.55), (0.12, -long - 0.72, 305, 0.7), (0.62, -long - 0.98, 345, 0.62),
                (1.35, -long - 1.08, 355, 0.52), (1.72, -long - 1.08, 0, 0.46), (1.98, -long - 1.08, 0, 0.24)]
        rings = []
        for x, z, a, h in path:
            a = math.radians(a)
            n, c, t = Vector((-math.sin(a), 0, math.cos(a))), Vector((x, 0, z)), 0.36 if h > 0.3 else 0.2
            rings.append([c + n * h * i + Vector((0, t * j, 0)) for i, j in ((-1, -0.45), (-0.6, -1), (0.6, -1), (1, -0.45), (1, 0.45), (0.6, 1), (-0.6, 1), (-1, 0.45))])
        return loft(rings, ["Teal Dark", "Teal Dark", "Mist Light", "Teal Dark", "Mist Light", "Mist Light", "Teal Dark", "Mist Light", "Teal Dark", "Teal Dark"])

    for d, long, turn in ((8.65, 2.7, 3), (10.85, 3.0, -3)):
        y, z = bc.edge(d, -1)
        p.add(bc.put(sock(0, long), d, y - 0.4, z + 0.05, turn))
        p.add(peg(bc, d, -1, turn=turn, out=0.38))

    # a wide sheet on three pegs
    d0, d1 = 13.55, 19.5
    p.add(pegged(bc, d0, d1, -1, [0.3, -0.45, -0.7, -0.45, 0.3, -0.5, -0.75, -0.45, 0.3], 6.3, [0.2, -0.9, 0.5, 1, -0.6, -0.9, 0.8, 0.5, -0.4], [(0, ""), (0.35, "Cream Light"), (0.78, "Cream Light"), (0.86, "Clay"), (1, "Cream Light")],
                 slant=1.4, amp=0.32, flare=0.4))
    for d in (d0 + 0.25, (d0 + d1) / 2, d1 - 0.25):
        p.add(peg(bc, d, -1))


run(MODEL, build)
