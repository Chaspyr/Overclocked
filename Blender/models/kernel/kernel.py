"""kernel: a heavy revolver with a large, round cylinder, in its plain base version."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.body import loft, sec

# --- measurements, y runs from the muzzle (-) to the grip (+) ---
MUZZLE = -1.24
TOP = 0.58                                  # height of the flat top
STRIP = (-0.765, -0.225, 0.10)              # y from, y to, width
FRAME = 0.10                                # half width
# cylinder
AXIS = 0.28                                 # height of the axis it turns around
DRUM = (-0.682, -0.338, 0.225)              # y front, y rear, radius to the corners
CHAMBERS, CHAMBER, DEEP = 0.13, 0.047, 0.25  # distance from the axis, radius, depth
BORE = AXIS + CHAMBERS                      # the barrel lies in line with the top chamber
WINDOW = (-0.692, -0.318, 0.05, 0.518)      # y front, y rear, z low, z high
# crane
PIVOT = (0.075, 0.03)                       # x, z
YOKE = (-0.745, -0.694)                     # y front, y rear
SWING = 100
# hammer
HINGE = (-0.06, 0.27)                       # y, z
COCK = -35

MODEL = Model(
    name="kernel",
    kind="weapon",
    size=(0.42, 1.4, 0.8),
    max_triangles=3500,
    colors=["Graphite", "Ink", "Gunmetal"],
    request="Blender/requests/003-weapons.md",
    origin="custom",                        # (0, 0, 0) is where the palm holds the grip
    slack=0.1,
    weapon=Weapon("pistol", muzzle=(0, MUZZLE, BORE),
                  strip=((0, (STRIP[0] + STRIP[1]) / 2, TOP), STRIP[2], STRIP[1] - STRIP[0]),
                  left=((0.06, -0.08, -0.06),)),
    moves=[
        Move("crane", turn=SWING, axis="Y", label="cylinder swings out to the left", carry=("cylinder",)),
        Move("cylinder", turn=60, axis="Y", label="one shot further"),
        Move("hammer", turn=COCK, axis="X", label="hammer turns back"),
    ],
    closeups=[
        Closeup("first person side: from behind and above left", at=(0, -0.4, 0.2), size=1.4, view=(0.5, 1, 0.5)),
        Closeup("the same, open", at=(0.1, -0.4, 0.2), size=1.4, view=(0.5, 1, 0.5), moved="crane"),
        Closeup("straight from behind", at=(0, 0, 0.2), size=0.95, view=(0.12, 1, 0.25)),
        Closeup("free view along the top", at=(0, 0, 0.42), size=0.7, view=(0, 1, 0.1)),
        Closeup("chambers, open at the back", at=(0.2, -0.3, 0.15), size=0.75, view=(0.45, 1, 0.45), moved="crane"),
        Closeup("the empty frame", at=(0, -0.5, 0.25), size=0.85, view=(1, 0.35, 0.3), moved="crane"),
        Closeup("the empty frame from the front", at=(0, -0.45, 0.25), size=0.85, view=(1, -0.6, 0.45), moved="crane"),
        Closeup("the crane, open from the front", at=(0.15, -0.72, 0.17), size=0.8, view=(0.7, -1, 0.3), moved="crane"),
        Closeup("cylinder and crane, closed", at=(0, -0.55, 0.25), size=0.85, view=(1, -0.3, 0.2)),
        Closeup("trigger and grip", at=(0, -0.08, 0.06), size=0.85, view=(1, -0.35, 0.05)),
        Closeup("hammer at rest", at=(0, -0.05, 0.42), size=0.55, view=(0.6, 1, 0.6)),
        Closeup("hammer back", at=(0, 0.0, 0.42), size=0.55, view=(0.6, 1, 0.6), moved="hammer"),
        Closeup("muzzle", at=(0, -1.1, 0.38), size=0.75, view=(0.6, -1, 0.35)),
        Closeup("flat strip", at=(0, -0.65, 0.5), size=1.3, view=(0.35, 0.5, 1)),
        Closeup("right side (-X)", at=(0, -0.5, 0.15), size=1.6, view=(-1, 0.15, 0.15)),
        Closeup("from below", at=(0, -0.5, 0.1), size=1.5, view=(0.7, -0.3, -1)),
        Closeup("from below, open", at=(0.1, -0.5, 0.1), size=1.5, view=(0.7, -0.3, -1), moved="crane"),
    ],
    notes=[
        "Reload: with the crane open, the axis of the cylinder lies at x 0.334, z 0.06, and the cylinder reaches from x 0.11 to 0.56 "
        "and from y -0.682 to -0.338. The left palm holds it from the outside and below, around (0.56, -0.50, 0.0), with the palm facing -X. "
        "To fill the chambers the fingers come from behind, around (0.34, -0.25, 0.06), where the space is free.",
        "To push out empty rounds, the left hand can press on the end of the rod, at (0.334, -0.97, 0.06) with the crane open.",
        "The hammer stays below the flat strip at rest and while it turns back.",
        "The six positions of the cylinder look the same, so it may go back to 0 degrees after each shot. The top chamber lies in line with the barrel.",
        "The flat strip lies on the frame only. The barrel in front of it is 0.03 lower.",
    ],
    rounds=4,
)


def cutter(x0, x1, y0, y1, z0, z1, color="Graphite"):
    return box((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), color)


def frame():
    f = prism([(-0.81, 0.16), (-0.81, TOP - 0.03), (-0.78, TOP), (-0.21, TOP), (-0.155, 0.50), (0.02, 0.435), (0.12, 0.31), (0.128, 0.20), (0.09, 0.145),
               (-0.245, 0.145), (-0.245, 0.045), (-0.30, -0.01), (-0.787, -0.01)], 2 * FRAME, axis="X", color="Graphite")
    f.bevel(0.035, where=lambda p: abs(p.x) > FRAME - 1e-3 and p.z > 0.36 and p.y > -0.80)   # the long top edges and the slope behind
    f.bevel(0.014, angle=50)
    # the round shield behind the cylinder
    f.join(lathe([(0.172, 0), (0.172, 0.035), (0.11, 0.08)], sides=12, axis="back", at=(0, WINDOW[1] - 0.004, AXIS), color="Graphite"))
    # the opening for the cylinder, from side to side
    y0, y1, z0, z1 = WINDOW
    f.cut(cutter(-0.3, 0.3, y0, y1 - 0.004, z0, z1))
    # where the crane lies in the frame: it turns out to the left and a little down
    f.cut(cutter(-0.048, 0.3, YOKE[0] - 0.006, y0 + 0.03, -0.1, 0.342))
    # the back end of the barrel, seen when the cylinder is out
    f.cut(lathe([(0.050, -0.02), (0.050, 0), (0.036, 0.014), (0.036, 0.06)], sides=10, axis="front", at=(0, y0, BORE), color="Ink"))
    # the slot of the hammer
    f.cut(prism([(-0.15, 0.22), (-0.01, 0.22), (0.085, 0.36), (0.085, 0.7), (-0.15, 0.7)], 0.095, axis="X", color="Graphite"))
    return f


def barrel():
    rear, front = -0.79, -1.14
    top = [(0.045, 0.548), (0.082, 0.511), (0.082, 0.352), (0.065, 0.335)]
    b = prism(top + [(-x, z) for x, z in reversed(top)], rear - front, axis="Y", at=(0, (rear + front) / 2, 0), color="Graphite")
    b.bevel(0.016, where=lambda p: p.y < front + 1e-3)
    lug = prism([(rear + 0.012, 0.19), (rear + 0.012, 0.36), (-1.11, 0.36), (-1.11, 0.315), (-1.03, 0.20), (-0.99, 0.19)], 0.124, axis="X", color="Graphite", bevel=0.014)
    return b.join(lug)


def grip():
    rows = [(0.20, 0.084, -0.125, 0.105), (0.06, 0.086, -0.104, 0.112), (-0.06, 0.096, -0.082, 0.136),
            (-0.235, 0.100, -0.050, 0.182), (-0.265, 0.084, -0.030, 0.168)]   # height, half width, y front, y back
    return loft([sec(z, w, (b - a) / 2, 0, (a + b) / 2, c=0.5, tilt=0.2) for z, w, a, b in rows], "Ink")


def drum():
    y0, y1, r = DRUM
    long = y1 - y0
    d = lathe([(r - 0.022, 0), (r, 0.022), (r, long - 0.013), (r - 0.013, long)], sides=12, axis="back", at=(0, y0, AXIS),
              colors=["Gunmetal Light", "Gunmetal", "Gunmetal Light"])
    d.paint("Gunmetal", lambda c, n: abs(n.y) > 0.99)
    # six chambers with a sloped rim, open at the back
    hole = lathe([(CHAMBER, -DEEP), (CHAMBER, -0.010), (CHAMBER + 0.007, 0), (CHAMBER + 0.007, 0.05)], sides=8, axis="back",
                 at=(0, y1, BORE), colors=["Ink", "Gunmetal Light", "Gunmetal Light"])
    hole.paint("Ink", lambda c, n: abs(n.y) > 0.99)
    # and six grooves between them, which take weight off the front
    groove = lathe([(0.043, -0.05), (0.043, 0.17), (0.018, 0.21)], sides=8, axis="back", at=(0, y0, AXIS + 0.226), color="Gunmetal")
    groove.spin(30, "Y", (0, 0, AXIS))
    for i in range(6):
        d.cut(hole.copy().spin(60 * i, "Y", (0, 0, AXIS)))
        d.cut(groove.copy().spin(60 * i, "Y", (0, 0, AXIS)))
    return d


def build(m):
    body = m.part("body")

    # 1. the big shapes: frame, heavy barrel and grip
    f, b = frame(), barrel()
    # a channel for the rod in front of the cylinder, open on the left
    channel = cutter(-0.034, 0.3, -0.985, -0.74, 0.240, 0.330)
    f.cut(channel)
    b.cut(channel)
    body.add(f, b, grip())

    # 2. the barrel itself, visible at the muzzle
    body.add(lathe([(0.060, 0), (0.060, 0.045), (0.080, 0.045), (0.080, 0.118), (0.066, 0.13), (0.042, 0.13), (0.036, 0.055)],
                   sides=12, axis="front", at=(0, MUZZLE + 0.13, BORE),
                   colors=["Gunmetal", "Gunmetal", "Gunmetal", "Gunmetal Light", "Gunmetal", "Ink"]))
    # trigger and its guard
    body.add(prism([(-0.345, 0.03), (-0.345, -0.02), (-0.305, -0.055), (-0.06, -0.055), (-0.06, -0.001), (-0.262, -0.001), (-0.285, 0.03)],
                   0.09, axis="X", color="Graphite", bevel=0.012))
    body.add(prism([(-0.185, 0.17), (-0.115, 0.17), (-0.117, 0.10), (-0.14, 0.055), (-0.188, 0.032), (-0.205, 0.055), (-0.176, 0.10)],
                   0.064, axis="X", color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # 3. the thumb piece that lets the cylinder go, and the pin of the hammer
    body.add(prism([(-0.175, 0.345), (-0.175, 0.385), (-0.085, 0.385), (-0.07, 0.37), (-0.07, 0.345)], 0.07, axis="X", at=(FRAME, 0, 0),
                   color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))
    body.add(cylinder(0.030, 2 * FRAME + 0.024, (0, *HINGE), "Gunmetal", sides=8, axis="X"))

    # --- cylinder ---
    c = m.part("cylinder", origin=(0, (DRUM[0] + DRUM[1]) / 2, AXIS))
    c.add(drum())
    c.add(lathe([(0.052, -0.03), (0.052, 0.003), (0.045, 0.010)], sides=6, axis="back", at=(0, DRUM[1], AXIS),
                colors=["Gunmetal", "Gunmetal Light"]))

    # --- crane: a flat arm in the frame, with the pin it turns around and the rod the cylinder sits on ---
    px, pz = PIVOT
    crane = m.part("crane", origin=(px, sum(YOKE) / 2, pz))
    y0, y1 = YOKE
    crane.add(prism([(-0.042, 0.10), (-0.042, 0.303), (0.110, 0.333), (0.110, 0.026), (0.086, 0.002), (0.03, 0.002)], y1 - y0, axis="Y",
                    at=(0, (y0 + y1) / 2, 0), color="Gunmetal", bevel=0.008, edge="Gunmetal Light"))
    crane.add(cylinder(0.018, 0.065, (px, -0.7325, pz), "Gunmetal", sides=8, axis="Y"))
    crane.add(cylinder(0.045, 0.06, (0, -0.68, AXIS), "Gunmetal", sides=8, axis="Y"))
    crane.add(lathe([(0.026, 0), (0.026, 0.19), (0.033, 0.19), (0.033, 0.225), (0.024, 0.235)], sides=8, axis="front",
                    at=(0, -0.735, AXIS), colors=["Gunmetal", "Gunmetal Light", "Gunmetal", "Gunmetal Light"]))

    # --- hammer ---
    h = m.part("hammer", origin=(0, *HINGE))
    h.add(prism([(-0.10, 0.25), (-0.022, 0.25), (0.0, 0.40), (0.008, 0.465), (0.065, 0.485), (0.07, 0.518), (-0.03, 0.54), (-0.085, 0.558),
                 (-0.135, 0.545), (-0.135, 0.44), (-0.105, 0.40)], 0.075, axis="X", color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))


run(MODEL, build)
