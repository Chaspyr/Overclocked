"""start_cover: the two large covers of the starts. A closed ticket booth for Ferry and a closed sorting office for the Post Office."""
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
B, K = "ticket_booth", "sorting_kiosk"
FLUSH = {"top": 0.25, "front": 0, "back": 0, "left": 0, "right": 0}      # players look around all four edges, so nothing sticks out


# --- pictures only ---------------------------------------------------------------

class Starts(Kit):
    """The kit in a plain yard for the pictures, in the sun of the game: Mist walls, a Stone floor, rough parcels and the two agents.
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
        rough = [box((15.6, 14, 6.5), base=(0, 0, 0), color="Sand Dark"), box((11.5, 10.5, 5), base=(0.8, -0.5, 6.4), color="Clay Dark", rot=(0, 0, 9)),
                 box((7.5, 7, 4), base=(-0.6, 0.4, 11.3), color="Clay", rot=(0, 0, -12))]
        extra = [s._helper("oc_show_wall", [box((110, 1, 16), base=(0, 0.5, 0), color="Mist")], (0, 0, 0)),
                 s._helper("oc_show_floor", [box((320, 320, 0.3), base=(0, 0, -0.3), color="Stone")], (0, 0, 0)),
                 s._helper("oc_show_parcels", rough, (0, 0, 0)),
                 self.agent(s, "surge"), self.agent(s, "haze")]
        aim = s._aim

        def sunny(view):
            view = aim(view)
            s.sun.rotation_euler = SUN.to_track_quat("Z", "Y").to_euler()
            return view

        s._aim, s.visible = sunny, [*home, *extra]
        out, _ = super().examples(s)
        for o in (*home, *extra):
            o.hide_render = True

        # from far away with an agent on both sides, as the pixels of a 1080p screen, enlarged, in color and in gray
        def far(label, pieces, eye, at, zoom):
            made = []
            for name, place, turn in pieces:
                new = self.find([*home, *extra], name).copy()
                s.scene.collection.objects.link(new)
                new.matrix_basis = Matrix.Translation(place) @ Matrix.Rotation(math.radians(turn), 4, "Z")
                new.hide_render = False
                made.append(new)
            wide = s.eye(eye, at, 1650, 1080)
            h, w = 720 // zoom, 1100 // zoom
            shot = wide[540 - h // 2:540 + h // 2, 825 - w // 2:825 + w // 2].repeat(zoom, 0).repeat(zoom, 1)
            full = np.zeros((720, 1100, 3), np.uint8)
            full[:shot.shape[0], :shot.shape[1]] = shot[:720, :1100]
            gray = (full @ np.array([0.2126, 0.7152, 0.0722])).round().astype(np.uint8)[..., None].repeat(3, 2)
            out.extend([(f"{label}, {zoom}X", full), ("THE SAME, BLACK AND WHITE", gray)])
            for o in made:
                bpy.data.objects.remove(o)

        sides = (("NORTH, SHADE", 0), ("WEST, SHADE", 90), ("SOUTH, SUN", 180), ("EAST, SUN", 270))
        for name in (B, K):
            for label, turn in sides:
                t = Matrix.Rotation(math.radians(turn), 4, "Z")
                spot = lambda x, y, z=0.0: tuple(t @ Vector((x, y, z)))
                half = 7 if name == B else 11.5 if turn in (0, 180) else 12
                for studs, zoom in ((40, 2), (100, 4)):
                    if studs == 100 and (name == B or turn == 0):
                        continue
                    pieces = [(name, (0, 0, 0), 180 if name == B else 0), ("show_floor", (0, 0, 0), 0), ("show_wall", spot(0, 24), turn),
                              ("show_surge", spot(-4, -half - 2), turn), ("show_haze", spot(3.4, -half - 2), turn)]
                    if name == K:
                        pieces.append(("show_parcels", (0, 0, 12), 0))
                    far(f"{name} {label}, FROM {studs} STUDS, PIXELS OF A 1080P SCREEN".upper().replace("_", " "), pieces, spot(0, -half - studs, 4.5), spot(0, 0, 4.5), zoom)
        for o in extra:
            bpy.data.objects.remove(o)
        for o in home:
            o.hide_render = False
        s._aim, s.visible = aim, home
        return out, 4


# In all pictures +Y is south and -X is east, as in the map. So the booth is turned: its front looks south.
WALLS = {"south": ((0, 26, 0), 0), "north": ((0, -26, 0), 180), "west": ((26, 0, 0), -90), "east": ((-26, 0, 0), 90)}


def yard(name, *agents, walls=("south",), more=()):
    """One of the two on the floor, walls further away, and agents: (name, (x, y), turn)."""
    top = [("show_parcels", (0, 0, 12), 0)] if name == K else []
    return [(name, (0, 0, 0), 180 if name == B else 0), *top, ("show_floor", (0, 0, 0), 0), *(("show_wall", *WALLS[w]) for w in walls), *more,
            *((f"show_{n}", (*at, 0), turn) for n, at, turn in agents)]


def around(name):
    """The four sides with both agents in front of them, and nobody in front from closer by."""
    out = []
    x, y = (7, 7) if name == B else (12, 11.5)
    far, near = (15, 9) if name == B else (19, 12)
    for label, d, half, turn, back in (("north, shade", (0, -1), y, 0, "south"), ("south, sun", (0, 1), y, 180, "north"),
                                       ("west, shade", (1, 0), x, 90, "east"), ("east, sun", (-1, 0), x, 270, "west")):
        along = (-d[1], d[0])
        spot = lambda out_, side, z=None: tuple(d[i] * (half + out_) + along[i] * side for i in (0, 1)) + (() if z is None else (z,))
        out.append(Show(f"{name}: {label}", yard(name, ("surge", spot(1.6, -2.4), turn), ("haze", spot(1.6, 1.8), turn), walls=(back,)), eye=(spot(far, 0, 4.5), (0, 0, 5.4))))
        out.append(Show(f"{name}: {label}, close by", yard(name, walls=(back,)), eye=(spot(near, 4, 4.5), spot(0, 0, 5.6))))
    return out


def close(label, piece, at, size, view):
    return Closeup(label, at=at, size=size, view=view, piece=piece)


GAP = [("show_wall", (0, -9, 0), 180)]           # the plain wall 2 behind the booth

MODEL = Model(
    name="start_cover",
    kind="medium prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Cream", "Teal", "Clay", "Mist", "Stone", "Graphite"],
    request="Blender/requests/014-ferry-post-office.md",
    kit=Starts([
        Item(B, (-7, -7, 0, 7, 7, 10), 5000, dents=ALL, top=0.25, out=FLUSH),
        Item(K, (-12, -11.5, 0, 12, 11.5, 12), 7000, dents=ALL, top=0.25, out=FLUSH),
    ], show=[
        *around(B),
        Show("booth: south and east, surge at the edge", yard(B, ("surge", (-8, 8), 225), walls=("north", "west")), eye=((-17, 19, 4.5), (0, 0, 4.6))),
        Show("booth: north and west, haze at the edge", yard(B, ("haze", (8, -8), 45), walls=("south", "east")), eye=((17, -19, 4.5), (0, 0, 4.6))),
        Show("booth: 2 in front of a plain wall, along the gap", yard(B, ("haze", (-3, -8), 90), walls=(), more=GAP), eye=((14, -8.1, 4.5), (0, -8, 4.4))),
        Show("booth: 2 in front of a plain wall, from the east", yard(B, ("surge", (-8.2, -8), 270), walls=(), more=GAP), eye=((-22, 6, 4.5), (0, -4, 4.8))),
        Show("booth: past the southwest edge", yard(B, ("surge", (8.4, -6), 180), walls=("north",)), eye=((9.6, 14, 4.5), (6, 0, 4.4))),
        Show("booth: past the northeast edge", yard(B, ("haze", (-8.4, 6), 0), walls=("south",)), eye=((-9.6, -14, 4.5), (-6, 0, 4.4))),
        *around(K),
        Show("kiosk: south and east, surge at the edge", yard(K, ("surge", (-13, 12.5), 225), walls=("north", "west")), eye=((-27, 26, 4.5), (0, 0, 7))),
        Show("kiosk: north and west, haze at the edge", yard(K, ("haze", (13, -12.5), 45), walls=("south", "east")), eye=((27, -26, 4.5), (0, 0, 7))),
        Show("kiosk: past the southwest edge", yard(K, ("haze", (13.4, -9), 180), walls=("north",)), eye=((15, 21, 4.5), (11, 0, 4.4))),
        Show("kiosk: past the northeast edge", yard(K, ("surge", (-13.4, 9), 0), walls=("south",)), eye=((-15, -21, 4.5), (-11, 0, 4.4))),
    ]),
    closeups=[
        close("booth: front", B, (0, -7, 5), 16.5, (0, -1, 0)),
        close("booth: back", B, (0, 7, 5), 16.5, (0, 1, 0)),
        close("booth: +X", B, (7, 0, 5), 16.5, (1, 0, 0)),
        close("booth: -X", B, (-7, 0, 5), 16.5, (-1, 0, 0)),
        close("booth: ticket", B, (-1.2, -7, 8.9), 6, (0.3, -1, -0.2)),
        close("booth: bell", B, (4.4, -7, 8.9), 3.4, (-0.5, -1, -0.2)),
        close("booth: portholes", B, (7, 0, 8.9), 6, (1, 0.4, -0.2)),
        close("booth: life ring", B, (-7, 0, 8.9), 6, (-1, 0.4, -0.2)),
        close("booth: anchor", B, (0, 7, 8.9), 6, (0.4, 1, -0.2)),
        close("booth: shutter and lock", B, (3, -7, 3.8), 5, (0.5, -1, 0.2)),
        close("booth: edge", B, (7, -7, 5), 11.5, (1, -0.9, 0.1)),
        close("booth: top", B, (0, 0, 10), 18, (-0.6, -1, 1.2)),
        close("kiosk: front", K, (0, -11.5, 6), 26, (0, -1, 0)),
        close("kiosk: back", K, (0, 11.5, 6), 26, (0, 1, 0)),
        close("kiosk: +X", K, (12, 0, 6), 26, (1, 0, 0)),
        close("kiosk: -X", K, (-12, 0, 6), 26, (-1, 0, 0)),
        close("kiosk: front sign", K, (0, -11.5, 9.9), 7, (0.3, -1, -0.25)),
        close("kiosk: back sign", K, (3.8, 11.5, 9.9), 7, (0.3, 1, -0.25)),
        close("kiosk: +X sign", K, (12, 1, 9.9), 7, (1, -0.3, -0.25)),
        close("kiosk: -X sign", K, (-12, 0, 9.9), 7, (-1, -0.3, -0.25)),
        close("kiosk: letter slots", K, (-8, -11.5, 9.9), 5, (-0.4, -1, -0.25)),
        close("kiosk: parcel doors", K, (-6, -11.5, 3.6), 8, (-0.4, -1, 0.15)),
        close("kiosk: edge", K, (12, -11.5, 6), 13.5, (1, -0.9, 0.1)),
        close("kiosk: top", K, (0, 0, 12), 30, (-0.6, -1, 1.2)),
    ],
    known_problems=[],
    notes=[
        "The booth: its front (-Y) has the ticket and the bell, +X three portholes, +Y the anchor, and -X the life ring.",
        "The kiosk: its front (-Y) has the parcel doors and the open envelope, +X the parcel, +Y the closed envelope, and -X the stamp.",
        "The pictures use plain walls, a floor and rough parcels that are not part of the model, the sun of the game, and the finished agents Surge and Haze.",
    ],
    rounds=4,
)


# --- shared shapes ---------------------------------------------------------------
# Everything is built facing the front. x runs to the right as you stand in front of a side, also after .face(side).

LIGHT = "Cream Light"


def octagon(w, h, cut):
    """A rectangle with cut corners, around (0, 0)."""
    x, y = w / 2, h / 2
    return [(-x + cut, -y), (x - cut, -y), (x, -y + cut), (x, y - cut),
            (x - cut, y), (-x + cut, y), (-x, y - cut), (-x, -y + cut)]


def ticket_shape(w, h, r, cut=0.1, steps=4):
    """The outline of a ticket: a round notch in the middle of both short sides."""
    x, z = w / 2, h / 2
    notch = [(x - r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in (-90 + 180 * i / steps for i in range(steps + 1))]
    right = [(x - cut, -z), (x, -z + cut), *notch, (x, z - cut), (x - cut, z)]
    return right + [(-a, -b) for a, b in right]


def stamp(outline, depth, side, back, slope=0.06):
    """A tool that presses a shallow panel with sloping sides into a wall at y = 0."""
    w, h = (max(p[i] for p in outline) * 2 for i in (0, 1))
    s = prism([(a * (w + 2 * slope) / w, b * (h + 2 * slope) / h) for a, b in outline], 2 * depth, color=side)
    kx, kz = (w - 2 * slope) / (w + 2 * slope), (h - 2 * slope) / (h + 2 * slope)
    for p in s.v:
        if p.y > 0:
            p.x, p.z = p.x * kx, p.z * kz
    return s.paint(back, "back")


def slab_on(x0, x1, z0, z1, wall, face, color=LIGHT, bevel=0.0, edge=None):
    """A flat plate between two heights. wall and face: how far its back and its front lie from the middle of the building."""
    back = wall - 0.05
    s = box((x1 - x0, face - back, z1 - z0), ((x0 + x1) / 2, -(face + back) / 2, (z0 + z1) / 2), color)
    return s.bevel(bevel, edge or color, where=lambda p: p.y < -face + 1e-3) if bevel else s


def flat(outline, wall, face, color, side=None, x=0.0, z=0.0, turn=0.0, bevel=0.0, edge=None):
    """The same with any outline. side: the color of its narrow sides, which draws a line around it in the shade too."""
    back = wall - 0.04
    s = prism(outline, face - back, color=side or color).paint(color, "front")
    if bevel:
        s.bevel(bevel, edge or color, where=lambda p: p.y < -(face - back) / 2 + 1e-3)
    return s.rotate(y=turn).move(x, -(face + back) / 2, z)


def block(x, y, cut, levels):
    """The building itself: straight, closed corners from the street to the top. levels: (height, color of what lies below it)."""
    ring = lambda z, i=0: [(a, b, z) for a, b in octagon(2 * (x - i), 2 * (y - i), cut)]
    top = levels[-1][0]
    rings = [ring(0), *(ring(z) for z, _ in levels[:-1]), ring(top - 0.12), ring(top, 0.12)]
    return loft(rings, [c for _, c in levels] + [LIGHT])


def recess(body, side, d, w, z0, z1, deep, back, low=None, rim=LIGHT):
    """Sinks the wall between the corners."""
    tool = box((w, 2 * deep, z1 - z0), (0, -d, (z0 + z1) / 2), rim).paint(back, "back")
    if low:
        tool.paint(low, "bottom")
    body.cut(tool.face(side))


# --- the ticket booth --------------------------------------------------------------

def shutter(x0, x1, z0, z1, count):
    """A closed roller shutter: one skin with shallow grooves of 0.05, and a heavy bar with bolts and a padlock along its lower edge."""
    foot = z0 + 0.42
    pitch = (z1 - foot) / count
    back, low, high = -6.72, -6.86, -6.91
    pts = [(back, foot)]
    for i in range(count):
        z = foot + i * pitch
        pts += [(low, z), (low, z + 0.07), (high, z + 0.13), (high, z + pitch - 0.02)]
    pts += [(low, z1), (back, z1)]
    skin = prism(pts, x1 - x0 - 0.05, axis="X", at=((x0 + x1) / 2, 0, 0), color=LIGHT)
    skin.paint("Cream", lambda c, n: abs(c.y - low) < 0.04 and n.y < -0.3)
    m = (x0 + x1) / 2
    bar = slab_on(x0, x1, z0, foot + 0.02, 6.8, 6.96, "Mist Light", 0.05)
    k = min(1.0, (x1 - x0) / 5)
    shackle = [(-0.2, 0), (-0.2, 0.2), (-0.1, 0.3), (0.1, 0.3), (0.2, 0.2), (0.2, 0), (0.1, 0), (0.1, 0.16), (0.05, 0.2), (-0.05, 0.2), (-0.1, 0.16), (-0.1, 0)]
    lock = Group(flat(octagon(0.62, 0.42, 0.08), 6.9, 7.0, "Stone Light", "Stone", x=m, z=z0 + 0.2), flat(shackle, 6.86, 6.98, "Stone", x=m, z=z0 + 0.38),
                 *(slab_on(m + a - 0.5 * k, m + a + 0.5 * k, z0 + 0.12, z0 + 0.3, 6.9, 6.99, "Mist") for a in (-1.35 * k, 1.35 * k)))
    return Group(skin, bar, lock)


def sea(w, n, depth, color, wall, face):
    """A strip of water with round waves. Its lower edge lies at -depth."""
    step = w / n
    top = [(-w / 2 + (i + a) * step, b) for i in range(n) for a, b in ((0, 0.0), (0.2, 0.2), (0.5, 0.29), (0.8, 0.2))] + [(w / 2, 0.0)]
    return flat([(-w / 2, -depth), (w / 2, -depth)] + top[::-1], wall, face, color)

def ticket_booth(p):
    D, WALL = 7.0, 6.8
    FOOT, COUNTER, HEAD, BAND, ROOF = 0.6, 3.05, 7.72, 8.06, 9.72
    IN = 6.1                                    # the corners are 0.9 wide
    body = block(D, D, 0.2, [(FOOT, "Mist"), (HEAD, LIGHT), (BAND, "Teal Light"), (ROOF, "Teal"), (10.0, LIGHT)])
    for side in ALL:
        recess(body, side, D, 2 * IN, FOOT - 0.03, HEAD - 0.03, 0.2, "Cream", "Mist Light")
        recess(body, side, D, 2 * IN, BAND + 0.03, ROOF - 0.03, 0.2, "Teal", "Teal Light", "Teal")
    p.add(body)
    p.add(box((11.6, 11.6, 0.16), (0, 0, 10.02), "Mist Light", 0.05), box((4, 4, 0.12), (1.5, 1, 10.14), "Mist", 0.04, "Mist Light"))

    def side_of(side, spans, panels):
        """spans: where the shutters are, the rest is closed plate. panels: (middle, width, outline) pressed below the counter."""
        apron = slab_on(-IN + 0.04, IN - 0.04, FOOT, COUNTER, WALL, 6.92)
        for x, shape in panels:
            apron.cut(stamp(shape, 0.08, "Cream", LIGHT).move(x, -6.92, (FOOT + COUNTER) / 2 + 0.02))
        parts = [apron, slab_on(-IN + 0.02, IN - 0.02, COUNTER + 0.02, COUNTER + 0.3, WALL, 6.99, "Mist Light", 0.06)]
        low, edge = COUNTER + 0.34, -IN + 0.04
        for x0, x1 in spans:
            parts += [slab_on(edge, x0 - 0.03, low, HEAD - 0.04, WALL, 6.97), shutter(x0, x1, low, HEAD - 0.04, 6)]
            edge = x1 + 0.03
        parts.append(slab_on(edge, IN - 0.04, low, HEAD - 0.04, WALL, 6.97))
        p.add(Group(*parts).face(side))

    big = ticket_shape(4.9, 1.7, 0.38, 0.12)
    side_of("front", [(-5.5, -0.35), (0.35, 5.5)], [(-2.95, big), (2.95, big)])
    side_of("right", [(-5.4, 5.4)], [(0, octagon(10.4, 1.7, 0.35))])
    side_of("left", [(-5.5, 1.6), (2.4, 5.5)], [(-1.95, octagon(7.0, 1.7, 0.35)), (3.95, octagon(3.1, 1.7, 0.35))])
    side_of("back", [(-3.9, 3.9)], [(-3.95, octagon(3.1, 1.7, 0.35)), (1.95, octagon(7.0, 1.7, 0.35))])

    # the band above the shutters tells where you are
    M = (BAND + ROOF) / 2
    ship = [(-0.75, 0.0), (-0.5, -0.36), (0.5, -0.36), (0.85, 0.0)]
    ticket = Group(flat(ticket_shape(4.6, 1.36, 0.27, 0.08), WALL, 6.93, LIGHT, "Teal Dark"),
                   *(slab_on(0.92, 1.04, z - 0.09, z + 0.09, 6.9, 6.97, "Teal Dark") for z in (-0.5, -0.17, 0.17, 0.5)),
                   flat(ship, 6.9, 6.98, "Teal Dark", x=-0.75, z=-0.02), slab_on(-1.15, -0.45, -0.04, 0.24, 6.9, 6.97, "Teal Dark"),
                   slab_on(-1.0, -0.75, 0.2, 0.48, 6.92, 6.955, "Clay Dark"),
                   *(slab_on(1.36, 1.82, z - 0.08, z + 0.08, 6.9, 6.97, "Clay") for z in (-0.32, 0, 0.32)))
    bell = lathe([(0.62, -0.55), (0.62, -0.4), (0.44, -0.2), (0.38, 0.15), (0.2, 0.36), (0.08, 0.4)], 10, "Clay", colors=["Clay Dark", "Clay", "Clay", "Clay Light", "Clay Light"])
    bell = Group(bell.scale(1, 0.28, 1).move(0, -6.81, 0), slab_on(-0.42, 0.42, 0.42, 0.62, WALL, 6.97, "Stone"), slab_on(-0.09, 0.09, 0.3, 0.5, WALL, 6.9, "Stone"),
                 slab_on(-0.13, 0.13, -0.74, -0.5, WALL, 6.9, "Stone Dark"))
    p.add(Group(ticket.rotate(y=-3).move(-1.0, 0, M), bell.move(4.3, 0, M + 0.05)).face("front"))

    def porthole(x):
        ring = tube(0.72, 0.48, 0.24, (0, -6.87, 0), "Mist Light", 12, axis="front", bevel=0.05)
        return Group(ring, cylinder(0.55, 0.12, (0, -6.82, 0), "Graphite", 12, axis="front"),
                     flat([(-0.28, -0.05), (-0.16, -0.17), (0.2, 0.2), (0.08, 0.32)], 6.87, 6.9, "Stone")).move(x, 0, M)
    p.add(Group(*(porthole(x) for x in (-3.4, 0, 3.4))).face("right"))

    ring = lathe([(0.4, -0.1), (0.76, -0.1), (0.76, 0.06), (0.66, 0.12), (0.5, 0.12), (0.4, 0.06)], 12, axis="front", ring=True, color=LIGHT).move(0, -6.86, 0)
    ropes = [box((0.32, 0.2, 0.44), (0, -6.9, 0.58), "Teal Dark").rotate(y=a) for a in (45, 135, 225, 315)]
    p.add(Group(Group(ring, *ropes).rotate(y=8).move(0, 0, M + 0.02), sea(2 * IN + 0.06, 9, 0.35, LIGHT, WALL, 6.88).move(0, 0, BAND + 0.36)).face("left"))

    arc = lambda r, a0, a1, n: [(r * math.sin(math.radians(a0 + (a1 - a0) * i / n)), -r * math.cos(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    anchor = Group(flat(arc(0.72, -72, 72, 6) + arc(0.46, 62, -62, 6), WALL, 6.95, LIGHT, z=0.02), slab_on(-0.12, 0.12, -0.6, 0.45, WALL, 6.97, LIGHT),
                   slab_on(-0.45, 0.45, 0.16, 0.36, WALL, 6.96, LIGHT), tube(0.24, 0.1, 0.18, (0, -6.85, 0.55), LIGHT, 8, axis="front"),
                   *(flat([(-0.2, 0), (0.2, 0), (0, 0.32)], WALL, 6.96, LIGHT, x=a * 0.6, z=-0.24) for a in (-1, 1)))
    vents = []
    for x in (-3.4, 3.4):
        vents += [flat(octagon(3.2, 1.2, 0.25), WALL, 6.88, "Teal Light", "Teal Dark", x=x), *(slab_on(x - 1.2, x + 1.2, z - 0.08, z + 0.08, 6.85, 6.92, "Teal Dark") for z in (-0.3, 0, 0.3))]
    p.add(Group(anchor, *vents).move(0, 0, M).face("back"))


# --- the sorting kiosk --------------------------------------------------------------

def letter_box(x0, x1, z0, z1, back, color=LIGHT, label="Mist", letter=None):
    """One letter box of the band: a small door with a metal plate around its dark slot, and a name plate."""
    G = 0.06
    face, x, z = back + 0.1, (x0 + x1) / 2, (z0 + z1) / 2 + 0.2
    out = [slab_on(x0 + G, x1 - G, z0 + G, z1 - G, back, face, color, 0.05),
           flat(octagon(1.75, 0.64, 0.2), face, face + 0.05, "Stone Light", "Stone", x=x, z=z), slab_on(x - 0.65, x + 0.65, z - 0.13, z + 0.13, face, face + 0.075, "Graphite"),
           slab_on(x - 0.45, x + 0.45, z - 0.67, z - 0.45, face, face + 0.05, label)]
    if letter:                                  # somebody's letter did not go in all the way
        paper = Group(slab_on(-0.5, 0.5, -0.66, 0, 0.05, 0.13, letter), slab_on(0.2, 0.4, -0.58, -0.36, 0.1, 0.15, "Teal Dark"))
        out.append(paper.rotate(y=6).move(x + 0.04, -face, z + 0.05))
    return Group(*out)


def parcel_door(x0, x1, z0, z1, wall, face, color=LIGHT, lock="Mist", hinge=-1):
    """A closed parcel door: one flat plate with a small round lock."""
    G = 0.05
    return Group(slab_on(x0 + G, x1 - G, z0 + G, z1 - G, wall, face, color, 0.05),
                 cylinder(0.14, 0.1, ((x0 + x1) / 2 - hinge * ((x1 - x0) / 2 - 0.36), -face - 0.01, (z0 + z1) / 2), lock, 6, axis="front"))

def envelope(face):
    """A closed envelope with a round seal."""
    line = [(-1.5, 0.93), (-1.5, 0.78), (0, -0.4), (1.5, 0.78), (1.5, 0.93)]
    lid = [(-1.4, 0.9), (-1.4, 0.83), (0, -0.27), (1.4, 0.83), (1.4, 0.9)]
    return Group(flat(octagon(3.1, 1.96, 0.1), face, face + 0.08, LIGHT, "Stone"), flat(line, face + 0.06, face + 0.09, "Stone"), flat(lid, face + 0.08, face + 0.115, "Cream"),
                 cylinder(0.36, 0.14, (0, -face - 0.07, -0.3), "Clay Dark", 8, axis="front", bevel=0.03, edge="Clay"))


def open_envelope(face):
    """An open envelope with a letter in it."""
    lid = flat([(-1.4, -0.2), (1.4, -0.2), (0.35, 0.98), (-0.35, 0.98)], face, face + 0.03, "Cream Dark", "Stone")
    page = flat(octagon(2.0, 1.6, 0.06), face, face + 0.06, LIGHT, "Stone", z=0.36)
    lines = [slab_on(-0.7, 0.7 - 0.5 * i, 0.78 - 0.3 * i, 0.9 - 0.3 * i, face + 0.04, face + 0.09, "Teal Dark") for i in range(2)]
    front = flat([(-1.4, -1.1), (1.4, -1.1), (1.4, 0.2), (0, -0.45), (-1.4, 0.2)], face + 0.04, face + 0.11, "Cream", "Stone")
    return Group(lid, page, *lines, front)


def postage(face):
    """A stamp with a cut edge, with the fan windmill of the town on it."""
    n, w, h = 5, 2.3, 2.3
    pts = []
    for k in range(4):
        for i in range(n):
            a, step = -w / 2 + i * w / n, w / n
            for t, d in ((0.3, 0), (0.5, 0.16), (0.7, 0)):
                x, z = a + step * t, -h / 2 + d
                c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[k]
                pts.append((x * c - z * s, x * s + z * c))
    blade = prism([(0.02, 0.05), (0.12, 0.76), (0.56, 0.62), (0.16, 0.02)], 0.07, at=(0, -face - 0.105, 0), color=LIGHT)
    return Group(flat(pts, face, face + 0.08, LIGHT, "Stone"), slab_on(-0.86, 0.86, -0.86, 0.86, face + 0.06, face + 0.1, "Teal"),
                 prism([(-0.12, 0), (0.12, 0), (0.22, -0.84), (-0.22, -0.84)], 0.085, at=(0, -face - 0.0725, 0), color="Mist Light"),
                 *(blade.copy().rotate(y=90 * i + 20) for i in range(4)), cylinder(0.13, 0.1, (0, -face - 0.1, 0), "Clay", 6, axis="front")).rotate(y=-4)


def parcel(face):
    """A parcel with string and a bow."""
    bow = [(-0.08, 0), (-0.62, 0.36), (-0.72, 0.02), (-0.08, -0.12), (0.08, -0.12), (0.72, 0.02), (0.62, 0.36), (0.08, 0)]
    return Group(flat(octagon(2.5, 1.8, 0.08), face, face + 0.08, LIGHT, "Stone", z=-0.2), slab_on(-0.11, 0.11, -1.13, 0.73, face + 0.06, face + 0.12, "Teal Dark"),
                 slab_on(-1.28, 1.28, -0.31, -0.09, face + 0.06, face + 0.115, "Teal Dark"), flat(bow, face + 0.03, face + 0.13, "Teal Dark", z=0.75),
                 slab_on(0.5, 1.0, 0.12, 0.52, face + 0.06, face + 0.11, "Clay")).rotate(y=3)


def sorting_kiosk(p):
    X, Y = 12.0, 11.5
    FOOT, BELT, BAND, ROOF = 0.7, 7.85, 8.25, 11.45
    POST, DEEP, SUNK = 1.0, 0.2, 0.25
    wide = {"front": 2 * (X - POST), "back": 2 * (X - POST), "left": 2 * (Y - POST), "right": 2 * (Y - POST)}
    dist = {"front": Y, "back": Y, "left": X, "right": X}
    body = block(X, Y, 0.22, [(FOOT, "Mist"), (BELT, LIGHT), (BAND, "Clay"), (ROOF, LIGHT), (12.0, LIGHT)])
    for side in ALL:
        recess(body, side, dist[side], wide[side], FOOT - 0.03, BELT - 0.03, DEEP, "Cream", "Mist Light")
        recess(body, side, dist[side], wide[side], BAND + 0.03, ROOF - 0.03, SUNK, "Cream Dark", "Cream Light")
    p.add(body)
    for s in (-1, 1):                           # quiet plates on the roof, beside the parcels
        p.add(box((2.4, 18, 0.16), (s * 10, 0, 12.02), "Mist Light", 0.05), box((14, 2.4, 0.16), (0, s * 9.4, 12.02), "Mist Light", 0.05))

    # 1. the calm part: a few large plates. Their shallow joints draw what the sign above them shows, light on light
    def plates(side, *edges):
        """Returns the plate in the middle."""
        d = dist[side]
        made = [slab_on(a + 0.04, b - 0.04, FOOT, BELT - 0.04, d - DEEP, d - 0.1, LIGHT, 0.05) for a, b in zip(edges, edges[1:])]
        for s in made:
            if s is not made[1]:
                p.add(s.face(side))
        return made[1]

    south = plates("back", -11, -6.6, 6.6, 11)          # the fold of an envelope
    south.cut(prism([(-6.2, BELT - 0.35), (-6.2, BELT - 0.51), (0, 3.6), (6.2, BELT - 0.51), (6.2, BELT - 0.35), (0, 3.76)], 0.1, at=(0, 0.1 - Y, 0), color="Cream"))
    p.add(south.face("back"))
    east = plates("left", -10.5, -7.6, 7.6, 10.5)       # the edge of a stamp
    east.cut(stamp(octagon(13.2, 5.5, 0.7), 0.06, "Cream", LIGHT).move(0, 0.1 - X, (FOOT + BELT) / 2))
    p.add(east.face("left"))
    west = plates("right", -10.5, -7.6, 7.6, 10.5)      # the straps of a parcel
    for x in (-0.75, 0.75):
        west.cut(box((0.14, 0.12, 6.5), (x, 0.1 - X, 4.25), "Cream"))
        for z in (3.7, 4.9):
            west.cut(box((6.2, 0.12, 0.14), (math.copysign(4.07, x), 0.1 - X, z), "Cream"))
    p.add(west.face("right"))
    # 2. the front: parcel doors of all sizes, light on light
    tones = {".": LIGHT, "m": "Mist Light"}
    columns = [(2.9, "2.8. 2.0. 2.25."), (1.9, "1.7. 1.75. 1.9. 1.7."), (2.5, "2.3m 2.85. 1.9."), (2.9, "1.9. 2.9. 2.25."), (1.6, "1.35. 1.4. 1.5. 1.4. 1.4."),
               (2.9, "2.6. 1.65. 2.8."), (2.5, "2.9. 1.9. 2.25."), (1.9, "1.6. 1.9. 1.7. 1.85."), (2.9, "2.1. 2.9. 2.05m")]
    x = -11.0
    for k, (w, rows) in enumerate(columns):
        rows = [(float(r[:-1]), tones[r[-1]]) for r in rows.split()]
        z, grow = FOOT + 0.02, (BELT - FOOT - 0.04) / sum(h for h, _ in rows)
        for h, tone in rows:
            p.add(parcel_door(x, x + w, z, z + h * grow, Y - DEEP, Y - 0.1, tone, hinge=(-1, 1)[k % 2]).face("front"))
            z += h * grow
        x += w

    # 3. the band that says "letters", with a sign of its own on every side
    LOW, HIGH = BAND + 0.06, ROOF - 0.06
    MID = (LOW + HIGH) / 2
    # one letter per column: l two letter boxes, P one tall parcel door, S the sign, which is wider
    signs = {"front": ("lPllSlll", "Teal", open_envelope), "back": ("llSllPll", "Teal", envelope),
             "right": ("lllSllPl", "Clay", parcel), "left": ("lPllSlll", "Clay", postage)}
    labels = ("Mist", "Teal", "Mist", "Clay", "Mist")
    letters = {3: "Clay Light", 10: LIGHT, 16: "Teal Light", 22: LIGHT, 29: "Clay Light", 35: LIGHT, 41: "Teal Light", 46: "Clay Light"}
    n = 0
    for side, (plan, tone, picture) in signs.items():
        back, sign = dist[side] - SUNK, 4.4
        a = -wide[side] / 2
        for kind in plan:
            b = a + (sign if kind == "S" else (wide[side] - sign) / 7)
            if kind == "S":
                p.add(Group(flat(octagon(b - a - 0.12, HIGH - LOW - 0.1, 0.45), back, back + 0.1, tone, bevel=0.05, edge=f"{tone} Light"),
                            picture(back + 0.1)).move((a + b) / 2, 0, MID).face(side))
            elif kind == "P":
                p.add(parcel_door(a, b, LOW, HIGH, back, back + 0.1, "Mist Light", "Stone", -1).face(side))
            else:
                for z0, z1 in ((LOW, MID), (MID, HIGH)):
                    p.add(letter_box(a, b, z0, z1, back, LIGHT, labels[n % 5], letters.get(n)).face(side))
                    n += 1
            a = b

def build(m):
    ticket_booth(m.part(B))
    sorting_kiosk(m.part(K))


run(MODEL, build)
