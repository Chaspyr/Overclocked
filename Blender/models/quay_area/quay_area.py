"""quay_area: the Quay of Boardwalk, put together from the finished pieces. Writes quay_area.json."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.area import Area, Seen  # noqa: E402

W, R, G, Q, C, D, H = "harbor_walls_sand_", "harbor_walls_", "harbor_ground_sand_", "harbor_ground_", "quay_cover_", "quay_details_", "harbor_details_"
NETS = [-98, 42, -98, 52]                                                       # the passage to Nets, not an opening in the list of the plan

AREA = Area(
    name="quay_area",
    group="quay",
    replaces=("quay", "landmark_quay", "cover_fish_stall", "cover_bollard_crates"),
    models=("harbor_walls_sand", "harbor_walls", "harbor_ground_sand", "harbor_ground", "quay_lighthouse", "quay_cover", "quay_details", "harbor_details", "quay_rest"),
    overhead=("quay_lighthouse", D + "gull", D + "net", H + "lamp_post", H + "vent", H + "plant_box", H + "sign"),
    free=("quay_rest", R + "ridge", Q + "quay_16", Q + "quay_4", D + "mooring_poles", D + "life_ring"),
    openings=("A1",),
    passages=(dict(id="Nets", name="Quay to Nets", line=NETS),),
    sight_to=("bakery",),
    most=80000,
    meshes=35,
    neighbors=("bakery_area", "basin_area"),
    still=(("fan_windmill", (0, -4, -4)),),
    unchanged="uploaded.json",
    far=110,
    views=(("FROM THE SOUTHWEST, over the water", (-0.75, 0.5, 0.6)), ("FROM THE NORTHEAST", (0.6, 0.75, -0.6)),
           ("FROM THE NORTHWEST, over the water", (-0.8, 0.4, -0.55)), ("FROM THE SOUTHEAST, with the sun", (0.6, 0.75, 0.6))),
    notes=[
        "The railing and the quay wall fit without a filler piece: 16 + 16 + 16 + 16 + 4 + 4 + 4 is exactly 76. The posts stand 4 studs apart in one rhythm with those of the Bakery.",
        "North of the opening to Nets, the plain wall in `quay_rest` between x -97 and -94 faces the passage. It stays plain until Nets is finished.",
        "`harbor_walls_sand_wall_16` and `harbor_walls_sand_corner_in` are not used here. They are in the file because Nets will need them, and an uploaded file can't change.",
        "Pieces that need no collision: everything of `quay_details` and `harbor_details`, `harbor_walls_ridge`, `quay_lighthouse` and `quay_rest`. The collision list of `boardwalk_blocks` stays as it is.",
    ],
)
plan, put = AREA.plan, AREA.put

# --- lines of the plan ---
X0, Z0, X1, Z1 = AREA.rect                                                      # the floor
A1 = next(o["line"] for o in plan.data["openings"] if o["id"] == "A1")
TOP, ROOF = 12, plan.roof
assert (X0, Z0, X1, Z1) == (-112, -24, -98, 52) and A1 == [X0, Z0, X1, Z0] and NETS[0] == X1 and NETS[3] == Z1, "the plan of the Quay changed: lay everything again"


def row(start, end, pieces, wall, facing):
    """Walls with their roof edge along a side, that must fit exactly between two places. wall: the line of the floor.
    0 is an end, 1 wide and as high as wall and roof edge together. "shop" is a closed shop front of 8."""
    way = 1 if end > start else -1
    deep = {"north": 0.5, "west": 0.5, "south": -0.5, "east": -0.5}[facing]     # the walls stand in the building
    t = start
    for p in pieces:
        w = {0: 1, "shop": 8}.get(p, p)
        mid = t + way * w / 2
        x, z = (mid, wall + deep) if facing in ("north", "south") else (wall + deep, mid)
        put(W + ("end" if p == 0 else "shop_8" if p == "shop" else f"wall_{p}"), x, 0, z, facing)
        if p:
            put(f"{R}roof_{w}", x, TOP, z, facing)
        t += way * w
    assert t == end, f"the walls from {start} to {end} end at {t}: choose other sizes"


# --- walls ---
put(W + "upright", X1 + 0.5, 0, Z0 + 1.5, "west")                               # A1, beside the side of the upright of the Bakery
row(Z0 + 2, NETS[1] - 1, ("shop", 8, 0, 8, 8, 0, 8, "shop", 0, 4, 8), X1, "west")     # the long east wall
put(W + "upright", X1 + 0.5, 0, NETS[1] - 0.5, "west")                          # the passage to Nets
put(W + "upright", X1 - 0.5, 0, Z1 + 0.5)
row(X1 - 1, X0 + 3, (0, 8, 0), Z1, "north")                                     # the south wall
put(W + "corner_out", X0 + 1.5, 0, Z1 + 1.5)
put(R + "roof_out", X0 + 1.5, TOP, Z1 + 1.5)
SOUTH = 64                                                                      # here the plain blocks of Nets begin
row(Z1 + 3, SOUTH, (8, 0), X0, "west")                                          # along the water
put("quay_rest", 0, 0, 0)

# --- floor: decks of 10 across the path, between borders of 2 ---
for k, (kind, turn) in enumerate((("a", 0), ("b", 180), ("a", 0), ("a", 180), ("b", 0), ("a", 180), ("a", 0), ("b", 180))):   # from north to south
    put(f"{G}deck_{kind}", (X0 + X1) / 2, 0, Z0 + 4.625 + 9.25 * k, rotation=(0, turn, 0))
for k in range(4):
    for x, facing in ((X0 + 1, "east"), (X1 - 1, "west")):
        put(G + "border_18", x, 0, Z0 + 9.25 + 18.5 * k, facing)
put(G + "border_10", (X0 + X1) / 2, 0, Z1 - 1, "north")
put(Q + "border_corner", X0 + 1, 0, Z1 - 1, rotation=(0, 90, 0))
put(Q + "border_corner", X1 - 1, 0, Z1 - 1, rotation=(0, 180, 0))

# --- quay wall and railing, just outside the floor ---
EDGE = X0 - 0.25
t = Z0
IN = 0.01                                                                       # so its first end lies inside the corner of the Bakery, not in one plane with it
for w in (16, 16, 16, 16, 4, 4, 4):
    put(f"{Q}quay_{w}", EDGE + IN, 0, t + w / 2 + IN, "west")
    put(f"{Q}railing_{w}", EDGE, 0, t + w / 2, "west")
    t += w
assert t == Z1
for k in range(3):                                                              # below the building
    put(Q + "quay_4", EDGE + IN, 0, Z1 + 2 + 4 * k + IN, "west")

# --- cover ---
for name, (x0, z0, x1, z1), _, _ in plan.cover:
    if AREA.mine((x0 + x1) / 2, (z0 + z1) / 2):
        put(C + name.removeprefix("cover_"), (x0 + x1) / 2, 0, (z0 + z1) / 2)

# --- on the roofs ---
put("quay_lighthouse", -91, ROOF, 10)
for x, z, facing in ((-91.5, -10, "west"), (-90, 0.5, "north"), (-79.5, 16.5, "north"), (-91, 23, "north"), (-90, 30, "west"), (-104, 57, "north")):
    put(R + "ridge", x, ROOF, z, facing)

# --- details: on walls above 8, or outside the railing ---
LAMPS = (28, 46)
for z in LAMPS:                                                                 # in the water, the lamp toward the street
    put(H + "lamp_post", X0 - 2.6, 0, z, "east")
# the top of the bent pipe above its lamp lies at (0.51, -0.5, 11.63) from its origin, before it is turned
put(D + "gull", X0 - 2.6 + 0.5, 11.63, LAMPS[0] - 0.51, "east")
put(D + "net", X1, 8.5, 7, "west")
put(H + "vent", X1, 9.4, -10, "west")
put(H + "plant_box", X1, 8.6, 16, "west")
put(H + "plant_box", X1, 8.6, 37, "west")
put(H + "sign", X1, 11.6, -5.5, "west")
put(H + "sign", X1, 11.6, 28.5, "west")
for z in (-4, 36):                                                              # between two fenders
    put(D + "life_ring", X0 - 0.5, -2.6, z, "west")
for z in (4, 22, 58):
    put(D + "mooring_poles", X0 - 4.5, 0, z, "west")

# --- pictures ---
AREA.seen = [
    Seen("From the passage to Nets, looking in", (-96.5, 49.5), (-107, 26), gray=True),
    Seen("A1, from the Bakery looking south", (-103, -28), (-105, 10), gray=True),
    Seen("A1, from the Quay looking north", (-105, -5), (-104, -40), gray=True),
    Seen("The fish stall, from the south", (-104, 27), (-108, 12), gray=True),
    Seen("From behind the stall, looking north past its edge", (-105.2, 19.4), (-104, -30)),
    Seen("From behind the stall, looking south past its edge", (-105.2, 8.6), (-103, 50), gray=True),
    Seen("From behind the crates, looking south", (-100, -12.5), (-104, 20), gray=True),
    Seen("From behind the crates, looking north", (-100, -4), (-105, -40)),
    Seen("Along the railing, looking north", (-110.5, 40), (-112, 0), look=2),
    Seen("The seagull, from the passage to Nets", (-100, 40), (-114, 28), look=11, fov=45),
    Seen("The seagull, from the stall", (-104, 19), (-114, 28), look=11, fov=45),
    Seen("Up along the east wall", (-109, -16), (-98, 10), look=9),
    Seen("The lighthouse, from the Quay", (-109, 34), (-91, 10), look=20),
]
# the only free line of 126 studs runs at an angle: past the east side of the stall, the west side of the bread van and the crates of the Bakery
FAR_N, FAR_S = (-113.8, -74.6), (-100.6, 50.6)
PAIR = lambda x, z, d: {"surge": (x - d, z), "haze": (x + d, z)}
for way, eye, there in (("north", (-101.5, 50.5), FAR_N), ("south", (-114.2, -74.5), FAR_S)):
    for how, low in (("standing", ()), ("crouching", ("surge", "haze"))):
        for fov, label in ((70, "normal view"), (20, "through the scope")):
            AREA.seen.append(Seen(f"The long line to the {way}, {how}, {label}", eye, there, PAIR(*there, 0.75), "long", fov=fov, crouch=low, look=4.5 if not low else 3.4))
AREA.seen += [                                                                 # crouching at the north end, the gap is one player wide
    Seen("The long line to the north, Haze crouching, through the scope", (-101.5, 50.5), FAR_N, {"haze": (FAR_N[0] - 0.75, FAR_N[1])}, "long", fov=20, crouch=("haze",), look=3.4),
    Seen("Scope to the north, players in A1", (-103, 50.5), (-103.5, -25), PAIR(-103.5, -25, 1.4), "long", fov=20),
    Seen("Scope to the south, from A1", (-104, -23), (-101.8, 50.6), PAIR(-101.8, 50.6, 1.5), "long", fov=20),
]
WHO = lambda x, z, dx, dz: {"surge": (x - dx, z - dz), "haze": (x + dx, z + dz)}
AREA.seen += [
    Seen("East wall, in the shade", (-110.8, 8), (-99.4, 0), WHO(-99.4, 0, 0, 1.6), "agents", fov=45),
    Seen("In front of a shop front", (-110.8, 30), (-99.4, 24), WHO(-99.4, 24, 0, 1.6), "agents", fov=45),
    Seen("East wall, along the wall", (-103, 40), (-99.6, 8), WHO(-100.4, 8, 0.9, 0), "agents", fov=30),
    Seen("South wall", (-105, 34), (-105, 50.6), WHO(-105, 50.6, 1.8, 0), "agents", fov=45),
    Seen("South wall, from A1", (-104, -23), (-103, 50.6), WHO(-103, 50.6, 1.8, 0), "agents", fov=20),
    Seen("Fish stall, from the south, in the sun", (-107, 36), (-109, 19.4), WHO(-108.6, 19.4, 1.3, 0), "agents", fov=40),
    Seen("Fish stall, from the north, in the shade", (-106, -8), (-109, 8.6), WHO(-108.6, 8.6, 1.3, 0), "agents", fov=40),
    Seen("Fish stall, from the street", (-99.5, 14), (-104.6, 14), WHO(-104.6, 14, 0, 1.6), "agents", fov=75),
    Seen("Crates, from the south", (-104, 8), (-100, -4.6), WHO(-100, -4.6, 1.1, 0), "agents", fov=45),
    Seen("Crates, from the Bakery", (-105, -36), (-100.5, -11.2), WHO(-100.5, -11.2, 1.3, 0), "agents", fov=35),
    Seen("Against the railing, from the wall", (-99.2, 34), (-110.8, 30), WHO(-110.8, 30, 0, 1.6), "agents", fov=45),
    Seen("In the opening A1, from the south wall", (-105, 49), (-104, -23.5), WHO(-104, -23.5, 1.8, 0), "agents", fov=20),
]
# most of the map lies too close behind a roof to see it. These are places from which it shows
LIGHT = (("the south of the Quay", (-110.5, 45), 38), ("the stall", (-110.5, 21), 55), ("A1", (-110.5, -22), 40), ("the railing of the Bakery", (-114, -50), 30),
         ("the north wall of the Bakery", (-104, -74), 26), ("the northeast of the square", (28, -25), 20), ("the north of the square", (6, -17), 24), ("the southeast of the square", (30, 10), 20))
AREA.seen += [Seen(f"The lighthouse, from {where}", at, (-91, 10), sheet="lighthouse", look=25, fov=fov, outline="quay_lighthouse") for where, at, fov in LIGHT]
AREA.seen += [Seen(f"The lighthouse, from {where}", at, (-91, 10), sheet="roof", look=25, fov=fov) for where, at, fov in LIGHT]
AREA.seen += [Seen("The shared roof, from A2", (-57, -30), (-80, -5), sheet="roof", look=16)]

if __name__ == "__main__":
    AREA.run(__file__)
