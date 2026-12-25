"""quay_details: a seagull with headphones, mooring poles, a life ring and a net that hangs to dry."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from oc import *
from oc.body import loft, place, slab, surface
from mathutils import Matrix, Vector

PERCH = Vector((0, 0, 11.63))              # its place in the game: on top of the bent pipe of a lamp post
LAMP = ("show_lamp", (0, 0, 0), 0)
WALL = ("show_wall", (0, 0, 0), 0)
QUAY = ("show_quay", (0, 0, 0), 0)
GULL = ("gull", tuple(PERCH), 0)
# where players stand, seen from the gull
PLACES = (("in front, 15 studs", (0, -15)), ("the passage to Nets", (-12.5, -14)), ("the stall", (8.5, -10)), ("its left side, 24 studs", (24, -3)),
          ("the example (-9, -22)", (-9, -22)), ("its right side", (-18, -2)), ("behind", (5, 20)), ("40 studs, along the railing", (39, -8)))


class Shown(Kit):
    """The kit with a lamp post, a wall and a quay around it, and the gull enlarged, also as a black outline. Nothing of this is exported."""

    def examples(self, s):
        home = s.visible
        extra = [s._helper("oc_quay_details_show_lamp", lamp_post(), (0, 0, 0)),
                 s._helper("oc_quay_details_show_wall", [box((30, 1, 16), base=(0, 0.5, 0), color="Sand")], (0, 0, 0)),
                 s._helper("oc_quay_details_show_quay", [box((60, 30, 6.5), base=(0, 15, -6.5), color="Sand Dark"), box((60, 0.5, 3), base=(0, 0.25, 0), color="Clay"),
                                                         box((160, 100, 1.3), base=(0, -50, -7.3), color="Teal")], (0, 0, 0))]
        s.visible = [*home, *extra]
        out, columns = super().examples(s)
        s.visible = home

        # the gull again, enlarged like a photo with a long lens
        gull = self.find(home, "gull")
        rest = gull.matrix_basis.copy()
        for o in (*home, *extra):
            o.hide_render = o is not gull and o is not extra[0]
        gull.matrix_basis = Matrix.Translation(PERCH)
        s.floor.location.z = -6.5
        spot = PERCH + Vector((0, 0, 0.55))
        layer = bpy.context.view_layer
        for label, (x, y) in PLACES:
            at = Vector((x, y, 4.5))
            lens = math.degrees(2 * math.atan(1.5 / (at - spot).length))
            out.append((f"gull from {label}, enlarged".upper(), s.eye(at, spot, 1100, 720, fov=lens)))
            layer.material_override = s.black
            s._render(8, 8, (255, 255, 255))
            s.floor.hide_render = True
            out.append(("THE SAME, OUTLINE ONLY", s._render(1100, 720, (255, 255, 255))))
            layer.material_override = None
        wide = s.eye(PERCH + Vector((-10, -23, -7.1)), PERCH + Vector((0, 0, 0.5)), 1650, 1080)
        out.append(("FROM 25 STUDS, THE PIXELS OF A 1080P SCREEN, 5X", wide[468:612, 715:935].repeat(5, 0).repeat(5, 1)))
        gull.matrix_basis = rest
        for o in home:
            o.hide_render = False
        for o in extra:
            bpy.data.objects.remove(o)
        return out, 4


MODEL = Model(
    name="quay_details",
    kind="small prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Cream", "Mist", "Ink", "Gunmetal", "Hair Blonde", "Teal", "Clay", "Stone"],
    request="Blender/requests/011-quay.md",
    kit=Shown([
        Item("gull", (-1.2, -1.3, -0.3, 1.2, 1.3, 1.9), 500, out=0),
        Item("mooring_poles", (-1.4, -1.4, -7.5, 1.4, 1.4, -0.4), 500, out=0),
        Item("life_ring", (-1, -0.5, -1, 1, 0, 1), 500, out=0),
        Item("net", (-2.6, -0.5, 0, 2.6, 0, 2.8), 500, out=0),
    ], show=[
        Show("gull on its lamp, a player at 25 studs", [LAMP, GULL], eye=((-10, -22, 4.5), (0, 0, 9))),
        Show("gull on its lamp, a player at 13 studs", [LAMP, GULL], eye=((8.5, -10, 4.5), (0, 0, 9.5))),
        Show("net at height 8.5, a player at 14 studs", [WALL, ("net", (0, 0, 8.5), 0)], eye=((-5, -13, 4.5), (0, 0, 7.5)), player=(3.5, -1.5, 0)),
        Show("net, along the wall", [WALL, ("net", (0, 0, 8.5), 0)], eye=((-14, -5, 4.5), (0, 0, 7.5)), player=(3.5, -1.5, 0)),
        Show("mooring poles from 25 studs along the quay", [QUAY, ("mooring_poles", (0, -4, 0), 0)], eye=((25, -6, 4.5), (0, -4, 0))),
        Show("mooring poles and life ring, over the water", [QUAY, ("mooring_poles", (3, -4, 0), 0), ("life_ring", (-2, 0, -2.6), 0)],
             eye=((-7, -14, 4.5), (0.5, 0, -2)), player=(-1, 3, 0)),
        Show("life ring on the quay wall", [QUAY, ("life_ring", (0, 0, -2.6), 0)], eye=((-3, -6, 1), (0, 0, -2.4))),
        Show("life ring from the corner of the quay", [QUAY, ("life_ring", (0, 0, -2.6), 0)], eye=((14, -3, 4.5), (0, 0, -2.4))),
    ]),
    closeups=[
        Closeup("face from below", piece="gull", at=(0, -0.45, 1.3), size=1.8, view=(-0.5, -1, -0.45)),
        Closeup("face from the other side", piece="gull", at=(0, -0.45, 1.3), size=1.8, view=(1, -0.7, -0.4)),
        Closeup("feet and saddle", piece="gull", at=(0, 0, 0.2), size=1.6, view=(-0.7, -1, 0.1)),
        Closeup("gull from behind", piece="gull", at=(0, 0, 0.8), size=2.8, view=(0.7, 1, 0.3)),
        Closeup("gull from above", piece="gull", at=(0, 0, 0.8), size=2.8, view=(-0.7, -0.6, 1)),
        Closeup("tops and rope", piece="mooring_poles", at=(0, 0, -1.3), size=3.4, view=(-0.5, -1, 0.6)),
        Closeup("life ring", piece="life_ring", at=(0, -0.25, 0), size=2.4, view=(-0.5, -1, 0.3)),
        Closeup("net from below", piece="net", at=(0, -0.2, 1.4), size=5.6, view=(-0.4, -1, -0.4)),
        Closeup("floats and hook", piece="net", at=(-1.6, -0.2, 2.2), size=2.4, view=(-0.6, -1, -0.2)),
    ],
    known_problems=["gull: as a black outline alone it is not a seagull from between straight in front and about 40 degrees toward +X, such as from the fish stall, and not from "
                    "behind: the beak lies in front of the head there, or behind it. In color it reads from there too."],
    notes=["gull: the saddle goes around the bent pipe of harbor_details_lamp_post, from -0.2 to 0.08 high and from -0.23 to 0.23 along Y. The origin lies on top of that pipe.",
           "gull: the head hangs 6 degrees crooked and is turned 24 degrees toward +X, so its beak shows in the outline for players at -X and at the side.",
           "mooring_poles: the tops are at -0.46, -0.72 and -0.95. Everything below the water at -6 is only there to go into it.",
           "life_ring and net touch the wall at y = 0 only with their plates. The net hangs up to 0.44 in front of the wall.",
           "The lamp post, the wall, the railing and the water in the pictures are not part of the model."],
    rounds=4,
)

BOLT = dict(color="Stone", top="Stone Light")


def lamp_post():
    """The upper part of harbor_details_lamp_post, so that the top of its bent pipe lies at PERCH."""
    crook = [(0, 0, 10.75), (0, -0.1, 11.22), (0, -0.34, 11.52), (0, -0.6, 11.46), (0, -0.72, 11.18)]
    post = Group(cylinder(0.24, 17.2, base=(0, 0, -6.4), color="Teal", sides=8), pipe(crook, 0.17, "Teal", 8), cylinder(0.32, 0.4, (0, 0, 10.75), "Teal Dark", 8),
                 box((0.62, 0.46, 0.95), (0, 0.38, 8.5), "Mist")).rotate(y=2.5)
    hood = [(0.33, -1.47), (0.28, -1.3), (0.34, -0.72), (0.46, -0.78), (0.46, -0.64), (0.25, -0.54), (0.25, -0.47), (0.38, -0.47), (0.38, -0.36), (0.22, -0.36),
            (0.22, -0.28), (0.31, -0.28), (0.31, -0.17), (0.16, -0.08), (0.16, 0.06)]
    lamp = lathe(hood, 8, at=(0.49, -0.72, 11.17), colors=["Teal Dark", "Cream Light"] + ["Teal"] * 12)
    return Group(post, lamp).move(-0.51, 0.5, 0).shells


# --- the gull --------------------------------------------------------------------------

def beak_ring(y, w, low, mid, high):
    return [(-w, y, low), (w, y, low), (w, y, mid), (0, y, high), (-w, y, mid)]


def build_gull(m):
    p = m.part("gull")
    # the saddle on the bent pipe
    p.add(prism([(-0.27, -0.2), (0.27, -0.2), (0.27, -0.02), (0.18, 0.08), (-0.18, 0.08), (-0.27, -0.02)], 0.46, color="Teal Dark"))
    for x in (-0.19, 0.19):
        p.add(prism([(0, 0.12), (-0.15, -0.28), (0.15, -0.28)], 0.09, axis="Z", at=(x, 0, 0.1), color="Hair Blonde"))
        p.add(box((0.11, 0.11, 0.42), base=(x, 0.04, 0.08), color="Hair Blonde"))
    # body, high chest and narrow tail
    p.add(loft([slab(-0.58, 0.24, 0.6, 0.96), slab(-0.4, 0.42, 0.45, 1.05), slab(0.08, 0.5, 0.36, 1.03), slab(0.55, 0.36, 0.45, 0.92), slab(0.88, 0.16, 0.6, 0.8)], "Cream Light"))
    p.add(box((0.42, 0.62, 0.12), (0, 0.85, 0.68), "Cream Light", rot=(4, 0, 0)))
    # folded wings with dark tips that nearly cross above the tail
    for s in (-1, 1):
        wing = prism([(-0.38, 0.6), (-0.3, 0.92), (0.1, 1.05), (0.78, 0.92), (0.74, 0.66), (0.1, 0.46)], 0.15, axis="X", color="Mist Dark")
        tip = prism([(0.7, 0.9), (0.7, 0.68), (1.28, 0.8)], 0.11, axis="X", color="Gunmetal")
        wing.v = [Vector((v.x - s * 0.12, v.y, v.z)) if v.y < -0.2 else v for v in wing.v]     # the shoulder lies against the chest
        p.add(Group(wing, tip).move(s * 0.5, 0, 0).rotate(z=s * 13, around=(s * 0.5, -0.1, 0)))

    # the head, built around its own middle
    head = lathe([(0.35, -0.5), (0.44, -0.1), (0.4, 0.14), (0.2, 0.32)], 8, "Cream Light").scale(y=1.1)
    parts, phones = [head], []
    parts.append(loft([beak_ring(-0.36, 0.17, -0.01, 0.05, 0.13), beak_ring(-0.72, 0.11, -0.1, 0.01, 0.09), beak_ring(-0.89, 0.045, -0.18, -0.07, -0.01)], "Hair Blonde"))
    parts.append(box((0.22, 0.42, 0.12), (0, -0.53, -0.115), "Hair Blonde Dark", rot=(12, 0, 0)))     # the mouth runs up to the cheeks: a smirk
    for s in (-1, 1):
        at, n = surface(head, (s * 1.3, -1.3, 0.05), (-s, 1, 0))
        eye = lathe([(0.115, -0.05), (0.115, 0.03)], 6, "Ink", axis="front")
        lid = prism([(-0.145, 0.01), (0.145, 0.01), (0.08, 0.14), (-0.08, 0.14)], 0.12, color="Mist Dark").rotate(y=s * 8)      # half closed: smug
        parts.append(place(Group(eye, lid), at, n))
        phones.append(lathe([(0.34, 0.36), (0.34, 0.6), (0.23, 0.7)], 8, axis=(s, 0, 0), colors=["Ink", "Gunmetal"]).paint("Ink", lambda c, n: abs(n.x) > 0.9))
    arch = [(0.58, 0.1), (0.55, 0.38), (0.3, 0.57), (-0.3, 0.57), (-0.55, 0.38), (-0.58, 0.1), (-0.44, 0.1), (-0.42, 0.32), (-0.25, 0.44), (0.25, 0.44), (0.42, 0.32), (0.44, 0.1)]
    phones.append(prism(arch, 0.28, color="Ink"))
    parts.append(Group(*phones).rotate(x=14).move(0, 0.17, -0.02))      # the band leans forward, so players below see it above the head
    p.add(Group(*parts).rotate(x=4, y=-6).rotate(z=24).move(0, -0.38, 1.28))


# --- in the water ----------------------------------------------------------------------

def build_poles(m):
    p = m.part("mooring_poles")
    r, low = 0.42, -7.44
    wide, narrow = 0.88, 0.45                   # from the middle to a pole, at the bottom and at z = 0

    def spot(angle, z):
        d = narrow + (wide - narrow) * z / low
        a = math.radians(angle)
        return Vector((d * math.cos(a), d * math.sin(a), z))

    poles = ((-100, -0.46), (20, -0.95), (140, -0.72))
    for angle, top in poles:
        foot, head = spot(angle, low), spot(angle, top)
        long = (head - foot).length
        axis = tuple(head - foot)
        p.add(lathe([(r, 0), (r, long - 0.1), (r - 0.1, long)], 8, axis=axis, at=foot, colors=["Clay Dark", "Clay"]))
        p.add(cylinder(r + 0.06, 0.34, spot(angle, -4.6), "Stone", 8, axis=axis))
    # a rope, three times around
    rings = []
    turns, thick, z0 = 3, 0.24, -2.3
    for i in range(turns):
        for dz, out in ((0.02, 0.03), (0.5, 0.15)):
            z = z0 + (i + dz) * thick
            rings.append([spot(a, z) + Vector((math.cos(math.radians(a + b)), math.sin(math.radians(a + b)), 0)) * (r + out) for a, _ in poles for b in (-60, 0, 60)])
    z = z0 + turns * thick
    rings.append([spot(a, z) + Vector((math.cos(math.radians(a + b)), math.sin(math.radians(a + b)), 0)) * (r + 0.03) for a, _ in poles for b in (-60, 0, 60)])
    p.add(loft(rings, "Cream Dark"))


def build_life_ring(m):
    p = m.part("life_ring")
    middle, thick, deep, z = 0.56, 0.21, 0.17, -0.12
    y = -0.21
    turn = [math.radians(60 * i) for i in range(6)]
    ring = lathe([(middle + thick * math.cos(a), deep * math.sin(a)) for a in turn], 12, "Cream Light", axis="front", ring=True, spin=15)
    ring.paint("Teal Dark", lambda c, n: round(math.degrees(math.atan2(c.x, c.z)) / 30 - 0.5) % 3 == 1)
    hung = [ring]
    for i in range(4):                          # the rope to hold on to, from band to band
        ends = [(0.67, 90 * i - 42), (0.83, 90 * i - 18), (0.83, 90 * i + 18), (0.67, 90 * i + 42)]
        hung.append(pipe([(r * math.sin(math.radians(a)), 0, r * math.cos(math.radians(a))) for r, a in ends], 0.05, "Cream Dark", 4))
    p.add(Group(*hung).rotate(y=4).move(0, y, z))
    # the hook
    p.add(box((0.5, 0.1, 0.6), (0, -0.05, 0.62), "Stone", 0.04, "Stone Light"))
    p.add(pipe([(0, -0.03, 0.14), (0, -0.44, 0.14)], 0.09, "Gunmetal", 6))
    p.add(cylinder(0.14, 0.08, (0, -0.44, 0.17), "Gunmetal", 6, axis="front"))


# --- the net ---------------------------------------------------------------------------

def build_net(m):
    p = m.part("net")
    cols, rows = 8, 3

    def node(i, j, y=0.0):
        u, v = 2 * i / cols - 1, j / rows
        top, low = 2.42 - 0.34 * (1 - u * u), 0.3 + 0.75 * u * u
        return Vector((2.3 * u * (1 - 0.14 * v), -0.2 + y - 0.1 * math.sin(math.pi * v), top + (low - top) * v))

    for start in (-2, 0, 2, 4, 6):              # the mesh: ropes that run down at an angle, both ways
        for way in (1, -1):
            line = [node(i if way > 0 else cols - i, j, 0.05 * way) for j in range(rows + 1) for i in [start + j] if 0 <= i <= cols]
            if len(line) > 1:
                p.add(pipe(line, 0.065, "Teal Dark", 4))
    p.add(pipe([node(i, 0) for i in range(0, cols + 1, 2)], 0.1, "Teal Dark", 4))
    p.add(pipe([node(i, rows) for i in range(0, cols + 1, 2)], 0.1, "Teal Dark", 4))
    for i in (0, cols):
        p.add(pipe([node(i, 0), node(i, 1), node(i, rows)], 0.1, "Teal Dark", 4))
    for i in (1, 2.5, 4, 5.5, 7):
        a, b = node(i - 0.4, rows), node(i + 0.4, rows)
        p.add(cylinder(0.2, 0.36, node(i, rows), "Cream", 6, axis=tuple(b - a)))
    for i in (0, cols):
        at = node(i, 0)
        p.add(box((0.36, 0.1, 0.5), (at.x, -0.05, at.z + 0.05), "Stone"))
        p.add(box((0.16, 0.42, 0.16), (at.x, -0.23, at.z + 0.02), "Stone Dark"))


def build(m):
    build_gull(m)
    build_poles(m)
    build_life_ring(m)
    build_net(m)


run(MODEL, build)
