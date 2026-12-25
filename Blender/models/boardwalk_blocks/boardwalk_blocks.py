"""boardwalk_blocks: the first map, Boardwalk, as plain blocks straight from Docs/maps/boardwalk.json, with nine landmarks."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

HIGHEST = 35         # the top of the lighthouse. Everything else stays lower
UNDER = 8            # the buildings go on this far below the street
ROOF = 16
SINK = 0.05          # how deep a landmark stands in its roof or cover

BOARDWALK = Map(
    file="Docs/maps/boardwalk.json",
    groups={
        "ferry": ("ferry", "nets_road", "nets_road_n", "laundry_road", "laundry_road_n"),
        "nets": ("nets", "nets_gate", "nets_link"),
        "quay": ("quay",),
        "bakery": ("bakery",),
        "steps": ("steps", "steps_turn", "steps_n"),
        "basin": ("square", "basin", "west_drain", "west_ramp", "west_turn", "west_door", "east_drain", "east_ramp", "east_turn", "east_door"),
        "laundry": ("laundry", "laundry_link"),
        "alley": ("alley_s", "alley_turn", "alley_n"),
        "cold_hall": ("cold_hall",),
        "post_office": ("post", "post_mid", "post_a", "post_b"),
    },
    walls={"ferry": "Mist", "nets": "Sand", "quay": "Sand", "bakery": "Clay", "steps": "Cream", "basin": "Cream",
           "laundry": "Sage", "alley": "Sage", "cold_hall": "Teal", "post_office": "Mist"},
    floors={"ferry": ("Mist Dark", "Stone Dark"), "nets": ("Sand Dark", "Clay Dark"), "quay": ("Sand Dark", "Clay Dark"),
            "bakery": ("Clay Dark", "Sand Dark"), "steps": ("Cream Dark", "Sand Dark"), "basin": ("Cream Dark", "Sand Dark"),
            "laundry": ("Sage Dark", "Stone Dark"), "alley": ("Sage Dark", "Stone Dark"), "cold_hall": ("Teal Dark", "Stone Dark"),
            "post_office": ("Mist Dark", "Stone Dark")},
    floor_of=dict.fromkeys(("basin", "west_drain", "east_drain", "west_ramp", "east_ramp"), ("Sand Dark", "Clay Dark")),
    roofs=dict.fromkeys(("ferry", "nets", "quay", "bakery", "steps", "basin", "laundry", "alley", "cold_hall", "post_office"), "Clay"),
    bands={**dict.fromkeys(("west_drain", "west_ramp", "west_turn", "west_door"), "Clay"),
           **dict.fromkeys(("east_drain", "east_ramp", "east_turn", "east_door"), "Teal")},
    rooms=("bakery", "cold_hall", "square"),
    leave_out=("Windmill tower",),
    full="Cream Light",  # dark agents were hard to see in front of Stone
    cover_colors=dict.fromkeys(("cover_pipe_valve_west", "cover_pipe_valve_east"), "Teal Light"),  # their walls are Cream
    over_floor=("steps", "laundry"),
    eyes=[
        Eye("A1 Quay into Bakery", (-98.7, -24.5), (-87.6, -47.5)),
        Eye("A2 West Drain into Bakery", (-63, -39), (-91, -46.5)),
        Eye("A3 Post Office to Bakery", (-60, -70), (-84, -57)),
        Eye("B1 Alley into Cold Hall", (77, -35), (81, -65)),
        Eye("B2 East Drain into Cold Hall", (63, -53), (92, -50)),
        Eye("B3 Post Office to Cold Hall", (60, -73.5), (83.5, -63)),
        Eye("M1 Steps into the square", (12, 25), (-11, 4)),
        Eye("M2 Post Office into the square", (-12, -33), (12, -10)),
        Eye("Start of the attackers", (17, 98), (46, 96)),
        Eye("Start of the defenders", (-4, -94), (24, -83)),
        Eye("Bottom of the Basin", (-17, -18), (12, -10)),
        Eye("Site A, in front of the Bread racks", (-104, -71), (-78, -71), "cover"),
        Eye("Site A, in front of the Oven", (-84.5, -25), (-91.5, -48), "cover"),
        Eye("Site B, in front of the Ice machine", (111.5, -79.5), (91, -66), "cover"),
        Eye("Site B, in front of the Cold store", (98.5, -72), (104, -46), "cover"),
        Eye("East Pipe valve", (60.5, -48), (59.5, -23), "cover"),
        Eye("West Pipe valve", (-54, -43.5), (-59.5, -27), "cover", least=15),
    ],
)
# the cover that changed color on 2026-12-24, also as a file of its own
BOARDWALK.also["cover"] = [name for name, _, _, high in BOARDWALK.cover if high > BOARDWALK.low_height]
MODEL = Model(
    name="boardwalk_blocks",
    kind="map",
    size=(400, 400, HIGHEST + UNDER),
    max_triangles=10000,
    origin="custom",
    colors=["Mist", "Sand", "Clay", "Cream", "Sage", "Teal", "Stone", "Ink",
            # only on landmarks
            "Graphite", "Gunmetal", "Pine", "Plum", "Hair Auburn", "Hair Blonde", "Hair Light Brown",
            "Skin Tan", "Skin Olive", "Skin Fair", "Skin Brown", "Surge", "Patch"],
    request="Blender/requests/004-boardwalk-blocks.md",
    map=BOARDWALK,
    notes=[
        "Changed on 2026-12-24: full cover went from Stone to Cream Light and the two Pipe valves to Teal Light. Compared byte by byte with the approved file: 17 of the 44 meshes differ, only in their colors, and the collision list is identical. `boardwalk_blocks_cover.glb` holds those 17 meshes at the same place in the map.",
        "Three landmarks stand on cover: `landmark_bakery` on `cover_oven`, `landmark_cold_hall` on `cover_ice_machine` and `landmark_post_office` on `cover_sorting_kiosk`. Move them together. Every cover has its origin at the middle of its own underside, every landmark at 0, 0, 0 of the map.",
        "The place for `fan_windmill` is the middle of its square in the plan, on the floor of the Basin: 0, -4, -4 in plan coordinates.",
        "The windmill is missing in the pictures at eye height. It will show up in M1, M2 and the one from the bottom of the Basin, but its square is never between the camera and the player.",
    ],
    known_problems=["Full cover has the same Cream Light as the frames of the openings. Where the two overlap in view, as at B2, only the light and shadow keep them apart."],
    rounds=5,
)


def turned(shape, x, h, z, angle=0):
    """Something built around (0, 0, 0) with its front to -Y, turned around the vertical and put at a plan position."""
    return shape.rotate(z=angle).move(*spot(x, h, z))


def ferry(p):
    """A USB plug that lies tilted like the bow of a ship, its wide sides upright, with its cable behind it."""
    x, h, z, up, turn = 30, 22.5, 77, 30, -30                 # its tip points northwest and up
    body = prism([(-4.5, -3), (-2.5, -5), (3.5, -5), (4.5, -4), (4.5, 4), (3.5, 5), (-2.5, 5), (-4.5, 3)], 6.4, color="Graphite")
    shell = box((8.4, 4.6, 7.4), (8.55, 0, 0), "Mist Light").cut(box((4, 3.4, 6.2), (12.75, 0, 0), "Ink"))
    holes = [box((1.8, 5.1, 1.8), (7.4, 0, side), "Ink") for side in (-1.8, 1.8)]
    plug = Group(body, shell, *holes, box((2.2, 1.3, 5.2), (11.7, 0, 0), "Cream Light"))
    p.add(plug.rotate(y=-up).rotate(z=turn).move(*spot(x, h, z)))
    back = lambda s, high: spot(x + s * math.cos(math.radians(turn)), high, z - s * math.sin(math.radians(turn)))
    p.add(pipe([back(3, 20.8), back(6.5, 18.8), back(8.5, ROOF - 0.5)], 1.1, "Ink", 8))


def nets(p):
    """A harbor crane with a cable spool. Its arm points northwest, so it shows its side to Nets and to the middle."""
    x, z = -100.5, 79
    ax, az = -0.6, -0.8                                       # where the arm points, in the plan
    turn = math.degrees(math.atan2(az, -ax))                  # the same in Blender, from +X
    on = lambda s, h: spot(x + ax * s, h, z + az * s)
    wood, steel = "Hair Light Brown", "Hair Blonde Dark"
    p.add(box((3, 3, 17), base=on(0, ROOF - SINK), color=steel, rot=(0, 0, turn)))
    p.add(box((20, 2, 2), on(5.5, 28.5), steel, rot=(0, 0, turn)))
    p.add(box((3.4, 4, 4), on(-3.6, 26.8), "Ink", rot=(0, 0, turn)))
    p.add(pipe([on(0, 32.2), on(14.4, 29)], 0.5, steel, 6))
    p.add(pipe([on(12, 28), on(12, 23)], 0.45, "Ink", 6))
    p.add(lathe([(3.4, -3), (3.4, -2), (2.2, -2), (2.2, 2), (3.4, 2), (3.4, 3)], 10, axis=spot(ax, 0, az), at=on(12, 22),
                colors=[wood, wood, "Ink", wood, wood]))


def quay(p):
    """A lighthouse."""
    x, z = -91, 10
    red, white = "Hair Auburn", "Cream Light"
    p.add(lathe([(5.2, ROOF - SINK), (4.8, 19), (4.4, 22), (4.0, 25), (3.6, 28)], 10, at=spot(x, 0, z), colors=[white, red, white, red]))
    p.add(cylinder(4.8, 1, base=spot(x, 27.95, z), color="Ink"))
    p.add(cylinder(2.7, 3.2, base=spot(x, 28.9, z), color="Surge"))
    p.add(cylinder(3.8, HIGHEST - 32, base=spot(x, 32, z), color=red, r2=0.4))


def bakery(p):
    """A round chimney with the plates of a heat sink, on the Oven."""
    x, z = -92, -56
    p.add(cylinder(2.5, 17, base=spot(x, 14 - SINK, z), color="Skin Tan Dark"))
    for n in range(6):
        p.add(pbox((10.8, 1.1, 10.8), base=(x, 14.9 + 2.3 * n, z), color="Gunmetal Light"))
    p.add(cylinder(3.1, 1.3, base=spot(x, 30, z), color="Ink"))


def steps(p):
    """An arch over the street with a crooked clock that shows on four sides."""
    x, z = 8, 36
    low = ROOF - SINK
    p.add(prism([(-10.5, low), (-7, low), (-7, 20.5), (-4, 23.5), (4, 23.5), (7, 20.5), (7, low), (10.5, low), (10.5, 26.5), (-10.5, 26.5)],
                4.5, at=spot(x, 0, z), color="Plum Light"))
    clock = Group(box((7.6, 7.6, 7), color="Plum"),
                  *(cylinder(3, 8.2, color="Cream Light", sides=12, axis=axis) for axis in ("X", "Y")))
    hands = [(-0.35, -0.35), (1.9, -0.35), (1.9, 0.35), (0.35, 0.35), (0.35, 2.4), (-0.35, 2.4)]
    clock = Group(clock, prism(hands, 8.6, "Y", color="Ink"), prism(hands, 8.6, "X", color="Ink"))
    p.add(clock.rotate(y=6).move(*spot(x, 29.6, z)))


def laundry(p):
    """Washing on two lines that meet in a corner, so one of them always shows its side. The southern line crosses the
    street between two roofs."""
    a, b, c = (73, 40), (51, 40), (49, 65)
    for x, z in (a, b, c):
        p.add(pbox((1.6, 12.5, 1.6), base=(x, ROOF - SINK, z), color="Hair Light Brown"))
    shirt = [(-4.2, 0.5), (4.2, 0.5), (4.2, -2.4), (2.4, -2.4), (2.4, -8), (-2.4, -8), (-2.4, -2.4), (-4.2, -2.4)]
    trousers = [(-2.6, 0.5), (2.6, 0.5), (2.9, -8.2), (0.8, -8.2), (0, -2.6), (-0.8, -8.2), (-2.9, -8.2)]
    sheet = [(-4, 0.5), (4, 0.5), (4, -7.6), (-4, -7.6)]
    sock = [(-1.3, 0.5), (1.3, 0.5), (1.3, -5.4), (-2.6, -5.4), (-2.6, -3.2), (-1.3, -3.2)]
    for one, two, washing in ((a, b, ((shirt, 0.29, "Hair Auburn", 10), (sheet, 0.71, "Cream Light", -10))),
                              (b, c, ((trousers, 0.2, "Pine Light", -12), (sheet, 0.5, "Plum Light", 10), (sock, 0.79, "Patch", -12)))):
        start, end = spot(one[0], 27, one[1]), spot(two[0], 27, two[1])
        way = end - start
        turn = math.degrees(math.atan2(way.y, way.x))
        sag = lambda t: start.lerp(end, t) - spot(0, 4 * t * (1 - t), 0)
        p.add(pipe([sag(t) for t in (0, 0.25, 0.5, 0.75, 1)], 0.3, "Ink", 6))
        for outline, t, color, wind in washing:  # the line runs through the top of everything that hangs on it
            p.add(prism(outline, 0.9, color=color).rotate(z=turn + wind).move(*sag(t)))


def alley(p):
    """Three pairs of round washing machine doors on top of each other. Every pair is crossed, so a door faces every side."""
    x, z, h = 78, 9.5, ROOF + 0.3
    p.add(turned(box((5.5, 5.5, 0.8), base=(0, 0, -SINK), color="Ink"), x, ROOF, z))
    green, seal, glass = "Pine Light", "Cream Light", "Ink"
    for r, turn in ((3.4, 0), (3.1, 25), (2.8, -15)):
        half, a, b = r * 1.02, r * 0.55, r * 0.8
        door = lathe([(a, -half - 0.6), (a, -half - 0.3), (b, -half - 0.3), (b, -half), (r, -half),
                      (r, half), (b, half), (b, half + 0.3), (a, half + 0.3), (a, half + 0.6)], 12, axis="front",
                     colors=[glass, seal, seal, green, green, green, seal, seal, glass])
        for side in (0, 90):
            p.add(turned(door.copy(), x, h + r * 0.966, z, turn + side))
        h += 2 * r * 0.966 - 0.2


def cold_hall(p):
    """An ice cream cone, on the Ice machine."""
    x, z = 91, -58
    p.add(cylinder(1.5, 9.5, base=spot(x, 14 - SINK, z), color="Hair Blonde", r2=4.1))
    p.add(blob((9.4, 9.4, 7), spot(x, 25, z), "Skin Brown"))
    p.add(blob((7, 7, 6), spot(x, 29.6, z), "Skin Fair Light"))
    p.add(blob((2, 2, 2), spot(x, 33, z), "Patch", detail=1))


def post_office(p):
    """A tower of parcels with an antenna, on the Sorting kiosk."""
    x, z, h = -4, -76.5, 12 - SINK
    for (w, d, high), turn, color in (((15, 13, 8.4), 8, "Hair Light Brown Light"), ((11, 10, 6.2), -14, "Skin Olive Dark"), ((7.6, 7.6, 4.6), 22, "Hair Light Brown Light")):
        p.add(turned(box((w, d, high), base=(0, 0, 0), color=color), x, h, z, turn))
        p.add(turned(box((2, d + 0.3, high + 0.25), base=(0, 0, -0.1), color="Cream Light"), x, h, z, turn))
        h += high - SINK
    for lean in (-1, 1):                                      # two ears, so it never looks like a cross
        p.add(pipe([spot(x, h - 0.4, z), spot(x + 2.6 * lean, h + 3.2, z + 1.2 * lean)], 0.4, "Ink", 6))


def build(m):
    parts = m.map.build(m)
    m.map.letter(parts["bakery"], "A", (-68, 9.5, -76), "south")
    m.map.letter(parts["cold_hall"], "B", (88, 8, -80), "south")
    for make in (ferry, nets, quay, bakery, steps, laundry, alley, cold_hall, post_office):
        make(m.part(f"landmark_{make.__name__}"))


run(MODEL, build)
