"""alley_doors: a crooked stack of round washing machine doors on top of the machine they came from. The top one stands ajar."""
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

ROOF = 16                                        # it stands on a roof this high
STANDS = [("", (0, 0, ROOF), 0)]
MIDDLE = (78, 9.5)                               # the place of the origin in the plan
# The buildings of the plan around it: x0, z0, x1, z1. What they hide in the pictures is hidden in the game too
PLAN = ((66, 4, 84, 44), (20, 1, 66, 44), (62, -52, 66, 1), (78, -36, 130, -7), (96, -7, 130, 110), (68, 84, 96, 104))

# Where players stand, seen from the origin, from pieces.md
EYES = (("the yard, southwest", (16, 64)), ("the yard, in front of the Alley", (-12, 40)), ("the southern Alley", (-16, 26)),
        ("the turn of the Alley", (-12, -13.5)), ("the northern Alley", (6, -29)), ("the Cold Hall", (10, -65.5)))


class Landmark(Kit):
    """A kit that shows its piece on the roofs of the plan, and its black outline from the eyes of players."""

    def examples(self, s):
        home = s.visible[0]
        rest, floor = home.matrix_basis.copy(), s.floor.location.z
        home.matrix_basis = Matrix.Translation((0, 0, ROOF))
        s.floor.location.z = -0.012
        parts = []
        for i, (x0, z0, x1, z1) in enumerate(PLAN):
            at, size = (MIDDLE[0] - (x0 + x1) / 2, (z0 + z1) / 2 - MIDDLE[1]), (x1 - x0, z1 - z0)
            parts += [box((*size, ROOF - 4), base=(*at, 0), color="Sage"), box((*size, 4), base=(*at, ROOF - 4), color="Teal")]
        town = s._helper("oc_town", parts, (0, 0, 0))
        plain, paint, gray = home.data.materials[0], town.data.materials[0], s._flat("oc_gray", (0.72, 0.72, 0.72))
        out = []

        def look(eye, aim, fov, w=900, h=700, sky=(191, 224, 242)):
            eye, aim = Vector(eye), Vector(aim)
            s._aim(eye - aim)
            s.sun.rotation_euler = Vector((-0.8, 0.75, 1.15)).to_track_quat("Z", "Y").to_euler()      # southeast, as in the game
            s.cam.location = eye
            s.cam.data.type, s.cam.data.sensor_fit, s.cam.data.angle = "PERSP", "VERTICAL", math.radians(fov)
            return s._render(w, h, sky)

        town.hide_render = False
        for one in self.show:
            s.floor.hide_render = False
            s.show_dummy(one.player)
            s.dummy.location.z = 0
            out.append((one.label.upper(), look(*one.eye, 70)))
        s.show_dummy()
        for label, p in EYES:
            eye, aim = Vector((*p, 4.5)), Vector((0, 0, ROOF + 9.2))
            fov = 2 * math.degrees(math.atan(10.3 / (aim - eye).length))
            s.floor.hide_render, town.hide_render = False, False
            out.append((f"from {label}, zoomed in".upper(), look(eye, aim, fov)))
            s.floor.hide_render = True
            home.data.materials[0], town.data.materials[0] = s.black, gray
            out.append((f"from {label}, black, as the roofs show it".upper(), look(eye, aim, fov, sky=(255, 255, 255))))
            town.hide_render = True
            out.append((f"from {label}, black, whole".upper(), look(eye, aim, fov, sky=(255, 255, 255))))
            home.data.materials[0], town.data.materials[0] = plain, paint
        bpy.data.objects.remove(town)
        home.matrix_basis, s.floor.location.z = rest, floor
        return out, 3


MODEL = Model(
    name="alley_doors",
    kind="landmark",
    size=None,
    max_triangles=0,
    colors=["Cream", "Mist", "Teal", "Stone", "Ink", "Graphite"],
    request="Blender/requests/013-laundry-alley.md",
    origin="custom",
    kit=Landmark([Item("", (-4.15, -4.15, 0, 4.15, 4.15, 18), 6000, out=0)], together=True, show=[
        Show("a player's view from the southern Alley", STANDS, player=(-10, 14, 0), eye=((-16, 26, 4.5), (-2, 0, 17))),
        Show("a player's view from the turn", STANDS, player=(-10.5, -7.5, 0), eye=((-12, -13.5, 4.5), (-1, 0, 20))),
        Show("a player's view from the Cold Hall", STANDS, player=(7, -44, 0), eye=((10, -65.5, 4.5), (0, 0, 14))),
    ]),
    closeups=[
        Closeup("the open door, from the south", at=(-0.4, 0, 13.6), size=9, piece="", view=(-0.45, 1, -0.4)),
        Closeup("the open door, from the turn", at=(-0.6, 0, 13.2), size=9, piece="", view=(-1, -0.9, -0.3)),
        Closeup("the closed door on the back", at=(0.3, 0, 13.6), size=8, piece="", view=(0.3, -1, -0.3)),
        Closeup("the middle door and its cradle", at=(0.4, 0, 8.8), size=7.5, piece="", view=(-0.5, -1, 0.15)),
        Closeup("the machine, from the north", at=(0, 0, 3.4), size=9.5, piece="", view=(-0.6, -1, 0.35)),
        Closeup("the machine, from the southwest", at=(0, 0, 3.4), size=9.5, piece="", view=(0.8, 1, 0.35)),
    ],
    known_problems=[
        "From the southern Alley (-16, 26) the outline is at its weakest: the door that stands ajar lies in front of the open drum, so in black there is no sky between those two. The handles, the hinge and the notch below still show, and in color it is clear.",
        "From the southwest of the yard (16, 64) the roof in between hides everything below about 13.4, so only the top door with its handle shows.",
    ],
    notes=[
        "The black pictures use the buildings of Docs/maps/boardwalk.json, 16 high. They hide more than the table in pieces.md says at two places in the yard: at the middle of the piece about 13.4 instead of 1 from (16, 64), and 11.5 instead of 2 from (-12, 40). The other four places match the table.",
    ],
    rounds=6,
)


def build(m):
    # --- measurements ---
    turn = 10                                    # the machine stands a little turned
    wide, deep, high, foot = 5.4, 5.1, 6.1, 0.7
    mid_r, mid_at, mid_turn, mid_roll = 2.35, (1.25, -0.1, 8.95), 84, 20
    top_r, top_at, top_turn, top_roll = 2.7, (1.0, -0.7, 13.85), 174, 47
    ajar_r, ajar = 1.95, 136                      # the door that stands ajar, and how far
    inner, gauge = 0.68, 0.3                     # the hole of a ring and its thickness, seen from its radius

    p = m.part()

    def ring(r, t, color, edge, sides=16, cut=None):
        """cut: the size of the cut corners. Two of them must fit in the thickness, or the ring folds through itself."""
        c = cut or 0.11 * r
        if 2 * c > t - 0.03:
            raise ValueError(f"ring(): cut corners of {c:.3f} don't fit in a thickness of {t:.3f}")
        return lathe([(inner * r, -t / 2), (r - c, -t / 2), (r, -t / 2 + c), (r, t / 2 - c), (r - c, t / 2), (inner * r, t / 2)], sides, axis="front", ring=True,
                     colors=[color, edge, color, edge, color, "Stone Dark"])

    def glass(r, t, bulge, back, shine, sides=16):
        """Bulges out at the front, and further at the back, like the bowl of a real door. shine: where the reflection sits, in degrees from the top."""
        h = inner * r
        f, b = bulge * r, back * r
        low = [(h * 0.45, -t / 2 - b), (h * 0.82, -t / 2 - b * 0.66), (h * 1.03, -t / 2 + 0.12)] if back else [(h * 1.03, -t / 2 + 0.05)]
        g = lathe(low + [(h * 1.03, t / 2 - 0.12), (h * 0.82, t / 2 + f * 0.66), (h * 0.45, t / 2 + f)], sides, "Ink", axis="front")

        def lit(c, n):
            a = (math.degrees(math.atan2(c.x, c.z)) - shine + 180) % 360 - 180
            return h * 0.5 < math.hypot(c.x, c.z) < h * 0.8 and abs(a) < 1.6 * 360 / sides
        return g.paint("Graphite", lit)

    def hinge(r, t, x):
        """Two lugs and a barrel, with sky between them."""
        g = [cylinder(0.17 * r, 1.05 * r, (x, 0, 0), "Stone Dark", 8, bevel=0.05, edge="Stone")]
        return Group(*g, *[box((x - 0.86 * r, t * 0.8, 0.22 * r), ((x + 0.86 * r) / 2, 0, s * 0.3 * r), "Stone", 0.05, "Stone Light") for s in (-1, 1)])

    def grip(r, t):
        """A handle on the other side, with a hole for a hand."""
        return Group(box((0.17 * r, t * 0.72, 0.84 * r), (-1.21 * r, 0, 0), "Stone", 0.05, "Stone Light"),
                     *[box((0.36 * r, t * 0.6, 0.17 * r), (-1.03 * r, 0, s * 0.32 * r), "Stone") for s in (-1, 1)])

    def pose(g, roll, lean, turned, at):
        return g.rotate(y=roll).rotate(x=lean).rotate(z=turned).move(*at)

    # --- 1. the machine, with a door on all four sides ---
    body = [box((6.3, 6.0, foot), base=(0, 0, 0), color="Stone", bevel=0.14, edge="Stone Light"),
            box((wide, deep, high - foot + 0.05), base=(0, 0, foot - 0.05), color="Teal", bevel=0.3, edge="Teal Light"),
            box((wide - 0.5, deep - 0.5, 0.3), base=(0, 0, high - 0.05), color="Mist Dark", bevel=0.1, edge="Mist")]
    for side, r, z, color in (("front", 1.8, 2.85, "Cream Light"), ("back", 2.05, 3.1, "Cream Light"), ("left", 1.6, 2.6, "Mist"), ("right", 1.7, 3.3, "Mist")):
        t, flip = 0.5, 180 if side in ("back", "left") else 0
        off = (deep if side in ("front", "back") else wide) / 2
        d = Group(ring(r, t, color, f"{color.split()[0]} Light" if color == "Mist" else "Cream"), glass(r, t, 0.26, 0, -45 - flip), hinge(r, t, 1.12 * r), grip(r * 0.98, t))
        body.append(d.rotate(y=flip).move(0.3 if side == "front" else 0, -off - t / 2 + 0.08, z).face(side))
    for side, way in (("front", 1), ("back", -1)):          # above the door: a knob, and a drawer for the soap
        panel = [box((4.4, 0.2, 0.75), (0, -0.02, 0), "Mist Light", 0.06), box((1.5, 0.2, 0.5), (way * 1.25, -0.14, 0), "Cream", 0.05, "Cream Light"),
                 cylinder(0.27, 0.34, (-way * 1.45, -0.2, 0), "Stone Dark", 8, axis="front", bevel=0.06, edge="Stone")]
        body.append(Group(*panel).move(0, -deep / 2 - 0.02, 5.48).face(side))
    p.add(Group(*body).rotate(z=turn))

    # --- 2. the door in the middle, on its edge in a cradle ---
    t = gauge * mid_r + 0.1
    cradle = prism([(-1.5, 0), (1.5, 0), (1.35, 0.95), (0.75, 0.5), (-0.75, 0.5), (-1.35, 0.95)], 2.1, "Y", color="Stone", bevel=0.08, edge="Stone Light")
    p.add(cradle.rotate(z=mid_turn).move(mid_at[0], mid_at[1], high + 0.2))
    d = Group(ring(mid_r, t, "Mist", "Mist Light"), glass(mid_r, t, 0.26, 0.4, -45 - mid_roll), hinge(mid_r, t, 1.2 * mid_r), grip(mid_r, t))
    p.add(pose(d, mid_roll, 4, mid_turn, mid_at))

    # --- 3. on top: the front of a machine with a closed door on its back and an open one on its front ---
    t, ta, x = 0.42 * top_r, gauge * ajar_r, 1.1 * top_r
    c = 0.1 * top_r
    hole = 0.7 * top_r
    drum = [lathe([(hole, 0.0), (hole, t / 2 - 0.02), (top_r - c, t / 2), (top_r, t / 2 - c), (top_r, -t / 2 + c), (top_r - c, -t / 2), (0.4, -t / 2)][::-1] + [(0.4, 0.0)], 20, axis="front", ring=True,
                  colors=["Cream", "Cream Light", "Mist Dark", "Cream", "Cream Light", "Stone Dark", "Stone Dark", "Stone"])]
    drum.append(cylinder(0.5, t / 2 + 0.2, (0, t / 4 - 0.06, 0), "Mist Dark", 8, axis="front"))
    for i in range(3):                           # the paddles inside, and the holes between them
        drum.append(box((0.36, 0.5, 0.95), (0, -0.2, hole - 0.42), "Mist Dark").spin(120 * i + 40, "Y"))
        for a, q in ((38, 1.4), (60, 0.88), (82, 1.4)):
            drum.append(cylinder(0.17, 0.12, (0, 0, q), "Ink", 6, axis="front").spin(120 * i + 40 + a, "Y"))
    r = top_r * 0.88
    back = Group(ring(r, 0.4, "Mist", "Mist Light", cut=0.15), glass(r, 0.4, 0.24, 0, 45 + top_roll))
    drum.append(back.rotate(z=180).move(0, t / 2 + 0.12, 0))
    drum += [hinge(top_r, t * 0.8, x).move(0, -t / 2 + 0.1, 0), grip(top_r * 0.96, t)]
    leaf = Group(ring(ajar_r, ta, "Cream Light", "Cream"), glass(ajar_r, ta, 0.24, 0.4, -45), grip(ajar_r, ta),
                 box((x - 0.86 * ajar_r, ta * 0.6, 0.36 * ajar_r), ((x + 0.86 * ajar_r) / 2, 0.1, 0), "Stone", 0.05, "Stone Light")).move(0, -t / 2 - ta / 2, 0)
    drum.append(leaf.spin(ajar, "Z", (x, -t / 2 + 0.1 - 0.1, 0)))
    p.add(pose(Group(*drum), top_roll, 0, top_turn, top_at))
    clamp = prism([(-0.9, -0.6), (0.9, -0.6), (1.3, 0.5), (0.7, 0.25), (-0.7, 0.25), (-1.3, 0.5)], 1.4, "Y", color="Stone", bevel=0.08, edge="Stone Light")
    p.add(clamp.rotate(z=top_turn - 180).move(1.1, -0.4, 11.3))                                       # the clamp between the two


run(MODEL, build)
