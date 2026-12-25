"""bayonet: a military bayonet that is held as a knife, as detailed as the baseline guns."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.body import loft

# --- measurements in studs, seen from the grip. The blade points to -Y, +X is the side the player sees ---
FREE = (-0.22, 0.20)            # the bare handle
HANDLE = ((0.215, 0.195), (0.235, 0.212))   # width and height over the ribs: at the ends, in the middle
RIBS, GROOVE, BACK = 7, 0.013, 0.009  # ribs around the handle, depth of the grooves between them, how far the smooth back and belly rise above the ribs
RING_Y, RING_Z = -0.3025, 0.256  # center of the ring
RING_OUT, RING_IN, RING_LONG, RING_SIDES = 0.132, 0.073, 0.105, 16
TIP = (-1.42, -0.029)           # y and z of the point
T = 0.044                       # half the thickness of the blade
BLOCK_X, BLOCK_TOP, BLOCK_END = 0.122, 0.110, 0.424

flat = math.cos(math.pi / RING_SIDES)
MODEL = Model(
    name="bayonet",
    kind="weapon",
    size=(0.32, 1.75, 0.5),
    slack=0.1,
    max_triangles=4500,
    origin="custom",
    own_colors={"Steel": "282A2E", "Bolt": "565B63", "Metal": "1C1D20", "Poly": "151618", "Hole": ("060607",)},
    colors=["Steel", "Bolt", "Metal", "Poly", "Hole"],
    weapon=Weapon("knife", agents=("surge", "haze"), free=FREE, right=((0.01, 0, -0.015), (-11, 20, 7)),
                  beside=(("baseline_guns/ak47/ak47.fbx", ()), ("baseline_guns/desert_eagle/desert_eagle.fbx", ()),
                          ("baseline_guns/pistol/pistol.fbx", ("Silencer",)))),
    request="Blender/requests/008-bayonet.md",
    closeups=[
        Closeup("first person side", at=(0, -0.25, 0.05), size=1.0, view=(0.45, 1, 0.9)),
        Closeup("guard and ring, front", at=(0, -0.33, 0.1), size=0.7, view=(0.7, -1, 0.35)),
        Closeup("guard and ring, behind", at=(0, -0.28, 0.12), size=0.65, view=(0.6, 1, 0.4)),
        Closeup("end block, behind", at=(0, 0.33, 0), size=0.45, view=(0.55, 1, 0.6)),
        Closeup("end block, player's side", at=(0, 0.3, 0), size=0.45, view=(1, 0.15, 0.25)),
        Closeup("end block, other side", at=(0, 0.3, 0), size=0.45, view=(-1, 0.45, 0.35)),
        Closeup("button", at=(0.13, 0.34, -0.03), size=0.22, view=(1, 0.5, 0.4)),
        Closeup("blade, groove and ground edge", at=(0, -0.68, 0), size=0.65, view=(1, -0.35, 0.2)),
        Closeup("the point", at=(0, -1.2, 0), size=0.6, view=(1, -0.5, 0.35)),
        Closeup("handle", at=(0, 0, 0), size=0.6, view=(1, 0.3, 0.55)),
    ],
    notes=[
        f"Tip of the blade: (0, {TIP[0]:g}, {TIP[1]:g}).",
        f"Ring: center (0, {RING_Y:g}, {RING_Z:g}), axis along Y, {2 * RING_OUT:.3f} across outside, the hole is {2 * RING_IN * flat:.3f} "
        f"to {2 * RING_IN:.3f} across, {RING_LONG:g} long.",
        f"Handle over the ribs: {HANDLE[0][0]:g} wide and {HANDLE[0][1]:g} high at the ends, {HANDLE[1][0]:g} wide and {HANDLE[1][1]:g} high in the "
        f"middle. With the smooth back and belly it is {HANDLE[0][1] + 2 * BACK:.3f} and {HANDLE[1][1] + 2 * BACK:.3f} high. The grooves are {GROOVE:g} deep. Free length {FREE[1] - FREE[0]:.2f}, from y {FREE[0]:g} to {FREE[1]:g}.",
    ],
    known_problems=[],
    rounds=5,
)


def oval(y, w, h, z=0.0):
    """A cross-section of the handle: w wide and h high, with two cuts on every corner."""
    a, b = w / 2, h / 2
    k, q = 0.60 * b, 0.19 * b
    corner = [(a, b - k), (a - q, b - q), (a - k, b)]
    pts = corner + [(-x, c) for x, c in reversed(corner)]
    pts += [(-x, -c) for x, c in corner] + [(x, -c) for x, c in reversed(corner)]
    return [(x, y, z + c) for x, c in pts]


def both(half):
    """A symmetrical outline from the points of its right half, listed from low to high."""
    return half + [(-x, z) for x, z in reversed(half)]


def screw(at, side, r=0.029, h=0.019, turn=30, color="Steel", closed=False):
    """A pin head with a bevel and a dark slot, on the left (side = 1) or right side of the weapon.
    closed: the slot ends inside the head with sloping ends, so a rim stays all around."""
    head = cylinder(r, h + 0.03, at=((h - 0.03) / 2, 0, 0), color=color, sides=10, axis="X", bevel=0.007, edge=f"{color} Edge")
    if closed:
        deep, over, long, half = 0.0095, 0.005, r - 0.018, 0.0055    # the ends slope at 45 degrees
        slot = loft([[(x, y, z) for y, z in ((-l, -half), (l, -half), (l, half), (-l, half))]
                     for x, l in ((h - deep, long - deep / 2), (h + over, long + deep / 2 + over))], "Hole")
    else:
        slot = box((0.02, r * 3, 0.011), at=(h + 0.0005, 0, 0), color="Hole")
    head.cut(slot.rotate(x=turn))
    if side < 0:
        head.rotate(z=180)
    return head.move(*at)

# --- the parts ----------------------------------------------------------------------

def blade():
    # y, back, end of the bevel or grind on the back, start of the ground edge, edge, half thickness, half width of the back and of the edge
    rows = [
        (-0.300, 0.098, 0.084, -0.091, -0.105, 0.060, 0.046, 0.046),
        (-0.442, 0.098, 0.084, -0.091, -0.105, 0.060, 0.046, 0.046),
        (-0.468, 0.098, 0.084, -0.044, -0.120, T, 0.031, 0.009),
        (-0.970, 0.098, 0.084, -0.044, -0.120, T, 0.031, 0.009),
        (-1.000, 0.086, 0.044, -0.045, -0.120, T, 0.011, 0.009),
        (-1.080, 0.051, 0.010, -0.048, -0.118, T, 0.011, 0.009),
        (-1.160, 0.026, -0.010, -0.050, -0.111, 0.043, 0.011, 0.009),
        (-1.240, 0.008, -0.019, -0.048, -0.098, 0.040, 0.011, 0.009),
        (-1.320, -0.004, -0.023, -0.042, -0.078, 0.034, 0.011, 0.009),
        (-1.385, -0.010, -0.025, -0.035, -0.057, 0.025, 0.011, 0.009),
        (TIP[0], TIP[1] + 0.014, TIP[1] + 0.004, TIP[1] - 0.004, TIP[1] - 0.014, 0.015, 0.010, 0.009),
    ]
    rings = []
    for y, top, high, low, edge, t, a, b in rows:
        half = [(b, edge), (t, low), (t, high), (a, top)]
        rings.append([(x, y, z) for x, z in both(half)])

    def color(band, side):
        # sides: 0 ground edge, 1 flank, 2 bevel or grind of the back, 3 the back itself, 4 to 6 the other side, 7 the edge itself
        side = {4: 2, 5: 1, 6: 0}.get(side, side)
        if side == 1:
            return "Steel"
        if side in (0, 7):
            return "Steel Edge" if side == 0 and band == 0 else "Steel" if band == 0 else "Bolt" if side == 0 else "Bolt Edge"
        if band < 3:
            return "Steel Edge" if side == 2 else "Steel"
        return "Bolt" if side == 2 else "Bolt Edge"

    body = loft(rings, color)
    # the groove: rounded ends, sloping walls and a dark bottom
    y0, y1, z, high, slope, deep = -0.985, -0.515, 0.020, 0.033, 0.012, 0.018

    def outline(h, y0=y0, y1=y1, z=z, r=0.033):
        ends = [math.radians(a) for a in (-90, -45, 0, 45, 90)]
        front = [(y0 + r - h * math.cos(a), z - h * math.sin(a)) for a in ends]
        back = [(y1 - r + h * math.cos(a), z + h * math.sin(a)) for a in ends]
        return front + back
    out = 0.01
    for side in (1, -1):
        rows = [[(side * x, a, b) for a, b in outline(h)]
                for x, h in ((T - deep, high - slope), (T + out, high + slope * out / deep))]
        tool = loft(rows, "Steel Edge")
        tool.paint("Hole", lambda c, n: abs(n.x) > 0.99 and abs(c.x) < T)
        body.cut(tool)
    # a shallow channel in the straight part of the back, made the same way
    y0, y1, high, slope, deep, top = -0.945, -0.497, 0.020, 0.007, 0.012, 0.098
    rows = [[(b, a, c) for a, b in outline(h, y0, y1, 0, high)]
            for c, h in ((top - deep, high - slope), (top + out, high + slope * out / deep))]
    tool = loft(rows, "Steel Edge")
    tool.paint("Hole", lambda c, n: abs(n.z) > 0.99 and c.z < top)
    body.cut(tool)
    return body


def handle():
    y0, y1 = FREE[0] - 0.02, FREE[1] + 0.02
    step = (FREE[1] - FREE[0]) / RIBS
    wall, low = 0.009, 0.010

    def size(y):
        t = max(0, 1 - (2 * abs(y - sum(FREE) / 2) / (FREE[1] - FREE[0])) ** 2)
        return [a + (b - a) * t for a, b in zip(*HANDLE)]

    def section(y, deep):
        w, h = size(y)
        return oval(y, w - 2 * deep, h - 2 * deep)

    rings, colors = [section(y0, 0)], []
    for i in range(1, RIBS):
        y = FREE[0] + i * step
        rings += [section(y - low / 2 - wall, 0), section(y - low / 2, GROOVE), section(y + low / 2, GROOVE), section(y + low / 2 + wall, 0)]
        colors += ["Poly", "Poly Edge", "Hole", "Poly Edge"]
    rings.append(section(y1, 0))
    parts = [loft(rings, colors + ["Poly"])]
    # a smooth back and belly, so the ribs lie on the sides like on the grips of the guns
    for s in (1, -1):
        rows = []
        for i in range(7):
            y = y0 + 0.01 + (y1 - y0 - 0.02) * i / 6
            z = size(y)[1] / 2
            rows.append([(x, y, s * (z + d)) for x, d in ((0.040, -0.03), (0.040, 0), (0.031, BACK), (-0.031, BACK), (-0.040, 0), (-0.040, -0.03))])
        parts.append(loft(rows, lambda band, side: "Poly Edge" if side in (1, 3) else "Poly"))
    # pins through the handle, on the smooth ends
    for y in (-0.193, 0.176):
        for s in (1, -1):
            parts.append(cylinder(0.018, 0.06, at=(s * (size(y)[0] / 2 - 0.021), y, 0), color="Steel", sides=10, axis="X", bevel=0.005, edge="Steel Edge"))
    return Group(*parts)


def collar(high, low, w, h):
    """A metal band in two steps around the end of the handle. high: the y of its thick side, low: of its thin side."""
    d, b = (1 if low > high else -1), 0.010
    m = high + d * 0.022
    rows = [(high, -b), (high + d * b, 0), (m, 0), (m + d * 0.007, -0.008), (low - d * 0.006, -0.008), (low, -0.014)]
    return loft([oval(y, w + 2 * o, h + 2 * o) for y, o in rows], ["Steel Edge", "Steel", "Steel Edge", "Steel", "Steel Edge"])


def guard():
    main = both([(0.070, -0.158), (0.108, -0.138), (0.126, -0.090), (0.151, -0.060), (0.151, 0.056), (0.130, 0.086), (0.118, 0.124), (0.085, 0.142)])
    cross = prism(main, 0.062, at=(0, -0.314, 0), color="Metal", bevel=0.013, edge="Metal Edge")
    step = prism(both([(0.060, -0.140), (0.094, -0.122), (0.126, -0.070), (0.126, 0.070), (0.094, 0.122), (0.060, 0.129)]),
                 0.052, at=(0, -0.279, 0), color="Metal", bevel=0.010, edge="Metal Edge")
    seat = prism(both([(0.050, -0.132), (0.086, -0.102), (0.086, 0.100), (0.050, 0.127)]),
                 0.052, at=(0, -0.350, 0), color="Steel", bevel=0.010, edge="Steel Edge")
    parts = [cross, step, seat]
    for s in (1, -1):   # rivets that hold the crosspiece together
        parts.append(cylinder(0.019, 0.055, at=(s * 0.110, -0.331, -0.002), color="Steel", sides=10, axis="Y", bevel=0.007, edge="Steel Edge", spin=18))
    return Group(*parts)


def ring():
    half, b, lip = RING_LONG / 2, 0.012, 0.010
    out, mid = RING_OUT, RING_OUT - lip
    profile = [(RING_IN, -half + 0.010), (RING_IN + 0.010, -half), (out - b, -half), (out, -half + b), (out, -0.022), (mid, -0.012),
               (mid, 0.012), (out, 0.022), (out, half - b), (out - b, half), (RING_IN + 0.010, half), (RING_IN, half - 0.010)]
    e, s = "Steel Edge", "Steel"
    band = lathe(profile, RING_SIDES, axis="Y", ring=True, at=(0, RING_Y, RING_Z), colors=[e, s, e, s, e, s, e, s, e, s, e, "Metal"])
    # the foot: it grows out of the guard and holds the lower half of the ring
    arc = [(0.104 * math.cos(math.radians(a)), RING_Z + 0.104 * math.sin(math.radians(a))) for a in (335, 315, 292.5, 270)]
    side = [(0.128, 0.095), (0.126, 0.137), (0.112, 0.159), (0.108, 0.200)]
    points = side + arc + [(-x, z) for x, z in reversed(side + arc[:-1])]
    foot = prism(points, 0.076, at=(0, RING_Y, 0), color="Metal")
    foot.bevel(0.011, "Metal Edge", where=lambda p: abs(p.x) > 0.107 and p.z > 0.096)
    return Group(band, foot)


def end_block():
    x, top, end = BLOCK_X, BLOCK_TOP, BLOCK_END
    c = 0.022       # cut corners along the block, like the handle

    def section(y, x, top, low):
        return [(a, y, b) for a, b in both([(x - c, low), (x, low + c), (x, top - c), (x - c, top)])]
    b = 0.013
    rows = [(0.228, x - b, top - b, -0.100), (0.243, x, top, -0.114), (0.330, x, top, -0.126), (end - 0.016, x, top, -0.126),
            (end, x - b, top - b, -0.100)]
    block = loft([section(*r) for r in rows],
                 lambda band, side: "Steel Edge" if band in (0, 3) or side in (0, 2, 4, 6) else "Steel")
    block.paint("Steel", "back")
    # the slot for the rail of a rifle: a T from behind, open to the back and on top
    y0, neck, wide, roof, floor = 0.305, 0.028, 0.056, top - 0.042, 0.008
    tee = both([(wide, floor), (wide, roof), (neck, roof), (neck, top + 0.05)])
    block.cut(prism(tee, 0.3, at=(0, y0 + 0.15, 0), color="Hole"))
    block.bevel(0.008, "Steel Edge", where=lambda p: abs(p.x) < wide + 0.001 and p.z > floor - 0.001 and (p.y > end - 0.0165 or p.z > top - 0.0135))
    # behind, the nut that pulls handle and block together
    nut = screw((0, 0, 0), 1, r=0.034, h=0.018, turn=65).rotate(z=90).move(0, end, -0.050)
    parts = [block, nut]
    # on the player's side a plate that a screw holds, with the button in it
    by, bz, sy, sz = 0.346, -0.042, 0.300, 0.034
    turn = math.degrees(math.atan2(sz - bz, sy - by))       # from the button to the screw
    r1, r2 = 0.052, 0.047

    def around(cy, cz, r, angles):
        return [(cy + r * math.cos(math.radians(turn + a)), cz + r * math.sin(math.radians(turn + a))) for a in angles]
    outline = around(by, bz, r1, (85, 121, 157, 193, 229, 275)) + around(sy, sz, r2, (-82, -41, 0, 41, 82))
    for s in (1, -1):
        plate = prism(outline, 0.05, axis="X", at=(s * (x - 0.005), 0, 0), color="Steel", bevel=0.007, edge="Steel Edge")
        if s > 0:
            plate.cut(cylinder(0.027, 0.04, at=(x + 0.0085 + 0.02, by, bz), color="Hole", sides=12, axis="X"))
            parts.append(cylinder(0.021, 0.092, at=(x - 0.008, by, bz), color="Bolt", sides=12, axis="X", bevel=0.007, edge="Bolt Edge"))
        else:       # the end of its pin on the other side
            parts.append(screw((-x - 0.020, by, bz), -1, r=0.037, h=0.018, turn=-30, closed=True))
        parts += [plate, screw((s * (x + 0.020), sy, sz), s, r=0.037, h=0.018, turn=30 * s, closed=True)]
    return Group(*parts)


def build(m):
    body = m.part("body")
    body.add(blade())
    body.add(handle())
    body.add(collar(-0.266, FREE[0], 0.250, 0.240))
    body.add(collar(0.240, FREE[1], 0.250, 0.234))
    body.add(guard())
    body.add(ring())
    body.add(end_block())
    for s in (1, -1):
        body.add(cylinder(0.024, 0.06, at=(s * 0.139, -0.314, -0.002), color="Steel", sides=10, axis="X", bevel=0.008, edge="Steel Edge"))


run(MODEL, build)
