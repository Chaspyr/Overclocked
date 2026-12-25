"""burst: a cheap, short, boxy submachine gun with a straight magazine that looks too long for it."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.body import loft, sec

# --- measurements, y runs from the muzzle (-) to the butt (+) ---
MUZZLE, BUTT = -1.10, 0.72
AXIS = 0.335                                # height of the barrel
# y front, y rear, z low, z high, half width
BOX = (-0.568, 0.35, 0.14, 0.50, 0.145)      # the one big box, its top is the flat strip
FRONT = (-1.00, -0.588, 0.21, 0.46, 0.125)   # square front part for the left hand
STRIP = (-0.55, 0.33)                       # y from, y to
# magazine: one straight stick
MAG_Y, MAG_L, MAG_W = -0.425, 0.16, 0.168
WELL_LOW, WELL_TOP = 0.08, 0.265
MAG_LOW = -0.59
CLEAR = 0.012                               # play around the moving parts
MAG_SLIDE = 0.35
# bolt, inside a hollow box
CAVITY = (0.098, -0.515, 0.115, 0.300, 0.415)  # half width, y from, y to, z from, z to
BOLT = (-0.49, -0.15)
BOLT_SLIDE = 0.24
WINDOW = (-0.515, -0.27)                    # the ejection opening
HANDLE_Y, HANDLE_Z = -0.19, 0.3575

MODEL = Model(
    name="burst",
    kind="weapon",
    size=(0.36, 1.9, 1.05),
    slack=0.1,
    max_triangles=3500,
    colors=["Graphite", "Ink", "Gunmetal"],
    request="Blender/requests/003-weapons.md",
    origin="custom",                             # (0, 0, 0) is where the palm holds the grip
    weapon=Weapon("rifle", muzzle=(0, MUZZLE, AXIS),
                  strip=((0, sum(STRIP) / 2, BOX[3]), 0.20, STRIP[1] - STRIP[0]),
                  left=((0, -0.70, (FRONT[2] + FRONT[3]) / 2), 2 * FRONT[4], FRONT[3] - FRONT[2])),
    moves=[
        Move("magazine", slide=(0, 0, -MAG_SLIDE), label="magazine slides straight down and out"),
        Move("bolt", slide=(0, BOLT_SLIDE, 0), label="bolt slides back"),
    ],
    closeups=[
        Closeup("first person side: from behind and above left", at=(0, 0, 0.15), size=1.6, view=(0.5, 1, 0.5)),
        Closeup("from the left (+X)", at=(0, -0.2, 0.0), size=1.5, view=(1, 0.12, 0.12)),
        Closeup("flat strip", at=(0, -0.1, 0.5), size=1.2, view=(0.4, 0.5, 1)),
        Closeup("free view along the top", at=(0, 0.2, 0.42), size=0.9, view=(0, 1, 0.1)),
        Closeup("ejection opening, closed", at=(0.12, -0.25, 0.35), size=0.8, view=(1, 0.3, 0.3)),
        Closeup("ejection opening, open", at=(0.12, -0.25, 0.35), size=0.8, view=(1, 0.3, 0.45), moved="bolt"),
        Closeup("trigger and grip", at=(0, -0.1, 0.04), size=0.85, view=(1, -0.35, 0.05)),
        Closeup("stock and butt", at=(0, 0.5, 0.28), size=0.9, view=(0.7, 1, 0.3)),
        Closeup("front part and its joint", at=(0, -0.75, 0.32), size=0.9, view=(1, -0.4, 0.4)),
        Closeup("muzzle", at=(0, -1.0, 0.33), size=0.65, view=(0.6, -1, 0.35)),
        Closeup("empty magazine well", at=(0, -0.43, 0.1), size=0.7, view=(1, 0.1, -0.75), moved="magazine"),
        Closeup("top of the magazine", at=(0, -0.43, -0.12), size=0.7, view=(0.8, 0.5, 0.6), moved="magazine"),
        Closeup("right side (-X)", at=(0, -0.2, 0.0), size=1.5, view=(-1, 0.15, 0.15)),
        Closeup("from below", at=(0, -0.2, 0.1), size=1.7, view=(0.7, -0.3, -1)),
    ],
    notes=[
        "The magazine is out of the well after 0.21. The full slide also brings its top below the trigger guard, so it can move "
        "away in any direction. How far it slides follows from the part inside the body, not from its whole length.",
        "The front part keeps the full size of the hold point from y = -0.59 to y = -1.00.",
        "The number of triangles is under the 2,500 of the target. The request allows fewer when the shapes don't need more.",
    ],
    rounds=3,
)


def cutter(x0, x1, y0, y1, z0, z1, color="Graphite"):
    return box((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), color)


def block(size, color, top, edge=0.016):
    """A long block with a wider cut along its two top edges."""
    y0, y1, z0, z1, half = size
    b = cutter(-half, half, y0, y1, z0, z1, color)
    b.bevel(top, where=lambda p: abs(p.x) > half - 1e-3 and p.z > z1 - 1e-3)
    return b.bevel(edge, angle=50)


def receiver():
    half = BOX[4]
    r = block(BOX, "Graphite", 0.035)
    # a short collar around the magazine
    r.join(cutter(-0.125, 0.125, -0.547, -0.304, WELL_LOW, BOX[2] + 0.05).bevel(0.012))
    r.cut(cutter(-MAG_W / 2 - CLEAR, MAG_W / 2 + CLEAR, MAG_Y - MAG_L / 2 - CLEAR, MAG_Y + MAG_L / 2 + CLEAR, -1, WELL_TOP))
    # room for the bolt, and the hole through which a round comes up
    w, y0, y1, z0, z1 = CAVITY
    r.cut(cutter(-w, w, y0, y1, z0, z1, "Ink"))
    r.cut(cutter(-0.055, 0.055, MAG_Y - 0.072, MAG_Y + 0.072, WELL_TOP - 0.05, z0 + 0.05, "Ink"))
    # the ejection opening on the left, with sloped edges
    a, b = WINDOW
    r.cut(cutter(0.05, 0.3, a, b, z0, z1))
    high, long = z1 - z0, b - a
    r.cut(box((high, long, 0.05), (half, (a + b) / 2, (z0 + z1) / 2), "Graphite", rot=(0, 90, 0),
              taper=((high + 0.044) / high, (long + 0.03) / long)))
    # the slot of the handle
    r.cut(cutter(0.05, 0.3, HANDLE_Y - 0.10, HANDLE_Y + BOLT_SLIDE + 0.035, HANDLE_Z - 0.026, HANDLE_Z + 0.026))
    return r


def grip():
    rows = [(0.20, 0.084, -0.125, 0.105), (0.06, 0.086, -0.104, 0.112), (-0.06, 0.096, -0.082, 0.136),
            (-0.235, 0.100, -0.050, 0.182), (-0.265, 0.084, -0.030, 0.168)]   # height, half width, y front, y back
    return loft([sec(z, w, (b - a) / 2, 0, (a + b) / 2, c=0.5, tilt=0.2) for z, w, a, b in rows], "Ink")


def build(m):
    body = m.part("body")

    # 1. the big shapes: one plain box and a square front part
    body.add(receiver(), grip())
    body.add(block(FRONT, "Ink", 0.03))
    # the narrower core that shows in the joint
    body.add(cutter(-0.105, 0.105, -0.62, -0.535, 0.235, 0.435))
    # a short stock: a square frame with one opening
    stock = cutter(-0.08, 0.08, 0.34, 0.67, 0.155, 0.445, "Ink").bevel(0.018)
    stock.cut(cutter(-1, 1, 0.425, 0.59, 0.24, 0.36, "Ink"))
    body.add(stock)
    pad = cutter(-0.105, 0.105, 0.645, BUTT, 0.075, 0.47, "Graphite")
    pad.bevel(0.03, where=lambda p: abs(p.x) > 0.1 and abs(p.z - 0.2725) > 0.19).bevel(0.016, angle=50)
    pad.panel("back", 0.03, 0.02)
    body.add(pad)

    # 2a. the very short barrel
    long = -0.96 - MUZZLE
    body.add(lathe([(0.075, 0), (0.075, long - 0.018), (0.057, long), (0.034, long), (0.028, long - 0.06)], sides=12, axis="front",
                   at=(0, MUZZLE + long, AXIS), colors=["Gunmetal", "Gunmetal Light", "Gunmetal", "Ink"]))
    # the other end of the barrel, visible when the bolt is open
    body.add(lathe([(0.046, 0), (0.046, 0.058), (0.024, 0.058), (0.018, 0.03)], sides=8, axis="back",
                   at=(0, CAVITY[1] - 0.037, HANDLE_Z), colors=["Gunmetal", "Gunmetal Light", "Ink"]))

    # 2b. trigger and its guard
    body.add(prism([(-0.322, 0.16), (-0.322, 0.0), (-0.272, -0.05), (-0.06, -0.05), (-0.06, 0.004), (-0.252, 0.004),
                    (-0.271, 0.023), (-0.271, 0.16)], 0.09, axis="X", color="Graphite", bevel=0.012))
    body.add(prism([(-0.212, 0.17), (-0.142, 0.17), (-0.144, 0.10), (-0.167, 0.055), (-0.215, 0.032), (-0.232, 0.055),
                    (-0.203, 0.10)], 0.064, axis="X", color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # 3. what the hands use: a selector for the thumb on the left, the magazine release for the finger on the right
    half = BOX[4]
    body.add(cylinder(0.036, 0.07, (half, 0.15, 0.205), "Gunmetal", sides=8, axis="right", bevel=0.01, edge="Gunmetal Light"))
    body.add(prism([(0.15, 0.187), (0.15, 0.223), (0.045, 0.218), (0.045, 0.192)], 0.06, axis="X", at=(half, 0, 0),
                   color="Gunmetal", bevel=0.008, edge="Gunmetal Light"))
    body.add(box((0.06, 0.08, 0.05), (-half, -0.25, 0.195), "Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # --- magazine: one straight stick with a foot ---
    mag = m.part("magazine", origin=(0, MAG_Y, WELL_TOP))
    a, b, top = MAG_Y - MAG_L / 2, MAG_Y + MAG_L / 2, WELL_TOP - 0.035
    stick = cutter(-MAG_W / 2, MAG_W / 2, a, b, MAG_LOW + 0.03, top, "Ink").bevel(0.014)
    groove = cutter(MAG_W / 2 - 0.02, 1, MAG_Y - 0.034, MAG_Y + 0.034, -0.47, 0.03, "Ink")
    mag.add(stick.cut(groove).cut(groove.copy().mirror("X")))
    mag.add(cutter(-0.105, 0.105, a - 0.02, b + 0.02, MAG_LOW, MAG_LOW + 0.075, "Ink").bevel(0.018))
    mag.add(box((0.052, 0.14, 0.05), (0.055, MAG_Y, WELL_TOP - 0.033), "Ink", bevel=0.008).mirrored("X"))
    mag.add(lathe([(0.034, 0), (0.034, 0.08), (0.014, 0.13)], sides=8, axis="front", at=(0, MAG_Y + 0.066, WELL_TOP - 0.014),
                  colors=["Gunmetal", "Gunmetal Light"]))

    # --- bolt ---
    y0, y1 = BOLT
    z0, z1 = CAVITY[3] + 0.01, CAVITY[4] - 0.01
    wide = 2 * (CAVITY[0] - 0.01)
    bolt_part = m.part("bolt", origin=(0, (y0 + y1) / 2, (z0 + z1) / 2))
    bolt_part.add(box((wide, y1 - y0, z1 - z0), (0, (y0 + y1) / 2, (z0 + z1) / 2), "Gunmetal", bevel=0.014,
                      edge="Gunmetal Light"))
    bolt_part.add(box((0.13, 0.05, 0.036), (0.125, HANDLE_Y, HANDLE_Z), "Gunmetal"))
    bolt_part.add(prism([(0.162, HANDLE_Y - 0.032), (0.162, HANDLE_Y + 0.032), (0.207, HANDLE_Y + 0.045),
                         (0.218, HANDLE_Y + 0.035), (0.218, HANDLE_Y - 0.022)], 0.066, axis="Z", at=(0, 0, HANDLE_Z),
                        color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))


run(MODEL, build)
