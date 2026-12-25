"""steps_clock: an arch between two roofs that carries a crooked alarm clock. The clock is a quartz crystal can, standing on its two pins."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from mathutils import Matrix, Vector

from oc import *
from oc.body import loft
from oc.kit import Item, Kit, Show

ROOF = 16                                        # it stands on two roofs this high
STANDS = [("", (0, 0, ROOF), 0)]

# Where players stand, seen from the origin, from pieces.md
EYES = (("the bend, straight below", (0, 20)), ("the bend, straight below, -4", (-4, 23)), ("the bend, west", (8, 20)), ("Steps, long part", (22, 30)),
        ("the square, in line", (-2, -56)), ("the square, beside it", (-18, -56)), ("the square, far side", (36, -64)), ("the square, close", (4, -30)))


class Landmark(Kit):
    """A kit that shows its piece on the two buildings beside the passage, and its black outline from the eyes of players."""

    def examples(self, s):
        home = s.visible[0]
        rest, floor = home.matrix_basis.copy(), s.floor.location.z
        home.matrix_basis = Matrix.Translation((0, 0, ROOF))
        s.floor.location.z = -0.012
        # the plan around it: west of the passage a building that ends at the bend, east of it a longer one
        blocks = ((60, 24, 36, 0), (60, 36, -36, 6))
        house = s._helper("oc_house", [box((w, d, ROOF - 0.1), base=(x, y, 0), color="Cream") for w, d, x, y in blocks]
                          + [box((w, d, 0.1), base=(x, y, ROOF - 0.1), color="Clay") for w, d, x, y in blocks], (0, 0, 0))
        gray = s._flat("oc_gray", (0.72, 0.72, 0.72))
        paint = house.data.materials[0]
        plain = home.data.materials[0]
        house.hide_render = False
        out = []

        def look(eye, aim, fov, w=900, h=700, sky=(191, 224, 242)):
            eye, aim = Vector(eye), Vector(aim)
            s._aim(eye - aim)
            s.sun.rotation_euler = Vector((-0.8, 0.75, 1.15)).to_track_quat("Z", "Y").to_euler()      # southeast, as in the game
            s.cam.location = eye
            s.cam.data.type, s.cam.data.sensor_fit, s.cam.data.angle = "PERSP", "VERTICAL", math.radians(fov)
            return s._render(w, h, sky)

        for one in self.show:
            s.floor.hide_render = False
            s.show_dummy(one.player)
            s.dummy.location.z = 0
            out.append((one.label.upper(), look(*one.eye, 70)))
        s.show_dummy()
        for label, p in EYES:
            eye, aim = Vector((*p, 4.5)), Vector((0, 0, ROOF + 8.8))
            fov = 2 * math.degrees(math.atan(10.5 / (aim - eye).length))
            s.floor.hide_render = False
            out.append((f"from {label}, zoomed in".upper(), look(eye, aim, fov)))
            s.floor.hide_render = True
            home.data.materials[0], house.data.materials[0] = s.black, gray
            out.append((f"from {label}, black outline".upper(), look(eye, aim, fov, sky=(255, 255, 255))))
            home.data.materials[0], house.data.materials[0] = plain, paint
        bpy.data.objects.remove(house)
        home.matrix_basis, s.floor.location.z = rest, floor
        return out, 4


MODEL = Model(
    name="steps_clock",
    kind="landmark",
    size=None,
    max_triangles=0,
    colors=["Mist", "Stone", "Clay", "Cream", "Ink"],
    request="Blender/requests/012-nets-steps.md",
    origin="custom",
    kit=Landmark([Item("", (-10.5, -4.3, 0, 10.5, 4.3, 17.5), 6000, out=0)], together=True, show=[
        Show("a player's view from the bend, 0, 20", STANDS, player=(2.5, 8, 0), eye=((0, 20, 4.5), (0, 0, 19))),
        Show("a player's view from the bend, -4, 23", STANDS, player=(1.5, 9, 0), eye=((-4, 23, 4.5), (0, 0, 14))),
        Show("a player's view from the square, -2, -56", STANDS, player=(1.5, -36, 0), eye=((-2, -56, 4.5), (0, 0, 14))),
        Show("a player's view from the square, 36, -64", STANDS, player=(22, -46, 0), eye=((36, -64, 4.5), (0, 0, 12))),
    ]),
    closeups=[
        Closeup("the clock, from the bend", at=(0, 0, 11.5), size=12, piece="", view=(-0.1, 1, -0.9)),
        Closeup("the clock, from the north", at=(0, 0, 12), size=12, piece="", view=(0.5, -1, -0.15)),
        Closeup("pins and collars", at=(0, 0, 6.8), size=8, piece="", view=(-0.5, -1, 0.35)),
        Closeup("bells, hammer and handle", at=(0, 0, 15), size=9.5, piece="", view=(0.55, 1, 0.5)),
        Closeup("underside of the arch", at=(0, 0, 4), size=20, piece="", view=(0.3, 0.8, -1)),
        Closeup("a leg", at=(8.6, 0, 1.8), size=8, piece="", view=(-0.8, -1, 0.4)),
    ],
    known_problems=[
        "From straight below in the bend (0, 20) the outline is at its weakest: players look up at 40 to 50 degrees, so the can looks low and wide, its bells touch it, and the hammer is hidden. The pins, the handle and the slant still show.",
        "From the west of the bend (8, 20) the building hides the left part of the clock, and from the long part of Steps (22, 30) it hides the pins and most of the arch.",
    ],
    rounds=3,
)


def rounded(w, low, high, r, n=6):
    """The front of a crystal can: flat at the bottom, half width w, the two upper corners round."""
    turn = lambda x, a: (x + r * math.cos(math.radians(a)), high - r + r * math.sin(math.radians(a)))
    pts = [(-w, low), (w, low)] + [turn(w - r, 90 * i / n) for i in range(n + 1)] + [turn(r - w, 90 + 90 * i / n) for i in range(n + 1)]
    return [p for i, p in enumerate(pts) if math.dist(p, pts[i - 1]) > 1e-3]


def build(m):
    # --- measurements ---
    span, crown = 7.6, 3.85                      # the opening: half its width at the roofs, and its height
    outer, top = 10.2, 5.05                      # the outside of the arch
    deep, slim = 4.2, 2.0                        # depth of the arch at the legs and at the crown
    tilt, pivot = 8, (0, 0, 5)                   # the clock leans toward +X
    can_low, can_high, half, corner = 8.15, 14.48, 3.7, 3.6
    can_deep, foot = 2.2, 0.4                   # depth of the can, height of its flange
    dial, face = 3.0, 2.68                       # radius of the rim and of the face
    pin_x, pin_r = 2.4, 0.62
    bell_r, bell_gap, bell_turn = 1.55, 0.85, 47
    handle = 17.35                               # the top of the handle, before the tilt

    p = m.part()

    # --- 1. the arch: seven thick blocks, every other one a little larger ---
    def ring(angle, grow):
        c, s_ = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        a, b = Vector((span * c, 0, crown * s_)), Vector((outer * c, 0, top * s_))
        way = (b - a).normalized()
        a, b = a - way * grow, b + way * grow
        d = (slim + (deep - slim) * abs(c) ** 2.5) / 2 + grow
        k, y = 0.16, Vector((0, 1, 0))
        return [a + way * k - y * d, b - way * k - y * d, b - y * (d - k), b + y * (d - k), b - way * k + y * d, a + way * k + y * d, a + y * (d - k), a - y * (d - k)]

    def block(a0, a1, grow, color, steps):
        tone = lambda band, side: f"{color} Light" if side in (1, 3) and grow else f"{color} Dark" if side == 6 else color
        p.add(loft([ring(a0 + (a1 - a0) * i / steps, grow) for i in range(steps + 1)], tone))

    for flip in (lambda a: a, lambda a: 180 - a):
        block(flip(4), flip(29), 0.0, "Clay", 3)
        block(flip(28), flip(51), 0.14, "Clay", 2)
        block(flip(50), flip(69), 0.0, "Clay", 2)
    block(67, 113, 0.14, "Clay", 6)                 # the keystone carries both pins

    for way in (-1, 1):                          # the two feet
        p.add(box((3.4, 6.0, 0.8), base=(way * 8.75, 0, 0), color="Stone", bevel=0.15, edge="Stone Light"))
        for y in (-1, 1):
            p.add(bolt((way * 8.75, y * 2.5, 0.8), "top", 0.22, 0.14, "Stone Dark", "Stone Light"))

    # --- 2. the crystal can on its two pins ---
    clock = []
    for way in (-1, 1):
        clock.append(cylinder(pin_r, can_low - 4.0 + 0.1, base=(way * pin_x, 0, 4.0), color="Stone", sides=8))
        clock.append(lathe([(0.97, 4.5), (0.97, 5.2), (pin_r + 0.05, 5.65)], 8, colors=["Stone Dark", "Stone Light"], at=(way * pin_x, 0, way * 0.3)))    # solder: both end equally high above the arch
        clock.append(cylinder(0.92, 0.24, base=(way * pin_x, 0, can_low - 0.18), color="Stone Dark", sides=8))
    clock.append(prism(rounded(half, can_low + 0.1, can_high, corner), can_deep, "Y", color="Mist", bevel=0.2, edge="Mist Light"))
    fx, fy, k = half + 0.28, can_deep / 2 + 0.32, 0.5
    clock.append(prism([(-fx + k, -fy), (fx - k, -fy), (fx, -fy + k), (fx, fy - k), (fx - k, fy), (-fx + k, fy), (-fx, fy - k), (-fx, -fy + k)], foot, "Z",
                       at=(0, 0, can_low + foot / 2), color="Stone", bevel=0.1, edge="Stone Light"))

    # --- 3. a clock face on both sides, with the same time ---
    mid, front = can_low + foot + dial + 0.02, can_deep / 2

    def side():
        s = [lathe([(dial, -0.1), (dial, 0.2), (dial - 0.1, 0.3), (face, 0.3), (face, 0.1)], 20, axis="front", colors=["Stone", "Stone Light", "Stone Light", "Stone Dark"])]
        s[0].paint("Cream Light", lambda c, n: n.y < -0.99 and c.xz.length < 0.1)
        for i in range(12):
            big = i % 3 == 0
            w, h = (0.42, 0.72) if big else (0.24, 0.36)
            s.append(box((w, 0.12, h), (0, -0.13, face - 0.14 - h / 2), "Ink").spin(30 * i, "Y"))
        s.append(prism([(-0.17, -0.5), (0.17, -0.5), (0.26, 1.35), (0, 1.74), (-0.26, 1.35)], 0.12, "Y", (0, -0.26, 0), "Ink"))
        s.append(prism([(-0.19, -0.4), (0.19, -0.4), (0.34, 1.0), (0, 1.5), (-0.34, 1.0)], 0.12, "Y", (0, -0.17, 0), "Ink").spin(120, "Y"))
        s.append(cylinder(0.34, 0.34, (0, -0.2, 0), "Ink", 8, axis="front"))
        return Group(*s).move(0, -front, mid)

    clock += [side(), side().spin(180)]

    # --- 4. what makes it an alarm clock: two bells, a hammer and a handle ---
    center = can_high - corner
    for way in (-1, 1):
        base = corner + bell_gap
        b = Group(cylinder(0.36, bell_gap + 0.9, base=(0, 0, corner - 0.3), color="Stone Dark", sides=6),
                  lathe([(0.5, base + 0.35), (bell_r - 0.22, base + 0.12), (bell_r - 0.1, base), (bell_r, base + 0.08), (bell_r, base + 0.4), (bell_r * 0.8, base + 0.95), (bell_r * 0.4, base + 1.25)], 10,
                        colors=["Clay Dark", "Cream", "Cream", "Cream Dark", "Cream Dark", "Cream"]))
        clock.append(b.spin(way * bell_turn, "Y").move(z=center))
    reach = corner + bell_gap + 1.12
    hx, hz = reach * math.sin(math.radians(bell_turn)), center + reach * math.cos(math.radians(bell_turn))
    clock.append(pipe([(-hx * math.cos(math.pi * i / 8), 0, hz + (handle - 0.34 - hz) * math.sin(math.pi * i / 8) ** 0.6) for i in range(9)], 0.34, "Stone Dark", 6))
    clock.append(box((0.55, 0.55, 1.1), base=(0, 0, can_high - 0.2), color="Stone Dark"))
    clock.append(box((1.9, 0.8, 0.62), base=(0, 0, can_high + 0.55), color="Ink", bevel=0.1))

    for s in clock:
        p.add(s.spin(tilt, "Y", pivot))


run(MODEL, build)
