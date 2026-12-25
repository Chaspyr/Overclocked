"""cipher: a solid, front-heavy rifle that steps down toward a thick closed barrel cover, with a curved magazine."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.body import loft, sec

# --- measurements, y runs from the muzzle (-) to the butt (+) ---
MUZZLE, BUTT = -1.94, 0.86
# the body goes down in steps: y front, y rear, z low, z high, half width
REAR = (-0.56, 0.32, 0.23, 0.49, 0.17)      # tall rear block, its top is the flat strip
FRONT = (-0.775, -0.315, 0.05, 0.425, 0.157)  # block around the magazine
COVER = (-1.60, -0.80, 0.063, 0.355, 0.145)  # thick closed barrel cover
CAP = (-1.84, -1.625, 0.078, 0.34, 0.13)    # its front end, almost at the muzzle
AXIS = 0.209                                # height of the barrel
LOWER = 0.134                               # half width of the part above the trigger
STRIP = (-0.53, 0.29)                       # y from, y to
# magazine: a straight neck inside the well, and below it a case along an arc
MAG_Y, MAG_L, MAG_W = -0.485, 0.25, 0.168
WELL_TOP = 0.225
CLEAR = 0.012                               # play around the moving parts
ARC_R, ARC_Z = 0.50, 0.035                  # the arc turns around (y = MAG_Y - ARC_R, z = ARC_Z)
CASE_END, PLATE = 43, (41.5, 50)            # degrees along the arc
# bolt, inside a hollow receiver
CAVITY = (0.098, -0.50, 0.18, 0.255, 0.360)  # half width, y from, y to, z from, z to
BOLT = (-0.488, -0.115)
WINDOW = (-0.50, -0.215)                    # the ejection opening
HANDLE_Y, HANDLE_Z = -0.155, 0.3075

MODEL = Model(
    name="cipher",
    kind="weapon",
    size=(0.42, 2.8, 0.95),
    slack=0.1,
    max_triangles=5000,
    colors=["Graphite", "Ink", "Gunmetal"],
    request="Blender/requests/003-weapons.md",
    origin="custom",                             # (0, 0, 0) is where the palm holds the grip
    weapon=Weapon("rifle", muzzle=(0, MUZZLE, AXIS),
                  strip=((0, sum(STRIP) / 2, REAR[3]), 0.20, STRIP[1] - STRIP[0]),
                  left=((0, -0.92, (COVER[2] + COVER[3]) / 2), 2 * COVER[4], COVER[3] - COVER[2])),
    moves=[
        Move("magazine", slide=(0, 0, -0.30), label="magazine slides straight down and out"),
        Move("bolt", slide=(0, 0.28, 0), label="bolt slides back"),
    ],
    closeups=[
        Closeup("first person side: from behind and above left", at=(0, 0.1, 0.2), size=1.7, view=(0.5, 1, 0.5)),
        Closeup("from the left (+X)", at=(0, -0.2, 0.1), size=1.6, view=(1, 0.12, 0.12)),
        Closeup("flat strip and the steps", at=(0, -0.4, 0.42), size=1.4, view=(0.6, -0.6, 0.8)),
        Closeup("free view along the top", at=(0, 0.2, 0.42), size=0.9, view=(0, 1, 0.1)),
        Closeup("ejection opening, closed", at=(0.12, -0.2, 0.31), size=0.8, view=(1, 0.3, 0.3)),
        Closeup("ejection opening, open", at=(0.12, -0.2, 0.31), size=0.8, view=(1, 0.3, 0.45), moved="bolt"),
        Closeup("trigger and grip", at=(0, -0.08, 0.02), size=0.85, view=(1, -0.35, 0.05)),
        Closeup("stock and butt", at=(0, 0.6, 0.18), size=1.0, view=(0.7, 1, 0.3)),
        Closeup("barrel cover and its joint", at=(0, -1.15, 0.2), size=1.3, view=(1, -0.3, 0.4)),
        Closeup("muzzle", at=(0, -1.75, 0.2), size=0.75, view=(0.6, -1, 0.35)),
        Closeup("empty magazine well", at=(0, -0.5, 0.08), size=0.8, view=(1, 0.1, -1.4), moved="magazine"),
        Closeup("top of the magazine", at=(0, -0.55, -0.25), size=0.9, view=(0.8, 0.5, 0.6), moved="magazine"),
        Closeup("right side (-X)", at=(0, -0.2, 0.12), size=1.6, view=(-1, 0.15, 0.15)),
        Closeup("from below", at=(0, -0.4, 0.1), size=1.7, view=(0.7, -0.3, -1)),
    ],
    notes=[
        "The curved magazine comes out in a straight line: only its straight neck sits in the well, "
        "and the curve starts below it. No turn is needed.",
        "The barrel cover keeps the full size of the hold point from y = -0.80 to y = -1.60.",
        "The number of triangles is under the 2,500 of the target. The request allows fewer when the shapes don't need more.",
    ],
    known_problems=[],
    rounds=6,
)


def cutter(x0, x1, y0, y1, z0, z1, color="Graphite"):
    return box((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), color)


def block(size, color, top, low=0.0, edge=0.016):
    """A long block with wide cuts along its top edges, and along its bottom edges if low is given."""
    y0, y1, z0, z1, half = size
    b = cutter(-half, half, y0, y1, z0, z1, color)
    b.bevel(top, where=lambda p: abs(p.x) > half - 1e-3 and p.z > z1 - 1e-3)
    if low:
        b.bevel(low, where=lambda p: abs(p.x) > half - 1e-3 and p.z < z0 + 1e-3)
    return b.bevel(edge, angle=50)


def receiver():
    half = REAR[4]
    r = block(REAR, "Graphite", 0.055, edge=0.014)
    y0, y1, z0, z1, w = FRONT
    front = prism([(y0, z0 + 0.06), (y0, z1), (y1, z1), (y1, z0), (y0 + 0.06, z0)], 2 * w, axis="X", color="Graphite")
    front.bevel(0.05, where=lambda p: abs(p.x) > w - 1e-3 and p.z > z1 - 1e-3).bevel(0.016, angle=40)
    r.join(front)
    r.join(prism([(-0.36, 0.25), (0.30, 0.25), (0.30, 0.20), (0.245, 0.145), (-0.36, 0.145)], 2 * LOWER, axis="X",
                 color="Graphite", bevel=0.014))
    # the magazine well, open at the bottom
    r.cut(cutter(-MAG_W / 2 - CLEAR, MAG_W / 2 + CLEAR, MAG_Y - MAG_L / 2 - CLEAR, MAG_Y + MAG_L / 2 + CLEAR, -1, WELL_TOP))
    # room for the bolt, and the hole through which a round comes up
    w, y0, y1, z0, z1 = CAVITY
    r.cut(cutter(-w, w, y0, y1, z0, z1, "Ink"))
    r.cut(cutter(-0.055, 0.055, MAG_Y - 0.10, MAG_Y + 0.10, WELL_TOP - 0.05, z0 + 0.05, "Ink"))
    # the ejection opening on the left, with sloped edges
    a, b = WINDOW
    r.cut(cutter(0.05, 0.3, a, b, z0, z1))
    high, long = z1 - z0, b - a
    r.cut(box((high, long, 0.05), (half, (a + b) / 2, (z0 + z1) / 2), "Graphite", rot=(0, 90, 0),
              taper=((high + 0.044) / high, (long + 0.044) / long)))
    # the slot of the handle
    r.cut(cutter(0.05, 0.3, HANDLE_Y - 0.10, HANDLE_Y + 0.28 + 0.035, HANDLE_Z - 0.026, HANDLE_Z + 0.026))
    return r


def grip():
    rows = [(0.20, 0.084, -0.125, 0.105), (0.06, 0.086, -0.104, 0.112), (-0.06, 0.096, -0.082, 0.136),
            (-0.235, 0.100, -0.050, 0.182), (-0.265, 0.084, -0.030, 0.168)]   # height, half width, y front, y back
    return loft([sec(z, w, (b - a) / 2, 0, (a + b) / 2, c=0.5, tilt=0.2) for z, w, a, b in rows], "Ink")


def arc_ring(angle, w, d, k):
    """A cross-section of the magazine at an angle along its arc: half width w, half depth d, cut corners k."""
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    pts = [(w - k, -d), (w, -d + k), (w, d - k), (w - k, d), (-w + k, d), (-w, d - k), (-w, -d + k), (-w + k, -d)]
    return [(x, MAG_Y - ARC_R + (ARC_R + r) * c, ARC_Z - (ARC_R + r) * s) for x, r in pts]


def build(m):
    body = m.part("body")

    # 1. the big shapes, stepping down from the receiver to the muzzle
    body.add(receiver(), grip())
    cover = block(COVER, "Ink", 0.055, 0.055)
    # one shallow recess on each side
    a, b, z = COVER[0] + 0.10, COVER[1] - 0.32, AXIS
    recess = prism([(a, z), (a + 0.035, z - 0.04), (b - 0.035, z - 0.04), (b, z), (b - 0.035, z + 0.04), (a + 0.035, z + 0.04)], 0.1,
                   axis="X", at=(COVER[4] + 0.028, 0, 0), color="Ink")
    body.add(cover.cut(recess).cut(recess.copy().mirror("X")))
    body.add(block(CAP, "Ink", 0.05, 0.05))
    # the narrower core that shows in the two joints
    body.add(block((-1.70, -0.72, 0.098, 0.32, 0.098), "Graphite", 0.05, 0.05))
    # a solid stock that gets deeper toward the shoulder
    stock = prism([(0.28, 0.41), (0.81, 0.41), (0.81, -0.03), (0.28, 0.155)], 0.20, axis="X",
                  color="Ink")
    stock.bevel(0.04, where=lambda p: p.z > 0.4 and abs(p.x) > 0.09).bevel(0.018, angle=40)
    body.add(stock)
    pad = prism([(0.79, 0.425), (BUTT, 0.425), (BUTT, -0.005), (BUTT - 0.045, -0.055), (0.79, -0.055)], 0.225, axis="X",
                color="Graphite")
    pad.bevel(0.04, where=lambda p: p.z > 0.4 and abs(p.x) > 0.1).bevel(0.016, angle=40)
    pad.panel("back", 0.03, 0.02)
    body.add(pad)

    # 2a. the short end of the barrel
    long = 0.13
    body.add(lathe([(0.098, 0), (0.098, long - 0.02), (0.078, long), (0.038, long), (0.032, long - 0.06)], sides=12, axis="front",
                   at=(0, MUZZLE + long, AXIS), colors=["Gunmetal", "Gunmetal Light", "Gunmetal", "Ink"]))
    # the other end of the barrel, visible when the bolt is open
    body.add(lathe([(0.046, 0), (0.046, 0.06), (0.024, 0.06), (0.018, 0.035)], sides=8, axis="back",
                   at=(0, CAVITY[1] - 0.04, HANDLE_Z), colors=["Gunmetal", "Gunmetal Light", "Ink"]))

    # 2b. trigger and its guard
    body.add(prism([(-0.335, 0.13), (-0.335, 0.0), (-0.285, -0.05), (-0.06, -0.05), (-0.06, 0.004), (-0.262, 0.004),
                    (-0.281, 0.023), (-0.281, 0.17), (-0.335, 0.17)], 0.09, axis="X", color="Graphite", bevel=0.012))
    body.add(prism([(-0.215, 0.17), (-0.145, 0.17), (-0.147, 0.10), (-0.17, 0.055), (-0.218, 0.032), (-0.235, 0.055),
                    (-0.206, 0.10)], 0.064, axis="X", color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # 3. what the hands use: a selector for the thumb on the left, the magazine release for the finger on the right
    body.add(cylinder(0.033, 0.07, (LOWER, 0.15, 0.187), "Gunmetal", sides=8, axis="right", bevel=0.01, edge="Gunmetal Light"))
    body.add(prism([(0.15, 0.170), (0.15, 0.204), (0.045, 0.200), (0.045, 0.174)], 0.06, axis="X", at=(LOWER, 0, 0),
                   color="Gunmetal", bevel=0.008, edge="Gunmetal Light"))
    body.add(box((0.06, 0.08, 0.05), (-LOWER, -0.25, 0.182), "Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # --- magazine ---
    mag = m.part("magazine", origin=(0, MAG_Y, WELL_TOP))
    mag.add(box((MAG_W, MAG_L, 0.21), (0, MAG_Y, 0.19 - 0.105), "Ink", bevel=0.012))
    w, d, k, steps = 0.103, 0.139, 0.02, 5
    mag.add(loft([arc_ring(0, w - 0.014, d - 0.014, k)] +
                 [arc_ring(1.6 + (CASE_END - 1.6) * i / steps, w, d, k) for i in range(steps + 1)], "Ink"))
    a, b = PLATE
    mag.add(loft([arc_ring(t, 0.123 - s, 0.159 - s, 0.025) for t, s in ((a, 0.014), (a + 1.6, 0), (b - 1.6, 0), (b, 0.014))], "Ink"))
    mag.add(box((0.052, 0.21, 0.05), (0.055, MAG_Y, 0.192), "Ink", bevel=0.008).mirrored("X"))
    mag.add(lathe([(0.034, 0), (0.034, 0.11), (0.012, 0.175)], sides=8, axis="front", at=(0, MAG_Y + 0.09, 0.211),
                  colors=["Gunmetal", "Gunmetal Light"]))

    # --- bolt ---
    y0, y1 = BOLT
    z0, z1 = CAVITY[3] + 0.01, CAVITY[4] - 0.01
    wide = 2 * (CAVITY[0] - 0.01)
    bolt_part = m.part("bolt", origin=(0, (y0 + y1) / 2, (z0 + z1) / 2))
    bolt_part.add(box((wide, y1 - y0, z1 - z0), (0, (y0 + y1) / 2, (z0 + z1) / 2), "Gunmetal", bevel=0.014,
                      edge="Gunmetal Light"))
    bolt_part.add(box((0.15, 0.05, 0.036), (0.135, HANDLE_Y, HANDLE_Z), "Gunmetal"))
    bolt_part.add(prism([(0.180, HANDLE_Y - 0.032), (0.180, HANDLE_Y + 0.032), (0.227, HANDLE_Y + 0.045),
                         (0.238, HANDLE_Y + 0.035), (0.238, HANDLE_Y - 0.022)], 0.066, axis="Z", at=(0, 0, HANDLE_Z),
                        color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))


run(MODEL, build)
