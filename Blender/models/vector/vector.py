"""vector: a long, straight, precise rifle in its plain base version."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.body import loft, sec

# Movements, also used for the report
MAG_SLIDE = (0, 0, -0.45)
BOLT_SLIDE = (0, 0.28, 0)

MODEL = Model(
    name="vector",
    kind="weapon",
    size=(0.4, 3.2, 0.85),
    max_triangles=5000,
    colors=["Graphite", "Ink", "Gunmetal"],
    request="Blender/requests/001-style-test.md",
    origin="custom",                             # (0, 0, 0) is where the palm holds the grip
    moves=[
        Move("magazine", slide=MAG_SLIDE, label="magazine slides down and out"),
        Move("bolt", slide=BOLT_SLIDE, label="bolt slides back"),
    ],
    closeups=[
        Closeup("first person side: from behind and above left", at=(0, 0.25, 0.25), size=1.7, view=(0.5, 1, 0.5)),
        Closeup("from the left (+X)", at=(0, -0.1, 0.12), size=1.6, view=(1, 0.12, 0.12)),
        Closeup("flat strip for the holographic sight", at=(0, -0.22, 0.46), size=1.3, view=(0.35, 0.5, 1)),
        Closeup("free view along the top", at=(0, 0.2, 0.42), size=0.9, view=(0, 1, 0.1)),
        Closeup("ejection opening, closed", at=(0.12, -0.2, 0.31), size=0.8, view=(1, 0.3, 0.3)),
        Closeup("ejection opening, open", at=(0.12, -0.2, 0.31), size=0.8, view=(1, 0.3, 0.45), moved="bolt"),
        Closeup("trigger and grip", at=(0, -0.08, 0.02), size=0.85, view=(1, -0.35, 0.05)),
        Closeup("stock and butt", at=(0, 0.72, 0.18), size=1.0, view=(0.7, 1, 0.3)),
        Closeup("handguard and its joint", at=(0, -1.0, 0.28), size=1.1, view=(1, -0.3, 0.4)),
        Closeup("muzzle", at=(0, -2.05, 0.3), size=0.75, view=(0.6, -1, 0.35)),
        Closeup("empty magazine well", at=(0, -0.5, 0.08), size=0.8, view=(0.6, 0.45, -1), moved="magazine"),
        Closeup("top of the magazine", at=(0, -0.5, -0.32), size=0.8, view=(0.8, 0.5, 0.6), moved="magazine"),
        Closeup("right side (-X)", at=(0, -0.1, 0.12), size=1.6, view=(-1, 0.15, 0.15)),
        Closeup("from below", at=(0, -0.2, 0.1), size=1.7, view=(0.7, -0.3, -1)),
    ],
    notes=[
        "The flat strip for the holographic sight has its center at (0, -0.22, 0.465) and is "
        "0.20 wide and 0.71 long. Nothing on the weapon is higher.",
        "The magazine slides 0.45 straight down (-Z), from its origin at (0, -0.485, 0.225).",
        "The bolt slides 0.28 straight back (+Y), from its origin at (0, -0.3015, 0.3075).",
        "The left hand holds the handguard around (0, -0.95, 0.29), where it is 0.25 wide and "
        "0.25 high. It has that full size from y = -0.79 to y = -1.28.",
        "1,772 triangles is under the 2,500 of the target. The request allows fewer when the shapes don't need more.",
    ],
    rounds=4,
)

# --- measurements, y runs from the muzzle (-) to the butt (+) ---
MUZZLE, BUTT = -2.25, 0.95
AXIS = 0.295                                # height of the barrel
# receiver: a wide upper half that overhangs a narrower lower half
UPPER = (-0.76, 0.32, 0.225, 0.425, 0.158)  # y front, y rear, z low, z high, half width
LOWER = 0.134                               # half width
STRIP = (-0.615, 0.175, 0.465)                # y from, y to, height of the flat top
# handguard
GUARD = (-0.79, -1.50, 0.165, 0.415, 0.125)  # y rear, y front, z low, z high, half width
# magazine and its well
MAG_Y, MAG_L, MAG_W = -0.485, 0.25, 0.168   # the part inside the well
WELL_LOW, WELL_TOP = 0.06, 0.225
MAG_LOW = -0.385
CLEAR = 0.012                               # play around the moving parts
# bolt, inside a hollow receiver
CAVITY = (0.098, -0.50, 0.18, 0.255, 0.360)  # half width, y from, y to, z from, z to
BOLT = (-0.488, -0.115)                     # y from, y to
WINDOW = (-0.50, -0.215)                    # the ejection opening
HANDLE_Y, HANDLE_Z = -0.155, 0.3075


def cutter(x0, x1, y0, y1, z0, z1, color="Graphite"):
    return box((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), color)


def receiver():
    front, rear, low, high, half = UPPER
    r = prism([(front, low), (front, high), (rear, high), (rear, low)], 2 * half, axis="X", color="Graphite")
    r.bevel(0.045, where=lambda p: p.z > high - 1e-3 and abs(p.x) > half - 1e-3)   # the two long top edges
    r.bevel(0.014, angle=50)
    lower = prism([(-0.745, 0.25), (0.30, 0.25), (0.30, 0.20), (0.245, 0.145), (-0.315, 0.145), (-0.315, WELL_LOW),
                   (-0.655, WELL_LOW), (-0.745, 0.17)], 2 * LOWER, axis="X", color="Graphite", bevel=0.014)
    r.join(lower)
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


def handguard():
    rear, front, low, high, half = GUARD
    g = prism([(rear, low), (rear, high), (front, high), (front, high - 0.08), (front + 0.22, low)], 2 * half, axis="X",
              color="Graphite")
    g.bevel(0.045, where=lambda p: abs(p.x) > half - 1e-3 and (abs(p.z - high) < 1e-3 or abs(p.z - low) < 1e-3))
    g.bevel(0.016, angle=30, where=lambda p: abs(p.x) < half - 0.03 or p.y < front + 0.21 and p.z < high - 0.06)
    # one long groove on each side
    groove = prism([(rear - 0.09, 0.255), (rear - 0.09, 0.325), (front + 0.07, 0.325), (front + 0.166, 0.255)], 0.1,
                   axis="X", at=(half + 0.028, 0, 0), color="Graphite")
    g.cut(groove).cut(groove.copy().mirror("X"))
    return g


def grip():
    rows = [(0.20, 0.084, -0.125, 0.105), (0.06, 0.086, -0.104, 0.112), (-0.06, 0.096, -0.082, 0.136),
            (-0.235, 0.100, -0.050, 0.182), (-0.265, 0.084, -0.030, 0.168)]   # height, half width, y front, y back
    return loft([sec(z, w, (b - a) / 2, 0, (a + b) / 2, c=0.5, tilt=0.2) for z, w, a, b in rows], "Ink")


def build(m):
    body = m.part("body")

    # 1. the big shapes: one straight line from butt to muzzle
    body.add(receiver(), handguard(), grip())
    y0, y1, top = STRIP
    body.add(prism([(y0, 0.39), (y0, top - 0.03), (y0 + 0.03, top), (y1 - 0.03, top), (y1, top - 0.03), (y1, 0.39)], 0.222,
                   axis="X", color="Graphite", bevel=0.01))
    stock = prism([(0.28, 0.395), (0.87, 0.395), (0.87, -0.06), (0.775, -0.06), (0.69, 0.165), (0.645, 0.205), (0.28, 0.205)], 0.19,
                  axis="X", color="Ink")
    stock.bevel(0.035, where=lambda p: p.z > 0.39 and abs(p.x) > 0.09).bevel(0.018, angle=50)
    body.add(stock)
    body.add(box((0.13, 0.08, 0.38), (0, 0.88, 0.155), "Graphite"))
    pad = box((0.21, 0.055, 0.49), (0, BUTT - 0.0275, 0.165), "Ink")
    pad.bevel(0.035, where=lambda p: abs(p.x) > 0.1 and abs(p.z - 0.165) > 0.24).bevel(0.016, angle=50)
    pad.panel("back", 0.03, 0.02)
    body.add(pad)

    # 2a. barrel and muzzle
    body.add(cylinder(0.11, 0.08, (0, (UPPER[0] + GUARD[0]) / 2, AXIS), "Gunmetal", sides=8, axis="Y"))
    body.add(cylinder(0.052, 0.67, (0, -1.69, AXIS), "Gunmetal", sides=12, axis="Y"))
    body.add(cylinder(0.078, 0.14, (0, GUARD[1] + 0.02, AXIS), "Gunmetal", sides=12, axis="Y", bevel=0.014, edge="Gunmetal Light"))
    long = 0.27
    muzzle = lathe([(0.056, 0), (0.084, 0.028), (0.084, long - 0.02), (0.064, long), (0.036, long), (0.030, long - 0.05)],
                   sides=12, axis="front", at=(0, MUZZLE + long, AXIS),
                   colors=["Gunmetal Light", "Gunmetal", "Gunmetal Light", "Gunmetal", "Ink"])
    # one long slot on each side lets the gas out
    for s in (1, -1):
        muzzle.cut(box((0.1, 0.12, 0.044), (s * 0.095, MUZZLE + 0.14, AXIS), "Ink"))
    body.add(muzzle)
    # the end of the barrel, visible when the bolt is open
    body.add(lathe([(0.046, 0), (0.046, 0.06), (0.024, 0.06), (0.018, 0.035)], sides=8, axis="back",
                   at=(0, CAVITY[1] - 0.04, HANDLE_Z), colors=["Gunmetal", "Gunmetal Light", "Ink"]))

    # 2b. trigger and its guard
    body.add(prism([(-0.335, 0.13), (-0.335, 0.0), (-0.285, -0.05), (-0.06, -0.05), (-0.06, 0.004), (-0.262, 0.004),
                    (-0.281, 0.023), (-0.281, 0.13)], 0.09, axis="X", color="Graphite", bevel=0.012))
    body.add(prism([(-0.215, 0.17), (-0.145, 0.17), (-0.147, 0.10), (-0.17, 0.055), (-0.218, 0.032), (-0.235, 0.055),
                    (-0.206, 0.10)], 0.064, axis="X", color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # 3. what the hands use: a selector for the thumb on the left, the magazine release for the finger on the right
    body.add(cylinder(0.036, 0.07, (LOWER, 0.15, 0.19), "Gunmetal", sides=8, axis="right", bevel=0.01, edge="Gunmetal Light"))
    body.add(prism([(0.15, 0.172), (0.15, 0.208), (0.045, 0.203), (0.045, 0.177)], 0.06, axis="X", at=(LOWER, 0, 0),
                   color="Gunmetal", bevel=0.008, edge="Gunmetal Light"))
    body.add(box((0.06, 0.08, 0.05), (-LOWER, -0.25, 0.185), "Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # --- magazine: a narrow neck inside the well, and a wider case under it ---
    mag = m.part("magazine", origin=(0, MAG_Y, WELL_TOP))
    a, b = MAG_Y - MAG_L / 2, MAG_Y + MAG_L / 2
    mag.add(box((MAG_W, MAG_L, 0.25), (0, MAG_Y, 0.19 - 0.125), "Ink", bevel=0.012))
    mag.add(prism([(a - 0.014, 0.045), (b + 0.014, 0.045), (b + 0.014, -0.30), (a - 0.014, -0.34)], 0.206, axis="X",
                  color="Ink", bevel=0.018))
    mag.add(prism([(a - 0.034, -0.312), (b + 0.034, -0.262), (b + 0.034, -0.335), (a - 0.034, MAG_LOW)], 0.246,
                  axis="X", color="Ink", bevel=0.018))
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
    bolt_part.add(box((0.14, 0.05, 0.036), (0.13, HANDLE_Y, HANDLE_Z), "Gunmetal"))
    bolt_part.add(prism([(0.172, HANDLE_Y - 0.032), (0.172, HANDLE_Y + 0.032), (0.217, HANDLE_Y + 0.045),
                         (0.228, HANDLE_Y + 0.035), (0.228, HANDLE_Y - 0.022)], 0.066, axis="Z", at=(0, 0, HANDLE_Z),
                        color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))


run(MODEL, build)
