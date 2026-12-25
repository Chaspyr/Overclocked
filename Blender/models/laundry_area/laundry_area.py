"""laundry_area: Laundry and the Alley of Boardwalk, put together from the finished pieces. Writes laundry_area.json."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.area import Area, Seen, plan_of  # noqa: E402

W, R, C = "harbor_walls_sage_", "harbor_walls_teal_", "harbor_walls_cream_"
G, GC = "harbor_ground_laundry_", "harbor_ground_cool_"
H, D = "harbor_details_", "laundry_details_"

rect = {a["id"]: a["rect"] for a in plan_of().areas}
(YX0, YZ0, YX1, YZ1), (LX0, LZ0, LX1, LZ1) = rect["laundry"], rect["laundry_link"]
(SX0, _, SX1, _), (TX0, TZ0, TX1, TZ1), (NX0, NZ0, NX1, _) = rect["alley_s"], rect["alley_turn"], rect["alley_n"]
FERRY = rect["laundry_road_n"]
assert (YX0, YZ0, YX1, YZ1, LX0, LZ0, LX1, LZ1) == (56, 44, 96, 84, 14, 48, 56, 58), "the plan of Laundry changed: lay everything again"
assert (SX0, SX1, TX0, TZ0, TX1, TZ1, NX0, NZ0, NX1) == (84, 96, 66, -7, 96, 4, 66, -36, 78), "the plan of the Alley changed: lay everything again"
assert (FERRY[0], FERRY[1], FERRY[2]) == (56, 84, 68)

AREA = Area(
    name="laundry_area",
    group=("laundry", "alley"),
    replaces=("laundry", "landmark_laundry", "cover_washing_machines", "alley", "landmark_alley", "cover_laundry_cart"),
    models=("harbor_walls_sage", "harbor_walls_teal", "harbor_walls_cream", "harbor_ground_laundry", "harbor_ground_cool", "laundry_line", "alley_doors",
            "laundry_cover", "laundry_details", "harbor_details", "laundry_rest"),
    overhead=("laundry_line", "alley_doors", H + "cable", H + "sign", H + "vent", H + "plant_box", D + "drying_floppy"),
    free=("laundry_rest", R + "ridge"),
    openings=("B1",),
    passages=(dict(id="Ferry", name="Ferry to Laundry", line=[FERRY[0], YZ1, FERRY[2], YZ1]), dict(id="Street-W", name="Steps to the street", line=[LX0, LZ0, LX0, LZ1]),
              dict(id="Street-E", name="The street into the yard", line=[YX0, LZ0, YX0, LZ1]), dict(id="Alley", name="Laundry to the Alley", line=[SX0, YZ0, SX1, YZ0])),
    sight_to=(("one point in this area and one in the finished Cold Hall", (), ("cold_hall",)),
              ("one point in this area and one in the finished Steps", (), ("steps", "steps_turn", "steps_n"))),
    legs={"laundry_line": (3, 18.1)},
    most=80000,
    meshes=45,
    plain=((96, 111, 128, 112), (127, -64, 128, 112)),                          # as in laundry_rest
    neighbors=("nets_area", "basin_area", "cold_hall_area"),
    still=(("fan_windmill", (0, -4, -4)),),
    unchanged="uploaded.json",
    far=150,
    views=(("FROM THE SOUTHWEST", (-0.6, 0.75, 0.55)), ("FROM THE NORTHEAST", (0.6, 0.75, -0.55)),
           ("FROM THE NORTHWEST", (-0.55, 0.8, -0.6)), ("FROM THE SOUTHEAST, with the sun", (0.6, 0.65, 0.6))),
    notes=[
        "The order matters: use this list together with the new `nets_area.json`, without the four thin pieces at x 14. With the old list those would lie inside the finished corners.",
        "The two sides of the opening to Ferry belong to Ferry, which stays plain. The Cream Light uprights stand on the side of this area.",
        "The turn of the Alley is not among the measured openings, because its walls have a plinth, a band and a guard at the foot of each outer corner. The collision boxes keep it at exactly 11.",
        "The street uses `harbor_ground_cool_tile_a` of the Cold Hall between the two new `gate` pieces, so its floor needs no mesh of its own.",
        "Pieces that need no collision: `laundry_line`, `alley_doors`, `laundry_details`, everything of `harbor_details` and `quay_details`, the roof ridges and `laundry_rest`. The collision list of `boardwalk_blocks` stays as it is.",
        "The floppy disk hangs west of the middle of the north wall. Further east the washing machines hide it from the opening to Ferry.",
    ],
    known_problems=[
        "From the yard you only see the top of the doors, and only along the south side and the east side. The roofs of 16 hide the rest: the place and the height are those of the block version.",
        "From the street nobody sees the doors. The washing line does the work there.",
        "In the sun the gray floor is about as light as the Sage walls. The color and the Sage Dark border separate them. In the shade it is a step darker.",
    ])
plan, put = AREA.plan, AREA.put
TOP, ROOF = 12, plan.roof


def row(start, end, sizes, wall, facing):
    """Walls with their roof edge along a side, that must fit exactly between two places. wall: the line of the floor.
    0 is an end, 1 wide and as high as wall and roof edge together."""
    way = 1 if end > start else -1
    deep = {"north": 0.5, "west": 0.5, "south": -0.5, "east": -0.5}[facing]     # the walls stand in the building
    t = start
    for w in sizes:
        def one(piece, at, h):
            x, z = (at, wall + deep) if facing in ("north", "south") else (wall + deep, at)
            put(piece, x, h, z, facing)
        if w == 0:
            one(W + "end", t + way / 2, 0)
        else:
            one(f"{W}wall_{w}", t + way * w / 2, 0)
            for k in range(2 if w == 16 else 1):
                r = min(w, 8)
                one(f"{R}roof_{r}", t + way * (r / 2 + 8 * k), TOP)
        t += way * (w or 1)
    assert t == end, f"the walls from {start} to {end} end at {t}: choose other sizes"


def corner(kind, x, z, turn):
    """x, z: where the two lines of the floor meet. turn: 0 when the building of an outer corner lies southeast, or the floor of an inner one northeast."""
    leg = 1.5 if kind == "out" else 0
    dx, dz = {0: (1, 1), 90: (1, -1), 180: (-1, -1), 270: (-1, 1)}[turn]
    put(f"{W}corner_{kind}", x + dx * leg, 0, z + dz * leg, rotation=(0, turn, 0))
    put(f"{R}roof_{kind}", x + dx * leg, TOP, z + dz * leg, rotation=(0, turn, 0))


LOWER = -0.01                                                                   # for a front that lies inside another piece, so their tops are not in one plane


def post(x, z, facing, h=0, kit=W):
    """An upright on the square around x, z. Its sides are flat, so an opening keeps its width when they look into it."""
    put(kit + "upright", x, h, z, facing)


# --- beside Steps: Cream to the west, and behind the uprights the Sage of the street begins ---
put(C + "end", LX0 + 0.5, 0, LZ0 - 1.5, "west")
post(LX0 + 0.5, LZ0 - 0.5, "west", kit=C)
post(LX0 + 0.5, LZ1 + 0.5, "west", kit=C)
put(C + "end", LX0 + 0.5, LOWER, LZ1 + 1.5, "west")                             # its front lies inside the last end of Steps

# --- the street ---
row(LX0 + 1, LX1 - 1, (0, 16, 0, 4, 0, 16, 0), LZ0, "south")
row(LX0 + 1, LX1 - 1, (0, 16, 0, 4, 0, 16, 0), LZ1, "north")

# --- the yard ---
post(YX0 - 0.5, LZ0 - 0.5, "east")
post(YX0 - 0.5, LZ1 + 0.5, "east")
row(LZ0 - 1, YZ0 + 1, (0, 0), YX0, "east")
corner("in", YX0, YZ0, 270)
row(YX0 + 1, SX0 - 1, (8, 0, 16, 0), YZ0, "south")
post(SX0 - 0.5, YZ0 - 0.5, "south")                                             # into the Alley
post(SX1 + 0.5, YZ0 - 0.5, "south", LOWER)                                      # its front lies inside the next wall
row(YZ0, YZ1 - 1, (16, 0, 16, 0, 4, 0), YX1, "west")
corner("in", YX1, YZ1, 90)
row(YX1 - 1, FERRY[2] + 1, (16, 0, 8, 0), YZ1, "north")
post(FERRY[2] + 0.5, YZ1 + 0.5, "north")                                        # to the Ferry
post(YX0 - 0.5, YZ1 - 0.5, "north", LOWER)
row(YZ1 - 1, LZ1 + 1, (8, 16), YX0, "east")

# --- the Alley ---
row(YZ0 - 1, TZ0 + 1, (8, 16, 0, 8, 16), SX1, "west")
row(YZ0 - 1, TZ1 + 3, (0, 8, 0, 16, 0, 8, 0), SX0, "east")
corner("out", SX0, TZ1, 270)
row(SX0 - 3, TX0 + 1, (0, 8, 4, 0), TZ1, "north")
corner("in", TX0, TZ1, 0)
corner("in", TX1, TZ0, 180)
row(TX1 - 1, NX1 + 3, (0, 8, 4, 0), TZ0, "south")
corner("out", NX1, TZ0, 90)
row(TZ0 - 3, NZ0 + 1, (8, 0, 16), NX1, "west")
row(TZ1 - 1, NZ0 + 1, (0, 16, 4, 16, 0), NX0, "east")
post(NX0 - 0.5, NZ0 + 0.5, "south", LOWER)                                      # B1. The Cold Hall has the other one
put("laundry_rest", 0, 0, 0)

# --- the floor of the yard: 3 x 4 slabs between borders of 2 ---
YARD = ("aAa", "AbA", "aAB", "AaA")                                             # rows from north to south. Capital: turned by 180 degrees
for j, line in enumerate(YARD):
    for i, kind in enumerate(line):
        put(f"{G}yard_{kind.lower()}", YX0 + 8 + 12 * i, 0, YZ0 + 6.5 + 9 * j, "north" if kind.islower() else "south")
for k in (0, 1):
    put(G + "border_18", YX0 + 11 + 18 * k, 0, YZ0 + 1, "south")
    put(G + "border_18", YX0 + 11 + 18 * k, 0, YZ1 - 1, "north")
    put(G + "border_18", YX0 + 1, 0, YZ0 + 11 + 18 * k, "east")
    put(G + "border_18", YX1 - 1, 0, YZ0 + 11 + 18 * k, "west")
for x, z, turn in ((YX0 + 1, YZ0 + 1, 0), (YX1 - 1, YZ0 + 1, 270), (YX1 - 1, YZ1 - 1, 180), (YX0 + 1, YZ1 - 1, 90)):
    put(G + "border_corner", x, 0, z, rotation=(0, turn, 0))

# --- the floor of the street ---
MID = (LZ0 + LZ1) / 2
put(G + "gate", LX0 + 2.25, 0, MID)
put(G + "gate", LX1 - 2.25, 0, MID, "south")
for k in range(3):
    put(GC + "tile_a", LX0 + 10 + 11 * k, 0, MID, "south" if k == 1 else "north")

# --- the floor of the Alley. No border crosses the path ---
SM, NM, TM = (SX0 + SX1) / 2, (NX0 + NX1) / 2, (TZ0 + TZ1) / 2
for k in range(4):
    put(G + "alley_10", SM, 0, TZ1 + 5 + 10 * k, "south" if k % 2 else "north")
put(G + "alley_turn", SM, 0, TM)
put(G + "alley_6", (NX1 + SX0) / 2, 0, TM)
put(G + "alley_turn", NM, 0, TM, "south")
for k in range(2):
    put(G + "alley_10", NM, 0, TZ0 - 5 - 10 * k, "north" if k % 2 else "south")
put(G + "alley_9", NM, 0, NZ0 + 4.5)

# --- cover and landmarks ---
place = {n: ((a + c) / 2, (b + d) / 2) for n, (a, b, c, d), _, _ in plan.cover}
for piece, box in (("washing_machines", "cover_washing_machines"), ("laundry_cart", "cover_laundry_cart")):
    put(f"laundry_cover_{piece}", place[box][0], 0, place[box][1])
put("laundry_line", 61, ROOF, 52.3)
put("alley_doors", 78, ROOF, 9.5)

# --- on the roofs ---
CABLES = (39.5,)                                                                 # over the south of the Alley, between two ridges. A second one at z 31 hangs across the doors for players in the yard
for z in CABLES:
    put(R + "ridge", SM - 9.5, ROOF, z, "west")
    put(R + "ridge", SM + 9.5, ROOF, z, "west")
    put(H + "cable", SM, ROOF + 1.6, z)
for x, z, facing in ((30, 37, "north"), (60, 27, "west"), (27, 64, "north"), (46, 72, "west"), (105, 54, "west"), (105, 70, "west"), (105, 12, "west"), (104, -6, "west"),
                     (84, -20, "west"), (82, 92, "north")):
    put(R + "ridge", x, ROOF, z, facing)

# --- details: on walls, above 8 ---
put(D + "drying_floppy", 61, 9.3, YZ0, "south")                                 # the joke. Further east the machines hide it from the Ferry
put(H + "sign", YX1, 11.6, 69, "west")
put(H + "sign", NX1, 11.6, -14, "west")
put(H + "sign", LX0 + 21, 11.6, LZ0, "south")
put(H + "vent", YX0, 9.4, 79, "east")
put(H + "vent", SX1, 9.4, 14, "west")
put(H + "vent", 74, 9.4, YZ1, "north")
put(H + "plant_box", YX1, 8.6, 80, "west")
put(H + "plant_box", SX0, 8.6, 12, "east")
put(H + "plant_box", LX0 + 21, 8.6, LZ1, "north")

# --- pictures ---
AREA.seen = [
    Seen("From the barrier of Ferry into the yard", (62, 87), (78, 58), gray=True),
    Seen("From Steps into the street", (6, 53.5), (40, 53), gray=True),
    Seen("The street, looking east", (18, 54), (60, 53), gray=True),
    Seen("The street, looking west", (52, 52), (14, 53), gray=True),
    Seen("From the yard into the Alley", (86, 60), (90, 20), gray=True),
    Seen("The first corner of the Alley, looking west", (92, 0), (66, -2), gray=True),
    Seen("The first corner, looking back south", (89, -3), (90, 44), gray=True),
    Seen("The second corner, looking north", (71, 0), (72, -36), gray=True),
    Seen("The second corner, looking back east", (70, -2), (96, -1), gray=True),
    Seen("From the Cold Hall through B1", (71, -42.5), (72.5, 0), gray=True),
    Seen("From the Alley to B1", (72, -10), (72, -40), gray=True),
    Seen("The yard, from the southeast corner", (93, 81), (62, 52), gray=True),
    Seen("Beside Steps, north side", (4, 54), (14, 47), sheet="walls", look=7),
    Seen("Beside Steps, south side", (4, 52), (14, 60), sheet="walls", look=7),
    Seen("The same corner, from the street", (24, 50), (13, 59), sheet="walls", look=7),
    Seen("B1, west side, from the Alley", (75, -28), (65, -37), sheet="walls", look=7),
    Seen("B1, east side, from the Alley", (69, -28), (79, -37), sheet="walls", look=7),
    Seen("The thin wall between the Alley and the Drain, from the Drain", (55, -30), (64, -18), sheet="walls", look=10),
    Seen("Ferry, west side of the opening", (66, 76), (55, 85), sheet="walls", look=7),
    Seen("Ferry, east side of the opening", (60, 92), (69, 84), sheet="walls", look=7),
    Seen("The east wall of the yard and the Alley", (70, 48), (96, 42), sheet="walls", look=8),
    Seen("The floppy disk, from the opening to Ferry", (62, 84), (61, 44), sheet="walls", look=9, fov=45),
    Seen("The floppy disk, from below", (64, 58), (61, 44), sheet="walls", look=10, fov=45),
    Seen("Where an orb will float, x 90, z 8", (92.5, 23), (89.5, 6), sheet="walls", look=2),
]
PAIR = lambda x, z, dx, dz=0: {"surge": (x - dx, z - dz), "haze": (x + dx, z + dz)}
LONG = (
    ("East wall, from Steps, 111 studs", (-15.75, 60.25), (95, 48.3), 0, 1.5),
    ("North wall of the turn, from the yard", (84, 83.25), (91.5, -6), 1.5, 0),
    ("South wall of the yard, from the turn", (94.75, -6.25), (87, 83), 1.5, 0),
    ("South wall of the turn, from the Cold Hall", (85.75, -79.25), (68.8, 3), 1.2, 0),
)
for label, eye, (x, z), dx, dz in LONG:
    AREA.seen += [Seen(f"{label}, {how}", eye, (x, z), PAIR(x, z, dx, dz), "long", fov=fov) for fov, how in ((70, "normal view"), (20, "through the scope"))]
AREA.seen += [
    Seen("North wall of the yard, sun", (66, 58), (68, 45), PAIR(68, 45, 1.6), "agents", fov=50),
    Seen("South wall of the yard, shade", (88, 70), (86, 83), PAIR(86, 83, 1.6), "agents", fov=50),
    Seen("West wall of the yard, sun", (69, 70), (57, 70), PAIR(57, 70, 0, 1.6), "agents", fov=50),
    Seen("East wall of the yard, shade", (83, 56), (95, 56), PAIR(95, 56, 0, 1.6), "agents", fov=50),
    Seen("North wall of the street, sun", (24, 57), (34, 49), PAIR(34, 49, 1.6), "agents", fov=50),
    Seen("South wall of the street, shade", (24, 49), (34, 57), PAIR(34, 57, 1.6), "agents", fov=50),
    Seen("West wall of the Alley, sun", (94, 34), (85, 38), PAIR(85, 38, 0, 1.6), "agents", fov=60),
    Seen("East wall of the Alley, shade", (85, 34), (95, 28), PAIR(95, 28, 0, 1.6), "agents", fov=60),
    Seen("North wall of the turn", (90, 10), (88, -6), PAIR(88, -6, 1.6), "agents", fov=45),
    Seen("South wall of the turn, shade", (72, -12), (74, 3), PAIR(74, 3, 1.6), "agents", fov=45),
    Seen("West wall of the northern Alley, sun", (77, -10), (67, -16), PAIR(67, -16, 0, 1.6), "agents", fov=55),
    Seen("East wall of the northern Alley, shade", (67, -14), (77, -20), PAIR(77, -20, 0, 1.6), "agents", fov=55),
    Seen("Machines, from the south, sun", (75, 82), (75, 67), PAIR(75, 67.2, 2), "agents", fov=45),
    Seen("Machines, from the north, shade", (75, 45), (75, 59), PAIR(75, 58.8, 2), "agents", fov=45),
    Seen("Machines, from the east, sun", (95, 63), (81, 63), PAIR(81.2, 63, 0, 1.6), "agents", fov=45),
    Seen("Machines, from the west, shade", (57, 63), (69, 63), PAIR(68.8, 63, 0, 1.6), "agents", fov=45),
    Seen("Machines, past the northwest edge", (60, 46), (70, 60), {"surge": (68.8, 64)}, "agents", fov=45),
    Seen("Cart, from the north", (90, 6), (87, 18), PAIR(86.5, 18, 1.5), "agents", fov=55),
    Seen("Cart, from the south", (91, 40), (87, 26), PAIR(86.5, 26, 1.5), "agents", fov=50),
    Seen("Behind the cart, crouching, from the south", (91, 42), (86, 18), {"haze": (86, 17.5), "surge": (90, 17.5)}, "agents", fov=40, crouch=("haze", "surge")),
]
LINE = (("the yard, southeast corner", (93, 81), 50), ("the yard, beside the machines", (66, 72), 60), ("the street, west end", (18, 54), 40), ("the street, east end", (42, 54), 75),
        ("the barrier of Ferry", (62, 86), 50), ("the road of Ferry", (60, 100), 40))
DOORS = (("the southwest corner of the yard", (58, 82.5), 30), ("the yard, in front of the Alley", (94, 56), 40), ("the southern Alley", (94, 38), 50), ("the turn of the Alley", (93, -5), 70),
         ("the northern Alley", (71, -22), 45), ("the Cold Hall, through B1", (68, -56), 25))
for piece, what, at, look, places in (("laundry_line", "line", (59, 46), 24, LINE), ("alley_doors", "doors", (78, 9.5), 25, DOORS)):
    AREA.seen += [Seen(f"The {what}, from {where}, outline", eye, at, sheet=f"{what}_outline", look=look, fov=fov, outline=piece) for where, eye, fov in places]
    AREA.seen += [Seen(f"The {what}, from {where}", eye, at, sheet=what, look=look, fov=fov) for where, eye, fov in places]
if __name__ == "__main__":
    AREA.run(__file__)
