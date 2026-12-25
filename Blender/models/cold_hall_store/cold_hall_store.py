"""cold_hall_store: the cold store of the Cold Hall. High cover in the shape of a thick, padded box with a lid, like a cool box."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from mathutils import Matrix
from oc import *
from oc.model import palette_material

WALLS = [("", (0, 0, 0), 0), ("show_south", (0, 0, 0), 0), ("show_east", (0, 0, 0), 0)]


class Shown(Kit):
    """The kit with the two plain Teal walls of the hall behind it, and pictures in the shade with Haze and Surge.
    In the game the sun comes from behind these walls, so both visible sides lie in the shade. Nothing of this is exported."""

    def examples(self, s):
        home = s.visible
        south = s._helper("oc_cold_hall_store_show_south", [box((60, 1, 16), base=(21, 4.5, 0), color="Teal")], (0, 0, 0))
        east = s._helper("oc_cold_hall_store_show_east", [box((1, 60, 16), base=(-8.5, -25, 0), color="Teal")], (0, 0, 0))
        s.visible = [*home, south, east]
        out, columns = super().examples(s)
        s.visible = home

        models = Path(__file__).resolve().parents[1]
        people = {}
        for name in ("haze", "surge"):
            before = set(bpy.data.objects)
            bpy.ops.import_scene.gltf(filepath=str(models / name / f"{name}.glb"))
            bpy.context.view_layer.update()
            people[name] = []
            for o in set(bpy.data.objects) - before:
                if o.type != "MESH":
                    o.hide_render = True
                    continue
                rest = o.matrix_world.copy()
                o.parent = None
                picture = next(n.image for n in o.data.materials[0].node_tree.nodes if n.type == "TEX_IMAGE")
                mat = palette_material(f"oc_show_{name}")
                next(n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE").image = picture
                o.data.materials.clear()
                o.data.materials.append(mat)
                people[name].append((o, rest))

        def stand(name, at, turn):
            for o, rest in people[name]:
                o.matrix_basis = Matrix.Translation(at) @ Matrix.Rotation(math.radians(turn), 4, "Z") @ rest

        store = home[0].copy()
        s.scene.collection.objects.link(store)
        store.location = (0, 0, 0)
        home[0].hide_render = True
        for o in (store, south, east):
            o.hide_render = False
        s.sun.hide_render = True
        for label, haze, surge, eye in (
                ("in the shade: Haze at the door, Surge at the wall", ((-3.6, -6, 0), 10), ((3.6, -6, 0), 0), ((1, -22, 4.5), (0, -4, 6))),
                ("in the shade: both on the west side", ((10, -1.6, 0), 90), ((10, 2, 0), 90), ((24, -4, 4.5), (8, 0, 6)))):
            stand("haze", *haze)
            stand("surge", *surge)
            out.append((label.upper(), s.eye(*eye, 1100, 720)))
        s.sun.hide_render = home[0].hide_render = False
        for o in [store, south, east, *(o for g in people.values() for o, _ in g)]:
            bpy.data.objects.remove(o)
        return out, columns


MODEL = Model(
    name="cold_hall_store",
    kind="landmark",
    size=None,
    max_triangles=0,
    colors=["Cream", "Mist", "Teal", "Clay", "Stone"],
    request="Blender/models/cold_hall_area/pieces.md",        # its own section and box. In request 010 it is the row cold_store
    origin="custom",
    kit=Shown([Item("", (-8, -4, 0, 8, 4, 14), 6000, dents=("front", "left"), top=0.25, exact=("back", "right"))],
              show=[
                  Show("the front from 18 studs, player at the wall", WALLS, eye=((3, -22, 4.5), (0, -4, 6)), player=(3.4, -6, 0)),
                  Show("the front from 18 studs, player at the door", WALLS, eye=((1, -22, 4.5), (-1, -4, 6)), player=(-3.2, -6, 0)),
                  Show("the west side from 16 studs", WALLS, eye=((24, -5, 4.5), (8, 0, 6)), player=(10.2, 0.6, 0)),
                  Show("from the corner, 40 studs", WALLS, eye=((33, -34, 4.5), (2, -2, 6)), player=(11, -7, 0)),
                  Show("close, looking up", WALLS, eye=((6.5, -13, 4.5), (3, -4, 9.6))),
                  Show("the door from 8 studs", WALLS, eye=((-1.2, -12, 4.5), (-3.2, -4, 4.5))),
              ]),
    closeups=[
        Closeup("door", at=(-3.4, -4, 4.3), size=8.6, view=(0.35, -1, 0.15), piece=""),
        Closeup("sign", at=(-3.4, -4, 10.2), size=5, view=(-0.3, -1, 0.05), piece=""),
        Closeup("cooling unit", at=(3.9, -4, 10.2), size=7.4, view=(-0.3, -1, 0.0), piece=""),
        Closeup("frosted pipes around the corner", at=(7.8, -3, 10.2), size=7, view=(0.9, -0.7, 0.05), piece=""),
        Closeup("west, upper part", at=(8, 0.4, 10.3), size=8.4, view=(1, -0.2, 0.0), piece=""),
        Closeup("corner and foot", at=(7.8, -3.8, 1.6), size=5.4, view=(0.9, -1, 0.4), piece=""),
        Closeup("lid", at=(7.4, -3.4, 12.8), size=5.4, view=(0.9, -1, 0.5), piece=""),
        Closeup("top", at=(0, 0, 14), size=16, view=(-0.3, -0.6, 1), piece=""),
    ],
    notes=[
        "The front (−Y) belongs to the north and its own left (+X) to the west. The back and its own right side are plain and stand against the walls.",
        "The top is flat at exactly 14 for x from −0.4 to 7.5 and y from −3.7 to 3.7.",
        "The Teal walls and the agents in the pictures are not part of the model.",
    ],
    known_problems=[],
    rounds=4,
)


# --- shared shapes ---------------------------------------------------------------

def octagon(w, h, c):
    """A rectangle with cut corners, around (0, 0)."""
    x, y = w / 2, h / 2
    return [(-x + c, -y), (x - c, -y), (x, -y + c), (x, y - c), (x - c, y), (-x + c, y), (-x, y - c), (-x, -y + c)]


def pad(x0, x1, z0, z1, front=0.0, color="Cream Light", soft=0.2, deep=0.15, back=0.25, cut=0.3):
    """A padded panel with cut corners and sloping sides. front: studs outside the box."""
    w, h, x, z = x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2
    ring = lambda less, y: [(x + a, y, z + b) for a, b in octagon(w - 2 * less, h - 2 * less, cut - 0.3 * less)]
    return loft([ring(0, -front + deep + back), ring(0, -front + deep), ring(soft, -front)], color)


def snowflake(r, depth, color):
    """Six arms with an arrow point, in one shape. As on the cover of the Basin."""
    arm = [(-0.10, 0.30), (-0.10, 0.52), (-0.30, 0.70), (-0.20, 0.82), (-0.10, 0.74), (0, 1.0),
           (0.10, 0.74), (0.20, 0.82), (0.30, 0.70), (0.10, 0.52), (0.10, 0.30)]
    pts = []
    for i in range(6):
        a = -math.radians(60 * i)
        pts += [((x * math.cos(a) - z * math.sin(a)) * r, (x * math.sin(a) + z * math.cos(a)) * r) for x, z in arm]
    return prism(pts, depth, color=color)


def slab(x, z, w, h, low, high, color, bevel=0.04, edge=None):
    """A block on a wall, from `low` to `high` studs outside the box."""
    return box((w, high - low, h), (x, -(low + high) / 2, z), color, bevel, edge or f"{color.split()[0]} Light")


def build(m):
    # --- measurements ---
    W, D, CUT = 8.0, 4.0, 0.5               # half the width and depth of the box, and the cut of its corner
    PLINTH, SHOULDER = 1.05, 7.7            # the padded wall lies between these heights
    UPPER = -0.4                            # above the shoulder the wall lies this far behind the box, so pipes and the unit have room
    LID, TOP = 12.4, 14.0
    door_x, door_w, door_z0, door_z1 = -3.4, 4.7, 1.2, 7.35
    corner = 1.0                            # width of the corner profile
    store = m.part()
    front = []                              # built with the front of the box at y = 0
    side = []

    def path(o):
        """From the east wall along the front, around the cut corner, to the south wall, `o` studs outside the box."""
        k = 0.414 * o
        return [(-W, -D - o), (W - CUT + k, -D - o), (W + o, -D + CUT - k), (W + o, D)]

    def sweep(profile, color):
        rows = [path(o) for o, _ in profile]
        return loft([[(*rows[j][i], z) for j, (_, z) in enumerate(profile)] for i in range(4)], color)

    def layers(rings, color):
        """A solid over the whole plan. rings: (studs outside the box, height)."""
        return loft([[(-W, D, z), *((x, y, z) for x, y in path(o))] for o, z in rings], color)

    def light(part, name):
        return part.paint(name, lambda c, n: 0.25 < abs(n.z) < 0.95)

    # --- 1. the big shape: plinth, padded wall, shoulder, upper wall and lid ---
    store.add(layers([(-0.3, 0), (-0.3, SHOULDER + 0.2)], "Mist Dark"))
    store.add(layers([(UPPER - 0.13, SHOULDER + 0.1), (UPPER - 0.13, LID + 0.05)], "Mist Dark"))
    store.add(light(sweep([(-0.6, 0), (0.1, 0), (0.1, PLINTH - 0.14), (-0.04, PLINTH), (-0.6, PLINTH)], "Stone"), "Stone Light"))
    store.add(light(sweep([(-0.6, SHOULDER), (0.1, SHOULDER), (0.18, SHOULDER + 0.08), (0.18, SHOULDER + 0.36), (UPPER - 0.05, SHOULDER + 0.78), (-0.6, SHOULDER + 0.78)], "Teal"), "Teal Light"))
    store.add(sweep([(-0.74, LID - 0.24), (-0.18, LID - 0.24), (-0.18, LID + 0.14), (-0.74, LID + 0.14)], "Teal Dark"))
    lid = layers([(-0.1, LID), (0.1, LID + 0.2), (0.1, TOP - 0.24), (-0.14, TOP)], "Mist Light")
    store.add(lid)

    def edge(low, high, o, color):
        """The cut corner profile."""
        k = 0.414 * o
        return prism([(W - corner, -D - o), (W - CUT + k, -D - o), (W + o, -D + CUT - k), (W + o, -D + corner), (W - corner, -D + corner)],
                     high - low, axis="Z", at=(0, 0, (low + high) / 2), color=color)
    store.add(edge(PLINTH - 0.05, SHOULDER + 0.05, 0.05, "Mist Light"), edge(SHOULDER + 0.4, LID, UPPER + 0.05, "Mist Light"))

    gap = 0.09
    low, high = PLINTH + 0.03, SHOULDER - 0.04
    frame = door_w / 2 + 0.3
    first, last = door_x + frame + 0.06, W - corner - gap
    mid = (first + last) / 2
    front += [pad(-W, door_x - frame - 0.06, low, high), pad(first, mid - gap, low, high), pad(mid + gap, last, low, high)]
    side += [pad(-D + corner + gap, 0.5 - gap, low, high), pad(0.5 + gap, D, low, high)]
    up_low, up_high = SHOULDER + 0.62, LID - 0.1
    front += [pad(-W, -gap, up_low, up_high, UPPER), pad(gap, W + UPPER - corner + 0.32, up_low, up_high, UPPER)]
    side += [pad(-D - UPPER + corner - 0.32, D, up_low, up_high, UPPER)]

    # a bumper for the trolleys
    def bumper(x0, x1):
        return prism([(0.1, 1.72), (-0.1, 1.72), (-0.18, 1.82), (-0.18, 2.12), (-0.1, 2.22), (0.1, 2.22)], x1 - x0, axis="X", at=((x0 + x1) / 2, 0, 0), color="Mist")
    front += [light(bumper(first + 0.25, last - 0.2), "Mist Light")]
    side += [light(bumper(-D + corner + 0.3, D), "Mist Light")]

    # --- 2. the door: a thick slab in the plane of the wall, on hinges, with a latch and a bar across it ---
    dz, dh = (door_z0 + door_z1) / 2, door_z1 - door_z0
    front.append(prism(octagon(door_w + 0.56, dh + 0.5, 0.62), 0.4, at=(door_x, 0.24, dz), color="Teal"))
    leaf = prism(octagon(door_w, dh, 0.5), 0.5, color="Teal Light", at=(door_x, 0.21, dz))
    leaf.bevel(0.12, "Teal Light", where=lambda p: p.y < 0)
    front.append(leaf)
    # Steel plates in Mist. In Teal alone the door looks like a hole with the Teal wall of the hall behind it, and one plate in Mist Light like glass
    inset, split = 0.42, 5.95
    for z0, z1 in ((door_z0 + inset, split - 0.05), (split + 0.05, door_z1 - inset)):
        front.append(pad(door_x - door_w / 2 + inset, door_x + door_w / 2 - inset, z0, z1, 0.13, "Mist", 0.13, 0.07, 0.1, 0.3))
    hinge_x = door_x - door_w / 2
    for z in (door_z0 + 0.68, door_z1 - 0.78):
        front.append(slab(hinge_x + 0.72, z, 1.9, 0.46, 0.0, 0.19, "Stone", 0.05))
        front.append(cylinder(0.2, 0.8, (hinge_x - 0.12, -0.05, z), "Stone", 8, bevel=0.05, edge="Stone Light"))
        front += [bolt((hinge_x + dx, -0.19, z), r=0.12, h=0.05, color="Stone Dark", top="Stone Light") for dx in (0.62, 1.32)]
    latch_x = door_x + door_w / 2
    front += [slab(latch_x - 0.42, 4.55, 0.62, 1.3, 0.0, 0.185, "Stone", 0.06), slab(latch_x + 0.2, 4.55, 0.5, 0.7, -0.05, 0.185, "Stone", 0.05),
              slab(latch_x - 0.2, 4.55, 1.1, 0.3, 0.1, 0.245, "Stone Light", 0.05)]
    bar_z, bar_w = 3.0, door_w + 1.5
    front.append(slab(door_x, bar_z, bar_w, 0.7, 0.02, 0.22, "Clay", 0.06))
    for s in (-1, 1):
        x = door_x + s * (door_w / 2 + 0.36)
        front += [slab(x, bar_z - 0.04, 0.5, 1.04, -0.05, 0.245, "Stone", 0.06)]

    # --- 3. above it: the sign ---
    sx, sz = door_x, 10.1
    sign = Group(prism(octagon(3.3, 2.9, 0.6), 0.3, at=(0, 0.25, 0), color="Clay", bevel=0.06, edge="Clay Light"),
                 prism(octagon(2.86, 2.46, 0.5), 0.1, at=(0, 0.08, 0), color="Teal"),
                 snowflake(1.05, 0.14, "Cream Light").move(0, 0.0, 0))
    front.append(sign.rotate(y=3).move(sx, 0, sz))
    for s in (-1, 1):
        front.append(slab(sx + s * 1.05, 11.75, 0.26, 1.1, -0.36, -0.12, "Stone", 0.04))

    # --- 4. the cooling unit ---
    ux, uz, uw, uh = 3.75, 10.05, 5.7, 3.1
    fx, fr = ux - 1.25, 1.2
    out = 0.12
    unit = slab(ux, uz, uw, uh, -0.6, out, "Mist Light", 0.13, "Mist Light")
    hole = cylinder(fr, 1.0, (fx, -out - 0.5 + 0.47, uz), "Teal Dark", 16, axis="Y")
    unit.cut(hole)
    front.append(unit)
    front.append(tube(fr + 0.2, fr - 0.06, 0.2, (fx, -out - 0.0, uz), "Teal", 16, axis="Y", bevel=0.05, edge="Teal Light"))
    blade = box((0.5, 0.09, 0.9), (0, 0, 0.6), "Cream Light", 0, taper=(1.9, 1)).rotate(z=20)
    front += [blade.copy().rotate(y=120 * i).move(fx, 0.12, uz) for i in range(3)]
    front.append(cylinder(0.32, 0.62, (fx, 0.12, uz), "Teal", 10, axis="Y", bevel=0.06, edge="Teal Light"))
    front.append(tube(0.8, 0.66, 0.1, (fx, -out + 0.0, uz), "Stone", 16, axis="Y"))
    for a in (60, 180, 300):                # the bars of the grille lie between the blades
        front.append(box((0.15, 0.1, fr), (0, 0, fr / 2), "Stone").rotate(y=a).move(fx, -out + 0.03, uz))

    def slats(w, h, count, x, o, z, color, rim=0.15, depth=0.12):
        """A shallow frame with slats. Its back lies `o` studs outside the box."""
        f = box((w, depth + 0.04, h), (0, 0.02 - depth / 2, 0), color, 0.035, f"{color} Light")
        f.panel("front", rim, 0.09, f"{color} Dark", f"{color} Dark")
        step = (h - 2 * rim) / count
        tall = step * 0.66
        one = prism([(-0.01, 0), (-depth + 0.02, 0), (-0.05, tall), (-0.01, tall)], w - 2 * rim + 0.06, axis="X", color=f"{color} Light")
        one.move(0, 0, -h / 2 + rim + (step - tall) / 2)
        return Group(f, one.array(count, (0, 0, step))).move(x, -o, z)

    front.append(slats(2.1, 2.3, 5, ux + 1.6, out, uz, "Teal"))
    front.append(slats(2.4, 0.66, 2, 4.4, 0.1, 0.5, "Stone", 0.12))
    side.append(slats(2.4, 0.66, 2, 1.6, 0.1, 0.5, "Stone", 0.12))

    # --- 5. the pipe from the unit, around the corner, in loops over the west side, and back ---
    r, o = 0.2, -0.14
    px, py = W + o, -D - o
    y0, y1, t, step = -2.3, 1.5, 0.22, 0.7
    heights = [11.1 - step * i for i in range(4)]
    def turn(y, z, way):
        return [(px, y - way * t, z), (px, y, z - t), (px, y, z - step + t), (px, y - way * t, z - step)]
    start = [(6.4, py), (W - CUT + 0.414 * o, py), (px, -D + CUT - 0.414 * o)]
    line = [(*p, heights[0]) for p in start] + turn(y1, heights[0], 1) + turn(y0, heights[1], -1) + turn(y1, heights[2], 1) + [(*p, heights[3]) for p in reversed(start)]
    store.add(pipe(line, r, "Clay", 8))
    for i, a, b in ((0, -2.7, -0.9), (0, 0.3, 1.0), (1, -1.7, 0.5), (2, -0.4, 1.1), (3, -3.1, -1.5), (3, -0.3, 0.6)):
        store.add(cylinder(r + 0.09, b - a, (px, (a + b) / 2, heights[i]), "Mist Light", 8, axis="Y", bevel=0.09, edge="Mist Light"))
    for y in (-1.95, 1.15):
        side.append(slab(y, 10.05, 0.3, 2.9, -0.5, 0.0, "Stone", 0.05).move(0, 0.0, 0))

    # a thermometer
    ty, tz = 2.85, 10.1
    side += [cylinder(0.85, 0.5, (ty, 0.2, tz), "Teal", 12, axis="Y", bevel=0.07, edge="Teal Light"),
             cylinder(0.66, 0.12, (ty, -0.07, tz), "Cream Light", 12, axis="Y"),
             box((0.12, 0.1, 0.55), (0, 0, 0.2), "Clay Dark").rotate(y=-50).move(ty, -0.14, tz)]

    side += [box((0.1, 0.1, 0.17), (0, 0, 0.5), "Teal Dark").rotate(y=a).move(ty, -0.12, tz) for a in (-120, -60, 0, 60, 120)]

    # --- 6. latches that hold the lid, as on a cool box ---
    def latch(x):
        strap = slab(x, LID + 0.1, 0.9, 1.5, -0.3, 0.24, "Teal", 0.06)
        strap.panel("front", 0.17, 0.06, "Teal Light", "Teal Dark")
        return Group(strap, slab(x, LID - 0.42, 0.6, 0.42, -0.5, 0.12, "Stone", 0.05))
    front += [latch(x) for x in (-6.5, 0.0, 6.5)]
    side += [latch(x) for x in (-2.1, 2.6)]

    # --- 7. the top, only outside the place of the snowman ---
    rib = box((0.6, 6.2, 0.24), base=(-7.2, 0.3, TOP - 0.06), color="Mist")
    rib.bevel(0.06, "Mist Light", where=lambda p: p.z > TOP)
    store.add(rib.array(6, (1.2, 0, 0)))

    for item in front:
        store.add(item.move(0, -D, 0))
    for item in side:
        store.add(item.rotate(z=90).move(W, 0, 0))

    # Hidden sides against the walls: one color, so nothing flickers where parts end in the same plane.
    store.paint("Cream Light", lambda c, n: (n.y > 0.99 and c.y > D - 0.005) or (n.x < -0.99 and c.x < -W + 0.005) or (n.z < -0.99 and c.z < 0.005))


run(MODEL, build)
