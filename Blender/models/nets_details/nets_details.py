"""nets_details: a network plug, mounted on a board like a prize fish."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from oc import *
from oc.body import loft
from mathutils import Matrix, Vector

HANG = Vector((0, 0, 9.2))                      # its place in the game, above the street
SPOT = HANG + Vector((0, -0.4, 1.8))            # the middle of the plug
SUN = Vector((0.75, -0.85, 1.0))                # from the southeast: the wall looks south, so east is +X
WALL = ("show_wall", (0, 0, 0), 0)
UP = ("prize_plug", tuple(HANG), 0)
# where players stand, seen from the wall below it: the yard, the passage to the Quay and the street to Steps
PLACES = (("straight, 15 studs", (0, -15)), ("from -X, 15 studs", (-11, -10)), ("from +X, 15 studs", (11, -10)),
          ("from the street, 40 studs", (30, -26)), ("along the wall, 20 studs", (-19, -6)))


class Shown(Kit):
    """The kit with a Sand wall behind it, the sun as in the game, and enlarged pictures. Nothing of this is exported."""

    def examples(self, s):
        home, aim, layer = s.visible, s._aim, bpy.context.view_layer
        wall = s._helper("oc_nets_details_show_wall", [box((90, 1, 16), base=(0, 0.5, 0), color="Sand")], (0, 0, 0))

        def sunny(view):
            view = aim(view)
            s.sun.rotation_euler = SUN.to_track_quat("Z", "Y").to_euler()
            return view

        s.visible, s._aim = [*home, wall], sunny
        out, _ = super().examples(s)

        plug = self.find(home, "prize_plug")
        rest = plug.matrix_basis.copy()
        plug.matrix_basis = Matrix.Translation(HANG)
        wall.hide_render = False

        def near(x, y):                         # the same place through a long lens
            at = Vector((x, y, 4.5))
            return s.eye(at, SPOT, 1100, 720, fov=math.degrees(2 * math.atan(2.4 / (at - SPOT).length)))

        for label, (x, y) in PLACES:
            out.append((f"{label}, enlarged".upper(), near(x, y)))
        s.sun.hide_render = True
        out.append(("STRAIGHT, IN THE SHADE, ENLARGED", near(-3, -15)))
        s.sun.hide_render = False
        for studs, k in ((15, 5), (40, 5)):
            wide = s.eye((-0.2 * studs, -studs, 4.5), SPOT, 1920, 1080)
            out.append((f"FROM {studs} STUDS, THE PIXELS OF A 1080P SCREEN, {k}X", wide[468:612, 850:1070].repeat(k, 0).repeat(k, 1)))
        wall.hide_render = True
        layer.material_override = s.black
        near(-3, -15)
        s.floor.hide_render = True
        out.append(("STRAIGHT, OUTLINE ONLY", s._render(1100, 720, (255, 255, 255))))
        layer.material_override = None

        plug.matrix_basis = rest
        s.visible, s._aim = home, aim
        bpy.data.objects.remove(wall)
        return out, 3


MODEL = Model(
    name="nets_details",
    kind="small prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Hair Light Brown", "Clay", "Mist", "Hair Blonde", "Teal", "Ink", "Gunmetal"],
    request="Blender/requests/012-nets-steps.md",
    kit=Shown([
        Item("prize_plug", (-2, -0.9, 0, 2, 0, 3.6), 500, out=0),
    ], show=[
        Show("a player at 15 studs, straight", [WALL, UP], eye=((0, -15, 4.5), (0, 0, 8.5))),
        Show("a player at 15 studs, from the side", [WALL, UP], eye=((-11, -10, 4.5), (0, 0, 8.5))),
        Show("a player at 40 studs, straight", [WALL, UP], eye=((0, -40, 4.5), (0, 0, 8.5))),
        Show("a player at 40 studs, from the side", [WALL, UP], eye=((30, -26, 4.5), (0, 0, 8.5))),
    ]),
    closeups=[
        Closeup("from below", piece="prize_plug", at=(0, -0.4, 1.8), size=4.7, view=(-0.4, -1, -0.35)),
        Closeup("contacts and click tab", piece="prize_plug", at=(-1.2, -0.5, 2.1), size=2.6, view=(-0.8, -1, 0.1)),
        Closeup("tail", piece="prize_plug", at=(1.1, -0.45, 2.1), size=2.4, view=(0.4, -1, -0.2)),
        Closeup("from above", piece="prize_plug", at=(0, -0.4, 1.8), size=4.7, view=(0.5, -1, 0.8)),
        Closeup("along the wall", piece="prize_plug", at=(0, -0.4, 1.8), size=4.4, view=(-1, -0.25, -0.2)),
        Closeup("back", piece="prize_plug", at=(0, -0.4, 1.8), size=4.7, view=(0.5, 1, 0.3)),
    ],
    known_problems=["As a black outline alone it is a board with something sticking out on both sides: the plug lies in front of the board, so its colors tell what it is."],
    notes=["prize_plug: the board touches the wall at y = 0. The nose of the plug points to -X.",
           "The wall in the pictures is not part of the model."],
    rounds=4,
)

BOARD = [(0, 0.03), (0.8, 0.34), (1.42, 1.05), (1.6, 2.0), (1.6, 3.05), (1.1, 3.57)]      # the right half of the shield (x, z)
THICK = 0.24                                    # of the board
MIDDLE = (0, 0, 1.96)                           # the plug on the board
TILT = 5                                        # its nose points up a little
NOSE, REAR, TOP = -1.88, -0.42, 0.64            # the block of the plug, around its own middle
CABLE_Y = -0.46


def strand(at, angle, long):
    """One half of the split cable with its bare copper end. angle: from straight up toward +X."""
    d = (math.sin(math.radians(angle)), 0, math.cos(math.radians(angle)))
    return lathe([(0.13, 0), (0.2, long - 0.2), (0.115, long - 0.2), (0.115, long)], 6, axis=d, at=at, colors=["Teal Light", "Teal Light", "Hair Blonde Dark"])


def rear_ring(x, high, y0, y1, c):
    """A cut-cornered cross-section of the rear of the plug."""
    y, deep = (y0 + y1) / 2, (y1 - y0) / 2
    return [Vector((x, y + a * deep, b * high)) for a, b in ((-1 + c, -1), (1 - c, -1), (1, -1 + c), (1, 1 - c), (1 - c, 1), (-1 + c, 1), (-1, 1 - c), (-1, -1 + c))]


def build(m):
    p = m.part("prize_plug")

    # the board: a shield with a light rim around a sunk panel, and a blank brass plate
    points = BOARD + [(-x, z) for x, z in reversed(BOARD) if x > 0]
    board = prism(points, THICK, at=(0, -THICK / 2, 0), color="Hair Light Brown Dark")
    board.bevel(0.08, "Clay", angle=60, where=lambda c: c.y < -THICK + 0.01)
    board.panel("front", 0.12, 0.05, side="Clay")
    board.paint("Clay", lambda c, n: n.y < -0.9 and c.y < -THICK + 0.03)
    p.add(board)
    p.add(box((1.0, 0.12, 0.34), (0, -0.23, 0.78), "Hair Blonde Dark").bevel(0.05, "Hair Blonde", where=lambda c: c.y < -0.28))

    # the plug: a block, and a rear that narrows to the cable
    fish = [box((REAR - NOSE, 0.68, 2 * TOP), ((NOSE + REAR) / 2, -0.47, 0), "Mist Light", 0.09, "Mist"),
            loft([rear_ring(REAR - 0.05, 0.5, -0.77, -0.14, 0.3), rear_ring(REAR + 0.42, 0.27, -0.73, -0.14, 0.45)], "Mist")]
    # five contacts in a dark slot, around the nose
    fish.append(box((0.6, 0.1, 1.1), (NOSE + 0.36, -0.79, 0), "Gunmetal"))
    for i in range(5):
        fish.append(box((0.6, 0.3, 0.125), (NOSE + 0.26, -0.72, 0.2125 * (i - 2)), "Hair Blonde Dark"))
    # the click tab is the fin on its back
    tab = [(0.1, -0.05), (0.1, 0.1), (0.3, 0.2), (1.46, 0.68), (1.54, 0.5), (0.52, 0.06), (0.5, -0.05)]
    fish.append(prism([(NOSE + x, TOP + z) for x, z in tab], 0.36, at=(0, -0.48, 0), color="Mist Light"))
    # eye and gills
    fish.append(cylinder(0.17, 0.1, (-0.98, -0.83, 0.2), "Ink", 8, axis="front"))
    for x in (-0.75, -0.6):
        fish.append(prism([(x - 0.05, -0.32), (x + 0.02, -0.32), (x + 0.09, 0.24), (x + 0.02, 0.24)], 0.08, at=(0, -0.8, 0), color="Mist Dark"))
    # the cable, split in two at its end: a tail fin
    fish.append(pipe([(REAR + 0.35, CABLE_Y, 0), (0.3, CABLE_Y, -0.14), (0.68, CABLE_Y, -0.1), (1.05, CABLE_Y, 0.1)], 0.22, "Teal", 6))
    fish.append(strand((0.93, CABLE_Y - 0.02, 0.04), 22, 1.12))
    fish.append(strand((0.93, CABLE_Y + 0.02, 0.04), 106, 0.98))
    # a clamp around the split holds the tail to the board
    clamp = [(-0.14, -0.27), (-0.62, -0.27), (-0.74, -0.13), (-0.74, 0.13), (-0.62, 0.27), (-0.14, 0.27)]
    fish.append(prism(clamp, 0.24, axis="X", color="Teal Dark").rotate(y=-27).move(0.99, 0, 0.07))
    p.add(Group(*fish).rotate(y=TILT).move(*MIDDLE))


run(MODEL, build)
