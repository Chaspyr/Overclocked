"""laundry_details: a floppy disk that really is floppy, hung out to dry between two socks."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from oc import *
from oc.body import loft, place
from mathutils import Matrix, Vector

HANG = Vector((0, 0, 9.3))                      # its place in the game, above the street
SPOT = HANG + Vector((0, -0.4, 1.6))            # the middle of the piece
SUN = Vector((0.75, -0.85, 1.0))                # from the southeast: the wall looks south, so east is +X
WALL = ("show_wall", (0, 0, 0), 0)
UP = ("drying_floppy", tuple(HANG), 0)
# where players stand, seen from the wall below it, and the height of their eyes
PLACES = (("straight, 15 studs", (0, -15, 4.5)), ("from -X, 20 studs", (-14, -14, 4.5)), ("from +X, 20 studs", (14, -14, 4.5)),
          ("straight, 40 studs", (0, -40, 4.5)), ("40 studs, eyes 1.5 higher", (0, -40, 6)), ("at an angle, 40 studs", (28, -28, 4.5)))


class Shown(Kit):
    """The kit with a Sage wall behind it, the sun as in the game, and enlarged pictures. Nothing of this is exported."""

    def examples(self, s):
        home, aim, layer = s.visible, s._aim, bpy.context.view_layer
        wall = s._helper("oc_laundry_details_show_wall", [box((90, 1, 16), base=(0, 0.5, 0), color="Sage")], (0, 0, 0))

        def sunny(view):
            view = aim(view)
            s.sun.rotation_euler = SUN.to_track_quat("Z", "Y").to_euler()
            return view

        s.visible, s._aim = [*home, wall], sunny
        out, _ = super().examples(s)

        piece = self.find(home, "drying_floppy")
        rest = piece.matrix_basis.copy()
        piece.matrix_basis = Matrix.Translation(HANG)
        wall.hide_render = False

        def near(x, y, z=4.5):                  # the same place through a long lens
            at = Vector((x, y, z))
            return s.eye(at, SPOT, 1100, 720, fov=math.degrees(2 * math.atan(2.1 / (at - SPOT).length)))

        def pixels(label, x, y, z=4.5):         # what a player really gets to see
            wide = s.eye((x, y, z), SPOT, 1920, 1080)
            out.append((f"{label}, THE PIXELS OF A 1080P SCREEN, 5X", wide[468:612, 850:1070].repeat(5, 0).repeat(5, 1)))

        for label, at in PLACES:
            out.append((f"{label}, enlarged".upper(), near(*at)))
        pixels("FROM 15 STUDS", 0, -15)
        pixels("FROM 40 STUDS", 0, -40)
        pixels("FROM 40 STUDS AT AN ANGLE", 28, -28)
        s.sun.hide_render = True
        out.append(("STRAIGHT, IN THE SHADE, ENLARGED", near(0, -40)))
        pixels("FROM 40 STUDS, IN THE SHADE", 0, -40)
        s.sun.hide_render = False
        wall.hide_render = True
        layer.material_override = s.black
        near(0, -40)
        s.floor.hide_render = True
        out.append(("FROM 40 STUDS, OUTLINE ONLY", s._render(1100, 720, (255, 255, 255))))
        layer.material_override = None

        piece.matrix_basis = rest
        s.visible, s._aim = home, aim
        bpy.data.objects.remove(wall)
        return out, 3


MODEL = Model(
    name="laundry_details",
    kind="small prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Graphite", "Ink", "Cream", "Mist", "Clay", "Teal", "Sand", "Stone"],
    request="Blender/requests/013-laundry-alley.md",
    kit=Shown([
        Item("drying_floppy", (-2, -0.9, 0, 2, 0, 3.2), 500, out=0),
    ], show=[
        Show("a player at 15 studs, straight", [WALL, UP], eye=((0, -15, 4.5), (0, 0, 8.5))),
        Show("a player at 40 studs, straight", [WALL, UP], eye=((0, -40, 4.5), (0, 0, 8.5)), player=(3, -3, 0)),
        Show("a player at 40 studs, at an angle", [WALL, UP], eye=((28, -28, 4.5), (0, 0, 8.5)), player=(3, -3, 0)),
    ]),
    closeups=[
        Closeup("from below", piece="drying_floppy", at=(0, -0.4, 1.6), size=4.4, view=(-0.4, -1, -0.45)),
        Closeup("top edge and pegs", piece="drying_floppy", at=(0, -0.45, 2.5), size=2.6, view=(0.4, -1, 0.3)),
        Closeup("wavy lower edge", piece="drying_floppy", at=(0, -0.45, 0.7), size=2.6, view=(-0.5, -1, -0.5)),
        Closeup("sock and bracket", piece="drying_floppy", at=(1.45, -0.45, 2.1), size=2.4, view=(0.7, -1, 0.2)),
        Closeup("along the wall", piece="drying_floppy", at=(0, -0.4, 1.6), size=4.0, view=(-1, -0.25, -0.2)),
        Closeup("back", piece="drying_floppy", at=(0, -0.4, 1.6), size=4.4, view=(0.5, 1, 0.3)),
    ],
    known_problems=["As a black outline alone it is washing on a line with one cut corner: the shutter, hub and label tell that it is a floppy disk."],
    notes=["drying_floppy: the two brackets touch the wall at y = 0. Nothing else does.",
           "The wall in the pictures is not part of the model."],
    rounds=6,
)

LINE_Y = -0.46                                  # everything hangs below this line
# where the line bends: bracket, sock, disk, disk, sock, bracket
LINE = [(-1.88, 3.0), (-1.36, 2.78), (-0.82, 2.62), (0.62, 2.6), (1.38, 2.76), (1.88, 3.0)]

HIGH, THICK = 2.15, 0.13                        # of the disk, which is 2 wide
COLS = [-1, -0.76, -0.5, -0.25, 0, 0.25, 0.5, 0.76, 1]
DROOP = [0.05, 0.0, 0.1, 0.2, 0.24, 0.16, 0.03, 0.0, 0.46]       # how far the top edge hangs down. The last one is the cut corner
FOLD = [0.12, 0.13, -0.03, -0.17, -0.09, 0.04, 0.16, 0.13, 0.0]   # how far the lower edge swings, - is toward the street
HEM = [0.02, -0.06, 0.07, 0.14, 0.1, -0.01, -0.1, -0.07, 0.06]   # seen from below, what lies against the wall looks lower, so it is


def skin(i, t, lift=0.0):
    """A point on the front of the soft disk: column i, and t from 0 at the top to 1 at the lower edge."""
    x = COLS[i] * (1 - 0.08 * math.sin(math.pi * max(t, 0)))
    y = LINE_Y - THICK / 2 + FOLD[i] * (0.2 + 0.8 * t) - lift
    return Vector((x, y, 2.6 - DROOP[i] * (1 - t) ** 3 - (HIGH - HEM[i]) * t))


def cloth(i0, i1, rows, front, back, colors, edge):
    """A closed layer that follows the folds, from column i0 to i1, with a color per band between rows.
    front, back: how far they lie before the skin. The back has no rows of its own."""
    v, f, c = [], [], []
    n, k = i1 - i0 + 1, len(rows)
    F = lambda a, b: b * n + a
    B = lambda a, b: n * k + (n if b else 0) + a
    for t in rows:
        v += [skin(i, t, front) for i in range(i0, i1 + 1)]
    for t in (rows[0], rows[-1]):
        v += [skin(i, t, back) for i in range(i0, i1 + 1)]
    for a in range(n - 1):
        for b in range(k - 1):                  # the same diagonal everywhere, so layers never cut through each other
            f += [(F(a, b), F(a, b + 1), F(a + 1, b + 1)), (F(a, b), F(a + 1, b + 1), F(a + 1, b))]
            c += [colors[b]] * 2
        f += [(B(a, 0), B(a + 1, 1), B(a, 1)), (B(a, 0), B(a + 1, 0), B(a + 1, 1))]
        f += [(F(a, 0), F(a + 1, 0), B(a + 1, 0), B(a, 0)), (F(a + 1, k - 1), F(a, k - 1), B(a, 1), B(a + 1, 1))]
        c += [colors[0]] * 2 + [edge] * 2
    f += [(B(0, 0), B(0, 1), *(F(0, b) for b in reversed(range(k)))), (B(n - 1, 1), B(n - 1, 0), *(F(n - 1, b) for b in range(k)))]
    c += [edge] * 2
    return raw(v, f, c)

def peg(x, z, lean=0, spring=True):
    """A clothespin over the line."""
    parts = [box((0.19, 0.36, 0.62), (0, 0, 0), "Sand Light", taper=(0.75, 0.6))]
    if spring:
        parts.append(box((0.25, 0.4, 0.1), (0, 0, 0.06), "Clay Dark"))
    return Group(*parts).rotate(y=lean).move(x, LINE_Y, z)


def sock(colors, long, way):
    """A sock that hangs from its cuff, with its toe to the side. colors: cuff, leg, heel, foot, toe."""
    a, b = -0.7 * long, -1.12 * long
    rows = [((-0.21, 0), (0.21, 0), 0.13), ((-0.22, -0.24), (0.22, -0.24), 0.14), ((-0.19, a), (0.2, a + 0.02), 0.11),
            ((-0.12, b), (0.22, a - 0.04), 0.12), ((0.27, b - 0.03), (0.34, a - 0.12), 0.12), ((0.5, b + 0.08), (0.5, a - 0.24), 0.07)]
    rings = [[Vector((p[0], -d, p[1])), Vector((q[0], -d, q[1])), Vector((q[0], d, q[1])), Vector((p[0], d, p[1]))] for p, q, d in rows]
    s = loft(rings, colors)
    return s if way > 0 else s.mirror("X")


def build(m):
    p = m.part("drying_floppy")

    # the disk, soft and heavy with water
    p.add(cloth(0, 8, (0, 0.34, 0.68, 1), 0, -THICK, ["Graphite"] * 3, "Ink"))
    p.add(cloth(2, 6, (-0.025, 0.325), 0.055, -0.04, ["Mist Dark"], "Mist"))                 # the metal shutter
    p.add(cloth(4, 5, (0.07, 0.27), 0.08, 0.02, ["Ink"], "Ink"))                            # its slot
    p.add(cloth(1, 7, (0.59, 0.68, 0.94), 0.07, -0.05, ["Teal", "Cream Light"], "Cream"))   # the blank label
    slope = skin(5, 0.46) - skin(3, 0.46)       # the hub lies flat on the fold
    hub = Group(cylinder(0.175, 0.14, (0, 0, 0), "Stone", 8, axis="front"), box((0.11, 0.1, 0.11), (0, -0.05, 0), "Ink"))
    p.add(place(hub, skin(4, 0.46), (slope.y, -slope.x, 0)))
    # the line and its brackets
    p.add(pipe([(x, LINE_Y, z) for x, z in LINE], 0.06, "Cream Light", 4))
    for x in (-1.9, 1.9):
        p.add(prism([(0, 0.14), (-0.62, 0.14), (-0.62, -0.1), (0, -0.4)], 0.18, axis="X", at=(x, 0, 3.0), color="Stone Dark"))
    # two socks, not a pair
    p.add(sock(["Teal Dark", "Clay Light", "Teal Dark", "Clay Light", "Teal Dark"], 1.0, -1).rotate(y=3).move(-1.38, LINE_Y, 2.75))
    p.add(sock(["Clay Dark", "Cream Light", "Clay Dark", "Cream Light", "Clay Dark"], 1.15, 1).rotate(y=-2).move(1.38, LINE_Y, 2.72))

    for x, z, lean in ((-0.82, 2.64, 5), (0.63, 2.62, -4)):
        p.add(peg(x, z, lean))
    p.add(peg(-1.36, 2.78, -6, False))
    p.add(peg(1.36, 2.78, 7, False))


run(MODEL, build)
