"""longshot: a very long, heavy bolt-action sniper rifle with a large scope, in its plain base version."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.body import loft, sec

# Movements, also used for the report
MAG_SLIDE = (0, 0, -0.30)
BOLT_TURN = 50
BOLT_SLIDE = (0, 0.36, 0)

# --- measurements, y runs from the muzzle (-) to the butt (+) ---
MUZZLE, BUTT = -3.30, 1.02
AXIS = 0.325                                # height of the barrel and the bolt
# receiver: a wide upper half that overhangs a narrower lower half, which runs on under the bolt
UPPER = (-0.80, 0.12, 0.225, 0.44, 0.156)   # y front, y rear, z low, z high, half width
LOWER = 0.134                               # half width
TANG = 0.232                                # height of the part behind the receiver, under the bolt
# fore-end, with the barrel lying in it
FORE = (-0.79, -1.24, -1.66, 0.165, 0.345, 0.125)  # y rear, y where it starts to rise, y front, z low, z high, half width
LEFT_Y = -0.975
# magazine and its well
MAG_Y, MAG_L, MAG_W = -0.50, 0.28, 0.168
WELL_LOW, WELL_TOP = 0.07, 0.22
MAG_LOW = -0.12
CLEAR = 0.012                               # play around the moving parts
# bolt, inside a hollow receiver
CAVITY = (0.076, -0.65, 0.03, 0.245, 0.402)  # half width, y from, y to, z from, z to
WINDOW = (-0.62, -0.265)                    # the opening on the right and the top
BOLT = (-0.615, 0.27)                       # y from, y to
BOLT_R = 0.07
HANDLE_Y, HANDLE_L, HANDLE_DOWN = 0.162, 0.235, 15  # the handle sits right behind the receiver
# scope
SCOPE_Z, SCOPE_REAR, SCOPE_FRONT = 0.665, 0.36, -0.955
TUBE, EYE, BELL = 0.084, 0.125, 0.152        # radii
MOUNTS = (-0.715, -0.075)

MODEL = Model(
    name="longshot",
    kind="weapon",
    size=(0.42, 4.3, 1.05),
    slack=0.1,
    max_triangles=5000,
    colors=["Graphite", "Ink", "Gunmetal"],
    request="Blender/requests/003-weapons.md",
    origin="custom",                             # (0, 0, 0) is where the palm holds the grip
    weapon=Weapon("rifle", muzzle=(0, MUZZLE, AXIS), left=((0, LEFT_Y, 0.29), 0.25, 0.25)),
    moves=[
        Move("magazine", slide=MAG_SLIDE, label="magazine slides out"),
        Move("bolt", turn=BOLT_TURN, axis="Y", label="handle turns up",
             then=Move("bolt", slide=BOLT_SLIDE, label="bolt slides back")),
    ],
    closeups=[
        Closeup("first person side: from behind and above left", at=(0, 0.0, 0.35), size=1.9, view=(0.5, 1, 0.4)),
        Closeup("first person side, bolt open", at=(0, 0.0, 0.35), size=1.6, view=(0.5, 1, 0.5), moved="bolt"),
        Closeup("from the left (+X)", at=(0, -0.1, 0.25), size=1.8, view=(1, 0.12, 0.12)),
        Closeup("right side (-X)", at=(0, -0.1, 0.25), size=1.8, view=(-1, 0.12, 0.12)),
        Closeup("rear lens", at=(0, 0.33, 0.66), size=0.6, view=(0.35, 1, 0.15)),
        Closeup("front lens", at=(0, -0.9, 0.66), size=0.7, view=(0.4, -1, 0.15)),
        Closeup("opening, bolt closed", at=(-0.05, -0.42, 0.38), size=0.8, view=(-0.8, 0.3, 0.55)),
        Closeup("opening, bolt open", at=(-0.05, -0.42, 0.38), size=0.8, view=(-0.8, 0.35, 0.55), moved="bolt"),
        Closeup("end of the barrel, bolt open", at=(-0.05, -0.6, 0.34), size=0.45, view=(-0.55, 0.75, 0.35), moved="bolt"),
        Closeup("handle closed", at=(-0.1, 0.15, 0.32), size=0.8, view=(-0.8, 0.9, 0.35)),
        Closeup("handle up and back, free of the scope and stock", at=(-0.05, 0.4, 0.42), size=0.95, view=(-0.8, 0.7, 0.3), moved="bolt"),
        Closeup("the same from behind", at=(0, 0.3, 0.45), size=0.9, view=(0, 1, 0.12), moved="bolt"),
        Closeup("trigger and grip", at=(0, -0.08, 0.04), size=0.9, view=(1, -0.35, 0.05)),
        Closeup("stock and butt", at=(0, 0.72, 0.16), size=1.1, view=(0.7, 1, 0.3)),
        Closeup("fore-end", at=(0, -1.2, 0.28), size=1.3, view=(1, -0.4, 0.4)),
        Closeup("muzzle", at=(0, -3.1, 0.33), size=0.8, view=(0.6, -1, 0.35)),
        Closeup("empty magazine well", at=(0, -0.5, 0.08), size=0.8, view=(0.6, 0.45, -1), moved="magazine"),
        Closeup("top of the magazine", at=(0, -0.5, -0.1), size=0.7, view=(0.8, 0.5, 0.6), moved="magazine"),
        Closeup("from below", at=(0, -0.2, 0.1), size=1.9, view=(0.7, -0.3, -1)),
    ],
    notes=[
        "The scope is fixed to `longshot_body` and is the highest part. The middle of its rear end is at "
        f"(0, {SCOPE_REAR:g}, {SCOPE_Z:g}) and it looks straight along -Y.",
        "To close the bolt, play the two movements backward: slide forward first, then turn down.",
        "When the bolt is open, the right hand holds the knob: at rest its center is at "
        "(-0.227, 0.162, 0.264), turned up at (-0.193, 0.162, 0.46), and fully back at (-0.193, 0.522, 0.46).",
        "During a reload the left hand holds the magazine at (0, -0.5, -0.03).",
    ],
    rounds=3,
)


def cutter(x0, x1, y0, y1, z0, z1, color="Graphite"):
    return box((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), color)


def receiver():
    front, rear, low, high, half = UPPER
    r = prism([(front, low), (front, high), (rear, high), (rear, low)], 2 * half, axis="X", color="Graphite")
    r.bevel(0.05, where=lambda p: p.z > high - 1e-3 and abs(p.x) > half - 1e-3)   # the two long top edges
    r.bevel(0.014, angle=50)
    lower = prism([(-0.775, 0.26), (0.118, 0.26), (0.118, TANG), (0.34, TANG), (0.34, 0.145), (-0.315, 0.145), (-0.315, WELL_LOW),
                   (-0.685, WELL_LOW), (-0.775, 0.17)], 2 * LOWER, axis="X", color="Graphite", bevel=0.014)
    r.join(lower)
    # the magazine well, open at the bottom
    r.cut(cutter(-MAG_W / 2 - CLEAR, MAG_W / 2 + CLEAR, MAG_Y - MAG_L / 2 - CLEAR, MAG_Y + MAG_L / 2 + CLEAR, -1, WELL_TOP))
    # room for the bolt, its way out at the back, and the hole through which a round comes up
    w, y0, y1, z0, z1 = CAVITY
    r.cut(cutter(-w, w, y0, y1, z0, z1, "Ink"))
    r.cut(cylinder(BOLT_R + 0.009, 0.4, (0, 0.2, AXIS), "Ink", sides=12, axis="Y"))
    r.cut(cutter(-0.055, 0.055, MAG_Y - 0.12, MAG_Y + 0.12, WELL_TOP - 0.05, z0 + 0.05, "Ink"))
    # the opening on the right, which runs on over the top so the player sees the bolt from the left as well
    a, b = WINDOW
    r.cut(cutter(-0.4, 0.05, a, b, 0.325, 0.6))
    return r


def fore_end():
    rear, bend, front, low, high, half = FORE
    g = prism([(rear, low), (rear, high), (front, high), (front, high - 0.06), (front + 0.05, 0.225), (bend, low)], 2 * half,
              axis="X", color="Ink")
    g.bevel(0.05, where=lambda p: abs(p.x) > half - 1e-3 and p.z < 0.24)
    g.bevel(0.018, angle=40, where=lambda p: p.z > 0.24)
    return g


def grip():
    rows = [(0.20, 0.084, -0.125, 0.105), (0.06, 0.086, -0.104, 0.112), (-0.06, 0.096, -0.082, 0.136),
            (-0.235, 0.100, -0.050, 0.182), (-0.265, 0.084, -0.030, 0.168)]   # height, half width, y front, y back
    return loft([sec(z, w, (b - a) / 2, 0, (a + b) / 2, c=0.5, tilt=0.2) for z, w, a, b in rows], "Ink")


def lens(r, y, back):
    """Dark glass with one slanted face that catches light. back: it faces the player."""
    s = 1 if back else -1
    glass = cylinder(r, 0.08, (0, y - s * 0.04, SCOPE_Z), "Ink", sides=12, axis="Y")
    glass.cut(box((0.4, 0.2, 0.2), (0, 0.1, 0), "Gunmetal").rotate(x=16).rotate(y=40).move(0, 0, 0)
              .scale(1, s, 1).move(r * 0.15, y - s * 0.004, SCOPE_Z + r * 0.18))
    return glass


def scope():
    long = SCOPE_REAR - SCOPE_FRONT
    p = [(0.099, 0.05), (0.103, 0.0), (EYE - 0.010, 0.0), (EYE, 0.012), (EYE, 0.06),            # soft ring around the eye
         (EYE - 0.014, 0.075), (EYE - 0.014, 0.24), (TUBE, 0.33),                               # eyepiece
         (TUBE, long - 0.185), (BELL, long - 0.115), (BELL, long - 0.014), (BELL - 0.014, long),  # tube and bell
         (BELL - 0.026, long), (BELL - 0.030, long - 0.05)]
    c = ["Ink"] * 5 + ["Graphite"] * 7 + ["Ink"]
    return lathe(p, sides=12, axis="front", at=(0, SCOPE_REAR, SCOPE_Z), colors=c)


def build(m):
    body = m.part("body")

    # 1. the big shapes
    body.add(receiver(), fore_end(), grip())
    stock = prism([(0.32, 0.222), (0.62, 0.222), (0.68, 0.30), (0.94, 0.30), (0.94, -0.15), (0.78, -0.15), (0.58, 0.01),
                   (0.46, 0.085), (0.32, 0.085)], 0.20, axis="X", color="Ink")
    stock.bevel(0.035, where=lambda p: abs(p.x) > 0.09 and p.y < 0.93).bevel(0.016, angle=50)
    body.add(stock)
    cheek = prism([(0.675, 0.27), (0.675, 0.36), (0.72, 0.42), (0.915, 0.42), (0.915, 0.27)], 0.23, axis="X", color="Graphite")
    cheek.bevel(0.045, where=lambda p: abs(p.x) > 0.11 and p.z > 0.35).bevel(0.014, angle=50)
    body.add(cheek)
    body.add(box((0.14, 0.08, 0.46), (0, 0.95, 0.11), "Graphite"))
    pad = box((0.22, 0.06, 0.59), (0, BUTT - 0.03, 0.12), "Ink")
    pad.bevel(0.035, where=lambda p: abs(p.x) > 0.105 and abs(p.z - 0.12) > 0.285).bevel(0.016, angle=50)
    pad.panel("back", 0.03, 0.02)
    body.add(pad)

    # 2a. one long, thick barrel
    body.add(lathe([(0.092, 0), (0.092, 0.80), (0.078, 1.05), (0.078, 2.18)], sides=12, axis="front", at=(0, -0.77, AXIS), color="Gunmetal"))
    long = 0.40
    muzzle = lathe([(0.080, 0), (0.114, 0.034), (0.114, long - 0.024), (0.090, long), (0.046, long), (0.038, long - 0.06)],
                   sides=12, axis="front", at=(0, MUZZLE + long, AXIS),
                   colors=["Gunmetal Light", "Gunmetal", "Gunmetal Light", "Gunmetal", "Ink"])
    # two wide slots on each side let the gas out
    for s in (1, -1):
        for y in (0.125, 0.255):
            muzzle.cut(box((0.1, 0.075, 0.09), (s * 0.122, MUZZLE + y, AXIS), "Ink"))
    body.add(muzzle)
    # the end of the barrel, visible when the bolt is open
    body.add(lathe([(0.073, 0), (0.073, 0.05), (0.066, 0.06), (0.036, 0.06), (0.028, 0.03)], sides=12, axis="back",
                   at=(0, CAVITY[1] - 0.04, AXIS), colors=["Gunmetal", "Gunmetal Light", "Gunmetal", "Ink"]))

    # 2b. scope on two mounts
    body.add(scope(), lens(0.102, SCOPE_REAR - 0.03, True), lens(0.126, SCOPE_FRONT + 0.03, False))
    for y in MOUNTS:
        body.add(box((0.15, 0.12, 0.18), (0, y, 0.515), "Gunmetal", bevel=0.012, edge="Gunmetal Light"))
        body.add(cylinder(0.112, 0.10, (0, y, SCOPE_Z), "Gunmetal", sides=12, axis="Y", bevel=0.012, edge="Gunmetal Light"))
    turret = -0.36
    body.add(box((0.206, 0.19, 0.206), (0, turret, SCOPE_Z), "Graphite", bevel=0.04))
    body.add(cylinder(0.062, 0.08, (0, turret, SCOPE_Z + 0.102), "Gunmetal", sides=8, bevel=0.012, edge="Gunmetal Light"))
    body.add(cylinder(0.062, 0.08, (0.112, turret, SCOPE_Z), "Gunmetal", sides=8, axis="right", bevel=0.012, edge="Gunmetal Light"))

    # 2c. trigger and its guard
    body.add(prism([(-0.335, 0.13), (-0.335, 0.0), (-0.285, -0.05), (-0.06, -0.05), (-0.06, 0.004), (-0.262, 0.004),
                    (-0.281, 0.023), (-0.281, 0.13)], 0.09, axis="X", color="Graphite", bevel=0.012))
    body.add(prism([(-0.215, 0.17), (-0.145, 0.17), (-0.147, 0.10), (-0.17, 0.055), (-0.218, 0.032), (-0.235, 0.055),
                    (-0.206, 0.10)], 0.064, axis="X", color="Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # 3. what the hands use: a selector for the thumb on the left, the magazine release for the finger on the right
    body.add(cylinder(0.036, 0.07, (LOWER, 0.15, 0.19), "Gunmetal", sides=8, axis="right", bevel=0.01, edge="Gunmetal Light"))
    body.add(prism([(0.15, 0.172), (0.15, 0.208), (0.045, 0.203), (0.045, 0.177)], 0.06, axis="X", at=(LOWER, 0, 0),
                   color="Gunmetal", bevel=0.008, edge="Gunmetal Light"))
    body.add(box((0.06, 0.08, 0.05), (-LOWER, -0.25, 0.19), "Gunmetal", bevel=0.01, edge="Gunmetal Light"))

    # --- magazine: a narrow neck inside the well, and a short, wider case under it ---
    mag = m.part("magazine", origin=(0, MAG_Y, WELL_TOP))
    a, b = MAG_Y - MAG_L / 2, MAG_Y + MAG_L / 2
    mag.add(box((MAG_W, MAG_L, 0.20), (0, MAG_Y, 0.19 - 0.10), "Ink", bevel=0.012))
    mag.add(prism([(a - 0.014, 0.052), (b + 0.014, 0.052), (b + 0.014, -0.05), (a - 0.014, -0.075)], 0.206, axis="X",
                  color="Ink", bevel=0.018))
    mag.add(prism([(a - 0.034, -0.048), (b + 0.030, -0.018), (b + 0.030, -0.085), (a - 0.034, MAG_LOW)], 0.242,
                  axis="X", color="Ink", bevel=0.018))
    mag.add(box((0.052, 0.24, 0.05), (0.055, MAG_Y, 0.184), "Ink", bevel=0.008).mirrored("X"))
    mag.add(lathe([(0.036, 0), (0.036, 0.14), (0.013, 0.215)], sides=8, axis="front", at=(0, MAG_Y + 0.11, 0.209),
                  colors=["Gunmetal", "Gunmetal Light"]))

    # --- bolt: a round bar with a handle on the right ---
    y0, y1 = BOLT
    bolt_part = m.part("bolt", origin=(0, HANDLE_Y, AXIS))
    long = y1 - y0
    bolt_part.add(lathe([(BOLT_R - 0.014, 0), (BOLT_R, 0.014), (BOLT_R, long - 0.06), (BOLT_R - 0.028, long)], sides=12, axis="back",
                        at=(0, y0, AXIS), colors=["Gunmetal Light", "Gunmetal", "Gunmetal Light"]))
    bolt_part.add(cylinder(0.086, 0.066, (0, HANDLE_Y, AXIS), "Gunmetal", sides=12, axis="Y", bevel=0.012, edge="Gunmetal Light"))
    arm = cylinder(0.034, HANDLE_L - 0.04, (-(HANDLE_L + 0.04) / 2, 0, 0), "Gunmetal", sides=8, axis="X")
    knob = lathe([(0.030, -0.052), (0.049, -0.024), (0.049, 0.024), (0.030, 0.048)], sides=8, axis="left", at=(-HANDLE_L, 0, 0),
                 colors=["Gunmetal Light", "Gunmetal", "Gunmetal Light"])
    bolt_part.add(Group(arm, knob).rotate(y=-HANDLE_DOWN).move(0, HANDLE_Y, AXIS))


run(MODEL, build)
