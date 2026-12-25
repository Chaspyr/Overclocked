"""bit: a small, square starting pistol. One block on a grip."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.body import loft, sec

# --- measurements, y runs from the muzzle (-) to the back (+) ---
LEAN = 0.27                                 # how far the grip goes back per stud down
AXIS = 0.345                                # height of the barrel
MUZZLE = -0.765
# slide: a hollow shell, solid at the back
SLIDE = (-0.745, 0.17, 0.254, 0.44, 0.116)   # y front, y rear, z low (just in the frame, so no light shines through), z high, half width
PULL = (0.015, 0.035, 0.104)                # where the slide gets narrower, so fingers can pull it back: y from, y to, half width
EDGE = 0.034                                # the cut along the two long top edges
CAVITY = (0.075, -0.695, 0.397)             # half width, y front, z high
BREECH = (-0.145, -0.015, 0.302)            # y of its face, y where it goes down to the frame, height of its underside
PORT = (-0.345, -0.165, 0.302, 0.380)       # the ejection opening: y from, y to, z from, z to
TRAVEL = 0.19
# frame and grip
FRAME = (-0.73, 0.18, 0.155, 0.255, 0.10)   # y front, y rear, z low, z high, half width
GRIP = (0.092, 0.13, -0.205)                # half width, half depth, height of the middle of its bottom
WELL = (0.060, 0.095)                       # half width, half depth
MAG = (0.048, 0.083, 0.235)                 # half width, half depth, height of its top
MAG_OUT = 0.52                              # studs down until the magazine is free

BOLT_SLIDE = (0, TRAVEL, 0)
MAG_SLIDE = (0, MAG_OUT * LEAN, -MAG_OUT)

MODEL = Model(
    name="bit",
    kind="weapon",
    size=(0.25, 0.95, 0.7),
    slack=0.1,
    max_triangles=2500,
    colors=["Graphite", "Ink", "Gunmetal"],
    request="Blender/requests/003-weapons.md",
    origin="custom",                        # (0, 0, 0) is where the palm holds the grip
    weapon=Weapon("pistol", muzzle=(0, MUZZLE, AXIS),
                  strip=((0, (SLIDE[0] + SLIDE[1]) / 2, SLIDE[3]), 0.135, 0.88),
                  left=((0.06, -0.08, -0.06),)),
    moves=[
        Move("magazine", slide=MAG_SLIDE, label="magazine slides out along the grip"),
        Move("bolt", slide=BOLT_SLIDE, label="slide goes back"),
    ],
    closeups=[
        Closeup("player's side: from behind and above left", at=(0, -0.2, 0.2), size=1.1, view=(0.5, 1, 0.5)),
        Closeup("player's side, slide back", at=(0, -0.2, 0.2), size=1.1, view=(0.5, 1, 0.5), moved="bolt"),
        Closeup("from the left (+X)", at=(0, -0.29, 0.08), size=1.1, view=(1, 0.05, 0.05)),
        Closeup("from the left, slide back", at=(0, -0.2, 0.08), size=1.25, view=(1, 0.05, 0.05), moved="bolt"),
        Closeup("ejection opening, closed", at=(0.1, -0.25, 0.34), size=0.5, view=(1, 0.35, 0.45)),
        Closeup("ejection opening, slide back", at=(0.1, -0.08, 0.34), size=0.5, view=(1, 0.35, 0.45), moved="bolt"),
        Closeup("barrel, slide back", at=(0, -0.62, 0.32), size=0.6, view=(0.8, -1, 0.5), moved="bolt"),
        Closeup("muzzle", at=(0, -0.7, 0.3), size=0.55, view=(0.55, -1, 0.3)),
        Closeup("back of the slide over the hand, slide back", at=(0, 0.2, 0.25), size=0.6, view=(0.8, 1, -0.35), moved="bolt"),
        Closeup("back", at=(0, 0.17, 0.25), size=0.6, view=(0.5, 1, 0.3)),
        Closeup("trigger and grip", at=(0, -0.17, 0.05), size=0.65, view=(1, -0.3, 0.05)),
        Closeup("empty well", at=(0, 0.05, -0.2), size=0.45, view=(0.35, -0.55, -1), moved="magazine"),
        Closeup("empty well, slide back", at=(0, 0.05, -0.2), size=0.45, view=(0.1, -0.35, -1), moved=("magazine", "bolt")),
        Closeup("top of the magazine", at=(0, 0.09, -0.32), size=0.4, view=(1, -0.5, 0.3), moved="magazine"),
        Closeup("right side (-X)", at=(0, -0.29, 0.08), size=1.1, view=(-1, 0.1, 0.1)),
        Closeup("from below", at=(0, -0.29, 0.1), size=1.1, view=(0.7, -0.3, -1)),
    ],
    notes=[
        "The flat strip is the top of the slide itself, so it belongs to `bit_bolt` and moves back with it on every shot. "
        "A holographic sight on it has to move along with `bit_bolt`.",
        "The barrel belongs to `bit_body` and stays in place when the slide goes back.",
        "With the slide fully back, its underside stays 0.007 above the highest point of the right hand of Surge and Haze (0.247), when "
        "the hold point of the hand is at the origin. Raising the hand or a longer slide movement would make them touch.",
        "During a reload the left hand goes down to the base of the magazine, and moves back up along the angle of the grip.",
    ],
    rounds=5,
)


def middle(z):
    """The middle of the grip, front to back, at a height."""
    return -LEAN * z


def leaning(rows, color, c=0.42):
    """A shape that follows the grip. rows: (z, half width, half depth, tilt)."""
    return loft([sec(z, w, d, 0, middle(z), c=c, tilt=t) for z, w, d, t in rows], color)


def cutter(x0, x1, y0, y1, z0, z1, color="Graphite"):
    return box((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), color)


def frame():
    y0, y1, z0, z1, half = FRAME
    f = prism([(y0, z1), (y1, z1), (y1, 0.234), (0.10, z0), (-0.60, z0), (y0, 0.215)], 2 * half, axis="X", color="Ink", bevel=0.014)
    w, d, low = GRIP
    f.join(leaning([(0.19, w, d, LEAN), (low + 0.014, w, d, LEAN), (low, w - 0.012, d - 0.012, LEAN)], "Ink"))
    # the well runs from the bottom of the grip up into the slide
    w, d = WELL
    return f.cut(leaning([(-0.6, w, d, LEAN), (0.5, w, d, LEAN)], "Ink", c=0.33))


def slide():
    y0, y1, z0, z1, half = SLIDE
    a, b, slim = PULL
    s = prism([(-half, y0), (half, y0), (half, a), (slim, b), (slim, y1), (-slim, y1), (-slim, b), (-half, a)], z1 - z0,
              axis="Z", at=(0, 0, (z0 + z1) / 2), color="Graphite")
    s.bevel(EDGE, where=lambda p: abs(p.x) > slim - 1e-3 and p.z > z1 - 1e-3)
    s.bevel(0.014, angle=40)
    s.panel("back", 0.026, 0.02)
    # room for the barrel, closed on top, in front and behind
    w, front, roof = CAVITY
    face, down, under = BREECH
    s.cut(prism([(front, 0), (front, roof), (face, roof), (face, under), (down, under), (down, 0)], 2 * w, axis="X", color="Ink"))
    # the hole for the barrel, open below for the rib under it
    s.cut(cylinder(0.053, 0.3, (0, y0, AXIS), "Ink", sides=12, axis="Y"))
    s.cut(cutter(-0.037, 0.037, y0 - 0.1, front + 0.02, 0, AXIS, "Ink"))
    # the ejection opening on the left, with sloped edges
    a, b, low, high = PORT
    s.cut(cutter(0.05, 0.3, a, b, low, high))
    tall, long = high - low, b - a
    return s.cut(box((tall, long, 0.05), (half, (a + b) / 2, (low + high) / 2), "Graphite", rot=(0, 90, 0),
              taper=((tall + 0.036) / tall, (long + 0.036) / long)))


def build(m):
    body = m.part("body")

    # 1. the big shapes: one block on a grip
    body.add(frame())
    bolt_part = m.part("bolt", origin=(0, (SLIDE[0] + SLIDE[1]) / 2, (SLIDE[2] + SLIDE[3]) / 2))
    bolt_part.add(slide())

    # 2a. the barrel, on a rib that fills the space down to the frame
    long = 0.42
    body.add(lathe([(0.048, 0), (0.048, long - 0.012), (0.038, long), (0.028, long), (0.024, long - 0.05)], sides=12, axis="front",
                   at=(0, MUZZLE + long, AXIS), colors=["Gunmetal", "Gunmetal Light", "Gunmetal", "Ink"]))
    body.add(cutter(-0.032, 0.032, FRAME[0] + 0.004, -0.22, 0.235, AXIS - 0.02, "Ink").bevel(0.008, angle=50))
    chamber = box((0.132, 0.21, 0.106), (0, -0.255, 0.340), "Gunmetal", bevel=0.012, edge="Gunmetal Light")
    body.add(chamber.cut(cylinder(0.026, 0.1, (0, -0.15, 0.340), "Ink", sides=8, axis="Y")))

    # 2b. trigger and its guard
    body.add(prism([(-0.39, 0.175), (-0.39, 0.01), (-0.34, -0.04), (-0.10, -0.04), (-0.10, 0.014), (-0.317, 0.014),
                    (-0.336, 0.033), (-0.336, 0.175)], 0.09, axis="X", color="Ink", bevel=0.012))
    body.add(prism([(-0.26, 0.18), (-0.19, 0.18), (-0.192, 0.11), (-0.215, 0.065), (-0.263, 0.042), (-0.28, 0.065),
                    (-0.251, 0.11)], 0.064, axis="X", color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # 3. what the hands use: the catch of the slide for the thumb, the magazine release for the finger on the right
    half = FRAME[4]
    body.add(cylinder(0.032, 0.058, (half + 0.004, -0.115, 0.205), "Gunmetal", sides=8, axis="right", bevel=0.01, edge="Gunmetal Light"))
    body.add(prism([(-0.115, 0.188), (-0.115, 0.222), (-0.015, 0.217), (-0.015, 0.193)], 0.052, axis="X", at=(half, 0, 0),
                   color="Gunmetal", bevel=0.008, edge="Gunmetal Light"))
    body.add(box((0.056, 0.07, 0.045), (-half, -0.215, 0.2), "Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # --- magazine: everything in it follows the angle of the grip ---
    w, d, top = MAG
    low = GRIP[2]
    mag = m.part("magazine", origin=(0, middle(top), top))
    mag.add(leaning([(low - 0.03, w, d, LEAN), (top, w, d, 0)], "Ink", c=0.36))
    plate = leaning([(low + 0.001, 0.1, 0.138, LEAN), (low - 0.053, 0.1, 0.138, LEAN)], "Ink", c=0.42)
    mag.add(plate.bevel(0.012, angle=60))
    lip = box((0.028, 0.105, 0.05), (0.033, middle(top) - 0.008, top + 0.004), "Ink", bevel=0.007)
    mag.add(lip.mirrored("X"))
    mag.add(lathe([(0.026, 0), (0.026, 0.07), (0.010, 0.112)], sides=8, axis="front", at=(0, -0.027, top + 0.022),
                  colors=["Gunmetal", "Gunmetal Light"]))


run(MODEL, build)
