"""nets_area: Nets and Steps of Boardwalk, put together from the finished pieces. Writes nets_area.json."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.area import Area, Seen, plan_of  # noqa: E402

S, R, C, N = "harbor_walls_sand_", "harbor_walls_", "harbor_walls_cream_", "harbor_walls_nets_"
GS, G, GN = "harbor_ground_sand_", "harbor_ground_", "harbor_ground_nets_"
H, Q, D = "harbor_details_", "quay_details_", "nets_details_"

rect = {a["id"]: a["rect"] for a in plan_of().areas}
M1 = next(o["line"] for o in plan_of().data["openings"] if o["id"] == "M1")
(NX0, NZ0, NX1, NZ1), (GX0, _, _, GZ1), (LX0, LZ0, LX1, LZ1) = rect["nets"], rect["nets_gate"], rect["nets_link"]
(SX0, SZ0, SX1, SZ1), (_, _, UX1, TZ1), (UX0, UZ0, _, _) = rect["steps"], rect["steps_turn"], rect["steps_n"]
FERRY, LAUNDRY = rect["nets_road_n"], rect["laundry_link"]
assert (NX0, NZ0, NX1, NZ1, GX0, GZ1, LX0, LZ0, LX1, LZ1) == (-94, 42, -60, 84, -98, 52, -60, 64, -16, 74), "the plan of Nets changed: lay everything again"
assert (SX0, SZ0, SX1, SZ1, UX1, TZ1, UX0, UZ0) == (-16, 48, -4, 88, 14, 60, 2, 24), "the plan of Steps changed: lay everything again"
assert (FERRY[0], FERRY[2], LAUNDRY[1], LAUNDRY[3]) == (-72, -60, 48, 58) and M1 == [UX0, UZ0, UX1, UZ0]

FAULT = "the fold above the cab window of `nets_crane`, see the known problems."

AREA = Area(
    name="nets_area",
    group=("nets", "steps"),
    replaces=("nets", "landmark_nets", "cover_cable_spools", "steps", "landmark_steps"),
    models=("harbor_walls_sand", "harbor_walls", "harbor_walls_cream", "harbor_walls_nets", "harbor_ground_sand", "harbor_ground", "harbor_ground_nets",
            "nets_crane", "steps_clock", "nets_cover", "nets_details", "quay_details", "harbor_details", "nets_rest"),
    overhead=("nets_crane", "steps_clock", H + "cable", H + "sign", H + "plant_box", Q + "net", D + "prize_plug"),
    free=("nets_rest", R + "ridge"),
    openings=("M1",),
    passages=(dict(id="Quay", name="Quay to Nets", line=[GX0, NZ0, GX0, GZ1]), dict(id="Ferry-W", name="Ferry to Nets", line=[FERRY[0], NZ1, FERRY[2], NZ1]),
              dict(id="Street-W", name="Nets to the street", line=[NX1, LZ0, NX1, LZ1]), dict(id="Street-E", name="The street into Steps", line=[SX0, LZ0, SX0, LZ1]),
              dict(id="Ferry-E", name="Ferry to Steps", line=[SX0, SZ1, SX1, SZ1]), dict(id="Laundry", name="Laundry to Steps", line=[UX1, LAUNDRY[1], UX1, LAUNDRY[3]])),
    sight_to=(("one point in this area and one in the finished Quay or the Bakery behind it", (), ("quay", "bakery")),
              ("one point in Steps and one in the square or the basin", ("steps", "steps_turn", "steps_n"), ("square", "basin"))),
    legs={"steps_clock": (2, 17.9)},
    most=100000,
    meshes=45,
    plain=((-112, 64, -111, 112), (-112, 111, -60, 112), (14, 60, 15, 61)),     # as in nets_rest
    neighbors=("bakery_area", "basin_area", "quay_area", "laundry_area", "ferry_area"),
    still=(("fan_windmill", (0, -4, -4)),),
    unchanged="uploaded.json",
    far=150,
    views=(("FROM THE SOUTHWEST", (-0.55, 0.75, 0.6)), ("FROM THE NORTHEAST", (0.55, 0.75, -0.6)),
           ("FROM THE SOUTH, higher", (0, 0.95, 0.4)), ("FROM THE SOUTHEAST, with the sun", (0.6, 0.65, 0.6))),
    notes=[
        "The north side of the passage to the Quay partly belongs to a neighbor that stays. `harbor_walls_nets_face_3` lies on it, at most 0.25 thick.",
        "Changed for request 013: the four thin pieces on the plain walls of Laundry are gone, two `harbor_walls_nets_face_end` and two `harbor_walls_cream_face_upright`. The finished walls there belong to `laundry_area`.",
        "Changed for request 014: `harbor_walls_nets_face_corner` on the plain corner of Ferry is gone. The finished walls there, at x -17 to -16 and z 86 to 88, belong to `ferry_area`. Nothing else in `nets_area.json` changed, so use it together with the new `ferry_area.json`.",
        "Some posts stand 0.01 lower than the others: their hidden front lies inside the next piece, and otherwise two tops would lie in one plane.",
        "Every roof edge of 16 is made of two of 8. That saves a different mesh per color.",
        "Pieces that need no collision: `nets_crane`, `steps_clock`, everything of `nets_details`, `quay_details` and `harbor_details`, `harbor_walls_ridge` and `nets_rest`. The collision list of `boardwalk_blocks` stays as it is.",
        "The windmill is not in `nets_area.json`. In the pictures and checks it stands at 0, -4, -4.",
    ],
    known_faults=(dict(piece="nets_crane", low=(-3.70, 0.12, 7.21), high=(-2.59, 0.97, 7.32), behind=0.3, what=FAULT),),
    known_problems=[
        "A small fault in the uploaded `nets_crane`, that stays. The frame of the cab window is also cut into the two narrow slanted edges above and below the window, and folds over itself there. "
        "In the space of the model (Blender axes) the upper place runs from -3.64, 0.14, 7.24 to -2.62, 0.95, 7.30: 1.3 long and 0.1 high. The lower one runs from -3.68, 0.16, 5.85 to -2.55, 0.97, 6.04. "
        "Add 16 for the height above the street. Seen from 264 places on the floor of the area and its neighbors, another surface of the crane always lies behind it, so nobody looks through the crane. "
        "The check makes an exception for the upper place only, because only that one turned up in it. The lower one still counts as an error if it ever does. "
        "The corrected line for `nets_crane.py`, tested on a copy but not applied: "
        "`cab.panel(lambda c, n: (n.x > 0.99 or abs(n.x - 0.765) < 0.02) and abs(n.y) < 0.01 and abs(c.y + 2.15) < 0.01, 0.16, 0.08, \"Gunmetal\", \"Gunmetal\")`. "
        "It only takes the window itself and the slope under it. The copy passed all checks with 3,560 triangles instead of 3,592, without a fold.",
        "From the middle of the Quay you only see the top half of the crane. A roof ridge of the finished Quay, at -104, 16, 57, hides the rest. It is not essential: without it the whole boom and the spool would show.",
        "You see the clock from the bend, the way into the square and the square itself. In the long part of Steps it only shows from the northwest, above the roofs.",
        "The flat border of the floor of Steps runs across the openings to the street and to Laundry. It lies level with the floor.",
    ])
plan, put = AREA.plan, AREA.put
TOP, ROOF = 12, plan.roof
STYLE = {"nets": (S, R), "steps": (C, C)}                                       # walls and roof edges


def row(start, end, sizes, wall, facing, style):
    """Walls with their roof edge along a side, that must fit exactly between two places. wall: the line of the floor.
    0 is an end, 1 wide and as high as wall and roof edge together."""
    walls, roofs = STYLE[style]
    way = 1 if end > start else -1
    deep = {"north": 0.5, "west": 0.5, "south": -0.5, "east": -0.5}[facing]     # the walls stand in the building
    t = start
    for w in sizes:
        def one(piece, at, h):
            x, z = (at, wall + deep) if facing in ("north", "south") else (wall + deep, at)
            put(piece, x, h, z, facing)
        if w == 0:
            one(walls + "end", t + way / 2, 0)
        else:
            one(f"{walls}wall_{w}", t + way * w / 2, 0)
            for k in range(2 if w == 16 else 1):
                r = min(w, 8)
                one((N if roofs == C and r == 4 else roofs) + f"roof_{r}", t + way * (r / 2 + 8 * k), TOP)
        t += way * (w or 1)
    assert t == end, f"the walls from {start} to {end} end at {t}: choose other sizes"


def corner(kind, x, z, turn, style):
    """x, z: where the two lines of the floor meet. turn: 0 when the building of an outer corner lies southeast, or the floor of an inner one northeast."""
    walls, roofs = STYLE[style]
    leg = 1.5 if kind == "out" else 0
    dx, dz = {0: (1, 1), 90: (1, -1), 180: (-1, -1), 270: (-1, 1)}[turn]
    put(f"{walls}corner_{kind}", x + dx * leg, 0, z + dz * leg, rotation=(0, turn, 0))
    put(f"{roofs}roof_{kind}", x + dx * leg, TOP, z + dz * leg, rotation=(0, turn, 0))


LOWER = -0.01                                                                   # for a front that lies inside another piece, so their tops are not in one plane


def post(x, z, facing, h=0):
    """An upright on the square around x, z. Its sides are flat, so an opening keeps its width when they look into it."""
    put(C + "upright", x, h, z, facing)


# --- the walls of Nets ---
put(N + "face_3", GX0 + 2.5, 0, NZ0, "south")                                   # on the plain wall in quay_rest, between the upright of the Quay and our wall
row(NX0, NX1 - 1, (0, 16, 8, 8), NZ0, "south", "nets")
corner("in", NX1, NZ0, 180, "nets")
row(NZ0 + 1, LZ0 - 1, (8, 4, 8), NX1, "west", "nets")
post(NX1 + 0.5, LZ0 - 0.5, "west")
post(NX1 + 0.5, LZ1 + 0.5, "west")
row(LZ1 + 1, NZ1 - 1, (8,), NX1, "west", "nets")
post(NX1 + 0.5, NZ1 - 0.5, "north", LOWER)                                      # its front lies inside our wall_8, not in one plane with the wall of Ferry
post(FERRY[0] - 0.5, NZ1 + 0.5, "north")
row(FERRY[0] - 1, NX0 + 1, (8, 4, 8), NZ1, "north", "nets")
corner("in", NX0, NZ1, 0, "nets")
row(NZ1 - 1, GZ1 + 3, (0, 8, 0, 8, 0, 8, 0), NX0, "east", "nets")
corner("out", NX0, GZ1, 270, "nets")
put(S + "end", GX0 + 0.5, LOWER, GZ1 + 0.5, "east")                                 # beside the upright of the Quay, with a flat side to the passage

# --- the street ---
row(NX1 + 1, SX0 - 1, (16, 0, 8, 0, 16), LZ0, "south", "nets")
row(NX1 + 1, SX0 - 1, (16, 0, 8, 0, 16), LZ1, "north", "nets")
post(SX0 - 0.5, LZ0 - 0.5, "east")                                              # here Sand becomes Cream
post(SX0 - 0.5, LZ1 + 0.5, "east")

# --- the walls of Steps ---
row(LZ0 - 1, SZ0 + 1, (0, 4, 8, 0), SX0, "east", "steps")
corner("in", SX0, SZ0, 270, "steps")
row(SX0 + 1, UX0 - 3, (0, 8, 4, 0), SZ0, "south", "steps")
corner("out", UX0, SZ0, 180, "steps")
row(SZ0 - 3, UZ0 + 1, (8, 4, 8), UX0, "east", "steps")
post(UX0 - 0.5, UZ0 + 0.5, "south", LOWER)                                             # M1, behind the thin uprights of the Basin
post(UX1 + 0.5, UZ0 + 0.5, "south", LOWER)
row(UZ0 + 1, LAUNDRY[1] - 2, (4, 8, 0, 8), UX1, "west", "steps")
# from z 46 to 48 and from 58 to 60 the walls belong to laundry_area
row(UX1, SX1 + 3, (0, 4, 0, 8, 0), TZ1, "north", "steps")
corner("out", SX1, TZ1, 0, "steps")
row(TZ1 + 3, SZ1 - 1, (0, 8, 0, 4, 0, 8, 0), SX1, "west", "steps")
post(SX1 + 0.5, SZ1 - 0.5, "south")
row(LZ1 + 1, SZ1 - 2, (0, 4, 0, 4, 0), SX0, "east", "steps")
# from z 86 to 88 the west wall belongs to ferry_area
put("nets_rest", 0, 0, 0)

# --- the floor of Nets: 3 x 4 slabs between borders of 2 ---
YARD = ("abA", "AaA", "BAa", "aAa")                                             # rows from north to south. Capital: turned by 180 degrees
for j, line in enumerate(YARD):
    for i, kind in enumerate(line):
        put(f"{GN}yard_{kind.lower()}", NX0 + 7 + 10 * i, 0, NZ0 + 6.75 + 9.5 * j, "north" if kind.islower() else "south")
for i in range(3):
    put(GS + "border_10", NX0 + 7 + 10 * i, 0, NZ0 + 1, "south")
    put(GS + "border_10", NX0 + 7 + 10 * i, 0, NZ1 - 1, "north")
for k in (0, 1):
    put(GN + "border_19", NX0 + 1, 0, NZ0 + 11.5 + 19 * k, "east")
    put(GN + "border_19", NX1 - 1, 0, NZ0 + 11.5 + 19 * k, "west")
for x, z, turn in ((NX0 + 1, NZ0 + 1, 0), (NX1 - 1, NZ0 + 1, 270), (NX1 - 1, NZ1 - 1, 180), (NX0 + 1, NZ1 - 1, 90)):
    put(G + "border_corner", x, 0, z, rotation=(0, turn, 0))
put(GN + "gate_4", GX0 + 2, 0, (NZ0 + GZ1) / 2, "east")                         # the passage to the Quay

# --- the floor of the street ---
MID = (LZ0 + LZ1) / 2
for k, kind in enumerate("aAaA"):
    put(f"{GN}yard_a", LX0 + 4.75 + 9.5 * k, 0, MID, "east" if kind == "a" else "west")
put(GN + "gate_4", LX1 - 4, 0, MID, "west")
put(GS + "border_10", LX1 - 1, 0, MID, "west")

# --- the floor of Steps: 12 wide, with a corner tile of 20 long at both ends of the bend, so no border crosses the path ---
X, Y = (SX0 + SX1) / 2, (UX0 + UX1) / 2
put(GN + "steps_turn", X, 0, SZ0 + 10)
put(GN + "steps_a", X, 0, SZ0 + 25)
put(GN + "steps_a", X, 0, SZ0 + 35, "south")
put(GN + "steps_6", (SX1 + UX0) / 2, 0, (SZ0 + TZ1) / 2, "west")
put(GN + "steps_turn", Y, 0, TZ1 - 10, "south")
put(GN + "steps_a", Y, 0, TZ1 - 25)
put(GN + "steps_6", Y, 0, UZ0 + 3)
# --- cover and landmarks ---
x0, z0, x1, z1 = next(r for n, r, _, _ in plan.cover if n == "cover_cable_spools")
put("nets_cover", (x0 + x1) / 2, 0, (z0 + z1) / 2)
put("nets_crane", -103.25, ROOF, 74.75)
put("steps_clock", (UX0 + UX1) / 2, ROOF, 36)

# --- on the roofs ---
CABLES = (-51, -37)                                                             # over the street, each between two ridges
for x in CABLES:
    put(R + "ridge", x, ROOF, MID - 9.5)
    put(R + "ridge", x, ROOF, MID + 9.5)
    put(H + "cable", x, ROOF + 1.6, MID, "west")
for x, z, facing in ((-80, 33, "north"), (-67, 34, "west"), (-51, 48, "west"), (-26, 52, "north"), (-84, 92, "north"), (-27, 80, "north"), (6, 72, "west"), (-10, 40, "north")):
    put(R + "ridge", x, ROOF, z, facing)

# --- details: on walls, above 8 ---
put(D + "prize_plug", -73, 9.2, NZ0, "south")                                   # the joke
put(Q + "net", NX1, 8.5, 47, "west")
put(Q + "net", NX0, 8.5, 78, "east")
put(Q + "net", -89, 8.5, NZ1, "north")
put(H + "sign", NX1, 11.6, 53, "west")
put(H + "sign", NX0, 11.6, 73.5, "east")
put(H + "sign", SX1, 11.6, 77.5, "west")
put(H + "plant_box", -77, 8.6, NZ1, "north")
put(H + "plant_box", SX0, 8.6, 54, "east")
put(H + "plant_box", UX1, 8.6, 33, "west")
put(H + "plant_box", SX1, 8.6, 82, "west")

# --- pictures ---
AREA.seen = [
    Seen("From the barrier of Ferry into Nets", (-65, 86), (-80, 58), gray=True),
    Seen("From the barrier of Ferry into Steps", (-10, 91), (-10, 60), gray=True),
    Seen("From the Quay into the passage", (-108, 40), (-90, 50), gray=True),
    Seen("From Nets to the passage and the Quay", (-70, 58), (-97, 47), gray=True),
    Seen("From Nets into the street", (-76, 72), (-50, 69), gray=True),
    Seen("The street, looking east", (-56, 70), (-20, 69), gray=True),
    Seen("The street, looking west", (-20, 68), (-60, 69), gray=True),
    Seen("From Steps to Laundry", (-10, 58), (14, 52.5), gray=True),
    Seen("From Laundry into Steps", (24, 53), (0, 54), gray=True),
    Seen("From the bend toward M1", (6, 57), (8.5, 24), gray=True),
    Seen("From the square through M1", (6, 8), (8.5, 45), gray=True),
    Seen("From the long part of Steps to the bend", (-12, 74), (-6, 50)),
    Seen("Up through the arch, to the windmill", (9, 58), (0, -4), sheet="walls", look=22),
    Seen("The prize fish, from the entrance", (-68, 78), (-73, 42), sheet="walls", look=9, fov=45),
    Seen("The prize fish, from below", (-70, 56), (-73, 42), sheet="walls", look=10, fov=50),
    Seen("North side of the passage, on the plain wall of the Quay", (-91, 50.5), (-97, 42), sheet="walls", look=7),
    Seen("The same, up to the roof", (-92, 49), (-96, 42), sheet="walls", look=13),
    Seen("The corner of Ferry, from Steps", (-6, 84), (-16, 88), sheet="walls", look=7),
    Seen("The same corner, from Ferry", (-20, 96), (-16, 88), sheet="walls", look=7),
    Seen("The posts beside Laundry", (4, 52), (14, 47), sheet="walls", look=7),
    Seen("The other side of Laundry", (4, 52), (14, 60), sheet="walls", look=7),
    Seen("Where Sand becomes Cream", (-7, 60), (-16, 66), sheet="walls", look=7),
    Seen("The south wall of Nets", (-80, 48), (-84, 84), sheet="walls", look=7),
    Seen("The west wall of Steps", (0, 57), (-16, 55), sheet="walls", look=8),
]
PAIR = lambda x, z, dx, dz=0: {"surge": (x - dx, z - dz), "haze": (x + dx, z + dz)}
LONG = (                                                                        # the free lines that were found by looking from every place on the floor
    ("South wall of Steps, from the north side of the square", (24.5, -31.25), (5.4, 59.2), 0.9, 0),
    ("West wall of Nets, from Steps", (-4.75, 64.75), (-93, 72), 0, 1.5),
    ("East wall of Steps, from Nets", (-93.25, 74.75), (-4.8, 68), 0, 1.5),
)
for label, eye, (x, z), dx, dz in LONG:
    AREA.seen += [Seen(f"{label}, {how}", eye, (x, z), PAIR(x, z, dx, dz), "long", fov=fov) for fov, how in ((70, "normal view"), (20, "through the scope"))]
M2, GAP = (-13.75, -45.75), (10.2, 59.2)                                       # past the windmill, the gap is one player wide
AREA.seen += [Seen(f"South wall of Steps, from behind M2, 108 studs, {who}, scope", M2, GAP, {who.lower(): GAP}, "long", fov=20) for who in ("Surge", "Haze")]
AREA.seen += [
    Seen("South wall of Steps, from the north of the square, crouching, scope", (24.5, -31.25), (5.4, 59.2), PAIR(5.4, 59.2, 0.9), "long", fov=20, crouch=("surge", "haze"), look=3.4),
    Seen("South wall of the passage, from the railing of the Bakery, scope", (-115.25, -75.25), (-97, 51.2), {"haze": (-97, 51.2)}, "long", fov=20),
    Seen("East wall of the passage, from the square, scope", (-24.25, -31.25), (13, 36), PAIR(13, 36, 0, 1.5), "long", fov=20),
    Seen("West wall of the passage, from the square, scope", (31, -31.25), (3, 36), PAIR(3, 36, 0, 1.5), "long", fov=20),
    Seen("North wall of Nets, from Ferry", (-58, 103), (-74.5, 43), PAIR(-74.5, 43, 1.5), "agents", fov=26),
    Seen("South wall of Nets, from the Quay", (-111, 21), (-76, 83), PAIR(-75.5, 83, 0.9), "agents", fov=22),
    Seen("East wall of Nets, from the Quay", (-111, 40), (-61, 55), PAIR(-61, 55, 0, 1.5), "agents", fov=26),
    Seen("West wall of Nets, from the yard", (-66, 74), (-93, 74), PAIR(-93, 74, 0, 1.6), "agents", fov=40),
    Seen("North wall of the street", (-30, 73), (-42, 65), PAIR(-42, 65, 1.6), "agents", fov=50),
    Seen("South wall of the street", (-30, 65), (-42, 73), PAIR(-42, 73, 1.6), "agents", fov=50),
    Seen("East wall of Steps, from the street", (-40, 69), (-5, 69), PAIR(-5, 69, 0, 1.6), "agents", fov=35),
    Seen("West wall of Steps, from Laundry", (30, 53), (-15, 55), PAIR(-15, 55, 0, 1.6), "agents", fov=30),
    Seen("North wall of Steps, from the long part", (-10, 84), (-8, 49), PAIR(-8, 49, 1.6), "agents", fov=35),
    Seen("South wall of Steps, from M1", (8, 26), (8, 59), PAIR(8, 59, 1.6), "agents", fov=35),
    Seen("Spools, from the south, in the sun", (-78, 82), (-80, 65), PAIR(-80, 65.2, 1.7), "agents", fov=45),
    Seen("Spools, from the north, in the shade", (-82, 43.5), (-80, 55), PAIR(-80, 54.8, 1.7), "agents", fov=60),
    Seen("Spools, from the east", (-62, 61), (-75, 60), PAIR(-74.8, 60, 0, 1.7), "agents", fov=50),
    Seen("Spools, from the passage to the Quay", (-95.5, 45), (-85, 59), PAIR(-85.2, 60, 0, 1.7), "agents", fov=55),
    Seen("Spools, past the southeast edge", (-66, 78), (-76, 64), {"surge": (-74.6, 58)}, "agents", fov=50),
]
CRANE = (("the southeast of Nets", (-66, 80), 40), ("the northeast of Nets", (-68, 50), 40), ("the street", (-24, 69), 22), ("the barrier of Ferry", (-61.5, 86), 40),
         ("the north of the Quay", (-105, -20), 22), ("the middle of the Quay", (-99.5, 26), 38))
CLOCK = (("the bend", (8, 57), 60), ("the bend, west", (1, 57), 50), ("the long part of Steps", (-14.5, 66), 38), ("the square, in line with M1", (10, -20), 28),
         ("the northeast of the square", (26, -24), 28), ("the northwest of the square", (-28, -28), 24))
for piece, what, at, look, places in (("nets_crane", "crane", (-103, 75), 25, CRANE), ("steps_clock", "clock", (8, 36), 25, CLOCK)):
    AREA.seen += [Seen(f"The {what}, from {where}, outline", eye, at, sheet=f"{what}_outline", look=look, fov=fov, outline=piece) for where, eye, fov in places]
    AREA.seen += [Seen(f"The {what}, from {where}", eye, at, sheet=what, look=look, fov=fov) for where, eye, fov in places]
if __name__ == "__main__":
    AREA.run(__file__)