"""start_details: a departure board that never finishes loading, and a letter by air that flew into the wall."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from oc import *
from mathutils import Matrix, Vector

HANG = {"loading_board": 9.2, "paper_plane": 9.6}               # height of the underside above the street
MIDDLE = {"loading_board": Vector((0, -0.4, 1.4)), "paper_plane": Vector((0, -0.9, 1.0))}
SUN = Vector((0.75, -0.85, 1.0))                # from the southeast: both walls look south, so east is +X
WALL = ("show_wall", (0, 0, 0), 0)
BOARD, PLANE = (("loading_board", (0, 0, 9.2), 0),), (("paper_plane", (0, 0, 9.6), 0),)
# where players stand, seen from the wall below the piece. Their eyes are at 4.5
PLACES = (("straight, 10 studs", (0, -10)), ("straight, 40 studs", (0, -40)), ("from -X, 20 studs", (-15, -13)),
          ("from +X, 20 studs", (15, -13)), ("from -X, 40 studs", (-28, -28)), ("from +X, 40 studs", (28, -28)))
MORE = ((("from the start, along the wall", (-27, -6)), ("from the street to the Cold Hall", (10, -24))))      # where post_area hangs the plane


class Shown(Kit):
    """The kit with a Mist wall behind it, the sun as in the game, and enlarged pictures. Nothing of this is exported."""

    def examples(self, s):
        home, aim, layer = s.visible, s._aim, bpy.context.view_layer
        wall = s._helper("oc_start_details_show_wall", [box((120, 1, 16), base=(0, 0.5, 0), color="Mist")], (0, 0, 0))

        def sunny(view):
            view = aim(view)
            s.sun.rotation_euler = SUN.to_track_quat("Z", "Y").to_euler()
            return view

        s.visible, s._aim = [*home, wall], sunny
        out, _ = super().examples(s)
        for o in home:
            o.hide_render = True
        wall.hide_render = False

        for name, high in HANG.items():
            piece, title = self.find(home, name), name.replace("_", " ").upper()
            rest = piece.matrix_basis.copy()
            piece.matrix_basis = Matrix.Translation((0, 0, high))
            piece.hide_render = False
            spot, half = MIDDLE[name] + Vector((0, 0, high)), 2.5 if name == "loading_board" else 1.6

            def near(x, y):                     # the same place through a long lens
                at = Vector((x, y, 4.5))
                return s.eye(at, spot, 1100, 720, fov=math.degrees(2 * math.atan(half / (at - spot).length)))

            def pixels(label, x, y):            # what a player really gets to see
                wide = s.eye((x, y, 4.5), spot, 1920, 1080)
                out.append((f"{title}, {label}, THE PIXELS OF A 1080P SCREEN, 5X", wide[468:612, 850:1070].repeat(5, 0).repeat(5, 1)))

            for label, at in PLACES + (MORE if name == "paper_plane" else ()):
                out.append((f"{title}, {label}, enlarged".upper(), near(*at)))
            pixels("40 STUDS", 0, -40)
            pixels("40 STUDS AT AN ANGLE", -28, -28)
            s.sun.hide_render = True
            out.append((f"{title}, 10 STUDS, IN THE SHADE", near(0, -10)))
            out.append((f"{title}, 40 STUDS, IN THE SHADE", near(0, -40)))
            pixels("40 STUDS, IN THE SHADE", 0, -40)
            s.sun.hide_render = False
            wall.hide_render = True
            layer.material_override = s.black
            near(0, -40)
            s.floor.hide_render = True
            out.append((f"{title}, 40 STUDS, OUTLINE ONLY", s._render(1100, 720, (255, 255, 255))))
            layer.material_override = None
            wall.hide_render = False
            piece.matrix_basis = rest
            piece.hide_render = True

        for o in home:
            o.hide_render = False
        s.visible, s._aim = home, aim
        bpy.data.objects.remove(wall)
        return out, 4


MODEL = Model(
    name="start_details",
    kind="small prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Cream", "Mist", "Teal", "Graphite", "Ink", "Stone"],
    request="Blender/requests/014-ferry-post-office.md",
    kit=Shown([
        Item("loading_board", (-3, -0.6, 0, 3, 0, 3), 500, out=0),
        Item("paper_plane", (-1.5, -2.6, 0, 1.5, 0, 2), 500, out=0),
    ], show=[
        Show("the board, a player at 10 studs", [WALL, *BOARD], eye=((0, -10, 4.5), (0, 0, 8.5))),
        Show("the board, a player at 40 studs", [WALL, *BOARD], eye=((0, -40, 4.5), (0, 0, 8.5)), player=(3, -3, 0)),
        Show("the plane, a player at 10 studs", [WALL, *PLANE], eye=((0, -10, 4.5), (0, 0, 8.5))),
        Show("the plane, a player at 40 studs", [WALL, *PLANE], eye=((0, -40, 4.5), (0, 0, 8.5)), player=(3, -3, 0)),
    ]),
    closeups=[
        Closeup("board, from below", piece="loading_board", at=(0, -0.4, 1.5), size=6.4, view=(-0.4, -1, -0.45)),
        Closeup("flaps, boat and bracket", piece="loading_board", at=(-1.6, -0.45, 2.0), size=2.9, view=(-0.4, -1, 0.1)),
        Closeup("the empty end of the bar", piece="loading_board", at=(1.9, -0.45, 1.0), size=2.6, view=(0.4, -1, -0.2)),
        Closeup("board, along the wall", piece="loading_board", at=(0, -0.3, 1.5), size=6.0, view=(-1, -0.3, -0.2)),
        Closeup("board, back", piece="loading_board", at=(0, -0.3, 1.5), size=6.4, view=(0.5, 1, 0.3)),
        Closeup("nose in the wall", piece="paper_plane", at=(-0.7, -0.2, 0.9), size=2.0, view=(-0.5, -1, 0.1)),
        Closeup("nose from below", piece="paper_plane", at=(-0.7, -0.2, 0.9), size=2.0, view=(-0.4, -1, -0.6)),
        Closeup("tail", piece="paper_plane", at=(0.7, -1.4, 0.9), size=2.6, view=(0.6, -1, 0.1)),
        Closeup("wings from above", piece="paper_plane", at=(0, -1.1, 1), size=3.4, view=(-0.6, -1, 0.5)),
        Closeup("underside", piece="paper_plane", at=(0, -1.1, 1), size=3.4, view=(0.8, -0.6, -1)),
    ],
    known_problems=["As a black outline alone the board is a rectangle with two brackets: the bar, the flaps and the boat lie in front of it, so its colors tell what it is.",
                    "paper_plane: from the right of a reader (+X), at 45 degrees or more, you look almost along the wings and see the tail and the keel. Its place in post_area is 5 studs from a corner on that side, so only someone right next to it sees that."],
    notes=["The wall in the pictures is not part of the model.",
           "loading_board: only the backs of its two rails touch the wall at y = 0. The bar fills from -X to +X, so for a reader the empty bit is at the right.",
           "paper_plane: the nose goes in at (-0.86, 0, 0.93). The dent and the cracks lie on the wall between x -1.5 and 0 and z 0 and 1.26. They stick out 0.08 to 0.12, so they show on the raised panel of `wall_8` (0.04) when it hangs in the middle of that wall at height 9.6, as in `post_area`. They need a flat piece of wall behind them, so do not hang it higher."],
    rounds=8,
)

# --- the departure board ---
WIDE, HIGH = 5.8, 2.83                          # of its body
BACK, FRONT = -0.1, -0.5
FACE = FRONT + 0.12                             # the dark face
INNER, LOW, SPLIT = 5.28, 0.26, 1.38              # width and underside of the dark face, middle of the crossbar
GAP, STRIPES = 0.1, 5                          # dark edge around the bar, slanted stripes on it
EMPTY = 0.75                                    # what is still to load
ROWS = (2.29, 1.75)                             # middle of the two rows of flaps
FLAP = 0.46
COLUMNS = [(-1.06, 0.44), (-0.56, 0.44), (0.2, 0.44), (0.7, 0.44), (1.2, 0.44), (2.14, 0.86)]    # middle and width


def board(p):
    body = box((WIDE, BACK - FRONT, HIGH), (0, (FRONT + BACK) / 2, HIGH / 2), "Cream Light")
    body.bevel(0.09, "Cream", where=lambda c: c.y < FRONT + 0.01)
    body.panel("front", 0.17, FACE - FRONT, color="Graphite", side="Cream Dark")
    p.add(body)
    # two rails on the wall that grip it over the top
    hook = [(0, 0.12), (0, 3), (-0.44, 3), (-0.55, 2.89), (-0.55, 2.59), (-0.45, 2.59), (-0.45, 2.8), (-0.13, 2.8), (-0.13, 0.12)]
    for x in (-1.95, 1.95):
        p.add(prism(hook, 0.66, axis="X", at=(x, 0, 0), color="Stone Dark"))
        p.add(bolt((x, -0.55, 2.745), r=0.12, h=0.05, color="Stone", top="Stone Light"))
    # the loading bar lies in a trough of its own, below a heavy crossbar
    p.add(box((INNER + 0.1, 0.16, 0.16), (0, FACE - 0.01, SPLIT), "Cream Light"))
    p.add(box((INNER + 0.06, 0.06, SPLIT - LOW + 0.03), (0, FACE - 0.005, (SPLIT + LOW) / 2 - 0.015), "Ink"))
    x0, x1, low, high = -INNER / 2 + GAP, INNER / 2 - GAP - EMPTY, LOW + GAP, SPLIT - 0.08 - GAP
    p.add(box((x1 - x0, 0.12, high - low), ((x0 + x1) / 2, FACE - 0.05, (low + high) / 2), "Teal"))
    step, lean = (x1 - x0 - 0.1) / STRIPES, 0.42
    for i in range(STRIPES):
        x = x0 + 0.04 + step * i
        p.add(prism([(x, low + 0.02), (x + step * 0.45, low + 0.02), (x + step * 0.45 + lean, high - 0.02), (x + lean, high - 0.02)],
                    0.08, at=(0, FACE - 0.1, 0), color="Teal Dark"))
    # rows of blank split flaps, one of them turning
    for r, z in enumerate(ROWS):
        for i, (x, w) in enumerate(COLUMNS):
            color = "Mist" if 1 < i < 5 else "Cream Light"
            if (r, i) == (1, 3):
                p.add(box((w, 0.07, FLAP / 2), (x, FACE - 0.025, z + FLAP / 4), color))
                p.add(box((w, 0.06, FLAP / 2), (x, FACE - 0.03, z), color).move(0, 0, -FLAP / 4).rotate(x=-44, around=(x, FACE - 0.03, z)))
            else:
                p.add(box((w, 0.07, FLAP), (x, FACE - 0.025, z), color))
        a, b = COLUMNS[0][0] - 0.27, COLUMNS[-1][0] + 0.48
        p.add(box((b - a, 0.12, 0.05), ((a + b) / 2, FACE - 0.025, z), "Graphite"))
    # a small ferry
    y = FACE - 0.03
    p.add(prism([(-2.42, 1.52), (-1.8, 1.52), (-1.42, 1.94), (-2.52, 1.94)], 0.1, at=(0, y, 0), color="Cream Light"))
    p.add(box((0.66, 0.08, 0.28), (-2.14, y, 2.03), "Mist"))
    p.add(box((0.24, 0.1, 0.36), (-2.22, y, 2.31), "Teal"))


# --- the paper airplane ---
NOSE = Vector((-0.86, 0, 0.93))                 # where it goes into the wall: on the raised panel of wall_8, which ends 1.26 above the origin
# it comes from the right of a reader and leans over, so its top and both wings show to players in front, at the left and at the right
TURN = (Matrix.Rotation(math.radians(50), 3, "Z") @ Matrix.Rotation(math.radians(3), 3, "X") @ Matrix.Rotation(math.radians(-48), 3, "Y"))
LONG, SPAN, KEEL = 2.72, 1.17, 0.54             # from tip to tail, half the width of the wings, depth of the keel
LIFT, HALF, PAPER = 0.14, 0.15, 0.09            # wing tips, half the width of the keel at the wings, thickness
TIP = NOSE + TURN @ Vector((0, 0.3, 0))         # inside the wall

def tail(x, z):
    return TIP + TURN @ Vector((x, -LONG, z))


def toward(p, y):
    """From a point of the tail toward the tip, until it reaches this y."""
    return TIP + (p - TIP) * ((y - TIP.y) / (p.y - TIP.y))


def on_wing(side, along, out, lift=0.0):
    """A point on top of a wing. along: 0 at the tip, 1 at the tail. out: 0 at the fold, 1 at the edge."""
    a, b = tail(side * (HALF - 0.06), PAPER), tail(side * SPAN, LIFT + PAPER)
    n = (a - TIP).cross(b - TIP).normalized()
    n = n if (TURN @ Vector((0, 0, 1))).dot(n) > 0 else -n
    return TIP + (a.lerp(b, out) - TIP) * along + n * lift


def sheet(side, corners, color, high=0.03, low=-0.025):
    """A thin layer on a wing. corners: (along, out)."""
    n = len(corners)
    v = [on_wing(side, *c, h) for h in (low, high) for c in corners]
    f = [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    return raw(v, f, color)


def crack(angle, start, long, way):
    """A short, sharp crack that points away from the nose. Long, thin and bent ones looked like the legs of an insect."""
    line = [(0, 0, 0.085), (0.45, 0.012, 0.038), (1, -0.01, 0.011)]           # along, aside, half width
    d = Vector((math.cos(math.radians(angle)), 0, math.sin(math.radians(angle))))
    side = Vector((-d.z, 0, d.x)) * way
    at = lambda t, s: NOSE + d * (start + long * t) + side * s
    edge = [at(t, s + w) for t, s, w in line] + [at(t, s - w) for t, s, w in reversed(line)]
    return prism([(q.x, q.z) for q in edge], 0.08, at=(0, -0.04, 0), color="Mist Dark")


def plane(p):
    ring = [(-SPAN, LIFT), (-HALF, 0), (0, -KEEL), (HALF, 0), (SPAN, LIFT),
            (SPAN, LIFT + PAPER), (HALF - 0.06, PAPER), (0, -KEEL + 0.28), (-HALF + 0.06, PAPER), (-SPAN, LIFT + PAPER)]
    ends = [tail(x, z) for x, z in ring]
    nose = [toward(q, -0.015) for q in ends]
    thicker = TURN @ Vector((0, 0, -0.08))      # or the paper ends paper-thin
    nose = [q + thicker * (i < 5) for i, q in enumerate(nose)]
    nose[7] = (nose[6] + nose[8]) / 2             # the fold closes toward the nose
    v = ends + [Vector((q.x, -0.015, q.z)) for q in nose]
    f = [tuple(reversed(range(10))), tuple(range(10, 20))] + [(i, (i + 1) % 10, (i + 1) % 10 + 10, i + 10) for i in range(10)]
    c = ["Cream", "Cream", "Cream Light", "Cream", "Cream", "Cream Light", "Cream Dark", "Cream Light", "Mist Dark", "Mist Dark", "Cream Light", "Cream Dark"]
    p.add(raw(v, f, c))
    # the second layer of paper on both wings
    for side in (-1, 1):
        p.add(sheet(side, [(0.24, 0.05), (0.8, 0.05), (0.24, 0.95)], "Cream"))
    # a stamp and an address. Both lie square to the fold, so what counts is along * out
    row = lambda side, a, b, near, far, *look: p.add(sheet(side, [(a, near / a), (b, near / b), (b, far / b), (a, far / a)], *look))
    row(-1, 0.78, 0.95, 0.32, 0.72, "Teal Dark", 0.04)
    row(-1, 0.835, 0.895, 0.45, 0.59, "Cream Light", 0.07, 0.0)
    for a, near in ((0.52, 0.27), (0.62, 0.41), (0.74, 0.55)):
        row(1, a, 0.92, near, near + 0.065, "Stone Dark", 0.03)
    # the dent slopes down into a dark hole. Its upper side lies in its own shade, its lower side catches light
    rim = [(12, 0.4), (55, 0.33), (95, 0.29), (140, 0.33), (185, 0.4), (230, 0.35), (278, 0.42), (322, 0.38)]
    n = len(rim)
    at = lambda a, r, y: NOSE + Vector((math.cos(math.radians(a)) * r, y, math.sin(math.radians(a)) * r))
    v = [at(a, r, 0) for a, r in rim] + [at(a, r * 0.92, -0.12) for a, r in rim] + [at(a + 8, 0.13 + 0.14 * r, -0.065) for a, r in rim]
    f = [tuple(reversed(range(n))), tuple(range(2 * n, 3 * n))]
    f += [(i + k, (i + 1) % n + k, (i + 1) % n + n + k, i + n + k) for k in (0, n) for i in range(n)]
    slope = ["Stone", "Stone Dark", "Stone Dark", "Stone", "Mist Dark", "Mist Light", "Mist Light", "Mist Dark"]
    p.add(raw(v, f, ["Mist Dark", "Graphite"] + ["Mist Dark"] * n + slope))
    # sharp cracks run on from the corners of the dent
    for a, start, long, way in ((152, 0.27, 0.2, -1), (190, 0.32, 0.3, 1), (222, 0.3, 0.2, 1), (264, 0.34, 0.36, 1), (300, 0.34, 0.19, -1)):
        p.add(crack(a, start, long, way))

def build(m):
    board(m.part("loading_board"))
    plane(m.part("paper_plane"))


run(MODEL, build)
