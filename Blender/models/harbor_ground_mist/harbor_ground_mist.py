"""harbor_ground_mist: the floor of both starts, Ferry and the Post Office. Heavy, dry Stone slabs between borders of Mist Dark."""
import json
import os
import sys
from dataclasses import dataclass
from functools import partial
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
from mathutils import Vector
from oc import *
from oc.recolor import MODELS, recolored

COOL = recolored("harbor_ground_cool", BORDER="Mist Dark")          # the floor of the Cold Hall, at the end of one of the streets

FLOOR = dict(out=0, top=0.1, exact=("left", "right", "front", "back", "top"))
SUN = Vector((-0.4056, 0.4056, 0.8192))         # southeast, 55 degrees high, as in the game: +Y is south and -X is east

# --- the slabs: x0, y0, x1, y1, up to the middle of the seams ---
# In every tile they turn around a small one, so no seam runs through a whole tile. Where a seam ends at the side of a piece, it lies at
# least 0.8 away from where the seams of its neighbors end, as they lie in the map and also when a tile is turned by 180 degrees.
YARD_A = [(-6.5, -4.5, 0.9, -0.7), (0.9, -4.5, 6.5, 1.9), (-6.5, -0.7, -3.1, 4.5), (-3.1, -0.7, 0.9, 1.9), (-3.1, 1.9, 6.5, 4.5)]
YARD_B = [(-6.5, -4.5, 3.3, -1.4), (3.3, -4.5, 6.5, 1.2), (1.9, 1.2, 6.5, 4.5)]                             # and PLATE and CHIP
QUAY_A = [(-1.3, -5, 6.5, -0.6), (-6.5, -5, -1.3, 1.6), (3.0, -0.6, 6.5, 5), (-1.3, -0.6, 3.0, 1.6), (-6.5, 1.6, 3.0, 5)]
QUAY_B = [(1.6, -5, 6.5, -1.2), (3.2, -1.2, 6.5, 5), (-6.5, 1.4, 3.2, 5)]
PLATE = {"yard_b": (-6.5, -1.4, 1.9, 4.5), "quay_b": (-6.5, -5, 1.6, 1.4)}
CHIP = {"yard_b": (1.9, -1.4, 3.3, 1.2), "quay_b": (1.6, -1.2, 3.2, 1.4)}
STREET_10 = [(-5, -5, 0.9, -1.1), (0.9, -5, 5, 2.1), (-5, -1.1, -0.6, 5), (-0.6, -1.1, 0.9, 2.1), (-0.6, 2.1, 5, 5)]
STREET_8 = [(-5, -4, 1.8, -1.3), (-5, -1.3, 1.8, 4), (1.8, -4, 5, 1.6), (1.8, 1.6, 5, 4)]
LANE_9 = [(-4, -4.5, 1.1, 1.5), (-4, 1.5, 1.1, 4.5), (1.1, -4.5, 4, -1.6), (1.1, -1.6, 4, 4.5)]
TURN = [(0.6, -6, 5, 1.4), (-6, -0.4, -2.2, 5), (-2.2, -0.4, 0.6, 1.4), (-2.2, 1.4, 5, 5)]
TURN_L = [(-5, -6), (0.6, -6), (0.6, -0.4), (-6, -0.4), (-6, -5), (-5, -5)]                                 # goes around the outer corner of the wall
# the borders: where their seams are
BORDERS = {"border_26": (-2.6, -0.9, 6.7), "border_20": (-5.7, 3.9, 5.3), "border_18": (-2.2, 4.9, 6.5)}              # the short stone has a stud
SIDES = {"street_10": (1.4, -2.4), "street_8": (-1.9, None), "lane_9": (None, 1.2)}                         # along the walls at -X and +X


# --- the examples stand where they stand in the map: X = -x and Y = z of the plan ---
@dataclass
class Look(Show):
    fov: float = 70


def eye(x, z, to_x, to_z, to_h=1.5, h=4.5):
    return (-x, z, h), (-to_x, to_z, to_h)


def placed(area, box, *wanted):
    """Pieces from the list of an area, inside a box (x0, z0, x1, z1) of the plan."""
    path, (x0, z0, x1, z1) = MODELS / area / f"{area}.json", box
    if not path.exists():
        return []
    return [(p["piece"], (-p["position"][0], p["position"][2], p["position"][1]), p["rotation"][1]) for p in json.loads(path.read_text(encoding="utf-8"))
            if p["piece"].startswith(wanted) and x0 <= p["position"][0] <= x1 and z0 <= p["position"][2] <= z1]


MINE, HARD = "harbor_ground_mist_", ("harbor_ground", "harbor_walls")
EVERYWHERE = (-200, -200, 200, 200)
FERRY = placed("ferry_area", EVERYWHERE, MINE)
POST = placed("post_area", EVERYWHERE, MINE)
BESIDE = [*placed("laundry_area", EVERYWHERE, "harbor_ground"), *placed("cold_hall_area", EVERYWHERE, "harbor_ground")]
BOOTH, KIOSK = ("show_booth", (0, 0, 0), 0), ("show_kiosk", (0, 0, 0), 0)
AT_FERRY = [*FERRY, BOOTH, *(p for p in placed("ferry_area", EVERYWHERE, *HARD, "ferry_rest") if not p[0].startswith(MINE)),
            *placed("nets_area", (-90, 40, 0, 92), *HARD, "nets_rest"), *placed("laundry_area", (40, 40, 100, 92), *HARD, "laundry_rest")]
AT_POST = [*POST, KIOSK, *(p for p in placed("post_area", EVERYWHERE, *HARD, "post_rest") if not p[0].startswith(MINE)),
           *placed("bakery_area", (-110, -100, -62, -40), *HARD), *placed("cold_hall_area", (62, -100, 112, -36), *HARD), *placed("basin_area", (-40, -36, 40, 10), *HARD, "harbor_basin")]


def ordered(floor, kind, order, x, z, deep):
    """The same floor with other tiles. order: rows from north to south, from west to east. Capital: turned by 180 degrees."""
    tiles = [(f"{MINE}{kind}_{k.lower()}", (-(x + 13 * i), z + deep * j, 0), 0 if k.islower() else 180) for j, row in enumerate(order) for i, k in enumerate(row)]
    return [*tiles, *(p for p in floor if not p[0].startswith(f"{MINE}{kind}_"))]


QUAY, YARD = ("AaAa", "aAaB"), ("aAaA", "bAaA", "aAaB", "AaAa")                 # better than those in ferry_area.py and post_area.py
FERRY_BEST, POST_BEST = ordered(FERRY, "quay", QUAY, -19.5, 95, 10), ordered(POST, "yard", YARD, -19.5, -93.5, 9)
AT_FERRY = [*FERRY_BEST, *AT_FERRY[len(FERRY):]]
AT_POST = [*POST_BEST, *AT_POST[len(POST):]]


def near(floor, x0, z0, x1, z1):
    return [p for p in floor if x0 <= -p[1][0] <= x1 and z0 <= p[1][1] <= z1]


def block(x0, z0, x1, z1, height, color):
    return [box((x1 - x0, z1 - z0, height), base=(-(x0 + x1) / 2, (z0 + z1) / 2, 0), color=color)]


class Shown(Kit):
    """The kit in both areas, together with the finished pieces around it and the sun of the game. Nothing of this is exported."""

    def find(self, objects, name):
        return next((o for o in objects if o.data.name.split(".")[0] == name), None) or super().find(objects, name)

    def examples(self, s):
        home, aim, look, shows = s.visible, s._aim, s.eye, self.show
        before = set(bpy.data.objects)
        folders = sorted((p.name for p in MODELS.iterdir()), key=len, reverse=True)
        used = {next(f for f in folders if n.startswith(f)) for n in {p[0] for one in shows for p in one.pieces} if not n.startswith((MINE, "show_"))}
        for name in sorted(used):
            bpy.ops.import_scene.gltf(filepath=str(MODELS / name / f"{name}.glb"))
        extra = [o for o in set(bpy.data.objects) - before if o.type == "MESH"]
        for o in extra:
            o.data.materials[0] = home[0].data.materials[0]     # the same palette
        for name, shells in (("show_booth", block(-6, 90, 8, 104, 10, "Cream Light")), ("show_kiosk", block(-16, -88, 8, -65, 12, "Cream Light"))):
            o = s._helper(name, shells, (0, 0, 0))
            o.data.name = name
            extra.append(o)

        def sunny(view):
            view = aim(view)
            s.sun.rotation_euler = SUN.to_track_quat("Z", "Y").to_euler()
            return view

        s._aim, s.visible, out = sunny, [*home, *extra], []
        for one in shows:
            self.show, s.eye = [one], partial(look, fov=getattr(one, "fov", 70))
            out += super().examples(s)[0]
        s._aim, s.visible, self.show = aim, home, shows
        del s.eye
        for o in set(bpy.data.objects) - before:
            bpy.data.objects.remove(o)
        return out, 2


NORTH_UP = (0, 0.12, 1)

MODEL = Model(
    name="harbor_ground_mist",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Stone", "Mist", "Sand"],
    request="Blender/requests/014-ferry-post-office.md",
    kit=Shown([
        Item("yard_a", (-6.5, -4.5, -0.5, 6.5, 4.5, 0), 1000, **FLOOR),
        Item("yard_b", (-6.5, -4.5, -0.5, 6.5, 4.5, 0), 1500, **FLOOR),
        Item("quay_a", (-6.5, -5, -0.5, 6.5, 5, 0), 1000, **FLOOR),
        Item("quay_b", (-6.5, -5, -0.5, 6.5, 5, 0), 1500, **FLOOR),
        Item("border_26", (-13, -1, -0.5, 13, 1, 0), 1000, **FLOOR),
        Item("border_20", (-10, -1, -0.5, 10, 1, 0), 1000, **FLOOR),
        Item("border_18", (-9, -1, -0.5, 9, 1, 0), 1000, **FLOOR),
        Item("border_corner", (-1, -1, -0.5, 1, 1, 0), 500, **FLOOR),
        Item("street_10", (-6, -5, -0.5, 6, 5, 0), 1000, **FLOOR),
        Item("street_8", (-6, -4, -0.5, 6, 4, 0), 1000, **FLOOR),
        Item("street_turn", (-6, -6, -0.5, 6, 6, 0), 1000, **FLOOR),
        Item("lane_9", (-5, -4.5, -0.5, 5, 4.5, 0), 1000, **FLOOR),
    ], show=[
        Look("Ferry and its streets from above, best order (north is up)", [*FERRY_BEST, BOOTH], view=NORTH_UP, player=(-17, 98, 0)),
        Look("the same, the order of ferry_area.py", [*FERRY, BOOTH], view=NORTH_UP, player=(-17, 98, 0)),
        Look("the quay from above, best order", near(FERRY_BEST, -28, 88, 28, 112), view=NORTH_UP, player=(-17, 98, 0)),
        Look("the yard of the Post Office from above, best order", near(POST_BEST, -28, -100, 28, -60), view=NORTH_UP, player=(4, -94, 0)),
        Look("the Post Office and its streets from above, best order", [*POST_BEST, KIOSK], view=NORTH_UP, player=(4, -94, 0)),
        Look("the same, the order of post_area.py", [*POST, KIOSK], view=NORTH_UP, player=(4, -94, 0)),
        Look("beside the floor of Laundry (north is up)", near([*FERRY_BEST, *BESIDE], 40, 70, 80, 105), view=NORTH_UP, player=(-62, 88, 0)),
        Look("beside the floor of the Cold Hall (north is up)", near([*POST_BEST, *BESIDE], 38, -95, 84, -55), view=NORTH_UP, player=(-58, -76, 0)),
        Look("Ferry, from the start of the attackers to the north", AT_FERRY, eye=eye(17, 100, 14, 88, 1), player=(-15, 91, 0)),
        Look("Ferry, from the start to the east", AT_FERRY, eye=eye(17, 98, 40, 98, 0.5), player=(-27, 100, 0)),
        Look("Ferry, from the southwest corner", AT_FERRY, eye=eye(-26, 110, 0, 98, 0), player=(12, 103, 0)),
        Look("Ferry, along the water to the west", AT_FERRY, eye=eye(26, 108, 0, 106, 0), player=(-10, 107, 0)),
        Look("down at the slab with the lines", AT_FERRY, eye=eye(24, 110, 19, 104, 0), player=(-15, 103, 0)),
        Look("the street to Nets, from Ferry", AT_FERRY, eye=eye(-26, 98, -60, 98, 0.5), player=(42, 99, 0)),
        Look("the corner of that street", AT_FERRY, eye=eye(-54, 99, -68, 96, 0), player=(66, 94, 0)),
        Look("from Nets into the street", AT_FERRY, eye=eye(-66, 80, -66, 100, 0.5), player=(64, 95, 0)),
        Look("the street to Laundry, from Ferry", AT_FERRY, eye=eye(26, 97, 60, 98, 0.5), player=(-46, 99, 0)),
        Look("from that corner to the floor of Laundry", AT_FERRY, eye=eye(62, 98, 62, 80, 0), player=(-60, 86, 0)),
        Look("the Post Office, from the start of the defenders to the east", AT_POST, eye=eye(-4, -94, 24, -88, 0), player=(-14, -93, 0)),
        Look("the Post Office, from the northwest corner", AT_POST, eye=eye(-26, -98, -10, -84, 0), player=(20, -91, 0)),
        Look("the Post Office, from the southeast corner", AT_POST, eye=eye(26, -62, 14, -76, 0), player=(-18, -73, 0)),
        Look("the Post Office, along the east side", AT_POST, eye=eye(18, -98, 18, -72, 0), player=(-20, -84, 0)),
        Look("the street to the Bakery (lane_9)", AT_POST, eye=eye(-26, -71, -60, -71, 0.5), player=(40, -72, 0)),
        Look("from the Bakery into that street", AT_POST, eye=eye(-68, -71, -40, -71, 0.5), player=(50, -70, 0)),
        Look("the street to the Cold Hall", AT_POST, eye=eye(26, -76, 60, -76, 0.5), player=(-46, -75, 0)),
        Look("from the Cold Hall into that street", AT_POST, eye=eye(68, -75, 40, -76, 0.5), player=(-50, -77, 0)),
        Look("the street to the square", AT_POST, eye=eye(-8, -62, -8, -34, 0.5), player=(7, -46, 0)),
        Look("the same through a scope from 40 studs: does anything look like a stair?", AT_POST, eye=eye(-9, -20, -8, -62, 1.5), player=(8, -56, 0), fov=20),
    ]),
    closeups=[
        Closeup("yard_a: the small slab", piece="yard_a", at=(-1, 0.6, 0), size=7, view=(-0.5, -1, 1)),
        Closeup("yard_b: chip, lines and pads", piece="yard_b", at=(-0.5, 0.6, 0), size=9, view=(-0.3, -1, 1.3)),
        Closeup("quay_b: chip, lines and pads", piece="quay_b", at=(-0.5, -1, 0), size=9, view=(-0.3, -1, 1.3)),
        Closeup("border_26: the short stone", piece="border_26", at=(-1.75, 0, 0), size=5, view=(-0.4, -1, 1)),
        Closeup("border_corner", piece="border_corner", at=(0, 0, 0), size=3, view=(-0.6, -1, 1)),
        Closeup("street_10: the small slab", piece="street_10", at=(0, 0.5, 0), size=8, view=(-0.5, -1, 1)),
        Closeup("street_turn: around the outer corner of the wall", piece="street_turn", at=(-4.5, -4.5, 0), size=5, view=(-0.8, -1, 1.2)),
        Closeup("street_turn: the whole corner", piece="street_turn", at=(0, 0, 0), size=17, view=(-0.4, -0.8, 1.6)),
    ],
    known_problems=["In the sun the floor is only a small step darker than the Mist walls, because the high sun lights a floor more than a wall. In the shade the step is clear.",
                    "The seams between the tiles themselves run on in straight lines, because every tile is a rectangle in a grid. The seams inside the tiles never do."],
    notes=["Best order of the quay, rows from north to south and from west to east (a, b: as built, A, B: turned by 180 degrees): AaAa, aAaB. In the first order of ferry_area.py "
           "(aAbA, AaAa) most of quay_b lies under the ticket booth.",
           "Best order of the yard: aAaA, bAaA, aAaB, AaAa. In the first order of post_area.py (aAaA, AbAa, aAaB, AaAa) one yard_b lies wholly under the sorting kiosk.",
           "Borders and streets as in the two area scripts. With these orders the ends of the seams of neighbors stay at least 0.8 apart everywhere. street_8 behind street_8, "
           "and lane_9 behind lane_9, must be turned every other time, or their long seams run on.",
           "Measured in the pictures, brightness of 255: floor 164 and walls 173 in the sun, floor 119 and walls 144 in the shade. The Stone is less blue than the Mist in both.",
           "The examples use the lists of the areas and the finished pieces around them. The booth and the kiosk are plain blocks in them."],
    rounds=4,
)

SAND = "Sand Dark"              # dry sand, only in the seam around the chip. Without it that dark stone melts into its seams. Around every small slab it looked like a row of hatches


def stud(x, y):
    """A round bolt, flush with the slab. Eight sides: six would look like an ice plate."""
    return cylinder(0.3, 0.3, (x, y, 0.15 - COOL.DEEP + 0.01), COOL.SEAM, 8), cylinder(0.19, 0.25, base=(x, y, -0.25), color="Stone", sides=8)


def build(m):
    rect = COOL.rect

    def slab(r, color=COOL.SLAB, studs=(), cut=0.2):
        """One stone with its studs."""
        stone, plugs = COOL.paver(rect(*r), color, cut), []
        for at in studs:
            hollow, plug = stud(*at)
            stone.cut(hollow)
            plugs.append(plug)
        return Group(stone, *plugs)

    edge = lambda *r, studs=(): slab(r, COOL.BORDER, studs, 0.12)

    def sand(r):
        """Dry sand in the seam around a slab, a little higher than the bed."""
        x0, y0, x1, y1 = r
        tool = lambda w, h: box((x1 - x0 + 2 * w, y1 - y0 + 2 * w, h), ((x0 + x1) / 2, (y0 + y1) / 2, -0.16), SAND)
        return tool(COOL.HALF - 0.001, 0.2).cut(tool(-0.2, 0.4))       # not under the slabs around it: it would show in the lines

    # --- the calm ones: four slabs around a small one ---
    for name, slabs, small, deep in (("yard_a", YARD_A, 3, 9), ("quay_a", QUAY_A, 3, 10)):
        p = m.part(name)
        x0, y0, x1, y1 = slabs[small]
        p.add(COOL.bed(13, deep))
        for i, r in enumerate(slabs):
            p.add(slab(r, studs=[(x0 + 0.6, y0 + 0.6), (x1 - 0.6, y1 - 0.6)] if i == small else ()))

    # --- the ones with a circuit: a small dark chip, with lines that leave it and end in pads ---
    for name, slabs, deep, lines in (
            ("yard_b", YARD_B, 9, ([(0, -0.4), (-1.6, -0.4), (-2.4, 0.4), (-4.4, 0.4)], [(0, 0.4), (-1.27, 0.4), (-2.07, 1.2), (-3.2, 1.2)])),
            ("quay_b", QUAY_B, 10, ([(0, 0.5), (-1.6, 0.5), (-2.6, -0.5), (-4.6, -0.5)], [(0, -0.3), (-1.27, -0.3), (-2.27, -1.3), (-3.2, -1.3)]))):
        p = m.part(name)
        x0, y0, x1, y1 = CHIP[name]
        p.add(COOL.bed(13, deep), sand(CHIP[name]), *(slab(r) for r in slabs))
        plate = COOL.paver(rect(*PLATE[name]), COOL.SLAB)
        for points in lines:
            points = [(x + x0 + (0.2 if i == 0 else 0), y + (y0 + y1) / 2) for i, (x, y) in enumerate(points)]
            hollow, plug = COOL.pad(points[-1])
            plate.cut(COOL.line(points)).cut(hollow)
            p.add(plug)
        p.add(plate, slab(CHIP[name], COOL.OTHER, cut=0.1))

    # --- along the walls of both starts ---
    for name, seams in BORDERS.items():
        p = m.part(name)
        half = int(name[-2:]) / 2
        stops = [-half, *seams, half]
        p.add(COOL.bed(2 * half, 2))
        for a, b in zip(stops, stops[1:]):
            p.add(edge(a, -1, b, 1, studs=[((a + b) / 2, 0)] if b - a < 2 else ()))
    COOL.build(m, ("border_corner",))

    # --- the streets: a border of 1 along both walls, and no seam across the whole path ---
    for name, slabs, small in (("street_10", STREET_10, 3), ("street_8", STREET_8, None), ("lane_9", LANE_9, None)):
        p = m.part(name)
        x, y = slabs[0][0], slabs[0][1]
        p.add(COOL.bed(2 - 2 * x, -2 * y))
        for i, r in enumerate(slabs):
            middle = [((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)]
            p.add(slab(r, studs=middle if i == small else ()))
        for x0, seam in ((x - 1, SIDES[name][0]), (-x, SIDES[name][1])):
            stops = [y, -y] if seam is None else [y, seam, -y]
            for a, b in zip(stops, stops[1:]):
                p.add(edge(x0, a, x0 + 1, b))

    # --- the corner of a street ---
    t = m.part("street_turn")
    t.add(COOL.bed(12, 12), COOL.paver(TURN_L, COOL.SLAB), *(slab(r) for r in TURN),
          slab((-6, -6, -5, -5), COOL.BORDER, cut=0.06), edge(5, -6, 6, -1.7), edge(5, -1.7, 6, 5), edge(-6, 5, 1.9, 6), edge(1.9, 5, 6, 6))


run(MODEL, build)
