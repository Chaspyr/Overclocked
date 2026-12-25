"""cold_hall_details: the letter B, two roof beams, and a snowman that cools itself with a table fan."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from oc import *
from oc.body import place, surface
from oc.plan import letter
from mathutils import Matrix, Vector

STREET = ("letter_b", (0, -300, 0), 0)     # behind the camera: puts the floor of the picture at the height of the street
HALL = ("show_hall", (0, 0, 0), 0)
STORE = ("show_store", (0, 0, 0), 0)
SNOWMAN = ("snowman", (4, -2.8, 14), 0)    # its place on the roof of the cold store, seen from the middle of that box
WALL_B = ("show_wall", (0, 0, 0), 0)


class Shown(Kit):
    """The kit with plain blocks around it: a hall of 48 x 48 with walls of 16 high, and a Cream Light block of 14 high.
    Nothing of this is exported."""

    def examples(self, s):
        home = s.visible
        walls = [box((50, 1, 16), base=(0, y, 0), color="Teal") for y in (-24.5, 24.5)]
        walls += [box((1, 48, 16), base=(x, 0, 0), color="Teal") for x in (-24.5, 24.5)]
        extra = [s._helper("oc_cold_hall_details_show_hall", walls, (0, 0, 0)),
                 s._helper("oc_cold_hall_details_show_store", [box((16, 8, 14), base=(0, 0, 0), color="Cream Light")], (0, 0, 0)),
                 s._helper("oc_cold_hall_details_show_wall", [box((24, 1, 16), base=(0, 0.5, 0), color="Teal")], (0, 0, 0))]
        s.visible = [*home, *extra]
        out, columns = super().examples(s)
        s.visible = home

        # the snowman again from the same places, enlarged like a photo with a long lens
        man = self.find(home, "snowman")
        rest = man.matrix_basis.copy()
        for o in home:
            o.hide_render = o is not man
        for o in extra:
            o.hide_render = o is not extra[1]
        s.floor.location.z = -0.02
        man.matrix_basis = Matrix.Translation(SNOWMAN[1])
        spot = Vector(SNOWMAN[1]) + Vector((0, 0, 1.1))
        for label, way, studs in (("20 studs, north", 0, 20), ("25 studs, northwest", 45, 25), ("40 studs, northwest", 40, 40), ("28 studs, almost west", 68, 28)):
            a = math.radians(way)
            at = (spot.x + studs * math.sin(a), spot.y - studs * math.cos(a), 4.5)
            lens = math.degrees(2 * math.atan(1.9 / (Vector(at) - spot).length))
            out.append((f"snowman from {label}, enlarged".upper(), s.eye(at, spot, 1100, 720, fov=lens)))
        man.matrix_basis = rest
        for o in home:
            o.hide_render = False
        s.floor.location.z = s.floor_z - 0.012
        for o in extra:
            bpy.data.objects.remove(o)
        return out, columns


CROSSING = [HALL, ("beam", (0, -14, 16), 0), ("beam", (0, 14, 16), 0), ("beam_high", (-14, 0, 16), 90)]

MODEL = Model(
    name="cold_hall_details",
    kind="small prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Ink", "Mist", "Teal", "Stone", "Cream", "Gunmetal", "Leather", "Hair Blonde"],
    request="Blender/models/cold_hall_area/pieces.md",
    kit=Shown([
        Item("letter_b", (-2.4, -0.25, 0, 2.4, 0, 6), 500, out=0, exact=("back", "front", "top")),
        Item("beam", (-25, -0.5, 0, 25, 0.5, 2.5), 500, out=0),
        Item("beam_high", (-25, -0.5, 0, 25, 0.5, 4), 500, out=0),
        Item("snowman", (-1.4, -0.9, 0, 1.4, 0.9, 2.5), 500, out=0),
    ], show=[
        Show("two beams and a beam_high across them, from the floor", CROSSING, eye=((10, -8, 4.5), (-14, 14, 15)), player=(-6, 8, 0)),
        Show("the crossing, from the floor", CROSSING, eye=((-5, 4, 4.5), (-14, 14, 17.4))),
        Show("one beam from the side, a player at 20 studs", [HALL, ("beam", (0, 14, 16), 0)], eye=((4, -5, 4.5), (0, 14, 14))),
        Show("foot of a beam on the wall, from the floor", [HALL, ("beam", (0, 14, 16), 0)], eye=((13, 6, 4.5), (23, 14, 16))),
        Show("foot of a beam_high on the wall, from the floor", [HALL, ("beam_high", (0, 14, 16), 0)], eye=((13, 6, 4.5), (23, 14, 17))),
        Show("letter B on a wall", [WALL_B, ("letter_b", (0, 0, 9), 0)], eye=((-4, -20, 4.5), (0, 0, 8)), player=(5, -3, 0)),
        Show("snowman on a block of 14 high, a player at 25 studs", [STORE, SNOWMAN], eye=((13, -26, 4.5), (3, -2.8, 10)), player=(4, -6, 0)),
        Show("snowman on a block of 14 high, a player at 40 studs", [STORE, SNOWMAN], eye=((26, -36, 4.5), (3, -2.8, 10)), player=(4, -6, 0)),
    ]),
    closeups=[
        Closeup("foot of the beam", piece="beam", at=(23.6, 0, 1.2), size=4.2, view=(-0.7, -1, 0.3)),
        Closeup("underside of the beam", piece="beam", at=(20, 0, 1.6), size=11, view=(-0.4, -1, -0.6)),
        Closeup("foot of the beam_high", piece="beam_high", at=(23.6, 0, 2), size=5.4, view=(-0.7, -1, 0.3)),
        Closeup("top of the beam", piece="beam", at=(8, 0, 1.8), size=8, view=(-0.4, 1, 0.6)),
        Closeup("snowman from below", piece="snowman", at=(0, 0, 1.25), size=3.6, view=(0.5, -1, -0.35)),
        Closeup("face", piece="snowman", at=(0.45, -0.4, 1.6), size=1.7, view=(0.2, -1, -0.1)),
        Closeup("fan", piece="snowman", at=(-0.8, 0.1, 1.2), size=2.6, view=(0.8, -0.8, 0.05)),
        Closeup("snowman from the back", piece="snowman", at=(0, 0, 1.25), size=3.6, view=(-0.5, 1, 0.2)),
    ],
    known_problems=[],
    notes=["letter_b: the outline of the block version, made as harbor_details_letter_a. Its back is flat at the front of the wall.",
           "beam and beam_high: only the two base plates touch the ground, for x from 24.05 to 25 on both sides. beam ends at 2.46 and at 2.40 between "
           "its feet. The underside of beam_high is at 2.63 or higher between its feet, so a crossing leaves 0.23 free.",
           "snowman: the fan stands at -X and shows its front to -Y and +X, so without rotation it is made for players north and west of it. "
           "Place it as close to the edge of the roof as the flat top allows, because the edge hides its foot from below.",
           "The Teal walls and the Cream Light block in the pictures are not part of the model."],
    rounds=3,
)

BOLT = dict(color="Stone", top="Stone Light")


def front_bevel(shape, width, edge):
    """Cut only the edges around the front."""
    y = min(p.y for p in shape.v) + 1e-4
    return shape.bevel(width, edge, where=lambda p: p.y < y)


# --- the letter ------------------------------------------------------------------------

def build_letter(m):
    b = letter("B", 6, 0.25, "Ink").move(0, -0.125, 0)
    m.part("letter_b").add(front_bevel(b, 0.05, "Ink"))


# --- the beams -------------------------------------------------------------------------

def build_beam(m, name, under):
    """under: height of the lowest edge of the girder, 1.1 or more."""
    high, slim = 1.3, 0.32                          # height of the girder, and how much thinner it is in its spans
    top = under + high
    end = 24.6                                      # it ends inside the shoe
    foot0, foot1 = 24.05, 25.0                      # the only place that may touch the ground
    strip = 0.2                                     # thickness of the flanges
    deep, thin = under, under + slim
    p = m.part(name)

    # the underside: deep at the feet and at two knots, with cut corners up to the thinner spans
    right = [(5.7, thin), (6.3, deep), (7.7, deep), (8.3, thin), (20.2, thin), (20.8, deep), (end, deep)]
    line = [(-x, z) for x, z in reversed(right)] + right
    web = prism(line + [(end - 0.02, top - 0.1), (-end + 0.02, top - 0.1)], 0.3, color="Mist").move(0, 0, 0.05)
    p.add(web)
    p.add(prism(line + [(x, z + strip) for x, z in reversed(line)], 0.66, color="Mist Light"))
    p.add(box((2 * end, 0.74, 0.2), (0, 0, top - 0.1), "Mist Light"))
    for x in (0, 7, 14, 21):                        # ribs, on both sides of the web at once
        for s in ((1, -1) if x else (1,)):
            p.add(box((0.28, 0.54, top - under - slim - 0.2), (s * x, 0, (top + under + slim) / 2), "Mist Light") if x in (0, 14) else box((0.28, 0.54, high - 0.2), (s * x, 0, top - high / 2), "Mist Light"))

    for s in (-1, 1):
        mid = s * (foot0 + foot1) / 2
        p.add(box((foot1 - foot0, 1.0, 0.16), base=(mid, 0, 0), color="Teal Dark"))
        p.add(box((0.7, 0.72, under), base=(mid, 0, 0.1), color="Teal", taper=(0.86, 0.9)))
        w, z0, z1, c = 0.44, under - 0.14, top + 0.06, 0.18
        shoe = [(-w, z0 + c), (-w + c, z0), (w - c, z0), (w, z0 + c), (w, z1 - c), (w - c, z1), (-w + c, z1), (-w, z1 - c)]
        p.add(prism(shoe, 0.88, at=(mid, 0, 0), color="Teal").paint("Teal Light", lambda q, n: n.z > 0.5))
        for side in ("front", "back"):
            y = -0.44 if side == "front" else 0.44
            p.add(bolt((mid, y, under + high / 2), facing=side, r=0.16, h=0.05, **BOLT))


# --- the snowman -----------------------------------------------------------------------

def build_snowman(m):
    """Players come from the north (-Y) and the west (+X), so the fan stands at -X and shows its front to both."""
    p = m.part("snowman")
    x, y = 0.42, -0.09                              # where the snowman stands
    look = 10                                       # degrees it looks toward +X
    snow = lathe([(0.46, 0.05), (0.64, 0.28), (0.62, 0.68), (0.4, 1.0), (0.54, 1.27), (0.54, 1.6), (0.36, 1.86)], 9, "Cream Light")
    snow.paint("Mist Light", lambda c, n: n.z < -0.3)
    man = [snow]

    def on_snow(px, pz, out=0.0):
        at, n = surface(snow, (px, -2, pz), (0, 1, 0))
        return at + n * out, n

    for px in (-0.19, 0.19):                        # eyes like lumps of coal
        at, n = on_snow(px, 1.58)
        man.append(place(lathe([(0.085, -0.08), (0.085, 0.03), (0, 0.05)], 6, "Ink", axis="front").scale(z=1.3), at, n))
    smile = [on_snow(px, pz, 0.01)[0] for px, pz in ((-0.28, 1.42), (-0.14, 1.3), (0.14, 1.3), (0.28, 1.42))]
    man.append(pipe(smile, 0.045, "Ink", 4))
    man.append(lathe([(0.11, -0.05), (0, 0.3)], 4, "Hair Blonde", axis="front", spin=45, at=on_snow(0, 1.48)[0]))
    for pz in (0.56, 0.82):                         # buttons
        at, n = on_snow(0, pz)
        man.append(place(lathe([(0.08, -0.1), (0, 0.08)], 5, "Ink", axis="front"), at, n))
    # the hat, a little crooked
    hat = lathe([(0.52, 0), (0.52, 0.09), (0.33, 0.09), (0.37, 0.58)], 7, colors=["Teal Dark", "Teal", "Teal Dark"])
    man.append(hat.rotate(y=5).move(0, 0, 1.83))
    man.append(lathe([(0.43, 0.98), (0.56, 1.08), (0.46, 1.2)], 7, colors=["Teal Dark", "Teal"]))
    p.add(Group(*man).rotate(z=look).move(x, y, 0))

    # the end of the scarf blows away from the fan
    tail = prism([(0, -0.1), (0.46, 0.04), (0.5, 0.32), (0, 0.1)], 0.12, color="Teal")
    p.add(tail.move(x + 0.43, y + 0.05, 1.1))
    # arms: one down, one up in the breeze
    p.add(pipe([(x + 0.5, y, 0.82), (x + 0.9, y - 0.05, 0.66)], 0.06, "Leather", 4))
    p.add(pipe([(x - 0.5, y, 0.82), (x - 0.78, y - 0.1, 1.12)], 0.06, "Leather", 4))

    # the table fan
    fx, fy, fz, r = -0.85, 0.04, 1.42, 0.6
    turn = 52
    dish = lathe([(0.24, -0.24), (r - 0.03, -0.08), (r, 0.12), (r - 0.1, 0.12), (r - 0.12, 0)], 8, axis="front",
                 colors=["Teal Dark", "Teal", "Teal Light", "Gunmetal"])
    blade = prism([(-0.05, 0.02), (0.2, 0.4), (-0.12, 0.42)], 0.1, color="Cream Light").move(0, -0.03, 0)
    hub = lathe([(0.16, -0.06), (0, 0.19)], 5, "Teal", axis="front")
    p.add(Group(dish, blade.radial(4, axis="Y"), hub).rotate(x=-4).rotate(z=turn).move(fx, fy, fz))
    sx, sy = fx - 0.12, fy + 0.1                    # the stand is behind the blades
    p.add(box((0.2, 0.2, 0.85), base=(sx, sy, 0.1), color="Teal Dark", rot=(0, 0, turn)))
    p.add(box((0.62, 0.56, 0.24), base=(sx + 0.06, sy, 0.05), color="Teal", taper=0.7, rot=(0, 0, turn)))
    # one plate for both
    p.add(box((2.74, 1.4, 0.1), base=(0, -0.02, 0), color="Mist Dark", taper=0.96))

def build(m):
    build_letter(m)
    build_beam(m, "beam", 1.1)
    build_beam(m, "beam_high", 2.63)
    build_snowman(m)


run(MODEL, build)
