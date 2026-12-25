"""nets_crane: a harbor crane that lifts a spool of cable as if it were a full fishing net."""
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

ROOF = 16                                        # it stands on a roof this high
STANDS = [("", (0, 0, ROOF), 0)]
MAST, TIP = (-3.3, 4.4), (4.4, -5.9)             # where pieces.md measures what a roof edge hides

# Where players stand, seen from the origin, and the height below which a roof edge hides the crane: at the mast, at the tip
EYES = (("Nets, southeast", (-37, 5), 3, 7), ("Nets, east", (-33, -20), 3, 7), ("the street", (-80, -6), 2, 4),
        ("the Quay, north", (2, -95), 5, 6), ("the Quay, middle", (4, -47), 12, 9), ("the Ferry barrier", (-37, 11), 6, 6))


class Landmark(Kit):
    """A kit that shows its piece on a plain building, and its black outline from the eyes of players in the street."""

    def examples(self, s):
        home = s.visible[0]
        rest, floor = home.matrix_basis.copy(), s.floor.location.z
        home.matrix_basis = Matrix.Translation((0, 0, ROOF))
        s.floor.location.z = -0.012
        house = s._helper("oc_house", [box((16.5, 34, ROOF), base=(0, 0, 0), color="Sand"), box((15.5, 33, 0.1), base=(0, 0, ROOF - 0.08), color="Clay")], (0, 0, 0))
        out, layer = [], bpy.context.view_layer
        house.hide_render = False
        for one in self.show:
            s.show_dummy(one.player)
            s.dummy.location.z = 0
            out.append((one.label.upper(), s.eye(*one.eye, 900, 700)))
        s.show_dummy()
        house.hide_render = True
        for label, p, at_mast, at_tip in EYES:
            eye, aim = Vector((*p, 4.5)), Vector((0, 0, ROOF + 9.2))
            a, b = Vector((*MAST, ROOF + at_mast)), Vector((*TIP, ROOF + at_tip))
            q, r = eye.lerp(a, 0.5), eye.lerp(b, 0.5)        # the roof edge: a line that hides exactly that much at both places
            q, r = q + (q - r) * 6, r + (r - q) * 6
            low, back = Vector((0, 0, -60)), (aim - eye).normalized() * 0.1
            edge = s._helper("oc_edge", [raw([q, r, r + low, q + low, q + back, r + back, r + low + back, q + low + back],
                                             [(0, 1, 2, 3), (7, 6, 5, 4), (4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3)], "Clay")], (0, 0, 0))
            fov = 2 * math.degrees(math.atan(10.5 / (aim - eye).length))
            edge.hide_render = False
            out.append((f"FROM {label.upper()}, zoomed in", s.eye(eye, aim, 900, 700, fov)))
            layer.material_override = s.black
            s.eye(eye, aim, 90, 70, fov)
            s.floor.hide_render = True
            out.append((f"FROM {label.upper()}, black, as the roof edge shows it", s._render(900, 700, (255, 255, 255))))
            edge.hide_render = True
            out.append((f"FROM {label.upper()}, black, whole", s._render(900, 700, (255, 255, 255))))
            layer.material_override = None
            bpy.data.objects.remove(edge)
        bpy.data.objects.remove(house)
        home.matrix_basis, s.floor.location.z = rest, floor
        return out, 3


MODEL = Model(
    name="nets_crane",
    kind="landmark",
    size=None,
    max_triangles=0,
    colors=["Sage", "Stone", "Gunmetal", "Cream", "Clay"],
    request="Blender/requests/012-nets-steps.md",
    origin="custom",
    kit=Landmark([Item("", (-8.25, -9.75, 0, 8.25, 9.75, 17), 6000, out=0)], together=True, show=[
        Show("from Nets", STANDS, player=(-24, -1, 0), eye=((-37, 5, 4.5), (0, -1, 16))),
        Show("from the street", STANDS, player=(-62, -6, 0), eye=((-80, -6, 4.5), (0, 0, 15))),
        Show("from the Quay, north", STANDS, player=(3, -76, 0), eye=((2, -95, 4.5), (0, 0, 15))),
    ]),
    closeups=[
        Closeup("spool and net, from below", at=(4.4, -5.9, 9.8), size=10, piece="", view=(-1, -0.3, -0.45)),
        Closeup("cab and house", at=(-3, 3, 6.5), size=11, piece="", view=(-1, -0.9, 0.1)),
        Closeup("spool and net, from the Quay", at=(4.4, -5.9, 10.2), size=10, piece="", view=(-0.1, -1, -0.35)),
        Closeup("tip and hook", at=(4.2, -5.6, 14.6), size=6, piece="", view=(-1, -0.2, 0.1)),
        Closeup("house from behind", at=(-4.6, 6, 6.5), size=11, piece="", view=(-0.5, 1, 0.45)),
        Closeup("portal and foot of the boom", at=(-3, 3.8, 4), size=12, piece="", view=(1, -0.5, 0.35)),
    ],
    known_problems=[
        "From the middle of the Quay (4, -47) the roof edge hides the house, and the spool overlaps the boom. What is left is a slanting boom with its stay, the hook and the upper half of the spool. It is the weakest of the six outlines.",
    ],
    notes=[
        "The boom points to (0.6, -0.8) and the axis of the spool runs along it, so Nets sees the core between the flanges and the Quay sees a flange with the net on it.",
        "In the black pictures the roof edge from the middle of the Quay hides everything below 12 at the mast. That height is an estimate: pieces.md only gives the 9 at the tip.",
    ],
    rounds=5,
)


def build(m):
    # --- measurements. Everything that turns with the crane is built along X, with the boom to +X, and turned at the end ---
    turn = -math.degrees(math.atan2(0.8, 0.6))
    pivot = -5.5                                 # where the crane turns on its portal
    foot, tip = Vector((-3.4, 0, 6.6)), Vector((6.45, 0, 16.05))
    peak = Vector((-6.3, 0, 12.9))
    hang = 7.3                                   # the hoist rope
    mid, flange, core, half = 9.45, 2.38, 0.95, 2.6  # the spool: height of its middle, radius, radius of its winding, half length
    gather = 13.05                               # where the net comes together in the hook
    rope = 0.17                                  # radius of the cables of the net
    frame, light = "Sage Dark", "Sage"          # green stands out from the blue sky, and from the teal lighthouse next to it

    p = m.part()
    top = []

    def bar(a, b, wide, deep, color=frame, edge=light, bevel=0.06):
        """A square beam in the plane of the boom."""
        a, b = Vector(a), Vector(b)
        d = (b - a).normalized()
        n = Vector((-d.z, 0, d.x)) * deep / 2
        return prism([(q.x, q.z) for q in (a - n, b - n, b + n, a + n)], wide, "Y", color=color, bevel=bevel, edge=edge)

    # --- 1. the portal, straight on the building ---
    cx, cy = pivot * 0.6, -pivot * 0.8
    square = lambda x, y, z, h: [Vector((x + a * h, y + b * h, z)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = cx + sx * 2.9, cy + sy * 2.9
            p.add(box((1.6, 1.6, 0.5), base=(x, y, 0), color="Stone", bevel=0.12, edge="Stone Light"))
            p.add(loft([square(x, y, 0.4, 0.42), square(cx + sx * 1.7, cy + sy * 1.7, 3.3, 0.5)], frame).bevel(0.08, light))
            p.add(bolt((x + sx * 0.58, y + sy * 0.58, 0.5), "top", 0.16, 0.12, "Stone", "Stone Light"))
    p.add(box((4.6, 4.6, 0.8), base=(cx, cy, 3.0), color=frame, bevel=0.14, edge=light))

    # --- 2. the house and the counterweight ---
    top.append(cylinder(1.8, 0.7, base=(pivot, 0, 3.7), color="Gunmetal", sides=12))
    top.append(box((6.5, 3.4, 0.45), base=(-5.85, 0, 4.2), color="Stone", bevel=0.08, edge="Stone Light"))
    top.append(prism([(-9, 4.5), (-2.75, 4.5), (-2.75, 6.6), (-3.7, 7.6), (-9, 7.6)], 3.1, "Y", color=frame, bevel=0.14, edge=light))
    for z, h in ((3.95, 1.5), (5.38, 2.05)):     # two blocks on top of each other
        top.append(box((2.0, 3.0, h), base=(-9.7, 0, z), color="Stone", bevel=0.15, edge="Stone Light"))
    for s in (-1, 1):
        vent = louvers(2.6, 1.7, 0.2, 4, light, frame, rim=0.18, bevel=0.05).move(0, -1.53, 0)
        top.append((vent if s < 0 else vent.rotate(z=180)).move(-7.0, 0, 6.15))
    top.append(box((1.5, 1.3, 0.45), base=(-6.4, 0, 7.55), color="Stone", bevel=0.08, edge="Stone Light"))

    # --- 3. the cab, on the side of Nets and the Quay ---
    cab = prism([(-5.0, 5.0), (-3.1, 5.0), (-2.3, 5.95), (-2.3, 7.35), (-5.0, 7.35)], 1.6, "Y", at=(0, -2.15, 0), color="Cream Light", bevel=0.08)
    cab.panel(lambda c, n: n.x > 0.7 and abs(n.y) < 0.01 and abs(c.y + 2.15) < 0.01, 0.16, 0.08, "Gunmetal", "Gunmetal")
    top.append(cab)
    top.append(box((1.75, 0.14, 1.3), (-3.42, -3.0, 6.42), "Cream Light", 0.04).panel("front", 0.14, 0.07, "Gunmetal", "Gunmetal"))
    top.append(box((3.1, 2.0, 0.28), base=(-3.55, -2.15, 7.3), color=frame, bevel=0.08, edge=light))

    # --- 4. the frame on the roof, and its stays ---
    for s in (-1, 1):
        for x in (-4.5, -8.5):
            top.append(pipe([(x, s * 1.1, 7.4), (peak.x, s * 0.35, peak.z)], 0.32, frame, 6))
    top.append(cylinder(0.62, 1.3, tuple(peak), "Stone", 10, axis="Y", bevel=0.1, edge="Stone Light"))

    # --- 5. the boom ---
    d = (tip - foot).normalized()
    n = Vector((-d.z, 0, d.x))
    length = (tip - foot).length
    deep = lambda t: 0.35 + (1.1 - 0.35) * t / 0.4 if t < 0.4 else 1.1 + (0.42 - 1.1) * (t - 0.4) / 0.6
    on = lambda t, side: foot + d * length * t + n * side * deep(t)
    for side in (-1, 1):
        top.append(bar(on(0, side), on(0.405, side), 0.72, 0.45))
        top.append(bar(on(0.395, side), on(1, side), 0.72, 0.45))
    top.append(cylinder(0.55, 1.3, tuple(foot), "Stone", 10, axis="Y", bevel=0.08, edge="Stone Light"))
    marks = [0.08, 0.23, 0.4, 0.57, 0.73, 0.88]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        w = 1 if i % 2 else -1
        top.append(bar(on(a, w), on(b, -w), 0.45, 0.36, edge=None, bevel=0))
    top.append(bar(on(0.9, 0), on(1.02, 0), 0.7, 1.1))
    top.append(cylinder(0.78, 0.95, tuple(tip), "Stone", 12, axis="Y", bevel=0.1, edge="Stone Light"))
    top.append(cable(peak, on(0.95, 1), 0.0, 0.18, "Gunmetal", 1, 6))
    top.append(cable(peak, (-9.6, 0, 7.2), 0.0, 0.18, "Gunmetal", 1, 6))

    # --- 6. the hoist rope and the hook ---
    top.append(cylinder(0.17, 1.4, base=(hang - 0.12, 0, 14.8), color="Gunmetal", sides=6))
    top.append(box((1.0, 0.8, 0.9), base=(hang, 0, 14.15), color="Stone", bevel=0.14, edge="Stone Light"))
    bow = [(hang + 0.42 * math.sin(math.radians(q)), 0, gather + 0.3 + 0.42 * math.cos(math.radians(q))) for q in (40, 90, 135, 180, 225, 275)]
    top.append(pipe([(hang, 0, 14.25), (hang, 0, 13.95)] + bow, 0.19, "Gunmetal", 6))

    # --- 7. the spool, along the boom ---
    for s in (-1, 1):
        top.append(cylinder(flange, 0.42, (hang + s * (half - 0.21), 0, mid), "Cream Light", 14, axis="X", bevel=0.1, edge="Cream"))
        top.append(cylinder(0.55, 0.4, (hang + s * (half + 0.1), 0, mid), "Stone", 8, axis="X", bevel=0.08, edge="Stone Light"))
    ribs, wide = 5, 2 * half - 0.6
    profile = [(core - 0.05, -wide / 2)]
    for k in range(ribs):
        z, w = -wide / 2 + wide * k / ribs, wide / ribs
        profile += [(core + 0.1, z + w * 0.25), (core + 0.1, z + w * 0.75), (core - 0.05, z + w)]
    top.append(lathe(profile, 10, axis="X", at=(hang, 0, mid), colors=["Clay Dark", "Clay", "Clay Dark"] * ribs))

    # --- 8. the net. Two cables hang from the hook, over the rim of a flange, straight across its flat side, below the spool and up
    #        the other side. Two more go around both flanges like a belt that is too long. On the flat sides they cross as a net ---
    face = half + 0.11
    at = lambda s, angle, r, u: Vector((hang + s * u, r * math.sin(math.radians(angle)), mid + r * math.cos(math.radians(angle))))
    droop = lambda a, b, sag: [a.lerp(b, t) - Vector((0, 0, sag * 4 * t * (1 - t))) for t in (0.14, 0.32, 0.5, 0.68, 0.86)]

    def side(s, a, b):
        """Over the rim at angle a (from the top), straight across the flat side to the rim at angle b, and around it."""
        return [at(s, a, flange + 0.13, half - 0.25), at(s, a, flange - 0.12, face), at(s, b, flange - 0.12, face), at(s, b, flange + 0.15, half - 0.25)]

    for w in (-1, 1):
        one, two = side(1, w * 32, w * 238), side(-1, -w * 32, -w * 238)
        ends = [Vector((hang + x, w * 0.08, gather)) for x in (0.12, -0.12)]
        top.append(pipe([ends[0]] + one + droop(one[-1], two[-1], 1.0) + two[::-1] + [ends[1]], rope, "Clay Dark", 6))
        one, two = side(1, w * 78, w * 197), side(-1, w * 78, w * 197)
        belt = droop(two[0], one[0], 0.55)
        top.append(pipe([belt[2]] + belt[3:] + one + droop(one[-1], two[-1], 1.05) + two[::-1] + belt[:2] + [belt[2].lerp(belt[3], 0.3)], rope, "Clay Dark", 6))
    knot = lambda q, r: blob((2 * r, 2 * r, 2 * r), q, "Clay Dark", 1)
    top.append(knot((hang, 0, gather), 0.42))
    for s in (-1, 1):
        for a, b in ((32, 238), (78, 197)):
            q, w = at(s, a, flange - 0.12, face), at(s, b, flange - 0.12, face)
            top.append(knot(q.lerp(w, q.y / (q.y - w.y)), 0.3))
    for s in top:
        p.add(s.spin(turn))


run(MODEL, build)