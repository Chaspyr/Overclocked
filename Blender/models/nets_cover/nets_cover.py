"""nets_cover: the cover of Nets. Two large cable spools, one flat and one on its side, packed in a heavy metal frame."""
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


class Nets(Kit):
    """The kit in a plain yard for the pictures, in the sun of the game: Sand walls, a Sand Dark floor, and the two agents.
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
        extra = [s._helper("oc_show_wall", [box((90, 1, 16), base=(0, 0.5, 0), color="Sand")], (0, 0, 0)),
                 s._helper("oc_show_floor", [box((130, 130, 0.3), base=(0, 0, -0.3), color="Sand Dark")], (0, 0, 0)),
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

        # every side alone from 40 studs with an agent on both sides, as the pixels of a 1080p screen, enlarged, in color and in gray
        for side, turn in (("NORTH (-Y), SHADE", 0), ("WEST (+X), SHADE", 90), ("SOUTH (+Y), SUN", 180), ("EAST (-X), SUN", 270)):
            turn_to = Matrix.Rotation(math.radians(turn), 4, "Z")
            made = []
            for name, at in (("", None), ("show_floor", (0, 0, 0)), ("show_wall", (0, 21, 0)), ("show_surge", (-5.4, 1, 0)), ("show_haze", (5.4, 1, 0))):
                new = self.find([*home, *extra], name).copy()
                s.scene.collection.objects.link(new)
                new.matrix_basis = turn_to @ Matrix.Translation(at) if at else Matrix.Identity(4)
                new.hide_render = False
                made.append(new)
            wide = s.eye(turn_to @ Vector((0, -44, 4.5)), turn_to @ Vector((0, 0, 4.5)), 1650, 1080)
            far = wide[420:660, 641:1008].repeat(3, 0).repeat(3, 1)[:720, :1100]
            gray = (far @ np.array([0.2126, 0.7152, 0.0722])).round().astype(np.uint8)[..., None].repeat(3, 2)
            out += [(f"{side}, FROM 40 STUDS, PIXELS OF A 1080P SCREEN, 3X", far), ("THE SAME, BLACK AND WHITE", gray)]
            for o in made:
                bpy.data.objects.remove(o)
        for o in extra:
            bpy.data.objects.remove(o)
        for o in home:
            o.hide_render = False
        s._aim, s.visible = aim, home
        return out, columns


def yard(*agents, walls=(("y", 1),)):
    """The spools on the floor of the yard, walls 21 studs away, and agents: (name, (x, y), turn)."""
    places = {("y", 1): ((0, 21, 0), 0), ("y", -1): ((0, -21, 0), 180), ("x", 1): ((21, 0, 0), -90), ("x", -1): ((-21, 0, 0), 90)}
    return [("", (0, 0, 0), 0), ("show_floor", (0, 0, 0), 0), *(("show_wall", *places[w]) for w in walls),
            *((f"show_{n}", (*at, 0), turn) for n, at, turn in agents)]


N, S_, W, E = ("y", -1), ("y", 1), ("x", 1), ("x", -1)

MODEL = Model(
    name="nets_cover",
    kind="medium prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Cream", "Mist", "Teal", "Sage", "Stone"],
    request="Blender/requests/012-nets-steps.md",
    kit=Nets([
        # nothing sticks out at the sides, because players look around all four edges
        Item("", (-4, -4, 0, 4, 4, 8), 5000, dents=ALL, top=0.25,
             out={"top": 0.25, "front": 0, "back": 0, "left": 0, "right": 0}),
    ], show=[
        Show("north (-Y), in the shade, from 15 studs", yard(("surge", (-5.3, -1.5), 0), ("haze", (5.3, -1.5), 0), walls=(S_,)), eye=((0, -19, 4.5), (0, 0, 4))),
        Show("south (+Y), in the sun, from 15 studs", yard(("surge", (5.3, 1.5), 180), ("haze", (-5.3, 1.5), 180), walls=(N,)), eye=((0, 19, 4.5), (0, 0, 4))),
        Show("west (+X), in the shade, from 15 studs", yard(("surge", (1.5, -5.3), 90), ("haze", (1.5, 5.3), 90), walls=(E,)), eye=((19, 0, 4.5), (0, 0, 4))),
        Show("east (-X), in the sun, from 15 studs", yard(("surge", (-1.5, 5.3), 270), ("haze", (-1.5, -5.3), 270), walls=(W,)), eye=((-19, 0, 4.5), (0, 0, 4))),
        Show("agents in front of north (-Y), shade", yard(("surge", (-1.6, -5), 0), ("haze", (1.6, -5), 0), walls=(S_,)), eye=((0, -19, 4.5), (0, 0, 4))),
        Show("agents in front of south (+Y), sun", yard(("surge", (1.6, 5), 180), ("haze", (-1.6, 5), 180), walls=(N,)), eye=((0, 19, 4.5), (0, 0, 4))),
        Show("agents in front of west (+X), shade", yard(("surge", (5, -1.6), 90), ("haze", (5, 1.6), 90), walls=(E,)), eye=((19, 0, 4.5), (0, 0, 4))),
        Show("agents in front of east (-X), sun", yard(("surge", (-5, 1.6), 270), ("haze", (-5, -1.6), 270), walls=(W,)), eye=((-19, 0, 4.5), (0, 0, 4))),
        Show("north and west, from the passage to the Quay", yard(("haze", (4.9, -4.9), 45), walls=(S_, E)), eye=((12, -14, 4.5), (0, 0, 3.8))),
        Show("south and east, from the street", yard(("surge", (-4.9, 4.9), 225), walls=(N, W)), eye=((-12, 14, 4.5), (0, 0, 3.8))),
        Show("south and west, a player peeks", yard(("surge", (4.6, -4.2), 180), walls=(N, E)), eye=((11, 15, 4.5), (0, 0, 3.8))),
        Show("north and east, a player peeks", yard(("haze", (-4.2, 4.6), 0), walls=(S_, W)), eye=((-15, -11, 4.5), (0, 0, 3.8))),
    ]),
    closeups=[
        Closeup("face at -Y, north", at=(0, -4, 4), size=10.5, view=(0, -1, 0), piece=""),
        Closeup("face at +X, west", at=(4, 0, 4), size=10.5, view=(1, 0, 0), piece=""),
        Closeup("face at +Y, south", at=(0, 4, 4), size=10.5, view=(0, 1, 0), piece=""),
        Closeup("face at -X, east", at=(-4, 0, 4), size=10.5, view=(-1, 0, 0), piece=""),
        Closeup("edge -X -Y", at=(-4, -4, 4), size=9.5, view=(-1, -0.9, 0.1), piece=""),
        Closeup("edge +X +Y", at=(4, 4, 4), size=9.5, view=(1, 0.9, 0.1), piece=""),
        Closeup("flat spool, from a player's height", at=(0.6, -4, 1.7), size=5, view=(0.5, -1, 0.5), piece=""),
        Closeup("spool on its side: the flange", at=(0, -4, 5.6), size=5.4, view=(-0.5, -1, 0.1), piece=""),
        Closeup("spool on its side: the cable", at=(4, 0, 5.2), size=5.8, view=(1, -0.5, 0.1), piece=""),
        Closeup("top", at=(0, 0, 8), size=11, view=(-0.6, -1, 1.3), piece=""),
    ],
    known_problems=[],
    notes=[
        "The pictures use a plain wall and floor that are not part of the model, the sun of the game, and the finished agents Surge and Haze.",
    ],
    rounds=7,
)


# --- shared shapes ---------------------------------------------------------------

def octagon(w, h, cut):
    """A rectangle with cut corners, around (0, 0)."""
    x, y = w / 2, h / 2
    return [(-x + cut, -y), (x - cut, -y), (x, -y + cut), (x, y - cut),
            (x - cut, y), (-x + cut, y), (-x, y - cut), (-x, -y + cut)]


ROOT = 3.4          # where the backs of all reliefs lie, inside the block


def winding(stations, z, h, tone):
    """One thick, round turn of cable along X, facing the front. stations: (x, how far its front lies from the middle).
    tone: the colors of its lower edge, its front and its upper edge."""
    a, low, face, high = z - h / 2, *tone
    section = ((0, 0.24), (0.11, 0.09), (0.32, 0), (0.7, 0), (1, 0.22))
    rings = [[(x, -3.2, a - 0.02), *((x, d - f, a + k * h) for k, d in section), (x, -3.2, a + h + 0.02)] for x, f in stations]
    return loft(rings, lambda band, side: (low, low, face, face, high, high, low)[side])


def bowed(w, f, drop):
    """The outline of something round, from above: a flat back inside the block and a front that curves back at both ends."""
    return [(-w, -ROOT), (-w, -f + drop), (-0.8 * w, -f + 0.42 * drop), (-0.42 * w, -f + 0.05 * drop), (0.42 * w, -f + 0.05 * drop),
            (0.8 * w, -f + 0.42 * drop), (w, -f + drop), (w, -ROOT)]


def shadow(shape):
    """A thin dark line below a flange, because no shadow draws it on the sides that never get sun."""
    return shape.paint("Cream Dark", lambda c, n: n.z < -0.3)


def bobbin(z0, z1, wide, core, thick, turns, tone, fine=True):
    """A spool that stands upright, seen from its side, facing the front: a flange, cable, and a flange."""
    out = []
    for z in (z0 + thick / 2, z1 - thick / 2):
        out.append(shadow(prism(bowed(wide, 3.97, 0.42), thick, axis="Z", at=(0, 0, z), color="Cream Light").bevel(0.08, "Cream Light", where=lambda q: q.y < -3.52)))
    a, h = z0 + thick, (z1 - z0 - 2 * thick) / turns
    stations = [(-core, 3.54), (-0.8 * core, 3.7), (-0.4 * core, 3.83), (0.4 * core, 3.83), (0.8 * core, 3.7), (core, 3.54)]
    if not fine:
        stations = [(-core, 3.54), (-0.55 * core, 3.8), (0.55 * core, 3.8), (core, 3.54)]
    return Group(*out, *(winding(stations, a + h * (i + 0.5), h, tone) for i in range(turns)))


# --- the block -------------------------------------------------------------------

FACE = 4.0
POST, FOOT, BEAM = 0.7, 0.42, 7.45          # width of the corner posts, height of the foot, underside of the upper beam
BACK = 3.52                                 # how far the solid panels behind the spools lie from the middle
DECK = 3.16                                 # top of the large flat spool, where the others stand on
TOP = 6.9                                   # top of the two upright spools

# lower edge, front and upper edge of a turn of cable
TEAL, SAGE = ("Teal Dark", "Teal", "Teal Light"), ("Sage Dark", "Sage", "Sage Light")


def build(m):
    p = m.part()
    HALF = FACE - POST

    # 1. the frame: one block with straight corners from the street to the top. Everything else lies inside its outline
    ring = lambda z, i=0: [(x, y, z) for x, y in octagon(2 * FACE - 2 * i, 2 * FACE - 2 * i, 0.18)]
    body = loft([ring(0), ring(FOOT), ring(7.9), ring(8.0, 0.1)], ["Stone", "Mist", "Mist Light"])
    k, deep = 0.5, 2 * (FACE - BACK)
    hole = [(-HALF, DECK - 0.1), (HALF, DECK - 0.1), (HALF, BEAM - k), (HALF - k, BEAM), (-HALF + k, BEAM), (-HALF, BEAM - k)]
    for side in ALL:
        body.cut(box((2 * HALF, deep, DECK - FOOT), (0, -FACE, (DECK + FOOT) / 2), "Mist Dark").face(side))
        body.cut(prism(hole, deep, at=(0, -FACE, 0), color="Mist Light").face(side))
        # a shallow channel in the beam, so its bolts stay inside the box and every edge stays straight
        body.cut(box((6.3, 0.16, 0.32), (0, -FACE, 7.69), "Mist Dark").face(side))
        p.add(Group(*(bolt((x, 0.08 - FACE, 7.69), r=0.13, h=0.07, top="Stone Light") for x in (-2.8, 2.8))).face(side))
    p.add(body)

    # 2. the large flat spool carries the others. You see it on all sides
    for side in ALL:
        p.add(bobbin(FOOT - 0.02, DECK, HALF + 0.04, 2.5, 0.42, 3, TEAL).face(side))

    # 3. on top of it, north (-Y): two upright spools, one in each corner. So each also shows at -X or +X
    def upright(x, wide, tone, fine=True):
        return bobbin(DECK - 0.02, TOP, wide, 0.76 * wide, 0.4, 4, tone, fine).move(x)

    p.add(upright(-1.72, 1.5, SAGE), upright(1.72, 1.5, TEAL))
    p.add(upright(1.92, 1.32, SAGE, False).face("left"), upright(-1.92, 1.32, TEAL, False).face("right"))

    # south (+Y): one spool on its side, as wide as the block. Its cable shows here
    R = 1.9
    C = DECK + R - 0.03
    rise = [(-1.42, 3.54), (-1.1, 3.72), (-0.5, 3.84), (0.5, 3.84), (1.1, 3.72), (1.42, 3.54)]
    w = 5.4 / 5
    for i in range(5):
        p.add(winding(rise, 0, w, ("Sage Dark", "Sage", "Sage Light")).rotate(y=90).move(-2.7 + w * (i + 0.5), 0, C).face("back"))
    for s in (-1, 1):
        p.add(prism([(y, z) for z, y in bowed(R, 3.97, 0.42)], 0.46, axis="X", at=(s * 2.93, 0, C), color="Cream Light")
              .bevel(0.06, "Cream Light", where=lambda q: q.y < -3.52).face("back"))

    # the end of its cable hangs down, with a chunky plug
    tail = pipe([(1.15, -3.6, C - 1.0), (1.15, -3.83, C - 1.5), (1.15, -3.83, DECK - 0.3), (1.0, -3.83, 2.2)], 0.16, "Sage Light", 6)
    plug = Group(box((0.66, 0.36, 0.62), (1.0, -3.81, 1.95), "Cream Light", 0.07, "Cream Light"), box((0.44, 0.26, 0.3), (1.0, -3.81, 1.55), "Stone", 0.04, "Stone Light"))
    p.add(Group(tail, plug).face("back"))

    # and at -X and +X its round flanges, with a hub
    for side, x in (("left", -1.42), ("right", 1.42)):
        disc = lathe([(R, 0), (R, 0.38), (R - 0.08, 0.46), (R - 0.28, 0.46), (R - 0.34, 0.36)], 16, axis="front", at=(0, -3.5, C),
                     colors=["Cream", "Cream Light", "Cream Light", "Cream"]).paint("Cream Light", lambda c, n: n.y < -0.99)
        # three windows, through which you see the cable: two turns, the outer one a little higher
        for turn in (0, 120, 240):
            for r0, r1, y, tone in ((0.92, 1.2, 0.17, "Sage"), (1.18, 1.46, 0.1, "Sage Light")):
                arc = lambda r, way: [(r * math.sin(math.radians(a * way)), r * math.cos(math.radians(a * way))) for a in (-43, -15, 15, 43)]
                disc.cut(prism(arc(r1, 1) + arc(r0, -1), 0.4, at=(0, -3.86 + y - 0.2, 0), color=tone).rotate(y=turn).move(0, 0, C))
        hub = prism(octagon(1.4, 1.4, 0.3), 0.2, at=(0, -3.86, C), color="Mist", bevel=0.05, edge="Mist Light")
        hub.cut(box((0.5, 0.2, 0.5), (0, -3.98, C), "Mist Dark"))
        p.add(Group(disc, hub).move(x).face(side))

    # the lid, held down by two straps
    p.add(box((6.6, 6.6, 0.2), (0, 0, 8.0), "Mist Light", 0.05, "Mist Light"))
    p.add(box((0.6, 7.0, 0.16), (-1.72, 0, 8.06), "Stone").mirrored("X"))


run(MODEL, build)