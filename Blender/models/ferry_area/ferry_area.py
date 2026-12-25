"""ferry_area: Ferry and its two streets of Boardwalk, put together from the finished pieces. Writes ferry_area.json."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.area import Area, Seen, plan_of  # noqa: E402

W, C, N = "harbor_walls_mist_", "harbor_walls_cream_", "harbor_walls_nets_"
ROOFS = {"clay": "harbor_walls_", "teal": "harbor_walls_teal_", "cream": C}      # the roof edges show the way: Clay to A, Teal to B, Cream in the middle
G, H = "harbor_ground_mist_", "harbor_details_"
Q = "harbor_ground_"

rect = {a["id"]: a["rect"] for a in plan_of().areas}
(FX0, FZ0, FX1, FZ1), (WX0, WZ0, _, WZ1), (NX0, NZ0, NX1, _) = rect["ferry"], rect["nets_road"], rect["nets_road_n"]
(_, _, EX1, _), (LX0, LZ0, LX1, _), STEPS = rect["laundry_road"], rect["laundry_road_n"], rect["steps"]
assert (FX0, FZ0, FX1, FZ1, WX0, WZ0, WZ1, NX0, NZ0, NX1) == (-28, 88, 28, 112, -72, 92, 104, -72, 84, -60), "the plan of Ferry changed: lay everything again"
assert (EX1, LX0, LZ0, LX1, STEPS[0], STEPS[2], STEPS[3]) == (68, 56, 84, 68, -16, -4, 88), "the plan beside Ferry changed: lay everything again"

AREA = Area(
    name="ferry_area",
    group=("ferry",),
    replaces=("ferry", "landmark_ferry", "cover_ticket_booth"),
    models=("harbor_walls_mist", "harbor_walls", "harbor_walls_teal", "harbor_walls_cream", "harbor_walls_nets", "harbor_ground_mist", "harbor_ground",
            "ferry_plug", "start_cover", "start_details", "harbor_details", "ferry_rest"),
    overhead=("ferry_plug", H + "cable", H + "sign", H + "plant_box", H + "lamp_post", "start_details_loading_board"),
    free=("ferry_rest", "harbor_walls_ridge", "harbor_walls_teal_ridge", Q + "quay_16", Q + "quay_4"),
    openings=("none of the list",),
    passages=(dict(id="Nets", name="Ferry to Nets", line=[NX0, NZ0, NX1, NZ0]), dict(id="Steps", name="Ferry to Steps", line=[STEPS[0], FZ0, STEPS[2], FZ0]),
              dict(id="Laundry", name="Ferry to Laundry", line=[LX0, LZ0, LX1, LZ0]), dict(id="West", name="Ferry into the street to Nets", line=[FX0, WZ0, FX0, WZ1]),
              dict(id="East", name="Ferry into the street to Laundry", line=[FX1, WZ0, FX1, WZ1])),
    sight_to=(("one point in this area and one in the finished Nets, Steps or Laundry", (), ("nets", "nets_link", "steps", "steps_turn", "steps_n", "laundry", "laundry_link")),),
    most=60000,
    meshes=45,
    plain=((-98, 111, -31, 112), (31, 111, 96, 112)),                           # as in ferry_rest
    neighbors=("nets_area", "laundry_area", "basin_area", "quay_area"),
    still=(("fan_windmill", (0, -4, -4)),),
    unchanged="uploaded.json",
    far=150,
    views=(("FROM THE SOUTH, over the water", (0.15, 0.55, 0.8)), ("FROM THE NORTH", (-0.15, 0.85, -0.6)),
           ("FROM THE SOUTHWEST, over the water", (-0.6, 0.5, 0.65)), ("FROM THE SOUTHEAST, with the sun", (0.6, 0.65, 0.6))),
    notes=[
        "The order matters: use this list together with the new `nets_area.json` of 193 pieces. With the old one, `harbor_walls_nets_face_corner` would stand inside the new upright beside Nets.",
        "Pieces that need no collision: `ferry_plug`, `start_details`, everything of `harbor_details`, the roof ridges and `ferry_rest`. The collision list of `boardwalk_blocks` stays as it is.",
        "The booth is turned by 180 degrees, so its ticket and its bell face the water and its portholes face the start.",
        "`harbor_walls_mist_face_4` and `face_end` are thin plates over `nets_rest` and `laundry_rest`, on the sides that belong to this area.",
    ],
    known_problems=[
        "From Laundry players see the plug from behind: the thick part and the cable, but not the metal end.",
        "From Steps near the square only the metal end shows past the building. A few studs further west a part of the thick piece shows too, and there it reads as a plug. In the bend of Steps the walls hide it.",
        "From the start only one of the two holes in the metal end shows above the roof edge.",
        "In the sun the gray floor is only a small step darker than the Mist walls (brightness 164 and 173 out of 255). In the shade the step is clear.",
    ])
plan, put = AREA.plan, AREA.put
TOP, ROOF = 12, plan.roof


def row(start, end, sizes, wall, facing, style):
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
                one((N if style == "cream" and r == 4 else ROOFS[style]) + f"roof_{r}", t + way * (r / 2 + 8 * k), TOP)
        t += way * (w or 1)
    assert t == end, f"the walls from {start} to {end} end at {t}: choose other sizes"


def corner(kind, x, z, turn, style):
    """x, z: where the two lines of the floor meet. turn: 0 when the building of an outer corner lies southeast, or the floor of an inner one northeast."""
    leg = 1.5 if kind == "out" else 0
    dx, dz = {0: (1, 1), 90: (1, -1), 180: (-1, -1), 270: (-1, 1)}[turn]
    put(f"{W}corner_{kind}", x + dx * leg, 0, z + dz * leg, rotation=(0, turn, 0))
    put(f"{ROOFS[style]}roof_{kind}", x + dx * leg, TOP, z + dz * leg, rotation=(0, turn, 0))


LOWER = -0.01                                                                   # for a front that lies inside another piece, so their tops are not in one plane


def post(x, z, facing, h=0):
    """An upright on the square around x, z. Its sides are flat, so an opening keeps its width when they look into it."""
    put(W + "upright", x, h, z, facing)


# --- the street to Nets ---
put(W + "face_end", NX0, 0, NZ0 + 1.5, "east")                                  # on the plain wall in nets_rest, beside the upright of Nets
put(W + "face_4", NX0, 0, NZ0 + 4, "east")
row(NZ0 + 6, WZ1 - 1, (8, 4, 0), NX0, "east", "clay")
corner("in", NX0, WZ1, 0, "clay")
row(NX0 + 1, FX0 - 1, (16, 0, 8, 0, 16), WZ1, "north", "clay")
post(NX1 + 0.5, NZ0 + 0.5, "south", LOWER)                                      # its front lies inside the next wall
row(NZ0 + 1, WZ0 - 3, (4,), NX1, "west", "clay")
corner("out", NX1, WZ0, 90, "clay")
row(NX1 + 3, FX0 - 1, (0, 8, 0, 8, 0, 8, 0), WZ0, "south", "clay")

# --- the street to Laundry ---
post(LX0 - 0.5, LZ0 + 0.5, "south", LOWER)
row(LZ0 + 1, WZ0 - 3, (4,), LX0, "east", "teal")
corner("out", LX0, WZ0, 180, "teal")
row(FX1 + 1, LX0 - 3, (0, 8, 0, 4, 0, 8, 0), WZ0, "south", "teal")
put(W + "face_end", LX1, 0, LZ0 + 1.5, "west")                                  # on the plain wall in laundry_rest, beside the upright of Laundry
row(LZ0 + 2, WZ1 - 1, (8, 0, 8), LX1, "west", "teal")
corner("in", LX1, WZ1, 90, "teal")
row(LX1 - 1, FX1 + 1, (16, 0, 4, 0, 16), WZ1, "north", "teal")

# --- Ferry ---
for x, side, facing in ((FX0, -0.5, "east"), (FX1, 0.5, "west")):
    post(x + side, WZ0 - 0.5, facing)                                           # into the streets. Here the color of the roof edges changes
    post(x + side, WZ1 + 0.5, facing)
    row(FZ0 + 1, WZ0 - 1, (0, 0), x, facing, "cream")
    row(WZ1 + 1, FZ1 - 3, (4,), x, facing, "cream")
corner("in", FX0, FZ0, 270, "cream")
corner("in", FX1, FZ0, 180, "cream")
corner("out", FX0, FZ1, 180, "cream")                                           # along the water
corner("out", FX1, FZ1, 90, "cream")
row(FX0 + 1, STEPS[0] - 1, (0, 8, 0), FZ0, "south", "cream")
post(STEPS[0] - 0.5, FZ0 - 0.5, "south")
put(C + "end", STEPS[0] - 0.5, 0, FZ0 - 1.5, "east")                            # on the side of Steps, as the wall beside it
row(STEPS[2] + 1, FX1 - 1, (0, 16, 8, 4, 0), FZ0, "south", "cream")
put("ferry_rest", 0, 0, 0)

# --- the floor of Ferry: 4 x 2 slabs between borders of 2 ---
QUAY = ("AaAa", "aAaB")                                                         # rows from north to south. Capital: turned by 180 degrees
for j, line in enumerate(QUAY):
    for i, kind in enumerate(line):
        put(f"{G}quay_{kind.lower()}", FX0 + 8.5 + 13 * i, 0, FZ0 + 7 + 10 * j, "north" if kind.islower() else "south")
for x in (-13, 13):
    put(G + "border_26", x, 0, FZ0 + 1, "south")
    put(G + "border_26", x, 0, FZ1 - 1, "north")
put(G + "border_20", FX0 + 1, 0, (FZ0 + FZ1) / 2, "east")
put(G + "border_20", FX1 - 1, 0, (FZ0 + FZ1) / 2, "west")
for x, z, turn in ((FX0 + 1, FZ0 + 1, 0), (FX1 - 1, FZ0 + 1, 270), (FX1 - 1, FZ1 - 1, 180), (FX0 + 1, FZ1 - 1, 90)):
    put(G + "border_corner", x, 0, z, rotation=(0, turn, 0))

# --- the floor of the streets ---
MID = (WZ0 + WZ1) / 2
put(G + "street_8", (NX0 + NX1) / 2, 0, NZ0 + 4)
put(G + "street_turn", (NX0 + NX1) / 2, 0, MID)
for k in range(4):
    put(G + "street_8", NX1 + 4 + 8 * k, 0, MID, "west" if k % 2 else "east")
for x, long, facing in ((33, 10, "west"), (42, 8, "east"), (51, 10, "east")):
    put(f"{G}street_{long}", x, 0, MID, facing)
put(G + "street_turn", (LX0 + LX1) / 2, 0, MID, "west")
put(G + "street_8", (LX0 + LX1) / 2, 0, LZ0 + 4, "south")

# --- the quay wall and its railing, just outside the floor ---
EDGE, t = FZ1 + 0.25, FX0
for w in (16, 4, 16, 4, 16):
    put(f"{Q}quay_{w}", t + w / 2, 0, EDGE, "south")
    put(f"{Q}railing_{w}", t + w / 2, 0, EDGE, "south")
    t += w
assert t == FX1

# --- cover and landmark ---
x0, z0, x1, z1 = next(r for n, r, _, _ in plan.cover if n == "cover_ticket_booth")
put("start_cover_ticket_booth", (x0 + x1) / 2, 0, (z0 + z1) / 2, "south")       # its front looks at the water
put("ferry_plug", 28, ROOF, 75.55)

# --- on the roofs ---
for x, color in ((-44, "clay"), (42, "teal")):                                  # a cable over each street, between two ridges
    for side in (-9.5, 9.5):
        put(ROOFS[color] + "ridge", x, ROOF, MID + side)
    put(H + "cable", x, ROOF + 1.6, MID, "west")
for x, z, facing, color in ((-66, 109, "north", "clay"), (-36, 109, "north", "clay"), (33, 109, "north", "teal"), (62, 109, "north", "teal"), (50, 80, "west", "teal")):
    put(ROOFS[color] + "ridge", x, ROOF, z, facing)

# --- details: on walls above 8, or outside the railing ---
put("start_details_loading_board", 18, 9.2, FZ0, "south")                       # the joke
put(H + "sign", -48, 11.6, WZ0, "south")
put(H + "sign", LX1, 11.6, 94.5, "west")
put(H + "plant_box", -21.5, 8.6, FZ0, "south")
put(H + "plant_box", NX0, 8.6, 94, "east")
put(H + "plant_box", 47, 8.6, WZ0, "south")
for x in (-20, 20):                                                             # in the water, the lamp toward the quay
    put(H + "lamp_post", x, 0, FZ1 + 2.6, "north")

# --- pictures ---
START = (17, 98)
AREA.seen = [
    Seen("From the start toward the street to Nets", START, (-28, 98), gray=True),
    Seen("From the start toward Steps", START, (-10, 88), gray=True),
    Seen("From the start toward the street to Laundry", START, (28, 97.5), gray=True),
    Seen("From Nets into the street", (-66, 80), (-66, 104), gray=True),
    Seen("From Steps into Ferry", (-10, 78), (-10, 112), gray=True),
    Seen("From Laundry into the street", (62, 80), (62, 104), gray=True),
    Seen("The street to Nets, looking west", (-30, 98), (-72, 98), gray=True),
    Seen("The street to Nets, looking east", (-69, 98), (-28, 98), gray=True),
    Seen("The street to Laundry, looking east", (30, 98), (68, 98), gray=True),
    Seen("The street to Laundry, looking west", (65, 98), (28, 98), gray=True),
    Seen("The corner in the west, toward Nets", (-64, 101), (-66, 84), gray=True),
    Seen("The corner in the east, toward Laundry", (60, 101), (62, 84), gray=True),
    Seen("Ferry from the southwest", (-26, 110), (10, 94), gray=True),
    Seen("The start, straight from the south", (17, 110), (14, 88), look=8),
    Seen("The start, toward the water", (17, 90), (12, 120), look=4),
    Seen("Beside Steps, x -16, z 86 to 88, from Ferry", (-10, 95), (-17, 87), sheet="walls", look=7),
    Seen("The same corner, from Steps", (-9, 79), (-16.5, 87), sheet="walls", look=7),
    Seen("The other side, from Steps", (-11, 79), (-3.5, 87), sheet="walls", look=7),
    Seen("Beside Nets, west side", (-63, 94), (-72, 86), sheet="walls", look=7),
    Seen("Beside Nets, east side", (-69, 94), (-60, 85), sheet="walls", look=7),
    Seen("Beside Laundry, west side", (65, 94), (56, 85), sheet="walls", look=7),
    Seen("Beside Laundry, east side", (59, 94), (68, 86), sheet="walls", look=7),
    Seen("The railing ends at the building, west", (-18, 104), (-28.5, 112), sheet="walls", look=5),
    Seen("The railing ends at the building, east", (18, 104), (28.5, 112), sheet="walls", look=5),
    Seen("The gap of 2 behind the booth", (-9, 89), (9, 89), sheet="walls", look=5),
    Seen("The departure board, from the start", START, (18, 88), sheet="walls", look=10, fov=50),
    Seen("The departure board, from the railing", (26, 111), (18, 88), sheet="walls", look=10, fov=40),
]
PAIR = lambda x, z, dx, dz=0: {"surge": (x - dx, z - dz), "haze": (x + dx, z + dz)}
LONG = (
    ("West end of the street to Nets, 100 studs", (27.75, 111.25), (-70.8, 95), 0, 1.5),
    ("East end of the street to Laundry, 96 studs", (-27.75, 111.25), (66.8, 96), 0, 1.5),
    ("South wall of the street to Nets, from the Quay, 96 studs", (-111.75, 25.25), (-57, 102.8), 1.2, 0),
)
for label, eye, (x, z), dx, dz in LONG:
    AREA.seen += [Seen(f"{label}, {how}", eye, (x, z), PAIR(x, z, dx, dz), "long", fov=fov) for fov, how in ((70, "normal view"), (20, "through the scope"))]
AREA.seen += [
    Seen("North wall of Ferry, sun", (18, 103), (18, 89), PAIR(18, 89.2, 1.6), "agents", fov=50),
    Seen("North wall of Ferry, beside Steps", (-20, 103), (-22, 89), PAIR(-22, 89.2, 1.6), "agents", fov=50),
    Seen("West wall of Ferry", (-16, 108), (-27, 108), PAIR(-26.8, 109, 0, 1.4), "agents", fov=50),
    Seen("East wall of Ferry, shade", (16, 108), (27, 108), PAIR(26.8, 109, 0, 1.4), "agents", fov=50),
    Seen("North wall of the street to Nets, sun", (-46, 102), (-44, 93), PAIR(-44, 93.2, 1.6), "agents", fov=60),
    Seen("South wall of the street to Nets, shade", (-46, 94), (-44, 103), PAIR(-44, 102.8, 1.6), "agents", fov=60),
    Seen("West end of the street to Nets, sun", (-58, 97), (-71, 97), PAIR(-70.8, 97, 0, 1.6), "agents", fov=50),
    Seen("East side of the corner to Nets, shade", (-70, 88), (-61, 88), PAIR(-61.2, 88, 0, 1.6), "agents", fov=60),
    Seen("North wall of the street to Laundry, sun", (40, 102), (42, 93), PAIR(42, 93.2, 1.6), "agents", fov=60),
    Seen("South wall of the street to Laundry, shade", (40, 94), (42, 103), PAIR(42, 102.8, 1.6), "agents", fov=60),
    Seen("East end of the street to Laundry, shade", (54, 97), (67, 97), PAIR(66.8, 97, 0, 1.6), "agents", fov=50),
    Seen("West side of the corner to Laundry, sun", (66, 88), (57, 88), PAIR(57.2, 88, 0, 1.6), "agents", fov=60),
    Seen("Booth, south side, sun", (1, 111.4), (1, 105), PAIR(1, 105.2, 1.6), "agents", fov=75),
    Seen("Booth, east side, sun", (23, 97), (9, 97), PAIR(9.2, 97, 0, 1.6), "agents", fov=45),
    Seen("Booth, west side, shade", (-21, 97), (-7, 97), PAIR(-7.2, 97, 0, 1.6), "agents", fov=45),
    Seen("Booth, north side, from Steps, shade", (-13, 78), (-4, 90), {"surge": (-4, 89), "haze": (-6.9, 89.2)}, "agents", fov=45),
    Seen("Booth, past the southwest edge", (-20, 109), (-6, 98), {"haze": (-7, 100)}, "agents", fov=45),
]
PLUG = (("the start of the attackers", START, 65), ("Ferry, near the water", (10, 108), 55), ("Ferry, southwest", (-20, 108), 40), ("Ferry, southeast", (25, 110), 55),
        ("Laundry, southeast of the yard", (94, 80), 40), ("Laundry, east of the yard", (94, 62), 40), ("Laundry, middle of the yard", (84, 70), 45),
        ("Steps, near the square", (8, 27), 45), ("Steps, west side of the street", (4, 25.5), 45))
AREA.seen += [Seen(f"The plug, from {where}, outline", eye, (28, 77), sheet="plug_outline", look=24, fov=fov, outline="ferry_plug") for where, eye, fov in PLUG]
AREA.seen += [Seen(f"The plug, from {where}", eye, (28, 77), sheet="plug", look=24, fov=fov) for where, eye, fov in PLUG]
if __name__ == "__main__":
    AREA.run(__file__)
