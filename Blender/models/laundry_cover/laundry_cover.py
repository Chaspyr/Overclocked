"""laundry_cover: the cover of Laundry and the Alley. Washing machines in two layers, back to back, and a heavy metal laundry cart."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
import numpy as np
from mathutils import Matrix, Vector
from oc import *

MODELS = Path(__file__).resolve().parents[1]
SUN = Vector((-0.4056, 0.4056, 0.8192))         # southeast, 55 degrees high, as in the game: +Y is south and -X is east
ALL = ("front", "back", "left", "right")
M, C = "washing_machines", "laundry_cart"


# --- pictures only ---------------------------------------------------------------

class Laundry(Kit):
    """The kit in a plain yard for the pictures, in the sun of the game: Sage walls, a Stone floor, and the two agents.
    Nothing of this is exported."""

    def agent(self, s, name):
        """A finished agent as one mesh, only for the pictures."""
        old = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(MODELS / name / f"{name}.glb"))
        bpy.context.view_layer.update()
        new = set(bpy.data.objects) - old
        points, faces, uvs, mat = [], [], [], None
        for o in new:
            if o.type != "MESH":
                continue
            base, uv = len(points), o.data.uv_layers[0].data
            points += [o.matrix_world @ v.co for v in o.data.vertices]
            for p in o.data.polygons:
                faces.append(tuple(i + base for i in p.vertices))
                uvs += [tuple(uv[k].uv) for k in p.loop_indices]
            mat = o.data.materials[0]
        low = min(p.z for p in points)
        mesh = bpy.data.meshes.new(f"oc_show_{name}")
        mesh.from_pydata([(p.x, p.y, p.z - low) for p in points], [], faces)
        layer = mesh.uv_layers.new(name="UVMap").data
        for k, at in enumerate(uvs):
            layer[k].uv = at
        mesh.materials.append(mat)
        for o in new:
            bpy.data.objects.remove(o)
        obj = bpy.data.objects.new(f"oc_show_{name}", mesh)
        s.scene.collection.objects.link(obj)
        obj.hide_render = True
        return obj

    def examples(self, s):
        home = s.visible
        extra = [s._helper("oc_show_wall", [box((90, 1, 16), base=(0, 0.5, 0), color="Sage")], (0, 0, 0)),
                 s._helper("oc_show_floor", [box((130, 130, 0.3), base=(0, 0, -0.3), color="Stone")], (0, 0, 0)),
                 self.agent(s, "surge"), self.agent(s, "haze")]
        aim = s._aim

        def sunny(view):
            view = aim(view)
            s.sun.rotation_euler = SUN.to_track_quat("Z", "Y").to_euler()
            return view

        s._aim, s.visible = sunny, [*home, *extra]
        out, columns = super().examples(s)
        for o in (*home, *extra):
            o.hide_render = True

        # from 40 studs with an agent on both sides, as the pixels of a 1080p screen, enlarged, in color and in gray
        def far(label, pieces, eye, at):
            made = []
            for name, place, turn in pieces:
                new = self.find([*home, *extra], name).copy()
                s.scene.collection.objects.link(new)
                new.matrix_basis = Matrix.Translation(place) @ Matrix.Rotation(math.radians(turn), 4, "Z")
                new.hide_render = False
                made.append(new)
            wide = s.eye(eye, at, 1650, 1080)
            shot = wide[420:660, 641:1008].repeat(3, 0).repeat(3, 1)[:720, :1100]
            gray = (shot @ np.array([0.2126, 0.7152, 0.0722])).round().astype(np.uint8)[..., None].repeat(3, 2)
            out.extend([(f"{label}, FROM 40 STUDS, PIXELS OF A 1080P SCREEN, 3X", shot), ("THE SAME, BLACK AND WHITE", gray)])
            for o in made:
                bpy.data.objects.remove(o)

        for label, turn, side in (("NORTH (-Y), SHADE", 0, 6.4), ("WEST (+X), SHADE", 90, 4.4), ("SOUTH (+Y), SUN", 180, 6.4), ("EAST (-X), SUN", 270, 4.4)):
            t = Matrix.Rotation(math.radians(turn), 4, "Z")
            spot = lambda x, y, z=0.0: tuple(t @ Vector((x, y, z)))
            far(label, [(M, (0, 0, 0), 0), ("show_floor", (0, 0, 0), 0), ("show_wall", spot(0, 21), turn),
                        ("show_surge", spot(-side, 0), turn), ("show_haze", spot(side, 0), turn)], spot(0, -44, 4.5), (0, 0, 4.5))
        for label, y, name in (("CART FROM THE NORTH", -1, "haze"), ("CART FROM THE SOUTH", 1, "surge")):
            far(label, [*alley((name, (-3.2, -y * 2), 0 if y < 0 else 180))], (-6, y * 43, 4.5), (-2, 0, 4.5))
        for o in extra:
            bpy.data.objects.remove(o)
        for o in home:
            o.hide_render = False
        s._aim, s.visible = aim, home
        return out, columns


def yard(*agents, walls=(("y", 1),)):
    """The machines on the floor of the yard, walls 18 studs away, and agents: (name, (x, y), turn)."""
    places = {("y", 1): ((0, 18, 0), 0), ("y", -1): ((0, -18, 0), 180), ("x", 1): ((18, 0, 0), -90), ("x", -1): ((-18, 0, 0), 90)}
    return [(M, (0, 0, 0), 0), ("show_floor", (0, 0, 0), 0), *(("show_wall", *places[w]) for w in walls),
            *((f"show_{n}", (*at, 0), turn) for n, at, turn in agents)]


def alley(*agents):
    """The cart against the west wall of the Alley: +X is west."""
    return [(C, (0, 0, 0), 0), ("show_floor", (0, 0, 0), 0), ("show_wall", (2, 0, 0), -90), *((f"show_{n}", (*at, 0), turn) for n, at, turn in agents)]


N, S_, W, E = ("y", -1), ("y", 1), ("x", 1), ("x", -1)


def close(label, piece, at, size, view):
    return Closeup(label, at=at, size=size, view=view, piece=piece)


MODEL = Model(
    name="laundry_cover",
    kind="medium prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Cream", "Mist", "Teal", "Clay", "Stone", "Ink", "Graphite"],
    request="Blender/requests/013-laundry-alley.md",
    kit=Laundry([
        Item(M, (-5, -3, 0, 5, 3, 8), 5000, dents=ALL, top=0.25),
        Item(C, (-2, -3, 0, 2, 3, 4), 1500, dents=("front", "back", "right"), top=0.1,
             out={"top": 0.1, "front": 0.25, "back": 0.25, "right": 0.25, "left": 0}, exact=("left",)),
    ], show=[
        Show("north (-Y), in the shade", yard(("surge", (-1.7, -4.4), 0), ("haze", (1.7, -4.4), 0), walls=(S_,)), eye=((0, -15, 4.5), (0, 0, 4))),
        Show("south (+Y), in the sun", yard(("surge", (1.7, 4.4), 180), ("haze", (-1.7, 4.4), 180), walls=(N,)), eye=((0, 15, 4.5), (0, 0, 4))),
        Show("west (+X), in the shade", yard(("surge", (6.4, -1.4), 90), ("haze", (6.4, 1.4), 90), walls=(E,)), eye=((17, 0, 4.5), (0, 0, 4))),
        Show("east (-X), in the sun", yard(("surge", (-6.4, 1.4), 270), ("haze", (-6.4, -1.4), 270), walls=(W,)), eye=((-17, 0, 4.5), (0, 0, 4))),
        Show("north, nobody in front", yard(walls=(S_,)), eye=((0, -13, 4.5), (0, 0, 4))),
        Show("south, nobody in front", yard(walls=(N,)), eye=((0, 13, 4.5), (0, 0, 4))),
        Show("west, nobody in front", yard(walls=(E,)), eye=((15, 0, 4.5), (0, 0, 4))),
        Show("east, nobody in front", yard(walls=(W,)), eye=((-15, 0, 4.5), (0, 0, 4))),
        Show("north and west, haze at the edge", yard(("haze", (5.8, -3.6), 45), walls=(S_, E)), eye=((13, -12, 4.5), (0, 0, 3.8))),
        Show("south and east, surge at the edge", yard(("surge", (-5.8, 3.6), 225), walls=(N, W)), eye=((-13, 12, 4.5), (0, 0, 3.8))),
        Show("south and west, a player peeks", yard(("surge", (5.7, -2.6), 180), walls=(N, E)), eye=((9, 15, 4.5), (0, 0, 3.8))),
        Show("north and east, a player peeks", yard(("haze", (-5.7, 2.6), 0), walls=(S_, W)), eye=((-9, -15, 4.5), (0, 0, 3.8))),
        Show("past the west edge, close by", yard(("haze", (6.2, 6.5), 0), walls=(S_, E)), eye=((7.6, -7, 4.5), (4, 3, 4.2))),
        Show("past the east edge, close by", yard(("surge", (-6.2, -6.5), 180), walls=(N, W)), eye=((-7.6, 7, 4.5), (-4, -3, 4.2))),
        Show("cart from the north", alley(("haze", (-3.4, 1.5), 0)), eye=((-5, -13, 4.5), (0, 0, 2.6))),
        Show("cart from the south", alley(("surge", (-3.4, -1.5), 180)), eye=((-5, 13, 4.5), (0, 0, 2.6))),
        Show("cart, agents behind it, from the north", alley(("haze", (-0.8, 3.9), 0)), eye=((-2.5, -12, 4.5), (0, 0, 3))),
        Show("cart, agents in front of it", alley(("haze", (-3.1, 1.2), 270), ("surge", (-3.1, -1.2), 270)), eye=((-9.5, 0, 4.5), (0, 0, 2.8))),
        Show("cart, size", [(C, (0, 0, 0), 0)], player=(-0.6, -4.6, 0), view=(-0.9, -1, 0.5)),
        Show("cart from the south, close by", alley(), eye=((-4, 9, 4.5), (0, 0, 2))),
    ]),
    closeups=[
        close("machines: north", M, (0, -3, 4), 11.5, (0, -1, 0)),
        close("machines: south", M, (0, 3, 4), 11.5, (0, 1, 0)),
        close("machines: west end", M, (5, 0, 4), 9.6, (1, 0, 0)),
        close("machines: east end", M, (-5, 0, 4), 9.6, (-1, 0, 0)),
        close("north: lower door", M, (0, -3, 1.9), 4.6, (-0.5, -1, 0.35)),
        close("north: upper doors", M, (2, -3, 6.4), 5.4, (0.4, -1, 0.05)),
        close("south: lower doors", M, (-1.5, 3, 1.9), 5.6, (0.4, 1, 0.35)),
        close("south: upper doors", M, (1.6, 3, 6.4), 5.4, (-0.4, 1, 0.05)),
        close("edge -X -Y", M, (-5, -3, 4), 9.5, (-1, -0.9, 0.1)),
        close("edge +X +Y", M, (5, 3, 4), 9.5, (1, 0.9, 0.1)),
        close("west: hoses", M, (5, 1.5, 1.6), 4.4, (1, 0.5, 0.35)),
        close("machines: top", M, (0, 0, 8), 12, (-0.6, -1, 1.3)),
        close("cart: long side", C, (-2, 0, 2), 7.2, (-1, 0, 0.05)),
        close("cart: north end", C, (0, -3, 2), 5.6, (-0.3, -1, 0.15)),
        close("cart: south end", C, (0, 3, 2), 5.6, (-0.3, 1, 0.15)),
        close("cart: wheel", C, (-2, -2.2, 1), 3.4, (-1, -0.8, 0.4)),
        close("cart: top", C, (0, 0, 4), 7.6, (-1, -0.5, 1.3)),
        close("cart: wall side", C, (2, 0, 2), 7.6, (1, -0.4, 0.3)),
    ],
    known_problems=[],
    notes=[
        "The glass of the lower layer ends at 2.66 studs and that of the upper layer starts at 6.10. Between them lie only light panels, light rings and light knobs.",
        "The pictures use plain walls and a floor that are not part of the model, the sun of the game, and the finished agents Surge and Haze.",
    ],
    rounds=4,
)


# --- shared shapes ---------------------------------------------------------------

def octagon(w, h, cut):
    """A rectangle with cut corners, around (0, 0)."""
    x, y = w / 2, h / 2
    return [(-x + cut, -y), (x - cut, -y), (x, -y + cut), (x, y - cut),
            (x - cut, y), (-x + cut, y), (-x, y - cut), (-x, -y + cut)]


def stamp(w, h, cut, depth, side, back, slope=0.07):
    """A tool that presses a panel with sloping sides into a wall at y = 0, facing the front."""
    s = prism(octagon(w + 2 * slope, h + 2 * slope, cut + slope), 2 * depth, color=side)
    kx, kz = (w - 2 * slope) / (w + 2 * slope), (h - 2 * slope) / (h + 2 * slope)
    for p in s.v:
        if p.y > 0:
            p.x, p.z = p.x * kx, p.z * kz
    return s.paint(back, "back")


def plate(w, h, depth, color, side=None, x=0.0, z=0.0, cut=0.0, back=0.05):
    """A raised plate on the wall at y = 0. side: the color of its narrow sides, which draws a line around it also in the shade."""
    size, at = depth + back, (x, (back - depth) / 2, z)
    s = prism(octagon(w, h, cut), size, at=at, color=side or color) if cut else box((w, size, h), at, side or color)
    return s.paint(color, "front")


def knob(r, x, z, color, out=0.12, sides=8):
    """A turning knob with a pointer. The wall is y = 0."""
    return Group(cylinder(r, out + 0.09, (x, (0.09 - out) / 2, z), color, sides, axis="front"),
                 box((0.08, 0.1, r * 0.9), (0, 0, r * 0.45), "Stone").rotate(y=35).move(x, 0.025 - out, z))


def low_vent(w, h, depth, color, count=3, rim=0.14):
    """The vent of `crate`: short slats close to the front."""
    frame = box((w, depth, h), (0, -depth / 2, 0), color, 0.05, f"{color} Light")
    frame.panel("front", rim, depth * 0.55, color=f"{color} Dark", side=f"{color} Dark")
    pitch = (h - 2 * rim) / count
    slat = box((w - 2 * rim + 0.06, 0.08, pitch * 0.6), color=color).paint(f"{color} Light", "front")
    slat.rotate(x=-28).move(0, -depth + 0.1, (1 - count) / 2 * pitch)
    return Group(frame, slat.array(count, (0, 0, pitch)))


def tub_mark(color, sign, edge):
    """The sign for washing on a plate: a tub with a wave in it. The wall is y = 0."""
    tub = prism([(-0.8, 0.5), (-0.55, -0.5), (0.55, -0.5), (0.8, 0.5), (0.6, 0.5), (0.41, -0.32), (-0.41, -0.32), (-0.6, 0.5)], 0.1, color=color)
    top = [(-0.58, 0.12), (-0.42, 0.24), (-0.22, 0.24), (-0.08, 0.1), (0.08, 0.1), (0.22, 0.24), (0.42, 0.24), (0.58, 0.12)]
    wave = prism(top + [(x * 0.94, z - 0.17) for x, z in top[::-1]], 0.09, at=(0, 0.02, 0), color=color)
    return Group(prism(octagon(2.2, 1.6, 0.35), 0.14, at=(0, -0.01, 0), color=sign, bevel=0.04, edge=edge), Group(tub, wave).move(0, -0.09, 0))

# --- the washing machines ----------------------------------------------------------

LIGHT, COOL = "Cream Light", "Mist Light"
SIDE = {LIGHT: "Cream Dark", COOL: "Mist Dark"}         # what draws a line on each
FX, FY, GAP = 4.92, 2.92, 0.035                         # faces of the machines, and half the gap between two of them
WIDE = 2 * FX / 3
LOWER, UPPER = (0.3, 4.0), (4.0, 8.03)


def door(r, glass, sides, rim, slope, hinge=-1):
    """A closed round door on a wall at y = 0: a thick ring, bulging Ink glass with one flat reflection, a hinge and a handle."""
    ring = lathe([(r, -0.04), (r, 0.1), (r - 0.08, 0.17), (glass + 0.1, 0.17), (glass, 0.03), (glass * 0.74, 0.1)], sides, axis="front",
                 colors=["Mist Dark", rim, rim, slope, "Ink"])
    k = glass
    shine = prism([(-0.5 * k, -0.02 * k), (-0.32 * k, -0.2 * k), (0.2 * k, 0.32 * k), (0.02 * k, 0.5 * k)], 0.1, at=(0, -0.075, 0), color="Graphite")
    arm = box((0.36, 0.28, 0.62), (hinge * (r - 0.02), -0.04, 0), "Stone Dark").paint("Stone", "front")
    grip = box((0.24, 0.32, 0.66), (-hinge * (r - 0.12), -0.05, 0), "Stone Dark").paint("Stone Light", "front")
    return Group(ring, shine, arm, grip)


def washer(kind, color, hinge=-1, ring=None, drawer=None, trim="Teal"):
    """The front of one machine on a wall at y = 0, its middle at x = 0. Heights are those of the block."""
    other, line = (COOL, "Mist") if color == LIGHT else (LIGHT, "Cream")
    out = []
    if kind in ("loader", "drawer"):            # the lower layer: the door low, drawer and knob above it, all light
        if kind == "loader":
            out.append(door(1.22, 0.9, 16, "Mist", ring or "Mist Dark", hinge).move(0, 0, 1.68))
        else:
            out.append(door(0.97, 0.7, 16, "Mist", ring or "Mist Dark", hinge).move(0, 0, 1.98))
            out += [plate(2.6, 0.5, 0.1, drawer, f"{drawer.split()[0]} Dark", 0, 0.68), box((0.9, 0.1, 0.12), (0, -0.12, 0.76), "Stone")]
        out += [plate(2.9, 0.68, 0.06, other, line, 0, 3.44), plate(1.15, 0.46, 0.12, color, SIDE[color], -hinge * 0.75, 3.44, back=0.07),
                knob(0.23, hinge * 0.95, 3.44, "Mist")]
    else:                                       # the upper layer: a tall plain panel, and the door high above it
        out.append(plate(2.8, 1.24, 0.06, color, SIDE[color], 0, 4.97))
        if kind == "column":
            out.append(door(1.03, 0.74, 14, COOL, ring or "Mist", hinge).move(hinge * 0.3, 0, 6.82))
            out += [plate(0.58, 1.7, 0.07, other, line, -hinge * 1.23, 6.9), knob(0.21, -hinge * 1.23, 7.34, trim),
                    *(box((0.26, 0.16, 0.2), (-hinge * 1.23, -0.05, z), c) for z, c in ((6.82, "Stone"), (6.44, f"{trim} Dark")))]
        else:
            out.append(plate(2.86, 2.06, 0.06, other, line, 0, 6.82, 0.4))
            out.append(door(0.98, 0.72, 14, color, ring or "Mist", hinge).move(0, 0, 6.82))
    return Group(*out)


# from left to right as you stand in front: (kind, color, hinge, ring, drawer, trim)
NORTH = ([("loader", LIGHT, -1), ("loader", COOL, 1, "Teal"), ("drawer", LIGHT, -1, None, "Mist")],
         [("column", COOL, -1), ("framed", LIGHT, 1), ("column", LIGHT, 1)])
SOUTH = ([("drawer", LIGHT, 1, None, "Clay"), ("loader", LIGHT, -1), ("loader", COOL, 1)],
         [("framed", LIGHT, -1), ("column", COOL, 1, None, None, "Clay"), ("framed", LIGHT, 1)])


def washing_machines(p):
    p.add(box((9.7, 5.7, 7.73), (0, 0, 4.05), "Mist Dark"))                     # what lies in the shallow joints
    foot = box((10.0, 6.0, 0.36), base=(0, 0, 0), color="Stone")
    p.add(foot.bevel(0.06, "Stone Light", where=lambda q: q.z > 0.01))
    for side, (low, high) in (("front", NORTH), ("back", SOUTH)):
        for (z0, z1), row in ((LOWER, low), (UPPER, high)):
            for i, one in enumerate(row):
                x = (i - 1) * WIDE
                a = -FX if i == 0 else x - WIDE / 2 + GAP
                b = FX if i == 2 else x + WIDE / 2 - GAP
                body = box((b - a, FY - GAP, z1 - z0 - 2 * GAP), ((a + b) / 2, -(FY + GAP) / 2, (z0 + z1) / 2), one[1])
                body.bevel(0.07, one[1], where=lambda q: q.y < -0.1)
                p.add(Group(body, washer(*one).move(x, -FY, 0)).face(side))

    # the two ends: calm in the middle, something of their own below 3 and above 6
    def end(side, *things):
        p.add(Group(*(plate(2.3, 1.24, 0.06, c, SIDE[c], x, 4.97) for x, c in ((-1.5, ENDS[side][0]), (1.5, ENDS[side][1])))).move(0, -FX, 0).face(side))
        for x, z, thing in things:
            p.add(thing.move(x, -FX, z).face(side))

    ENDS = {"right": (NORTH[1][2][1], SOUTH[1][0][1]), "left": (SOUTH[1][2][1], NORTH[1][0][1])}
    # west (+X): hoses in a clamp, a vent, and the sign for washing
    hoses = Group(*(pipe([(-w, 0.05, -1.56), (-w, 0.05, h), (-w + 0.3, 0.05, h + 0.3), (w - 0.3, 0.05, h + 0.3), (w, 0.05, h), (w, 0.05, -1.56)], 0.2, c, 6)
                    for w, h, c in ((0.98, 0.72, "Stone"), (0.52, 0.25, "Teal"))),
                  box((2.5, 0.3, 0.34), (0, -0.01, -0.4), "Clay").paint("Clay Light", "top"),
                  *(bolt((x, -0.16, -0.4), r=0.1, h=0.04, top="Stone Light") for x in (-0.75, 0.75)))
    end("right", (-1.5, 1.6, low_vent(2.1, 1.5, 0.16, "Teal", 3)), (1.5, 1.6, hoses), (-1.5, 6.95, tub_mark(LIGHT, "Teal", "Teal Light")),
        (1.5, 6.95, low_vent(2.0, 0.9, 0.16, "Mist", 2)))
    # east (-X): a large service hatch, a round lid of the filter, and a wide vent
    hatch = Group(prism(octagon(2.2, 2.0, 0.4), 0.17, at=(0, -0.015, 0), color="Clay", bevel=0.05, edge="Clay Light"),
                  *(bolt((x, -0.1, z), r=0.12, h=0.06, top="Stone Light") for x in (-0.8, 0.8) for z in (-0.7, 0.7)),
                  box((0.9, 0.14, 0.2), (0, -0.1, 0), "Stone").paint("Stone Light", "top"))
    # the type plate: a line of writing, two short ones and a mark, too simple to read
    label = Group(plate(1.9, 1.1, 0.08, "Clay", "Clay Dark", cut=0.25),
                  *(box((w, 0.12, 0.13), (x, -0.06, z), "Cream Light") for w, x, z in ((1.3, 0, 0.27), (0.72, -0.29, 0), (0.72, -0.29, -0.27), (0.36, 0.45, -0.13))))
    lid = Group(cylinder(0.72, 0.2, (0, -0.03, 0), "Mist", 12, axis="front", bevel=0.06, edge="Mist Light"), box((0.96, 0.12, 0.24), (0, -0.12, 0), "Stone").paint("Stone Light", "top"))
    end("left", (1.5, 1.6, hatch), (-1.5, 1.3, lid), (-1.5, 6.95, low_vent(2.1, 1.3, 0.16, "Clay", 3)), (1.5, 6.95, label))


# --- the laundry cart --------------------------------------------------------------

def laundry_cart(p):
    """The wall is x = +2."""
    NEAR = 1.975                                # trims end here, so only one color lies in the plane of the wall

    def level(front, side, cut, z, back=NEAR):
        return [(back, -side, z), (back, side, z), (-front + cut, side, z), (-front, side - cut, z), (-front, -side + cut, z), (-front + cut, -side, z)]

    # 1. the big shape: a tub of plate steel on a closed skirt, with a thick rim and a flat lid
    body = loft([level(1.88, 2.88, 0.22, z, 2) for z in (0.05, 3.9)], COOL)
    p.add(loft([level(2.0, 3.0, 0.24, 0), level(2.0, 3.0, 0.24, 1.08), level(1.86, 2.86, 0.2, 1.22)], ["Mist", "Mist Light"]))
    p.add(loft([level(1.9, 2.9, 0.22, 3.06, 1.95), level(2.16, 3.16, 0.26, 3.18, 1.95), level(2.16, 3.16, 0.26, 3.54, 1.95), level(2.06, 3.06, 0.24, 3.62, 1.95)], ["Teal Dark", "Teal Dark", "Teal Light"]))
    lid = loft([level(2.04, 3.04, 0.22, 3.6), level(2.04, 3.04, 0.22, 3.88), level(1.92, 2.92, 0.2, 4.0)], COOL)
    lid.cut(stamp(4.9, 2.9, 0.4, 0.05, "Mist Dark", COOL).face("top").rotate(z=90).move(-0.05, 0, 4.0))
    p.add(lid)

    # 2. four wheels as thick discs. Their treads show at both ends
    for y in (-2.48, 2.48):
        p.add(cylinder(0.7, 0.6, (-1.9, y, 0.7), "Stone Dark", 12, axis="X", bevel=0.08, edge="Stone"))
        p.add(cylinder(0.7, 0.55, (1.68, y, 0.7), "Stone Dark", 12, axis="X"))
        p.add(cylinder(0.34, 0.16, (-2.16, y, 0.7), "Clay", 8, axis="X"))

    # 3. the long side: the sign for washing between two pressed panels
    for y in (-1.98, 1.98):
        body.cut(stamp(1.3, 1.36, 0.3, 0.08, "Mist Dark", COOL).move(y, -1.88, 2.14).face("left"))
    p.add(tub_mark(LIGHT, "Teal", "Teal Light").move(0, -1.88, 2.14).face("left"))
    # the two ends: a push bar that lies flat above a pressed panel
    for side in ("front", "back"):
        way = 1 if side == "front" else -1
        body.cut(stamp(2.6, 0.9, 0.25, 0.08, "Mist Dark", COOL).move(way * 0.05, -2.88, 1.86).face(side))
        bar = Group(box((2.9, 0.28, 0.3), (0, -0.14, 0), "Clay", 0.07, "Clay Light"), *(box((0.4, 0.26, 0.5), (x, -0.1, 0), "Stone", 0.05, "Stone Light") for x in (-1.0, 1.0)))
        p.add(bar.move(way * 0.05, -2.88, 2.72).face(side))
    p.add(Group(*(bolt((x, -2.16, 3.36), r=0.12, h=0.06, top="Stone Light") for x in (-2.4, 0, 2.4))).face("left"))
    p.add(body)


def build(m):
    washing_machines(m.part(M))
    laundry_cart(m.part(C))


run(MODEL, build)
