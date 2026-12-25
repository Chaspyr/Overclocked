"""quay_lighthouse: a lighthouse that is a giant plug. The tower is the ribbed sleeve of the cable, the lantern room is the body, and the prongs point at the sky."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from mathutils import Matrix, Vector

from oc import *
from oc.body import loft, place
from oc.kit import Item, Kit, Show

ROOF = 16                                        # it stands on a roof this high
STANDS = [("", (0, 0, ROOF), 0)]

# Where players stand, seen from the origin, and the height below which the wall in front hides the lighthouse from there
EYES = (("Quay 19.5, 40", (19.5, 40), 9), ("Quay 19.5, 10", (19.5, 10), 9), ("Quay 19.5, -32", (19.5, -32), 9), ("Bakery 23, -84", (23, -84), 9),
        ("Bakery 15, -72", (15, -72), 9), ("Square -109, -30", (-109, -30), 6), ("Square -119, -35", (-119, -35), 6))


class Landmark(Kit):
    """A kit that shows its pieces on a plain building, and its black outline from the eyes of players in the street."""

    def examples(self, s):
        home = s.visible[0]
        rest, floor = home.matrix_basis.copy(), s.floor.location.z
        home.matrix_basis = Matrix.Translation((0, 0, ROOF))
        s.floor.location.z = -0.012
        house = s._helper("oc_house", [box((34, 66, ROOF), base=(-10, -1, 0), color="Sand"), box((33, 65, 0.1), base=(-10, -1, ROOF - 0.08), color="Clay")], (0, 0, 0))
        wall = s._helper("oc_front", [box((80, 0.2, 60), color="Stone")], (0, 0, 0))
        out, layer = [], bpy.context.view_layer
        house.hide_render = False
        for one in self.show:
            s.show_dummy(one.player)
            s.dummy.location.z = 0
            out.append((one.label.upper(), s.eye(*one.eye, 900, 700)))
        s.show_dummy()
        house.hide_render = True
        for label, p, low in EYES:
            eye, aim = Vector((*p, 4.5)), Vector((0, 0, ROOF + 11))
            way, far = Vector((*p, 0)).normalized(), Vector((*p, 0)).length
            top = 4.5 + (low + ROOF - 4.5) * (far - 5.5) / far      # the edge of the wall meets the axis of the tower at that height
            wall.location = way * 5.5 + Vector((0, 0, top - 30))
            wall.rotation_euler = (0, 0, math.atan2(way.y, way.x) + math.pi / 2)
            fov = 2 * math.degrees(math.atan(9.5 / (aim - eye).length))
            wall.hide_render = False
            out.append((f"FROM {label.upper()}, zoomed in, hidden below {low}", s.eye(eye, aim, 900, 700, fov)))
            s.floor.hide_render = wall.hide_render = True
            layer.material_override = s.black
            s.eye(eye, Vector((0, 0, ROOF + 9.3)), 90, 70, fov * 1.25)
            s.floor.hide_render = True
            out.append((f"FROM {label.upper()}, black outline, whole", s._render(900, 700, (255, 255, 255))))
            layer.material_override = None
        for o in (house, wall):
            bpy.data.objects.remove(o)
        home.matrix_basis, s.floor.location.z = rest, floor
        return out, 3


MODEL = Model(
    name="quay_lighthouse",
    kind="landmark",
    size=None,
    max_triangles=0,
    colors=["Cream", "Teal", "Stone", "Gunmetal", "Hair Blonde"],
    request="Blender/requests/011-quay.md",
    origin="custom",
    kit=Landmark([Item("", (-5.5, -5.5, 0, 5.5, 5.5, 18.9), 8000, out=0)], together=True, show=[
        Show("from the Quay, 19.5, 40", STANDS, player=(16, 28, 0), eye=((19.5, 40, 4.5), (4, 6, 17))),
        Show("from the Bakery, 23, -84", STANDS, player=(16, -66, 0), eye=((23, -84, 4.5), (4, 0, 17))),
        Show("from the square, -119, -35", STANDS, player=(-104, -30, 0), eye=((-119, -35, 4.5), (0, 0, 17))),
    ]),
    closeups=[
        Closeup("lantern room, from below", at=(0, 0, 13), size=11, piece="", view=(0.45, 1, -0.75)),
        Closeup("lantern room, from the north-west", at=(0, 0, 13.2), size=11, piece="", view=(0.6, -1, -0.45)),
        Closeup("prongs", at=(0, 0, 16.6), size=8, piece="", view=(-0.6, -1, 0.45)),
        Closeup("underside of the gallery", at=(0, 0, 11), size=11, piece="", view=(-0.4, -0.7, -1)),
        Closeup("top of the tower", at=(0, 0, 9.8), size=6, piece="", view=(0.5, -1, -0.25)),
        Closeup("foot and cable", at=(-1.5, -2, 1.6), size=11, piece="", view=(-0.7, -1, 0.55)),
    ],
    known_problems=[
        "From the middle of the Quay (19.5, 10) players look up at more than 45 degrees. The two prongs stay apart, but the body hides the lower half of both, and the gallery and the body run into one slanted shape. It is the weakest of the seven outlines.",
    ],
    notes=[
        "The two prongs stand on a line that is turned -22 degrees from the X axis, not the -30 of `pieces.md`: with the later list of eye points they are the furthest apart that way.",
    ],
    rounds=3,
)


def octagon(hx, hy, cut):
    """The corner points of a rectangle with cut corners, from above."""
    return [(-hx + cut, -hy), (hx - cut, -hy), (hx, -hy + cut), (hx, hy - cut), (hx - cut, hy), (-hx + cut, hy), (-hx, hy - cut), (-hx, -hy + cut)]


def slab(hx, hy, cut, low, high, color, bevel=0.0, edge=None, where=None):
    s = prism(octagon(hx, hy, cut), high - low, "Z", at=(0, 0, (low + high) / 2), color=color)
    return s.bevel(bevel, edge, where=where) if bevel else s


def ring(hx, hy, cut, z):
    return [Vector((x, y, z)) for x, y in octagon(hx, hy, cut)]


def build(m):
    # --- measurements ---
    turn = -22                                   # the long side of the plug, and the line of the prongs
    foot_r, neck_r, sides = 3.0, 1.38, 12        # the tapering tower
    deck_low, deck = 11.15, 11.6                 # the gallery
    body = (3.25, 1.75, 0.55)                    # half length, half depth and cut corner of the plug, which is the lantern room
    glass_top, shoulder, plate_top = 13.7, 14.85, 15.07
    out_x, out_y = 4.65, 2.55                    # how far the gallery reaches
    rail = deck + 0.95
    spread, pin, top = 2.15, 0.6, 18.84           # the prongs: from the middle to each of them, their radius, their end
    ribs, pitch, rib_h, first = 6, 1.72, 0.86, 0.7

    p = m.part()
    parts = []
    at = lambda z: foot_r + (neck_r - foot_r) * z / deck_low

    # --- 1. the tower: a tapering sleeve with thick ribs ---
    parts.append(cylinder(3.75, 0.45, base=(0, 0, 0), color="Stone", sides=sides, bevel=0.12, edge="Stone Light"))
    parts.append(lathe([(foot_r, 0.3), (neck_r, deck_low + 0.1)], sides, "Cream Light"))
    for k in range(ribs):
        z = first + pitch * k
        a, b, out, c = at(z), at(z + rib_h), 0.3, 0.14
        parts.append(lathe([(a - 0.1, z), (a + out - c, z), (a + out, z + c), (b + out, z + rib_h - c), (b + out - c, z + rib_h), (b - 0.1, z + rib_h)], sides,
                           colors=["Teal Dark", "Teal Dark", "Teal Dark", "Teal", "Teal"]))

    # --- 2. the gallery on its collar ---
    head = [loft([ring(1.3, 1.3, 0.5, deck_low - 0.5), ring(2.6, 1.6, 0.6, deck_low + 0.05)], "Cream")]
    head.append(slab(out_x, out_y, 1.1, deck_low, deck, "Stone", 0.12, "Stone Light"))
    line = octagon(out_x - 0.24, out_y - 0.24, 1.0)
    for i, a in enumerate(line):
        b = line[(i + 1) % 8]
        head.append(pipe([(*a, rail), (*b, rail)], 0.17, "Gunmetal", 6))
        n = 2 if math.dist(a, b) > 3 else 1
        for k in range(n):
            q = [a[j] + (b[j] - a[j]) * k / n for j in (0, 1)]
            head.append(cylinder(0.2, rail + 0.2 - deck + 0.05, base=(*q, deck - 0.05), color="Gunmetal", sides=6))

    for way in (-1, 1):                          # brackets that carry the two far ends
        head.append(prism([(way * x, z) for x, z in ((1.2, deck_low + 0.12), (3.95, deck_low + 0.12), (3.95, deck_low - 0.12), (1.2, deck_low - 1.0))], 0.75, "Y", color="Teal Dark"))

    # --- 3. the body of the plug: one block with square shoulders and windows all around ---
    head.append(slab(*body, deck - 0.05, shoulder, "Cream Light", 0.3, None, where=lambda q: q.z > shoulder - 0.01))

    def window(w, x, y, facing):
        low, high = deck + 0.3, glass_top
        s = box((w, 0.3, high - low), (0, 0, 0), "Teal Dark", 0.05, "Teal").panel("front", 0.17, 0.12, "Hair Blonde", "Hair Blonde Dark")
        return place(s, (x, y, (low + high) / 2), facing)

    for way in (-1, 1):
        for k in (-1, 0, 1):
            head.append(window(1.6, k * 1.78, way * body[1], (0, way, 0)))
        head.append(window(1.9, way * body[0], 0, (way, 0, 0)))

    # --- 4. the prongs ---
    head.append(slab(2.84, 0.95, 0.4, shoulder - 0.1, plate_top, "Teal Dark", 0.08, "Teal", where=lambda q: q.z > plate_top - 0.01))
    for way in (-1, 1):
        head.append(lathe([(pin + 0.08, plate_top - 0.1), (pin + 0.08, plate_top + 0.38), (pin, plate_top + 0.46), (pin, top - 0.5), (pin * 0.78, top - 0.16), (pin * 0.38, top)], 10,
                          colors=["Gunmetal", "Gunmetal Light", "Stone", "Stone Light", "Stone Light"]).move(way * spread))
    parts += [s.spin(turn) for s in head]

    # --- 5. the cable at the foot, and the gland it goes into ---
    parts.append(pipe([(-0.6, -2.2, 0.59), (-1.6, -4.0, 0.59), (-2.6, -4.45, 0.59), (-4.4, -4.45, 0.59)], 0.6, "Teal Dark", 8))
    parts.append(box((1.3, 1.9, 1.7), base=(-4.8, -4.45, 0), color="Stone", bevel=0.13, edge="Stone Light"))
    parts.append(cylinder(0.82, 0.5, (-3.95, -4.45, 0.78), "Gunmetal", 8, axis="X", bevel=0.08, edge="Gunmetal Light"))
    for s in parts:
        p.add(s)


run(MODEL, build)
