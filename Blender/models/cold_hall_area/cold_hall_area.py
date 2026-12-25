"""cold_hall_area: the Cold Hall of Boardwalk, put together from the finished pieces. Writes cold_hall_area.json."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.area import Area, Seen  # noqa: E402

W, R, G, M, C, D, H, S = ("harbor_walls_cool_", "harbor_walls_teal_", "harbor_ground_cool_", "cold_hall_machine_", "cold_hall_cover_", "cold_hall_details_",
                          "harbor_details_", "basin_details_")

AREA = Area(
    name="cold_hall_area",
    group="cold_hall",
    replaces=("cold_hall", "landmark_cold_hall", "cover_ice_machine", "cover_freezer_row", "cover_stacked_freezers", "cover_shelf", "cover_cold_store",
              "cover_cool_boxes", "cover_counter"),
    models=("harbor_walls_cool", "harbor_walls_teal", "harbor_walls_cream", "harbor_ground_cool", "cold_hall_machine", "cold_hall_cover", "cold_hall_store",
            "cold_hall_details", "harbor_details", "basin_details", "cold_hall_rest"),
    overhead=(M + "cone", D + "beam", D + "beam_high", D + "snowman", H + "vent", H + "sign", S + "frost_pipe"),
    free=("cold_hall_rest", R + "ridge", D + "letter_b"),
    still=(("fan_windmill", (0, -4, -4)),),
    neighbors=("basin_area", "bakery_area"),
    unchanged="uploaded.json",
    far=95,
    views=(("FROM THE SOUTHWEST", (-0.6, 0.75, 0.6)), ("FROM THE NORTHEAST", (0.6, 0.75, -0.6)), ("FROM THE WEST, lower", (-0.9, 0.5, 0.1)), ("FROM THE SOUTHEAST, with the sun", (0.6, 0.75, 0.6))),
    notes=[
        "West of B1, 1 stud of the wall belongs to `boardwalk_blocks_alley`, which stays. `harbor_walls_cream_face_upright` lies flat on it, at most 0.25 thick, as beside M1 in the Basin. It may stay when the Alley is finished.",
        "At B3 the wall north of the opening stands on this side of the line and the wall south of it on the side of the Post Office, as in the plan. Both uprights stand on their own wall, and the opening is 10 wide between them.",
        "The cold store is a model of its own, `cold_hall_store`, because it is a small building with its own walls, door and roof.",
        "Two beams run from north to south over the east side, and one from west to east near the south wall, on taller feet, so it crosses over the other two. None of them lies above the plant area.",
        "Pieces that need no collision: everything of `cold_hall_details`, `harbor_details` and `basin_details`, `harbor_walls_teal_ridge`, `cold_hall_machine_cone`, `harbor_walls_cream_face_upright` and `cold_hall_rest`. The collision list of `boardwalk_blocks` stays as it is.",
    ],
    known_problems=[
        "Haze stands out from the Teal walls a little less than Surge. Average difference in color (CIELAB) between the clothes and the wall, measured in `preview_7_agents.png`: in the sun Haze 40 and Surge 42, in the shade Haze 34 and Surge 38. "
        "Haze's green is lighter than Surge's navy, so a lighter wall helps both and does not close the gap. The walls can be made lighter with `WALL` in `harbor_walls_cool.py`, but then the light cover stands out less.",
    ],
)
plan, put = AREA.plan, AREA.put

# --- lines of the plan ---
X0, Z0, X1, Z1 = AREA.rect                                                      # the floor
line = {o["id"]: o["line"] for o in plan.data["openings"]}
B1, B2, B3 = line["B1"], line["B2"], line["B3"]
TOP, ROOF = 12, plan.roof
assert B1[1] == Z1 and B2[0] == B3[0] == X0 and B3[1] == Z0, "the openings no longer lie on the sides of the floor"


def row(start, end, sizes, wall, facing):
    """Walls with their roof edge along a side, that must fit exactly between two places. wall: the line of the floor.
    0 in sizes is an end, 1 wide and as high as wall and roof edge together."""
    way = 1 if end > start else -1
    deep = {"north": 0.5, "west": 0.5, "south": -0.5, "east": -0.5}[facing]     # the walls stand in the building
    t = start
    for w in sizes:
        mid = t + way * (w or 1) / 2
        x, z = (mid, wall + deep) if facing in ("north", "south") else (wall + deep, mid)
        put(f"{W}wall_{w}" if w else W + "end", x, 0, z, facing)
        if w:
            put(f"{R}roof_{w}", x, TOP, z, facing)
        t += way * (w or 1)
    assert t == end, f"the walls from {start} to {end} end at {t}: choose other sizes"


def corner(x, z, turn):
    put(W + "corner_in", x, 0, z, rotation=(0, turn, 0))
    put(R + "roof_in", x, TOP, z, rotation=(0, turn, 0))


# --- walls ---
put(W + "upright", X0 + 0.5, 0, Z0 - 0.5, "west")                               # B3. Its flat side bounds the opening, so nothing sticks into it
row(X0 + 1, X1 - 1, (4, 0, 8, 0, 4, 0, 8, 0, 4, 0, 8, 0, 4), Z0, "south")       # north. The letter hangs on the wall of 8 in the middle
corner(X1, Z0, 180)
row(Z0 + 1, Z1 - 1, (16, 0, 8, 0, 16), X1, "west")                              # east
corner(X1, Z1, 90)
row(X1 - 1, B1[2] + 1, (16, 16), Z1, "north")                                   # south, half of it behind the cold store
put(W + "upright", B1[2] + 0.5, 0, Z1 + 0.5)                                    # B1
put("harbor_walls_cream_face_upright", B1[0] - 0.5, 0, Z1)                      # on the plain wall of the Alley
corner(X0, Z1, 0)
row(Z1 - 1, B2[3] + 1, (4, 0, 8, 0), X0, "east")                                # west, up to B2
put(W + "upright", X0 - 0.5, 0, B2[3] + 0.5, "east")
put(W + "upright", X0 - 0.5, 0, B2[1] - 0.5, "east")
row(B2[1] - 1, B3[3] + 1, (0, 4, 0), X0, "east")                                # between B2 and B3
put(W + "upright", X0 - 0.5, 0, B3[3] + 0.5, "east")
put("cold_hall_rest", 0, 0, 0)

# --- floor: a border of 2 around tiles of 11 x 10 ---
assert (X1 - X0, Z1 - Z0) == (48, 44), "the floor has another size: lay the tiles again"
for j, tiles in enumerate(("a2 a0 a2 b2", "a0 a2 a0 a2", "b0 a0 a2 a0", "a0 a2 a0 a2")):    # from north to south. b stays out of the plant area
    for i, (kind, turn) in enumerate(tiles.split()):
        put(f"{G}tile_{kind}", X0 + 7.5 + 11 * i, 0, Z0 + 7 + 10 * j, rotation=(0, 90 * int(turn), 0))
for i in range(4):
    put(G + "border_11", X0 + 7.5 + 11 * i, 0, Z0 + 1, "south")
    put(G + "border_11", X0 + 7.5 + 11 * i, 0, Z1 - 1, "north")
    put(G + "border_10", X0 + 1, 0, Z0 + 7 + 10 * i, "east")
    put(G + "border_10", X1 - 1, 0, Z0 + 7 + 10 * i, "west")
for x, z, turn in ((X0 + 1, Z0 + 1, 0), (X1 - 1, Z0 + 1, 270), (X1 - 1, Z1 - 1, 180), (X0 + 1, Z1 - 1, 90)):
    put(G + "border_corner", x, 0, z, rotation=(0, turn, 0))

# --- cover and landmark ---
cover = {n: ((a + c) / 2, (b + d) / 2, high) for n, (a, b, c, d), _, high in plan.cover}
for name in ("freezer_row", "stacked_freezers", "shelf", "cool_boxes", "counter"):
    put(C + name, cover[f"cover_{name}"][0], 0, cover[f"cover_{name}"][1])
MX, MZ, HIGH = cover["cover_ice_machine"]
put(M + "machine", MX, 0, MZ)
put(M + "cone", MX, HIGH, MZ)
SX, SZ, HIGH = cover["cover_cold_store"]
put("cold_hall_store", SX, 0, SZ)

# --- details: on walls above 8, and on roofs ---
put(D + "letter_b", 88, 8, Z0, "south")                                         # the same place as in the block version
put(D + "snowman", SX - 4, HIGH, SZ - 2.7)
for x in (103, 109):
    put(D + "beam", x, ROOF, (Z0 + Z1) / 2, "west")
put(D + "beam_high", (X0 + X1) / 2, ROOF, Z1 - 3.5)
IN = 0.04                                                                       # the calm face of a wall lies a little behind the line
put(S + "frost_pipe", 102, 10, Z0 - IN, "south")
put(S + "frost_pipe", X1 + IN, 10, (Z0 + Z1) / 2, "west")
put(H + "vent", 81, 9.4, Z0, "south")
put(H + "vent", 95, 9.4, Z0, "south")
put(H + "vent", X0, 9.4, -39, "east")
put(H + "sign", X0, 11.6, (B2[1] + B3[3]) / 2, "east")
for x, z, facing in ((76, -87, "north"), (90, -87, "north"), (106, -87, "north"), (118, -70, "west"), (118, -58, "west"), (118, -46, "west"), (92, -29, "north"), (106, -29, "north")):
    put(R + "ridge", x, ROOF, z, facing)

# --- pictures ---
AREA.seen = [
    Seen("B1, from the Alley looking in", (72, -33), (82, -58), gray=True),
    Seen("B2, from the Basin looking in", (61, -57), (88, -56), gray=True),
    Seen("B3, from the Post Office looking in", (61, -75), (88, -66), gray=True),
    Seen("From the ice machine toward B1", (84.5, -50.5), (72, -36)),
    Seen("From the ice machine toward B2", (84.5, -60), (64, -57)),
    Seen("From the ice machine toward B3", (84.5, -66), (64, -75)),
    Seen("From the northeast corner", (110, -78), (88, -58)),
    Seen("Toward the cold store", (98, -66), (103, -44), look=7),
    Seen("The letter, from the plant area", (90, -65.5), (88, -80), look=8),
    Seen("B1, looking up at the cone", (70, -34), (91, -58), sheet="roof", look=20),
    Seen("B2, looking up at the cone", (62, -59), (91, -58), sheet="roof", look=20),
    Seen("B3, looking up at the cone", (62, -77), (91, -58), sheet="roof", look=20),
    Seen("Under the beams, looking south", (106, -78), (104, -40), sheet="roof", look=14),
    Seen("The snowman, from the counter", (99, -62), (100, -42.7), sheet="roof", look=14, fov=45),
    Seen("The cone, from the attackers' side of the Alley", (72, -12), (91, -58), sheet="roof", look=16),
]
WHO = lambda x, z, dx, dz: {"surge": (x - dx, z - dz), "haze": (x + dx, z + dz)}
AREA.seen += [
    Seen("Coolant next to the ice machine", (103, -77), (87, -69), {"haze": (89, -70)}, "coolant", look=1.5, field=("coolant_field", (86, -67.5))),
    Seen("The same place without Coolant", (103, -77), (87, -69), {"haze": (89, -70)}, "coolant", look=1.5),
    Seen("North wall", (82, -66), (84, -78.5), WHO(84, -78.5, 1.8, 0), "agents", fov=45),
    Seen("North wall, east half", (99, -58), (100, -78.5), WHO(100, -78.5, 1.8, 0), "agents", fov=40),
    Seen("East wall", (97.5, -51), (110.5, -54), WHO(110.5, -54, 0, 1.8), "agents", fov=45),
    Seen("South wall, in the shade", (92, -50.5), (92, -37.5), WHO(92, -37.5, 1.6, 0), "agents", fov=45),
    Seen("West wall, south of B2", (80, -54.2), (65.5, -49.6), WHO(65.5, -49.6, 0, 1.1), "agents", fov=40),
    Seen("West wall, between the openings", (80, -67), (65.5, -66), WHO(65.5, -66, 0, 1.3), "agents", fov=40),
    Seen("Ice machine, from the west", (79.6, -67), (84.6, -58), {"surge": (82.3, -57.6), "haze": (84.8, -59.2)}, "agents", fov=55),
    Seen("Ice machine, from the south, in the shade", (89, -40), (91, -50.5), WHO(91, -50.5, 1.8, 0), "agents", fov=50),
    Seen("Ice machine, from the east", (110, -56), (97.5, -58), WHO(97.5, -58, 0, 1.8), "agents", fov=45),
    Seen("Ice machine, from the north", (90, -78), (91, -65.5), WHO(91, -65.5, 1.8, 0), "agents", fov=45),
    Seen("Cold store, from the north", (99, -57), (102, -45.5), WHO(102, -45.5, 1.8, 0), "agents", fov=45),
    Seen("Cold store, from the west", (80, -40), (94.5, -40), WHO(94.5, -40, 0, 1.4), "agents", fov=45),
    Seen("Freezer row, from the west", (62, -58), (70.5, -60), WHO(70.5, -60, 0, 1.4), "agents", fov=60),
    Seen("Freezer row, from the east", (85, -61), (79.5, -60), WHO(79.5, -60, 0, 1.4), "agents", fov=70),
    Seen("Stacked freezers, from the east", (92, -73), (77.5, -75), WHO(77.5, -75, 0, 1.8), "agents", fov=45),
    Seen("Shelf, from the Alley", (75, -30), (74, -41.5), WHO(74, -41.5, 1.4, 0), "agents", fov=50),
    Seen("Shelf, from the ice machine", (84, -51), (78.5, -46), WHO(78.5, -46, 0.8, 1.1), "agents", fov=60),
    Seen("Cool boxes and counter", (88, -76), (104, -58.5), {"surge": (107.5, -66), "haze": (104, -58.5)}, "agents", fov=45),
]

if __name__ == "__main__":
    AREA.run(__file__)
