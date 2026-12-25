"""basin_details: a swimming ring, a frosted pipe and a drift of flour for the walls around the Basin."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from mathutils import Vector

STREET = ("flour", (0, -150, 0), 0)        # behind the camera: puts the floor of the picture at the height of the street

MODEL = Model(
    name="basin_details",
    kind="small prop",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Teal", "Cream", "Mist", "Sand", "Stone", "Gunmetal"],
    request="Blender/requests/009-basin.md",
    kit=Kit([
        Item("swim_ring", (-1.7, -1.1, -3.6, 1.7, 0, 0.5), 500, out=0),
        Item("frost_pipe", (-4, -0.9, -1.6, 4, 0, 0.6), 500, out=0),
        Item("flour", (-3, -0.25, 0, 3, 0, 1.6), 500, out=0),
    ], show=[
        Show("ring at height 11, a player at 20 studs", [STREET, ("swim_ring", (0, 0, 11), 0)], eye=((-4, -19.6, 4.5), (0, 0, 8))),
        Show("ring at height 11, a player at 40 studs", [STREET, ("swim_ring", (0, 0, 11), 0)], eye=((-8, -39.2, 4.5), (0, 0, 8))),
        Show("frost pipe at height 10, a player at 20 studs", [STREET, ("frost_pipe", (0, 0, 10), 0)], eye=((-4, -19.6, 4.5), (0, 0, 8))),
        Show("two frost pipes in a row, a player at 20 studs", [STREET, ("frost_pipe", (-4, 0, 10), 0), ("frost_pipe", (4, 0, 10), 0)],
             eye=((-4, -19.6, 4.5), (0, 0, 8))),
        Show("flour, a player at 8 studs", [STREET, ("flour", (0, 0, 0), 0)], eye=((-2, -7.7, 4.5), (0, 0, 1.5))),
        Show("flour, a player at 20 studs", [STREET, ("flour", (0, 0, 0), 0)], eye=((-4, -19.6, 4.5), (0, 0, 2.5))),
    ]),
    closeups=[
        Closeup("ring from below", piece="swim_ring", at=(0, -0.5, -1.6), size=4.8, view=(-0.4, -1, -0.35)),
        Closeup("hook and rope", piece="swim_ring", at=(0, -0.5, -0.2), size=2.2, view=(-0.7, -1, 0.1)),
        Closeup("valve", piece="swim_ring", at=(0.8, -0.7, -2.8), size=1.8, view=(0.6, -1, 0.1)),
        Closeup("frost pipe from below", piece="frost_pipe", at=(0, -0.5, -0.4), size=8.6, view=(-0.4, -1, -0.35)),
        Closeup("end in the wall, and a clamp", piece="frost_pipe", at=(-2.7, -0.45, -0.2), size=3.2, view=(-0.6, -1, -0.3)),
        Closeup("icicles", piece="frost_pipe", at=(1.6, -0.45, -0.7), size=3.0, view=(0.4, -1, -0.2)),
        Closeup("flour from above", piece="flour", at=(0, -0.1, 0.6), size=6.6, view=(-0.4, -1, 0.5)),
        Closeup("flour along the wall", piece="flour", at=(0, -0.1, 0.4), size=5.0, view=(-1, -0.45, 0.35)),
    ],
    known_problems=[],
    notes=["swim_ring: hangs 4 degrees crooked: it swings toward -X, and its +X side hangs lower.",
           "frost_pipe: both ends go into the wall, so two in a row are two separate pipes with their flanges 0.07 apart.",
           "flour: everything stays below height 0.6, so it lies on the flat front of the plinth. Its front is 0.135 out at the rim and 0.25 at most.",
           "The pictures have no wall, because a kit can place only its own pieces."],
    rounds=4,
)

BOLT = dict(color="Stone", top="Stone Light")


def octagon(w, h, c):
    """A rectangle with cut corners around (0, 0)."""
    x, z = w / 2, h / 2
    return [(-x + c, -z), (x - c, -z), (x, -z + c), (x, z - c), (x - c, z), (-x + c, z), (-x, z - c), (-x, -z + c)]


# --- the swimming ring ---------------------------------------------------------------

def build_ring(m):
    crooked = 4
    outer, thick = 1.59, 0.47                   # radius of the whole ring and of its tube
    middle = outer - thick
    y, z = -0.49, -1.97                         # its center
    hang = -0.56                                # where the rope lies over the hook
    p = m.part("swim_ring")

    turn = [math.radians(22.5 + 45 * i) for i in range(8)]
    ring = lathe([(middle + thick * math.cos(a), thick * math.sin(a)) for a in turn], 12, "Cream Light", axis="front", ring=True)
    stripe = lambda c, n: round(math.degrees(math.atan2(c.x, c.z)) / 30) % 12 // 2 % 2 == 0
    ring.paint("Teal", stripe)                  # six wide stripes, two sides each
    hung = [ring.move(0, y, z)]

    # the rope: two bands around the tube and two strands to the hook
    for side in (-1, 1):
        a = math.radians(30 * side)
        out = Vector((math.sin(a), 0, math.cos(a)))
        along = (math.cos(a), 0, -math.sin(a))
        hung.append(cylinder(thick + 0.05, 0.2, Vector((0, y, z)) + out * middle * math.cos(math.pi / 12), "Sand Light", 8, axis=along))
        hung.append(pipe([Vector((0, y, z)) + out * (outer - 0.02), (0, hang, 0.03)], 0.1, "Sand Light", 6))
    # the valve
    v = math.radians(135)
    spot = Vector((middle * math.sin(v), y - thick * math.cos(math.radians(22.5)), z + middle * math.cos(v)))
    hung.append(lathe([(0.25, -0.05), (0.25, 0.05), (0.16, 0.05), (0.16, 0.15)], 8, axis="front", at=spot,
                      colors=["Teal Dark", "Teal Dark", "Cream Light"]))
    p.add(Group(*hung).rotate(y=crooked))

    # the hook
    p.add(prism(octagon(0.7, 0.84, 0.18), 0.16, color="Stone").move(0, -0.08, 0.04))
    p.add(pipe([(0, -0.08, -0.08), (0, -0.62, -0.08), (0, -0.88, 0.08), (0, -0.88, 0.38)], 0.13, "Gunmetal", 6))
    p.add(bolt((0, -0.16, 0.3), r=0.12, h=0.07, **BOLT))


# --- the frosted pipe ----------------------------------------------------------------

PIPE_Y, FLAT = -0.42, 0.31                      # the axis, and from there to the flat sides
CORNER = FLAT / math.cos(math.pi / 8)
HALF = FLAT * math.tan(math.pi / 8)             # half the width of a flat side


def frost_cap(stations):
    """Frost over the top of the pipe. stations: (x, height above the pipe, how far it hangs down over the front)."""
    points, faces, colors = [], [], []
    for x, high, low in stations:
        front, top = PIPE_Y - FLAT - 0.075, FLAT + high
        points += [(x, PIPE_Y + 0.27, 0.1), (x, front + 0.12, low), (x, front, low + 0.06), (x, front, HALF + 0.05), (x, PIPE_Y - 0.2, top), (x, PIPE_Y + 0.27, top)]
    n = 6
    for s in range(len(stations) - 1):
        a = s * n
        for i in range(n):
            j = (i + 1) % n
            faces.append((a + i, a + n + i, a + n + j, a + j))
            colors.append("Cream Light" if i in (3, 4) else "Mist Light")
    faces += [tuple(range(n)), tuple(reversed(range(len(points) - n, len(points))))]
    return raw(points, faces, colors + ["Mist Light"] * 2)


def icicle(x, long, r, y=PIPE_Y):
    top = -FLAT + 0.14                          # its root lies inside the pipe
    return lathe([(0, -FLAT - long), (r * 0.66, -FLAT - long + r * 1.3), (r, top)], 5, at=(x, y, 0), spin=x * 40, color="Mist Light")


def build_frost(m):
    end, bend = 3.52, 0.23
    clamps = (-1.75, 1.75)
    p = m.part("frost_pipe")
    run_ = [(-end, -0.03, 0), (-end, PIPE_Y + bend, 0), (-end + bend, PIPE_Y, 0), (end - bend, PIPE_Y, 0), (end, PIPE_Y + bend, 0), (end, -0.03, 0)]
    p.add(pipe(run_, CORNER, "Teal Light", 8))
    for x in (-end, end):                       # flanges on the wall
        p.add(cylinder(0.48, 0.15, (x, -0.075, 0), "Stone", 8, axis="front"))
    for x in clamps:                            # their upper half lies under the frost
        p.add(prism([(0, -0.4), (-0.64, -0.4), (-0.83, -0.2), (-0.83, 0.16), (-0.6, 0.3), (0, 0.3)], 0.44, axis="X", at=(x, 0, 0), color="Stone Dark"))
        p.add(bolt((x, -0.83, -0.02), r=0.13, h=0.07, **BOLT))
    p.add(frost_cap([(-3.25, 0.07, 0.1), (-3.0, 0.18, -0.02), (-2.35, 0.18, -0.02), (-2.1, 0.18, 0.12), (-1.05, 0.23, 0.12), (-0.8, 0.23, -0.12),
                     (0.4, 0.23, -0.12), (0.65, 0.2, 0.1), (2.15, 0.16, 0.1), (2.4, 0.16, -0.06), (3.05, 0.16, -0.06), (3.25, 0.07, 0.08)]))
    # icicles in two groups, and one by itself
    for x, long, r in ((-1.15, 0.55, 0.19), (-0.72, 1.12, 0.25), (-0.26, 0.4, 0.18), (2.3, 0.8, 0.23), (2.74, 0.36, 0.18), (-2.8, 0.42, 0.19)):
        p.add(icicle(x, long, r))

# --- the flour -----------------------------------------------------------------------

RIM = 0.135                                     # the edge of every drift, in front of the plinth


def drift(points, deep, core, color):
    """A low heap against the wall. points: its outline (x, z) over the top, from the left foot to the right one, both at z = 0.
    deep: how far it comes out at the foot. core: x where it is deepest."""
    n = len(points)
    half = [(core + (x - core) * 0.62, z * 0.6) for x, z in points]
    v = [(x, 0, z) for x, z in points] + [(x, -RIM, z) for x, z in points] + [(x, -RIM - (deep - RIM) * 0.7, z) for x, z in half] + [(core, -deep, 0)]
    f = [tuple(range(n)), (2 * n - 1, 3 * n - 1, 3 * n, 2 * n, n, 0, n - 1)]
    for i in range(n - 1):
        f += [(i, i + n, i + n + 1, i + 1), (i + n, i + 2 * n, i + 2 * n + 1, i + n + 1), (i + 2 * n, 3 * n, i + 2 * n + 1)]
    return raw(v, f, color).paint("Sand Light", lambda c, nn: nn.y > 0.9 or nn.z < -0.9)


def hill(x0, x1, high, lean=1.0, n=9):
    """The outline of a soft heap: flat feet and a round top. lean > 1 moves the top toward x1."""
    out = []
    for i in range(n):
        t = i / (n - 1)
        out.append((x0 + (x1 - x0) * t, high * math.sin(math.pi * t ** lean) ** 1.3 if 0 < i < n - 1 else 0))
    return out


def build_flour(m):
    p = m.part("flour")
    # a thin wide layer against the wall, with two soft heaps in front of it
    p.add(drift(hill(-2.95, 0.5, 0.42), 0.17, -1.2, "Sand Light"))
    p.add(drift(hill(-0.6, 2.95, 0.5, 0.85), 0.17, 1.0, "Sand Light"))
    p.add(drift(hill(-1.35, 1.75, 0.52, 1.1), 0.25, 0.3, "Cream Light"))
    p.add(drift(hill(-2.45, -0.5, 0.29), 0.23, -1.5, "Cream Light"))


def build(m):
    build_ring(m)
    build_frost(m)
    build_flour(m)


run(MODEL, build)
