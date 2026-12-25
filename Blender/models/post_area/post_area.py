"""post_area: the Post Office and its three streets of Boardwalk, put together from the finished pieces. Writes post_area.json."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.area import Area, Seen, plan_of  # noqa: E402

W, C, N = "harbor_walls_mist_", "harbor_walls_cream_", "harbor_walls_nets_"
ROOFS = {"clay": "harbor_walls_", "teal": "harbor_walls_teal_", "cream": C}      # the roof edges show the way: Clay to A, Teal to B, Cream in the middle
G, H = "harbor_ground_mist_", "harbor_details_"

rect = {a["id"]: a["rect"] for a in plan_of().areas}
(PX0, PZ0, PX1, PZ1), (MX0, _, MX1, MZ1), (AX0, AZ0, _, AZ1), (_, BZ0, BX1, BZ1) = rect["post"], rect["post_mid"], rect["post_a"], rect["post_b"]
assert (PX0, PZ0, PX1, PZ1, MX0, MX1, MZ1) == (-28, -100, 28, -60, -14, -2, -32), "the plan of the Post Office changed: lay everything again"
assert (AX0, AZ0, AZ1, BX1, BZ0, BZ1) == (-64, -76, -66, 64, -82, -70), "the plan of its streets changed: lay everything again"

AREA = Area(
    name="post_area",
    group=("post_office",),
    replaces=("post_office", "landmark_post_office", "cover_sorting_kiosk"),
    models=("harbor_walls_mist", "harbor_walls", "harbor_walls_teal", "harbor_walls_cream", "harbor_walls_nets", "harbor_ground_mist",
            "post_parcels", "start_cover", "start_details", "harbor_details", "post_rest"),
    overhead=("post_parcels", H + "cable", H + "sign", H + "plant_box", H + "vent", "start_details_paper_plane"),
    free=("post_rest", "harbor_walls_ridge", "harbor_walls_teal_ridge"),
    openings=("A3", "B3", "M2"),
    passages=(dict(id="Middle", name="The Post Office into the street to the square", line=[MX0, PZ1, MX1, PZ1]),
              dict(id="West", name="The Post Office into the street to the Bakery", line=[PX0, AZ0, PX0, AZ1]),
              dict(id="East", name="The Post Office into the street to the Cold Hall", line=[PX1, BZ0, PX1, BZ1])),
    sight_to=(("one point in this area and one in the finished Bakery, the square or the Cold Hall", (), ("bakery", "square", "basin", "cold_hall")),
              ("one point in this area and one in the finished Steps", (), ("steps", "steps_turn", "steps_n"))),
    most=60000,
    meshes=45,
    neighbors=("bakery_area", "basin_area", "cold_hall_area", "nets_area", "laundry_area"),
    still=(("fan_windmill", (0, -4, -4)),),
    unchanged="uploaded.json",
    far=140,
    views=(("FROM THE SOUTHWEST", (-0.55, 0.8, 0.6)), ("FROM THE NORTHEAST", (0.55, 0.8, -0.6)),
           ("FROM THE NORTHWEST", (-0.6, 0.75, -0.55)), ("FROM THE SOUTHEAST, with the sun", (0.6, 0.65, 0.6))),
    notes=[
        "Pieces that need no collision: `post_parcels`, `start_details`, everything of `harbor_details`, the roof ridges and `post_rest`. The collision list of `boardwalk_blocks` stays as it is.",
        "The uprights of the openings A3, B3 and M2 belong to the Bakery, the Cold Hall and the square. This area ends against them and adds none.",
        "The parcels stand on the flat middle of the kiosk, at exactly 12. The thin plates on its roof lie outside that spot.",
        "The paper airplane hangs in the northeast corner, because there players see it from the start and from the street to the Cold Hall.",
    ],
    known_problems=[
        "From the start of the defenders players look up steeply at the parcels, over the edge of the kiosk: only the top parcels and a slanted antenna show. From the yard, the square, the Bakery and the Cold Hall the whole pile or its upper half shows. From Steps the windmill hides most of it.",
        "On the longest lines an agent stands partly behind the edge of a building: in the pictures from 108 and 116 studs about half of the body shows. The longest line with a whole agent is 102 studs, from Steps to the kiosk.",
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


# --- the Post Office ---
corner("in", PX0, PZ0, 270, "cream")
corner("in", PX1, PZ0, 180, "cream")
corner("in", PX1, PZ1, 90, "cream")
corner("in", PX0, PZ1, 0, "cream")
row(PX0 + 1, PX1 - 1, (8, 0, 16, 4, 16, 0, 8), PZ0, "south", "cream")
row(PZ0 + 1, AZ0 - 1, (8, 0, 4, 0, 8), PX0, "east", "cream")
row(AZ1 + 1, PZ1 - 1, (4,), PX0, "east", "cream")
row(PZ0 + 1, BZ0 - 1, (8, 8), PX1, "west", "cream")
row(BZ1 + 1, PZ1 - 1, (8,), PX1, "west", "cream")
row(PX0 + 1, MX0 - 1, (8, 4), PZ1, "north", "cream")
row(MX1 + 1, PX1 - 1, (0, 8, 0, 8, 0, 8, 0), PZ1, "north", "cream")
for x, z, facing in ((PX0 - 0.5, AZ0 - 0.5, "east"), (PX0 - 0.5, AZ1 + 0.5, "east"), (PX1 + 0.5, BZ0 - 0.5, "west"), (PX1 + 0.5, BZ1 + 0.5, "west"),
                     (MX0 - 0.5, PZ1 + 0.5, "north"), (MX1 + 0.5, PZ1 + 0.5, "north")):
    post(x, z, facing)                                                          # into the streets. Here the color of the roof edges changes

# --- the street to the square, up to the uprights of the Basin ---
row(PZ1 + 1, MZ1 - 1, (8, 0, 8, 0, 8), MX0, "east", "cream")
row(PZ1 + 1, MZ1 - 1, (8, 0, 8, 0, 8), MX1, "west", "cream")

# --- the street to the Bakery ---
post(AX0 + 0.5, AZ0 - 0.5, "east", LOWER)                                       # its front lies inside the next wall
row(AX0 + 1, PX0 - 1, (8, 0, 16, 0, 8), AZ0, "south", "clay")
row(AX0 + 1, PX0 - 1, (8, 0, 16, 0, 8), AZ1, "north", "clay")

# --- the street to the Cold Hall, up to its uprights ---
row(PX1 + 1, BX1 - 1, (8, 0, 16, 0, 8), BZ0, "south", "teal")
corner("in", BX1, BZ0, 180, "teal")                                             # also the piece of wall beside B3, z -82 to -81
row(PX1 + 1, BX1 - 1, (8, 0, 16, 0, 8), BZ1, "north", "teal")
put("post_rest", 0, 0, 0)

# --- the floor of the yard: 4 x 4 slabs between borders of 2 ---
YARD = ("aAaA", "bAaA", "aAaB", "AaAa")                                         # rows from north to south. Capital: turned by 180 degrees
for j, line in enumerate(YARD):
    for i, kind in enumerate(line):
        put(f"{G}yard_{kind.lower()}", PX0 + 8.5 + 13 * i, 0, PZ0 + 6.5 + 9 * j, "north" if kind.islower() else "south")
for x in (-13, 13):
    put(G + "border_26", x, 0, PZ0 + 1, "south")
    put(G + "border_26", x, 0, PZ1 - 1, "north")
for z in (-89, -71):
    put(G + "border_18", PX0 + 1, 0, z, "east")
    put(G + "border_18", PX1 - 1, 0, z, "west")
for x, z, turn in ((PX0 + 1, PZ0 + 1, 0), (PX1 - 1, PZ0 + 1, 270), (PX1 - 1, PZ1 - 1, 180), (PX0 + 1, PZ1 - 1, 90)):
    put(G + "border_corner", x, 0, z, rotation=(0, turn, 0))

# --- the floor of the streets ---
MM, AM, BM = (MX0 + MX1) / 2, (AZ0 + AZ1) / 2, (BZ0 + BZ1) / 2
for z, long, facing in ((-55, 10, "north"), (-46, 8, "south"), (-37, 10, "south")):
    put(f"{G}street_{long}", MM, 0, z, facing)
for k in range(4):
    put(G + "lane_9", AX0 + 4.5 + 9 * k, 0, AM, "west" if k % 2 else "east")
for x, long, facing in ((32, 8, "west"), (41, 10, "east"), (51, 10, "west"), (60, 8, "east")):
    put(f"{G}street_{long}", x, 0, BM, facing)

# --- cover and landmark ---
x0, z0, x1, z1 = next(r for n, r, _, _ in plan.cover if n == "cover_sorting_kiosk")
put("start_cover_sorting_kiosk", (x0 + x1) / 2, 0, (z0 + z1) / 2)               # its front looks at the start of the defenders
put("post_parcels", -4, 12, -76.5)

# --- on the roofs ---
for x, z, color in ((-46, AM, "clay"), (46, BM, "teal")):                       # a cable over two streets, between two ridges. Not over the one to the square: there it would hang in front of the parcels
    for side in (-9.5, 9.5):
        put(ROOFS[color] + "ridge", x, ROOF, z + side)
    put(H + "cable", x, ROOF + 1.6, z, "west")
for x, z, facing, color in ((-36, -88, "west", "clay"), (-12, -106, "north", "clay"), (12, -106, "north", "teal"), (37, -92, "west", "teal"),
                            (-24, -52, "north", "clay"), (10, -52, "north", "teal"), (36, -60, "west", "teal")):
    put(ROOFS[color] + "ridge", x, ROOF, z, facing)

# --- details: on walls, above 8 ---
put("start_details_paper_plane", 23, 9.6, PZ0, "south")                       # the joke
put(H + "sign", PX0, 11.6, -84, "east")
put(H + "sign", 35, 11.6, BZ0, "south")
put(H + "vent", PX1, 9.4, -95, "west")
put(H + "vent", -58, 9.4, AZ1, "north")
put(H + "plant_box", -21, 8.6, PZ0, "south")
put(H + "plant_box", PX1, 8.6, -65, "west")
put(H + "plant_box", 58, 8.6, BZ1, "north")

# --- pictures ---
START = (-4, -94)
AREA.seen = [
    Seen("From the start toward the street to the Bakery", (-22, -94), (-30, -70), gray=True),
    Seen("From the start toward the street to the Cold Hall", (12, -94), (30, -75), gray=True),
    Seen("The start, from the west", (-26, -97), (4, -92), gray=True),
    Seen("The start, from the east", (26, -97), (-4, -92), gray=True),
    Seen("From the yard toward the street to the square", (-8, -62), (-8, -32), gray=True),
    Seen("From the square through M2", (-8, -28), (-8, -65), gray=True),
    Seen("The street to the square, looking south", (-8, -57), (-8, -30), gray=True),
    Seen("From the Bakery through A3", (-69, -71), (-28, -71), gray=True),
    Seen("The street to the Bakery, looking west", (-30, -71), (-64, -71), gray=True),
    Seen("From the Cold Hall through B3", (69, -75), (28, -77), gray=True),
    Seen("The street to the Cold Hall, looking east", (30, -76), (64, -75), gray=True),
    Seen("The yard, from the southeast corner", (26, -62), (-6, -80), gray=True),
    Seen("The yard, from the southwest corner", (-26, -62), (-4, -84), gray=True),
    Seen("From Steps, where the longest line begins", (13.75, 38.25), (-10, -64), gray=True, fov=50),
    Seen("From the Cold Hall, where its long line begins", (85.75, -63.5), (-26, -99), gray=True, fov=50),
    Seen("From the Bakery, where its long line begins", (-115.75, -60), (-16, -72), gray=True, fov=50),
    Seen("B3, x 64, z -82 to -80, from the Cold Hall", (69, -74.5), (64, -81.5), sheet="walls", look=7),
    Seen("The same corner, from the street", (54, -73), (64, -82), sheet="walls", look=7),
    Seen("B3, south side, from the street", (54, -79), (64, -69.5), sheet="walls", look=7),
    Seen("A3, north side, from the street", (-54, -69), (-64, -76.5), sheet="walls", look=7),
    Seen("A3, south side, from the street", (-54, -74), (-64, -65.5), sheet="walls", look=7),
    Seen("M2, west side, from the street", (-5, -42), (-14.5, -32), sheet="walls", look=7),
    Seen("M2, east side, from the street", (-11, -42), (-1.5, -32), sheet="walls", look=7),
    Seen("From the yard to the Bakery street", (-16, -90.5), (-28.5, -76), sheet="walls", look=8),
    Seen("From the yard to the Cold Hall street", (16, -62), (28.5, -76), sheet="walls", look=8),
    Seen("The paper airplane, from the start", START, (23, -100), sheet="walls", look=10.5, fov=40),
    Seen("The paper airplane, from below", (18, -90), (23, -100), sheet="walls", look=10.5, fov=45),
    Seen("The paper airplane, from the southwest", (12, -72), (23, -100), sheet="walls", look=10, fov=30),
]
PAIR = lambda x, z, dx, dz=0: {"surge": (x - dx, z - dz), "haze": (x + dx, z + dz)}
LONG = (                                                                        # the farthest places from where a whole agent shows. Further away it is only a slit
    ("Kiosk, south side, from Steps, 102 studs", (13.75, 35.75), (-10.5, -63.8)),
    ("Northwest corner of the yard, from the Cold Hall, 116 studs", (85.75, -63.25), (-25, -98.8)),
    ("West wall of the street to the square, from Steps, 108 studs", (9.75, 59.75), (-12.8, -46)),
)
for label, eye, at in LONG:
    AREA.seen += [Seen(f"{label}, {how}", eye, at, {who: at}, "long", fov=fov) for who, fov, how in (("surge", 70, "normal view"), ("surge", 20, "through the scope"), ("haze", 20, "through the scope"))]
AREA.seen += [
    Seen("Kiosk, east side, from the Cold Hall, 83 studs", (88.75, -64.25), (9.2, -85), PAIR(9.2, -85, 0, 1.4), "agents", fov=30),
    Seen("Kiosk, west side, from the Bakery, 66 studs", (-82.25, -63.25), (-17.2, -75.5), PAIR(-17.2, -75.5, 0, 1.4), "agents", fov=30),
    Seen("South wall of the yard, from the Bakery, 70 studs", (-67.25, -73.25), (2, -61.2), {"haze": (2, -61.2)}, "agents", fov=20),
    Seen("Kiosk, south side, sun and shade", (-8, -50), (-9, -64), PAIR(-9, -63.8, 1.6), "agents", fov=45),
    Seen("Kiosk, east side, sun", (22, -76), (9, -76), PAIR(9.2, -76, 0, 1.6), "agents", fov=50),
    Seen("Kiosk, west side, shade", (-27, -76), (-17, -76), PAIR(-17.2, -76, 0, 1.6), "agents", fov=60),
    Seen("Kiosk, north side, shade", (-4, -99), (-4, -89), PAIR(-4, -89.2, 1.6), "agents", fov=60),
    Seen("Kiosk, past the southeast edge", (20, -62), (8, -74), {"haze": (9.1, -72)}, "agents", fov=50),
    Seen("North wall of the yard, sun", (-8, -89.5), (-10, -99), PAIR(-10, -98.8, 1.6), "agents", fov=60),
    Seen("West wall of the yard, sun", (-18, -90), (-27, -90), PAIR(-26.8, -90, 0, 1.6), "agents", fov=60),
    Seen("South wall of the yard, shade", (14, -74), (16, -61), PAIR(16, -61.2, 1.6), "agents", fov=50),
    Seen("East wall of the yard, shade", (14, -90), (27, -91), PAIR(26.8, -91, 0, 1.6), "agents", fov=50),
    Seen("Street to the square, west wall, sun", (-4, -46), (-13, -46), PAIR(-12.8, -46, 0, 1.6), "agents", fov=60),
    Seen("Street to the square, east wall, shade", (-12, -46), (-3, -46), PAIR(-3.2, -46, 0, 1.6), "agents", fov=60),
    Seen("Street to the Bakery, north wall, sun", (-44, -67.5), (-46, -75), PAIR(-46, -74.8, 1.6), "agents", fov=70),
    Seen("Street to the Bakery, south wall, shade", (-44, -74.5), (-46, -67), PAIR(-46, -67.2, 1.6), "agents", fov=70),
    Seen("Street to the Cold Hall, north wall, sun", (44, -72), (46, -81), PAIR(46, -80.8, 1.6), "agents", fov=60),
    Seen("Street to the Cold Hall, south wall, shade", (44, -80), (46, -71), PAIR(46, -71.2, 1.6), "agents", fov=60),
]
PARCELS = (("the start of the defenders", START, 95), ("the yard, southeast", (20, -63), 55), ("the square, in line with M2", (-8, -12), 30), ("the south of the square", (-10, 20), 25), ("Steps", (8, 40), 22),
           ("the Bakery, through A3", (-100, -73), 25), ("the Bakery, further away", (-112, -60), 25), ("the Cold Hall, further away", (110, -66), 25), ("the street to the Cold Hall", (55, -76), 35))
AREA.seen += [Seen(f"The parcels, from {where}, outline", eye, (-4, -76.5), sheet="parcels_outline", look=24, fov=fov, outline="post_parcels") for where, eye, fov in PARCELS]
AREA.seen += [Seen(f"The parcels, from {where}", eye, (-4, -76.5), sheet="parcels", look=24, fov=fov) for where, eye, fov in PARCELS]
if __name__ == "__main__":
    AREA.run(__file__)
