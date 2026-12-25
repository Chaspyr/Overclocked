"""basin_area: the Basin of Boardwalk, put together from the finished pieces. Writes basin_area.json."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.area import Area, Seen, plan_of  # noqa: E402

line = {o["id"]: o["line"] for o in plan_of().data["openings"]}
A2, B2, M1, M2 = (line[k] for k in ("A2", "B2", "M1", "M2"))
W, G, B, C, D, S = "harbor_walls_cream_", "harbor_ground_cream_", "harbor_basin_", "basin_cover_", "harbor_details_", "basin_details_"

AREA = Area(
    name="basin_area",
    group="basin",
    replaces=("basin", "cover_pipe_valve_west", "cover_pipe_valve_east", "cover_ice_boxes"),
    models=("harbor_walls_cream", "harbor_walls", "harbor_walls_teal", "harbor_ground_cream", "harbor_basin", "basin_cover", "basin_details", "harbor_details", "basin_rest"),
    overhead=(D + "cable", D + "vent", D + "plant_box", D + "sign", S + "swim_ring", S + "frost_pipe"),
    free=("basin_rest", "harbor_walls_ridge", "harbor_walls_teal_ridge", B + "ramp"),
    openings=("A2", "B2", "M1", "M2"),
    plain=((M1[2] + 6, M1[3], M1[2] + 9, M1[3] + 1),),                          # as in basin_rest
    still=(("fan_windmill", (0, -4, -4)),),
    neighbors=("bakery_area",),
    unchanged="uploaded.json",
    far=150,
    views=(("FROM THE SOUTHWEST", (-0.6, 0.7, 0.6)), ("FROM THE NORTHEAST", (0.6, 0.7, -0.6)), ("FROM THE SOUTH, higher", (0, 0.9, 0.42)), ("FROM THE SOUTHEAST, with the sun", (0.6, 0.7, 0.6))),
    notes=[
        "Beside M1, 5 studs of the southern wall on each side belong to `boardwalk_blocks_steps`, which stays. `harbor_walls_cream_face_4` and `harbor_walls_cream_face_upright` lie flat on that wall, at most 0.25 thick, so the square has one finished wall. They may stay when Steps is finished. The same thin upright stands north of A2, on a square of `bakery_rest`.",
        "The edge along the ramps is the straight `harbor_basin_edge_8`. The ramp hides its lower part, so what you see follows the slope, and no sloped piece is needed.",
        "Every roof edge of 16 is made of two of 8. That saves a different mesh per color.",
        "Pieces that need no collision: everything of `harbor_details` and `basin_details`, both ridges, `harbor_walls_cream_face_4`, `harbor_walls_cream_face_upright` and `basin_rest`. The collision list of `boardwalk_blocks` stays as it is.",
        "The windmill is not in `basin_area.json`. In the pictures and checks it stands at 0, -4, -4.",
    ],
)
plan, put = AREA.plan, AREA.put

# --- lines of the plan ---
at = {a["id"]: a["rect"] for a in plan.areas}
SX0, SZ0, SX1, SZ1 = at["square"]
BX0, BZ0, BX1, BZ1 = at["basin"]
DZ0, DZ1 = at["west_drain"][1], at["west_drain"][3]                             # both drains and ramps lie between these lines
LOW, TOP, ROOF = at and next(a["height"] for a in plan.areas if a["id"] == "basin"), 12, plan.roof
WX0, WX1, WZ0, WZ1 = at["west_turn"][0], at["west_turn"][2], at["west_turn"][1], at["west_turn"][3]
EX0, EX1, EZ0, EZ1 = at["east_turn"][0], at["east_turn"][2], at["east_turn"][1], at["east_turn"][3]
RUN = at["west_ramp"][2] - at["west_ramp"][0]
SIDE = {"clay": "harbor_walls_", "teal": "harbor_walls_teal_", "cream": W}
assert (at["east_drain"][1], at["east_drain"][3], WZ1, EZ1) == (DZ0, DZ1, DZ1, DZ1), "the drains no longer lie in one line"


def row(start, end, sizes, wall, facing, roof):
    """Walls with their roof edge along a side, that must fit exactly between two places. wall: the line of the floor.
    0 in sizes is an end, 1 wide and as high as wall and roof edge together."""
    way = 1 if end > start else -1
    deep = {"north": 0.5, "west": 0.5, "south": -0.5, "east": -0.5}[facing]     # the walls stand in the building
    place = lambda t: (t, wall + deep) if facing in ("north", "south") else (wall + deep, t)

    def one(piece, t, h):
        x, z = place(t)
        put(piece, x, h, z, facing)
    t = start
    for w in sizes:
        if w == 0:
            one(W + "end", t + way / 2, 0)
        else:
            one(f"{W}wall_{w}", t + way * w / 2, 0)
            for k in range(2 if w == 16 else 1):
                r = min(w, 8)
                one(f"{SIDE[roof]}roof_{r}", t + way * (r / 2 + 8 * k), TOP)
        t += way * (w or 1)
    assert t == end, f"the walls from {start} to {end} end at {t}: choose other sizes"


def corner(kind, x, z, turn, roof):
    """x, z: where the two lines of the floor meet. turn: 0 when the building of an outer corner lies southeast, or the floor of an inner one northeast."""
    leg = 1.5 if kind == "out" else 0
    dx, dz = {0: (1, 1), 90: (1, -1), 180: (-1, -1), 270: (-1, 1)}[turn]
    put(f"{W}corner_{kind}", x + dx * leg, 0, z + dz * leg, rotation=(0, turn, 0))
    put(f"{SIDE[roof]}roof_{kind}", x + dx * leg, TOP, z + dz * leg, rotation=(0, turn, 0))


# --- the square ---
for x, facing, turns in ((SX0, "east", (180, 270)), (SX1, "west", (90, 0))):
    row(SZ0 + 1, DZ0 - 3, (0, 8, 0, 8, 0), x, facing, "cream")
    row(DZ1 + 3, SZ1 - 1, (0, 8, 0, 8, 0), x, facing, "cream")
    corner("out", x, DZ0, turns[0], "cream")
    corner("out", x, DZ1, turns[1], "cream")
corner("in", SX0, SZ0, 270, "cream")
corner("in", SX1, SZ0, 180, "cream")
corner("in", SX0, SZ1, 0, "cream")
corner("in", SX1, SZ1, 90, "cream")
row(SX0 + 1, M2[0] - 1, (16,), SZ0, "south", "cream")
put(W + "upright", M2[0] - 0.5, 0, SZ0 - 0.5, "south")
put(W + "upright", M2[2] + 0.5, 0, SZ0 - 0.5, "south")
row(M2[2] + 1, SX1 - 1, (16, 16), SZ0, "south", "cream")
row(SX0 + 1, M1[0] - 5, (0, 8, 0, 8, 0, 8, 0), SZ1, "north", "cream")           # from here to M1 stands the plain wall of Steps
put(W + "face_4", M1[0] - 3, 0, SZ1)
put(W + "face_upright", M1[0] - 0.5, 0, SZ1)
put(W + "face_upright", M1[2] + 0.5, 0, SZ1)
put(W + "face_4", M1[2] + 3, 0, SZ1)
put(W + "face_4", M1[2] + 7, 0, SZ1)
row(M1[2] + 9, SX1 - 1, (8,), SZ1, "north", "cream")

# --- the west side ---
put(W + "face_upright", WX0 - 0.5, 0, WZ0, "south")                             # A2, beside the uprights of the Bakery
put(W + "upright", WX0 - 0.5, 0, A2[3] + 0.5, "east")
row(A2[3] + 1, WZ1 - 1, (16, 0, 16), WX0, "east", "clay")
corner("in", WX0, WZ1, 0, "clay")
row(WX0 + 1, SX0 - 3, (8, 0, 8, 0, 8), WZ1, "north", "clay")
row(WX0, WX1 - 1, (0, 8), WZ0, "south", "clay")
corner("in", WX1, WZ0, 180, "clay")
row(WZ0 + 1, DZ0 - 3, (16, 0, 4, 0, 8, 0), WX1, "west", "clay")
corner("out", WX1, DZ0, 90, "clay")
row(WX1 + 3, SX0 - 3, (0, 8, 4, 0), DZ0, "south", "clay")

# --- the east side ---
corner("in", EX0, EZ0, 270, "teal")
row(EX0 + 1, EX1, (8, 0), EZ0, "south", "teal")
put(W + "upright", EX1 + 0.5, 0, EZ0 - 0.5, "south")                            # B2
put(W + "upright", EX1 + 0.5, 0, B2[3] + 0.5, "west")
row(B2[3] + 1, EZ1 - 1, (16, 0, 8, 0, 8, 0, 16), EX1, "west", "teal")
corner("in", EX1, EZ1, 90, "teal")
row(SX1 + 3, EX1 - 1, (8, 0, 8, 0, 8), EZ1, "north", "teal")
row(EZ0 + 1, DZ0 - 3, (16, 8, 0, 8, 16), EX0, "east", "teal")
corner("out", EX0, DZ0, 180, "teal")
row(SX1 + 3, EX0 - 3, (0, 4, 8, 0), DZ0, "south", "teal")
put("basin_rest", 0, 0, 0)

# --- the street ---
RING = BZ0 - 1 - SZ0, SZ1 - BZ1 - 1, BX0 - 1 - SX0, DZ0 - 1 - BZ0 + 1, BZ1 + 1 - DZ1 - 1
assert RING == (9, 9, 11, 13, 13), f"the street around the basin has another size: {RING}"
for x in range(SX0 + 8, SX1, 16):
    put(G + "street_16", x, 0, SZ0 + 4.5, "south")
    put(G + "street_16", x, 0, SZ1 - 4.5)
for x, turn in ((SX0 + 5.5, 0), (SX1 - 5.5, 180)):
    for z in (BZ0 - 1 + 6.5, BZ1 + 1 - 6.5):
        put(G + "side_11", x, 0, z, rotation=(0, turn, 0))
for x0, z0, z1, kinds in ((WX0, WZ0, WZ1, "abaab"), (EX0, EZ0, EZ1, "aabaaba")):
    assert (z1 - z0) == 9 * len(kinds), "a turn has another length: lay the tiles again"
    for k, kind in enumerate(kinds):
        put(f"{G}turn_{kind}", x0 + 5, 0, z0 + 4.5 + 9 * k, "south" if k % 2 else "north")
put(G + "sill", WX0 - 1, 0, (A2[1] + A2[3]) / 2)
put(G + "sill", EX1 + 1, 0, (B2[1] + B2[3]) / 2, "south")

# --- below the street ---
assert (BX1 - BX0, BZ1 - BZ0) == (40, 36), "the basin has another size: lay the tiles again"
for i in range(4):
    for j in range(3):
        put(B + "floor", BX0 + 5 + 10 * i, LOW, BZ0 + 6 + 12 * j, "south" if (i + j) % 2 else "north")
MID = (DZ0 + DZ1) / 2
for way, start, end, ramp in ((-1, BX0, at["west_drain"][0], 0), (1, BX1, at["east_drain"][2], 180)):
    assert abs(start - end) == 24
    for k in (6, 18):
        put(B + "grate", start + way * k, LOW, MID, rotation=(0, ramp, 0))
    put(B + "ramp", end + way * RUN / 2, 0, MID, rotation=(0, ramp, 0))
    for z, facing in ((DZ0 - 0.5, "south"), (DZ1 + 0.5, "north")):              # from the corner of the basin to the top of the ramp
        put(B + "edge_post", start + way * 0.5, 0, z, facing)
        t = start + way
        for w in (0, 4, 0, 4, 0, 4, 8, 8):
            put(f"{B}edge_{w}" if w else B + "edge_post", t + way * (w or 1) / 2, 0, z, facing)
            t += way * (w or 1)
        assert t == end + way * RUN
    x, facing = start + way * 0.5, "east" if way < 0 else "west"
    for z0, z1, first in ((BZ0, DZ0 - 1, 1), (BZ1, DZ1 + 1, -1)):               # from the inner corner to the drain
        put(B + "edge_post", x, 0, z0 - first * 0.5, facing)
        put(B + "edge_8", x, 0, z0 + first * 4, facing)
        put(B + "edge_4", x, 0, z0 + first * 10, facing)
        assert z0 + first * 12 == z1
for x in range(BX0 + 4, BX1, 8):
    put(B + "edge_8", x, 0, BZ0 - 0.5, "south")
    put(B + "edge_8", x, 0, BZ1 + 0.5, "north")

# --- cover ---
cover = {n: r for n, r, _, _ in plan.cover}
for name in ("pipe_valve_west", "pipe_valve_east", "ice_boxes"):
    x0, z0, x1, z1 = cover[f"cover_{name}"]
    put(C + name, (x0 + x1) / 2, 0, (z0 + z1) / 2)

# --- details: on walls and roofs ---
RIDGE = {-1: "harbor_walls_ridge", 1: "harbor_walls_teal_ridge"}
HANG = ROOF + 1.6
# the building between the east turn and the Alley is only 4 wide, and the one to the Cold Hall 2, too thin for a ridge. So the cables
# over the east turn hang 2.25 further west than its middle, both where the Alley is the neighbor
EAST_MID = (EX0 + EX1) / 2 - 2.25
for way, x, turn_x, zs in ((-1, -39, (WX0 + WX1) / 2, (-17,)), (1, 39, EAST_MID, (-14, -30))):
    put(RIDGE[way], x, ROOF, MID - 9.5)                                         # over the drain, between two ridges
    put(RIDGE[way], x, ROOF, MID + 9.5)
    put(D + "cable", x, HANG, MID, "west")
    for z in zs:                                                                # over the turn
        put(RIDGE[way], turn_x - 9.5, ROOF, z, "west")
        put(RIDGE[way], turn_x + 9.5, ROOF, z, "west")
        put(D + "cable", turn_x, HANG, z)
for x, z, facing in ((-38, -30, "west"), (-38, 14, "west"), (-22, -36, "north"), (-14, 28.5, "north"), (-46, 13, "north")):
    put(RIDGE[-1], x, ROOF, z, facing)
for x, z, facing in ((38, -30, "west"), (38, 14, "west"), (8, -36, "north"), (24, -36, "north"), (27, 28.5, "north"), (46, 13, "north")):
    put(RIDGE[1], x, ROOF, z, facing)
IN = 0.04                                                                       # the calm face of a wall lies a little behind the line
put(S + "swim_ring", SX0 - IN, 13, 9, "east")                                        # the joke, beside the basin
put(S + "frost_pipe", 44, 10, DZ0 - IN, "south")
put(S + "frost_pipe", 48, 10, DZ1 + IN)
put(S + "frost_pipe", EX1 + IN, 10, -30, "west")
put(S + "frost_pipe", EX0 - IN, 10, -32, "east")
put(S + "flour", WX0, 0, -12, "east")
put(S + "flour", WX1, 0, -31, "west")
put(S + "flour", -57, 0, WZ1)
put(D + "vent", SX1, 9.4, -17, "west")
put(D + "vent", SX0, 9.4, -26, "east")
put(D + "vent", 27, 9.4, SZ1)
put(D + "plant_box", SX0, 8.6, -17, "east")
put(D + "plant_box", SX1, 8.6, 18, "west")
put(D + "plant_box", -26, 8.6, SZ1)
put(D + "sign", WX1, 11.6, -26.5, "west")
put(D + "sign", EX0, 11.6, -36.5, "east")

# --- pictures ---
AREA.seen = [
    Seen("M1, from Steps looking in", (9, 27), (-6, -10), gray=True),
    Seen("M2, from the Post Office looking in", (-9, -35), (6, 0), gray=True),
    Seen("A2, from the Bakery looking in", (-69, -40), (-55, -35), gray=True),
    Seen("B2, from Cold Hall looking in", (69, -58), (55, -53), gray=True),
    Seen("From the basin floor toward M1", (16, -19), (6, 24)),
    Seen("From the basin floor toward M2", (-15, 11), (-7, -32)),
    Seen("From the bottom of the west ramp up", (-42.5, -4), (-56, -5)),
    Seen("From the bottom of the east ramp up", (42.5, -4), (56, -5)),
    Seen("West turn, looking north", (-57, -2), (-57, -40)),
    Seen("East turn, looking north", (57, -2), (57, -50)),
    Seen("The swimming ring, from the basin", (-9, 6), (-32, 9), look=12),
    Seen("The square, looking southeast", (-28, -28), (20, 16)),
    Seen("From the Cold Hall, looking up at the roof of the Basin", (84, -50), (63, -42), sheet="roof", look=16),
    Seen("From the Alley, looking up at the roof of the Basin", (77, -4), (64, -20), sheet="roof", look=16),
    Seen("From the Cold Hall, close to the wall", (79, -40), (62, -32), sheet="roof", look=16),
    Seen("From the Alley, looking north", (75, 2), (64, -26), sheet="roof", look=16),
]
WHO = lambda x, z, dx, dz: {"surge": (x - dx, z - dz), "haze": (x + dx, z + dz)}
AREA.seen += [
    Seen("On the rim, seen from the basin", (10, 10), (11, -23.2), WHO(11, -23.2, 1.6, 0), "agents", fov=40),
    Seen("On the west rim, seen from the basin", (12, -14), (-21.2, -15), WHO(-21.2, -15, 0, 1.6), "agents", fov=40),
    Seen("In the basin, seen from the rim", (22, 12), (-8, 6), WHO(-8, 6, 1.4, 1.4), "agents", fov=40),
    Seen("Against the edge, seen from the rim", (-6, 16), (-10, -20.5), WHO(-10, -20.5, 1.6, 0), "agents", fov=40),
    Seen("In the west drain, from the basin", (-9, -4), (-39, -4), WHO(-39, -4, 0, 1.8), "agents", fov=40),
    Seen("In the east drain, from the basin", (9, -4), (39, -4), WHO(39, -4, 0, 1.8), "agents", fov=40),
    Seen("In the west drain, from the top of the ramp", (-55, -4), (-30, -4), WHO(-30, -4, 0, 1.8), "agents", fov=40),
    Seen("In front of the wall behind M1, from Steps", (9, 32), (22, -30.5), WHO(22, -30.5, 1.8, 0), "agents", fov=26),
    Seen("In front of the wall behind M2, from the Post Office", (-9, -38), (-20, 22.5), WHO(-20, 22.5, 1.8, 0), "agents", fov=26),
    Seen("Beside M1, on the wall of Steps", (14, -12), (18, 22.5), WHO(18, 22.5, 1.8, 0), "agents", fov=40),
    Seen("In front of the west valve", (-56, -43), (-60, -26.6), WHO(-60, -26.6, 1.2, 0), "agents", fov=40),
    Seen("In front of the ice boxes", (56, -8), (54, -34.4), WHO(54, -34.4, 1.2, 0), "agents", fov=40),
    Seen("In front of the east valve", (57, -47), (60, -22.4), WHO(60, -22.4, 1.2, 0), "agents", fov=40),
    Seen("The west valve, from the side", (-53, -36), (-60, -21), sheet="cover", fov=50),
    Seen("The east valve, from the side", (53, -32), (60, -17), sheet="cover", fov=50),
    Seen("The ice boxes, from the side", (61, -26), (54, -39), sheet="cover", fov=50, look=2),
    Seen("The west valve, from the south", (-55, -4), (-60, -21), sheet="cover", fov=50),
]

if __name__ == "__main__":
    AREA.run(__file__)
