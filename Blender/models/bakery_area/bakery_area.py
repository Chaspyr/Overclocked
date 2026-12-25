"""bakery_area: the Bakery of Boardwalk, put together from the finished pieces. Writes bakery_area.json."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.area import Area, Seen, _file  # noqa: E402

AREA = Area(
    name="bakery_area",
    group="bakery",
    replaces=("bakery", "landmark_bakery", "cover_bakery_shop", "cover_oven", "cover_bread_van", "cover_flour_silo", "cover_flour_sacks", "cover_bread_racks", "cover_crates"),
    models=("harbor_walls", "harbor_ground", "bakery_oven", "bakery_shop", "bakery_cover", "crate", "harbor_details", "bakery_rest"),
    overhead=("bakery_oven_chimney", "harbor_details_cable", "harbor_details_lamp_post", "harbor_details_sign", "harbor_details_plant_box",
              "harbor_details_vent", "harbor_details_pipe", "harbor_details_pipe_corner"),
    free=("bakery_rest", "harbor_walls_ridge", "harbor_ground_quay_16", "harbor_ground_quay_4", "harbor_ground_quay_corner",
          "harbor_details_letter_a"),
    notes=[
        "`bakery_rest` is an extra model that the request doesn't name. It holds the plain roofs behind the finished walls, the plain walls that other areas see, and the ground below them. It also closes the slit between the two crates. Without it there would be holes in the roofs, and players could look between the crates.",
        "The walls are 1 stud deep, not 2, because the plain blocks of the Post Office, the West Drain and the Quay begin 1 stud behind the front. All openings and collision boxes stay the same.",
        "The railing is a closed panel, because its collision is a solid wall of 3 high.",
        "Pieces that need no collision: everything of `harbor_details`, `harbor_walls_ridge`, `bakery_oven_chimney` and `bakery_rest`. The collision list of `boardwalk_blocks` stays as it is.",
        "In the bread racks, the shelves between 3 and 6 studs are closed drawers, so agents stand out in front of them.",
    ],
)
plan = AREA.plan
put = AREA.put

# --- lines of the plan ---
X0, Z0, X1, Z1 = AREA.rect                                                      # the floor
SHORE = max(r[2] for r in plan.data["water"] if r[2] < X1 and r[0] < X0)        # west of this line lies water
line = {o["id"]: o["line"] for o in plan.data["openings"]}
A1, A2, A3 = line["A1"], line["A2"], line["A3"]
cover = {c["what"]: c for c in plan.data["cover"]}
HALF = 0.5                                                                      # half the depth of a wall
TOP = 12                                                                        # height of the walls, where the roof edge begins

assert A1[1] == Z1 and A2[0] == A3[0] == X1 and A3[1] == Z0, "the openings no longer lie on the sides of the floor"


def walls(kind, h, start, way, sizes, line, facing):
    """A row of pieces along a side. way: 1 or -1 along the side. Returns where it ends."""
    for w in sizes:
        mid = start + way * w / 2
        x, z = (mid, line) if facing in ("north", "south") else (line, mid)
        put(f"harbor_walls_{kind}_{w}", x, h, z, facing)
        start += way * w
    return start


def side(start, end, sizes, line, facing):
    """A row of walls with its roof edge, that must fit exactly between two places."""
    way = 1 if end > start else -1
    for kind, h in (("wall", 0), ("roof", TOP)):
        got = walls(kind, h, start, way, sizes, line, facing)
        assert got == end, f"the walls from {start} to {end} end at {got}: choose other sizes"


def corner(kind, x, z, turn):
    for name, h in ((f"corner_{kind}", 0), (f"roof_{kind}", TOP)):
        put(f"harbor_walls_{name}", x, h, z, rotation=(0, turn, 0))


# --- walls. They stand in the building, 1 deep, with their front on the line of the floor ---
LEG = 3                                                                         # the outer corner, along both sides
corner("out", SHORE + 1.5, Z0 - 1.5, 90)
side(SHORE + LEG, X1 - 1, (4, 16, 16, 8), Z0 - HALF, "south")                   # north side, ends with the letter
put("harbor_walls_upright", X1 - HALF, 0, Z0 - HALF, "south")             # A3, the wall runs on behind it

BACK = Z0 - 40                                                                  # the northern end of the building
side(Z0 - LEG, BACK + 1, (16, 16, 4), SHORE + HALF, "west")                     # north of the site, along the water
put("harbor_walls_end", SHORE + HALF, 0, BACK + HALF, "west")

put("harbor_walls_upright", X1 + HALF, 0, A3[3] + HALF, "west")                 # east side, between A3 and A2
side(A3[3] + 1, A2[1] - 1, (16, 4), X1 + HALF, "west")
put("harbor_walls_upright", X1 + HALF, 0, A2[1] - HALF, "west")
put("harbor_walls_upright", X1 + HALF, 0, A2[3] + HALF, "west")
side(A2[3] + 1, Z1 - 1, (8,), X1 + HALF, "west")
corner("in", X1, Z1, 90)
side(X1 - 1, A1[2] + 1, (16, 16), Z1 + HALF, "north")                           # south side
put("harbor_walls_upright", A1[2] + HALF, 0, Z1 + HALF, "north")
put("bakery_rest", 0, 0, 0)

# --- floor: a border of 2 around tiles of 16 ---
TILES = [["a", "a", "b"], ["a", "a", "a"], ["b", "a", "b"]]                     # from north to south, from west to east. "b" stays out of the plant area
TURNS = [[0, 90, 270], [180, 90, 270], [180, 270, 0]]
for row in range(3):
    for col in range(3):
        put(f"harbor_ground_tile_{TILES[row][col]}", X0 + 10 + 16 * col, 0, Z0 + 10 + 16 * row, rotation=(0, TURNS[row][col], 0))
assert (X1 - X0, Z1 - Z0) == (52, 52), "the floor has another size: lay the tiles again"
for k in range(3):
    for z, facing in ((Z0 + 1, "south"), (Z1 - 1, "north")):
        put("harbor_ground_border_16", X0 + 10 + 16 * k, 0, z, facing)
    for x, facing in ((X0 + 1, "east"), (X1 - 1, "west")):
        put("harbor_ground_border_16", x, 0, Z0 + 10 + 16 * k, facing)
for x, z, turn in ((X0 + 1, Z0 + 1, 0), (X1 - 1, Z0 + 1, 270), (X1 - 1, Z1 - 1, 180), (X0 + 1, Z1 - 1, 90)):
    put("harbor_ground_border_corner", x, 0, z, rotation=(0, turn, 0))

# --- quay and railing, just outside the floor ---
Q = 0.25
start = Z0
for w in (16, 16, 16, 4):
    for name in ("quay", "railing"):
        put(f"harbor_ground_{name}_{w}", X0 - Q, 0, start + w / 2, "west")
    start += w
assert start == Z1
for z in (Z0 - Q, Z1 + Q):
    put("harbor_ground_quay_corner", X0 - Q, 0, z)
put("harbor_ground_quay_4", (X0 + SHORE) / 2, 0, Z0 - Q, "north")
put("harbor_ground_railing_4", (X0 + SHORE) / 2, 0, Z0 - Q, "north")
put("harbor_ground_quay_4", (X0 + SHORE) / 2, 0, Z1 + Q, "south")
put("harbor_ground_railing_end", X0 + 1.75, 0, Z1 + Q, "north")                 # its light post stands beside A1
start = Z0 - 0.01                                                              # its first end is hidden in the piece around the corner
for w in (16, 16, 4, 4):                                                        # below the building north of the site
    put(f"harbor_ground_quay_{w}", SHORE - Q, 0, start - w / 2, "west")
    start -= w


# --- cover and landmark ---
def middle(what):
    x0, z0, x1, z1 = cover[what]["rect"]
    return (x0 + x1) / 2, (z0 + z1) / 2


for what, piece in (("Bakery shop", "bakery_shop"), ("Oven", "bakery_oven_oven"), ("Bread van", "bakery_cover_bread_van"), ("Flour silo", "bakery_cover_flour_silo"),
                    ("Flour sacks", "bakery_cover_flour_sacks"), ("Bread racks", "bakery_cover_bread_racks")):
    x, z = middle(what)
    put(piece, x, 0, z)
OX, OZ = middle("Oven")
put("bakery_oven_chimney", OX, cover["Oven"]["height"], OZ)
x0, z0, x1, z1 = cover["Crates"]["rect"]
put("crate", x0 + 2, 0, (z0 + z1) / 2)
put("bakery_cover_crate_half", x0 + 5, 0, (z0 + z1) / 2)

# --- details: on walls above 6, on roofs, or outside the railing ---
D = "harbor_details_"
ROOF = plan.roof
put(D + "letter_a", -68, 9.5, Z0, "south")                                      # the same place as in the block version
for z in (Z0 + 12, Z1 - 12):                                                    # in the water, the lamp toward the street
    put(D + "lamp_post", X0 - 2, 0, z, "east")
for x in (OX - 2.6, OX + 2.6):                                                  # from a ridge on the roof to the chimney
    put(D + "cable", x, ROOF + 1.6, OZ - 5.4 - 8, "west")
RIDGE = OZ - 5.4 - 16 - 1.5                                                     # the cables end at the front of this ridge
for x in (OX - 12, OX, OX + 12, OX + 22):
    put("harbor_walls_ridge", x, ROOF, RIDGE)
for x in (OX - 14, OX, OX + 14):
    put("harbor_walls_ridge", x, ROOF, RIDGE - 14)
for x in (-88, -76):
    put("harbor_walls_ridge", x, ROOF, -19)
put("harbor_walls_ridge", -58, ROOF, -54, "west")
FAN = SHORE + LEG + 2                                                           # on the plain wall_4 of the north side
put(D + "vent", FAN, 9.2, Z0, "south")
for h in (12.2, 16.2):                                                          # a pipe out of its top, to a bend above the roof
    put(D + "pipe", FAN, h, Z0, rotation=(0, 180, 90))
put(D + "pipe_corner", FAN, 19.2, Z0, "south")
put(D + "plant_box", X1, 8.1, A2[1] - 3, "west")                                # on the wall_4 beside A2
put(D + "sign", -89, 11.6, Z0, "south")                                         # between two walls, where it never covers the letter
put(D + "sign", A1[2] + 1.6, 11.6, Z1, "north")                                 # beside A1

# --- pictures ---
eye = lambda x, z: (x, z)
AREA.seen = [
    Seen("A1, from the Quay looking in", (-105, -23), (-93, -52), gray=True),
    Seen("A2, from the West Drain looking in", (-62.5, -39), (-92, -48), gray=True),
    Seen("A3, from the Post Office looking in", (-62.5, -71), (-92, -62), gray=True),
    Seen("From the Oven toward A1", (-99, -52), (-105, -24)),
    Seen("From the Oven toward A2", (-85, -48), (-64, -39)),
    Seen("From the Oven toward A3", (-85, -60), (-64, -71)),
    Seen("Along the railing, looking north", (-114.5, -27), (-114.5, -76)),
    Seen("Along the railing, looking south", (-114.5, -74), (-113.5, -24)),
    Seen("The shop, from the plant area", (-88, -46), (-76, -31), look=6),
]
WHO = lambda x, z, dx, dz: {"surge": (x - dx, z - dz), "haze": (x + dx, z + dz)}
AREA.seen += [
    Seen("30 studs, north wall", (-104, -45), (-104, -74.5), WHO(-104, -74.5, 2, 0), "agents", fov=40),
    Seen("70 studs, north wall, from the Quay", (-111, -5), (-104.6, -74.5), WHO(-104.6, -74.5, 1.3, 0), "agents", fov=20),
    Seen("30 studs, east wall", (-84, -57), (-65.5, -57), WHO(-65.5, -57, 0, 2), "agents", fov=40),
    Seen("30 studs, shop", (-83.5, -62), (-77, -33.5), WHO(-77, -33.5, 1.8, 0), "agents", fov=40),
    Seen("30 studs, south wall", (-83, -54), (-92, -25.5), WHO(-92, -25.5, 1.8, 0), "agents", fov=40),
    Seen("30 studs, oven from the south", (-90, -26), (-90, -48.5), WHO(-90, -48.5, 2, 0), "agents", fov=40),
    Seen("30 studs, oven from the east", (-65, -60), (-84.5, -57), WHO(-84.5, -57, 0, 2), "agents", fov=40),
    Seen("30 studs, van from the south", (-103, -20), (-101, -34.5), WHO(-101, -34.5, 2, 0), "agents", fov=40),
    Seen("70 studs, van from the Quay", (-106, 34), (-103.5, -34.5), WHO(-103.5, -34.5, 1.7, 0), "agents", fov=20),
    Seen("30 studs, silo from the west", (-108, -45), (-79.5, -48.3), WHO(-79.5, -48.3, 0, 1.4), "agents", fov=40),
    Seen("30 studs, bread racks from the west", (-106, -71), (-77.5, -71), WHO(-77.5, -71, 0, 2), "agents", fov=40),
    Seen("Flour sacks and crates from the site", (-88, -47), (-83, -37), WHO(-83, -36.5, 1.6, 0), "agents", fov=50),
]

if __name__ == "__main__":
    AREA.run(__file__)
