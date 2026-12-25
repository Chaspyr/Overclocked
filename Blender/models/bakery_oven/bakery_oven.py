"""bakery_oven: a big baking oven built from machine parts, with a chimney that is a heat sink. The baker keeps bread warm on it."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.kit import Item, Kit, Show

TOP = 14                                         # the chimney stands here
BOTH = [("oven", (0, 0, 0), 0), ("chimney", (0, 0, TOP), 0)]

MODEL = Model(
    name="bakery_oven",
    kind="landmark",
    size=None,
    max_triangles=0,
    colors=["Cream", "Clay", "Mist", "Stone", "Gunmetal", "Hair Blonde"],
    request="Blender/requests/007-bakery.md",
    origin="custom",
    kit=Kit([
        Item("oven", (-6, -6, 0, 6, 6, 14), 8500, dents=("front", "back", "left", "right"), top=0.25),
        Item("chimney", (-5.4, -5.4, 0, 5.4, 5.4, 18), 6000, at=(0, 0, TOP), out=0),
    ], together=True, show=[
        Show("front, as a player sees it", BOTH, player=(-3.5, -9, 0), eye=((-9, -30, 4.5), (0, 0, 13))),
        Show("control side, as a player sees it", BOTH, player=(9, 2.5, 0), eye=((30, -9, 4.5), (0, 0, 13))),
        Show("pipe side, as a player sees it", BOTH, player=(2, 9, 0), eye=((9, 30, 4.5), (0, 0, 13))),
        Show("bread side, as a player sees it", BOTH, player=(-9, 2, 0), eye=((-30, 9, 4.5), (0, 0, 13))),
    ]),
    closeups=[
        Closeup("oven door", at=(0, -6, 9.6), size=9, view=(-0.4, -1, 0.05)),
        Closeup("foot of the front", at=(-3.2, -6, 2.2), size=6.5, view=(-0.5, -1, 0.3)),
        Closeup("controls", at=(6, 0, 10.2), size=9.5, view=(1, -0.4, 0.1)),
        Closeup("oven mitt", at=(6, 2, 6.7), size=3.5, view=(1, -0.5, 0.15)),
        Closeup("bread window", at=(-6, 0, 10.4), size=9.5, view=(-1, -0.4, 0.05)),
        Closeup("pipes and vent", at=(-1.5, 6, 9.2), size=9.5, view=(-0.4, 1, 0.15)),
        Closeup("warm bread between the fins", at=(-1.5, -5, 17.5), size=9, view=(-0.5, -1, 0.15)),
        Closeup("top of the chimney", at=(0, 0, 28.5), size=11, view=(-0.7, -1, 0.35)),
    ],
    known_problems=[],
    notes=[
        "The two meshes stand on each other: `bakery_oven_chimney` has its origin in the middle of its underside, 14 studs above that of `bakery_oven_oven`.",
        "The front (-Y) is the arched oven door, +X the controls, +Y the pipes, and -X the bread window.",
        "The bread behind the window and on the lowest fin is Hair Blonde, as asked for bread elsewhere in the request. The window has no pane, because the material can not be see-through.",
    ],
    rounds=3,
)


def square(half, cut):
    """The corner points of a square with cut corners."""
    a = half - cut
    return [(-a, -half), (a, -half), (half, -a), (half, a), (a, half), (-a, half), (-half, a), (-half, -a)]


def cut_rect(w, h, cut):
    x, z = w / 2, h / 2
    return [(-x + cut, -z), (x - cut, -z), (x, -z + cut), (x, z - cut), (x - cut, z), (-x + cut, z), (-x, z - cut), (-x, -z + cut)]


def slab(half, cut, low, high, color, bevel=0.0, edge=None, where=None):
    s = prism(square(half, cut), high - low, "Z", at=(0, 0, (low + high) / 2), color=color)
    return s.bevel(bevel, edge, where=where) if bevel else s


def plate(w, h, cut, x, z, back, front, color, bevel=0.0, edge=None):
    """A flat plate on the front, between two distances from the middle of the oven."""
    s = prism(cut_rect(w, h, cut), front - back, "Y", at=(x, -(front + back) / 2, z), color=color)
    return s.bevel(bevel, edge, where=lambda p: p.y < -front + 0.01) if bevel else s


def vent(w, h, count, x, y, z, color="Stone"):
    """A shallow vent, as on wall_doorway: wedge-shaped slats with dark gaps, behind the front of the rim. y: the wall."""
    rim, depth = 0.17, 0.2
    frame = box((w, depth, h), (0, -depth / 2, 0), color, 0.03, color + " Light")
    frame.panel("front", rim, 0.13, "Stone Dark", "Stone Dark")
    step = (h - 2 * rim) / count
    tall = step * 0.6
    slat = prism([(-0.03, 0), (-0.17, 0), (-0.1, tall), (-0.03, tall)], w - 2 * rim + 0.06, axis="X", color=color + " Light")
    slat.move(0, 0, -h / 2 + rim + (step - tall) / 2)
    return Group(frame, slat.array(count, (0, 0, step))).move(x, -y, z)


def loaf(length, r, at, turn=0.0):
    """A long loaf with three cuts, lying along X. at: the middle of its bottom."""
    n = length / 2
    body = lathe([(r * 0.35, -n), (r * 0.86, -n * 0.72), (r, 0), (r * 0.86, n * 0.72), (r * 0.35, n)], 8, "Hair Blonde", axis="X")
    cuts = [box((0.17, r * 0.95, 0.12), (0, 0, r * h), "Hair Blonde Light", rot=(0, 0, 32), bevel=0.03)   # on the slope that players see
            .rotate(38).move(x * length) for x, h in ((-0.25, 0.81), (0, 0.91), (0.25, 0.81))]
    return Group(body, *cuts).scale(1, 1, 0.85).rotate(z=turn).move(at[0], at[1], at[2] + r * 0.76)


def bun(r, at):
    """A round loaf with a cross on top."""
    body = lathe([(r * 0.8, 0), (r, r * 0.35), (r * 0.8, r * 0.85), (r * 0.35, r * 1.12)], 9, "Hair Blonde")
    body.paint("Hair Blonde Light", lambda c, n: n.z > 0.75)
    return Group(body).rotate(z=35).move(*at)


def build(m):
    # --- measurements of the oven, as distances from its middle ---
    wall, post, belt, foot = 5.85, 6.08, 6.15, 6.15   # lower part. The box is 6
    upper = 5.6                                  # the part above the belt lies back a little
    foot_h, belt_low, belt_high = 1.4, 7.9, 8.5
    door_r, frame_w, sill, spring = 3.1, 0.95, 6.7, 9.0   # the arch: half its opening, its bottom, and where it starts to bend

    oven = m.part("oven")

    def on(side, *items):
        for item in items:
            oven.add(item.face(side))

    # --- 1. big shapes ---
    oven.add(slab(foot, 0.6, 0, foot_h, "Stone", 0.13, "Stone Light", where=lambda p: p.z > 1))
    low = box((wall * 2, wall * 2, 6.9), base=(0, 0, 1.3), color="Cream")
    low = low.cut(box((door_r * 2 + 0.6, 1.5, 3), (0, -5.55 - 0.75, sill - 0.1 + 1.5), "Stone Dark"))
    oven.add(low)
    corner = prism([(4.95, -post), (post - 0.4, -post), (post, -post + 0.4), (post, -4.95), (4.95, -4.95)], 6.7, "Z",
                   at=(0, 0, 1.25 + 3.35), color="Mist")
    corner.paint("Mist Light", lambda c, n: n.x > 0.5 and n.y < -0.5)
    oven.add(corner.radial(4))
    o, i, c, gap = belt, 5.2, 0.5, door_r + frame_w - 0.15   # the belt is open where the arch stands
    ring = [(gap, -o), (o - c, -o), (o, -o + c), (o, o - c), (o - c, o), (-o + c, o), (-o, o - c), (-o, -o + c), (-o + c, -o), (-gap, -o),
            (-gap, -i), (-i, -i), (-i, i), (i, i), (i, -i), (gap, -i)]
    oven.add(prism(ring, belt_high - belt_low, "Z", at=(0, 0, (belt_low + belt_high) / 2), color="Clay")
             .bevel(0.12, "Clay Light", where=lambda p: max(abs(p.x), abs(p.y)) > i + 0.1 and abs(p.z - 8.2) > 0.2))
    body = slab(upper, 1.0, 8.4, 13.1, "Cream Light")
    body.paint("Cream", lambda c, n: abs(abs(n.x) - abs(n.y)) < 0.1 and abs(n.z) < 0.1)
    body.panel("left", 0.5, 1.2, "Stone Dark", "Stone")
    oven.add(body)
    oven.add(slab(5.9, 0.9, 12.95, 13.45, "Clay"))
    oven.add(slab(6.2, 0.65, 13.38, TOP, "Mist", 0.13, "Mist Light"))

    # bolts of the corner posts and the roof plate
    for side in ("front", "right", "back", "left"):
        for x in (-5.27, 5.27):
            for z in (1.85, 7.45):
                on(side, bolt((x, -post, z), r=0.18, h=0.09, top="Stone Light"))

    def panel(x, w, low=1.75, high=6.05, screws=True):
        """A calm side panel with thumbscrews, like on a computer case."""
        z, h = (low + high) / 2, high - low
        out = [plate(w, h, 0.35, x, z, wall - 0.1, wall + 0.12, "Cream Light", 0.06)]
        if screws:
            out += [bolt((x + a * (w / 2 - 0.42), -wall - 0.12, z + b * (h / 2 - 0.42)), r=0.17, h=0.08, top="Stone Light")
                    for a in (-1, 1) for b in (-1, 1)]
        return Group(*out)

    # --- 2. the front: the oven door in its arch ---
    steps = 9

    def arch(r, bottom):
        bend = [(-r * math.cos(math.pi * k / steps), spring + r * math.sin(math.pi * k / steps)) for k in range(steps + 1)]
        return [(-r, bottom), *bend, (r, bottom)]

    inner, outer = door_r + 0.02, door_r + frame_w - 0.07
    oven.add(prism(arch(outer, sill - 0.2) + arch(inner, sill - 0.2)[::-1], 0.82, "Y", at=(0, -5.71, 0), color="Clay Dark"))
    r0, r1 = door_r, door_r + frame_w
    for k in range(steps):
        a, b = (math.pi * (k + e) / steps for e in (0.035, 0.965))
        key = k == steps // 2
        s1 = r1 + (0.32 if key else 0)
        points = [(r * math.cos(t), spring + r * math.sin(t)) for r, t in ((r0, a), (s1, a), (s1, b), (r0, b))]
        front = 6.25 if key else 6.21
        oven.add(prism(points, front - 5.7, "Y", at=(0, -(front + 5.7) / 2, 0), color="Cream Light" if key else "Clay")
                 .bevel(0.07, None if key else "Clay Light", where=lambda p: p.y < -6.1))
    tall = (spring - sill) / 2
    for x in (-1, 1):
        for k in range(2):
            oven.add(box((frame_w, 0.51, tall - 0.08), (x * (r0 + r1) / 2, -5.955, sill + tall * (k + 0.5)), "Clay")
                     .bevel(0.07, "Clay Light", where=lambda p: p.y < -6.1))
    oven.add(box((9.0, 0.85, 0.5), (0, -5.825, sill - 0.24), "Stone", 0.08, "Stone Light"))
    # the door itself, hinged at the bottom, with a window and a long handle
    oven.add(prism(arch(door_r + 0.05, sill - 0.05), 0.5, "Y", at=(0, -5.45, 0), color="Mist Dark"))
    leaf = [(x * 0.87, spring + (z - spring) * 0.87 if z > spring else z) for x, z in arch(door_r, sill + 0.3)]
    oven.add(prism(leaf, 0.35, "Y", at=(0, -5.7, 0), color="Mist").bevel(0.07, "Mist Light", where=lambda p: p.y < -5.8))
    window = plate(3.9, 1.35, 0.3, 0, 10.05, 5.8, 6.04, "Stone", 0.04, "Stone Light")
    oven.add(window.panel("front", 0.2, 0.1, "Gunmetal", "Stone Dark"))
    oven.add(cylinder(0.17, 4.5, (0, -6.05, 8.4), "Gunmetal", 8, axis="X", bevel=0.05, edge="Gunmetal Light"))
    for x in (-1.75, 1.75):
        oven.add(box((0.4, 0.4, 0.5), (x, -5.99, 8.4), "Stone", 0.06, "Stone Light"))
        oven.add(cylinder(0.2, 0.9, (x, -5.9, sill + 0.17), "Stone", 8, axis="X"))
    on("front", panel(0, 9.4, 3.15, 5.95), panel(0, 9.4, 1.7, 3.0, screws=False), vent(4.4, 0.95, 2, 0, foot - 0.12, 0.66, "Mist"))
    on("front", box((3.2, 0.2, 0.32), (0, -6.13, 2.4), "Mist", 0.06, "Mist Light"))   # the wide drawer for ash
    for x in (-1.2, 1.2):
        on("front", box((0.36, 0.3, 0.44), (x, -6.05, 2.4), "Stone", 0.05, "Stone Light"))

    # --- 3. its left side (+X): the controls ---
    on("right", panel(0, 9.4), vent(3.4, 0.95, 2, 2.4, foot - 0.12, 0.66, "Mist"))
    mid = 10.75
    on("right", plate(8.5, 3.7, 0.5, 0, mid, 5.5, 5.8, "Mist", 0.08, "Mist Light"))
    gx = -2.2                                    # the big thermometer
    on("right", tube(1.55, 1.2, 0.45, (gx, -5.97, mid), "Stone", 14, axis="front", bevel=0.09, edge="Stone Light"),
       cylinder(1.3, 0.25, (gx, -5.8, mid), "Cream Light", 14, axis="front"))
    for k in range(7):
        t = box((0.12, 0.1, 0.3), (0, -5.94, 0.92), "Stone Dark" if k < 5 else "Gunmetal").spin(-120 + 40 * k, "Y")
        on("right", t.move(gx, 0, mid))
    needle = prism([(-0.13, -0.3), (0.13, -0.3), (0.05, 0.88), (-0.05, 0.88)], 0.1, "Y", at=(0, -5.96, 0), color="Gunmetal").spin(52, "Y")
    on("right", needle.move(gx, 0, mid), bolt((gx, -5.95, mid), r=0.2, h=0.12, color="Gunmetal", top="Gunmetal Light"))
    screen = plate(3.7, 1.25, 0.2, 1.95, mid + 0.85, 5.75, 5.97, "Stone", 0.05, "Stone Light")
    on("right", screen.panel("front", 0.17, 0.1, "Gunmetal", "Stone Dark"))
    for k, h in enumerate((0.25, 0.4, 0.6, 0.7, 0.55, 0.65)):
        on("right", box((0.3, 0.12, h), base=(0.7 + 0.5 * k, -5.88, mid + 0.47), color="Mist Light"))
    for k, turn in enumerate((-40, 15, 70)):     # knobs
        knob = Group(cylinder(0.5, 0.4, (0, -5.95, 0), "Clay", 10, axis="front", bevel=0.08, edge="Clay Light"),
                     box((0.13, 0.1, 0.42), (0, -6.17, 0.2), "Cream Light")).spin(turn, "Y")
        on("right", knob.move(0.7 + 1.25 * k, 0, mid - 0.95))
    # a rail with the oven mitt
    rail = 7.35
    on("right", cylinder(0.13, 5.2, (0.4, -6.06, rail), "Gunmetal", 8, axis="X"))
    for x in (-1.9, 2.7):
        on("right", box((0.34, 0.45, 0.42), (x, -5.98, rail), "Stone", 0.06, "Stone Light"))
    mitt = prism([(-0.42, -0.2), (0.42, -0.2), (0.5, -0.5), (0.84, -0.72), (0.9, -1.0), (0.72, -1.1), (0.5, -0.98), (0.44, -1.3),
                  (0.2, -1.55), (-0.2, -1.55), (-0.45, -1.3), (-0.5, -0.7)], 0.3, "Y", at=(0, -6.02, 0), color="Clay")
    mitt.bevel(0.07, "Clay Light", where=lambda p: p.y < -6.1)
    on("right", Group(mitt, box((1.05, 0.38, 0.4), (0, -6.02, -0.02), "Cream Light", 0.07)).spin(5, "Y").move(1.5, 0, rail))

    # --- 4. the back: pipes, a valve and the hot air vent ---
    on("back", panel(-0.98, 7.3), vent(3.4, 0.95, 2, -1.4, foot - 0.12, 0.66, "Mist"))
    on("back", plate(5.6, 3.7, 0.5, -1.4, mid, 5.5, 5.72, "Mist", 0.08, "Mist Light"))
    on("back", louvers(4.6, 2.75, 0.42, 4, "Stone", "Stone Dark", rim=0.24, bevel=0.05).move(-1.4, -5.7, mid))
    for x, color, light in ((3.2, "Clay Dark", "Clay"), (4.1, "Stone", "Stone Light")):   # from the foot up into the roof
        on("back", pipe([(x, -5.92, 1.2), (x, -5.92, 13.5)], 0.29, color, 8))
        for z in (1.6, 12.75):
            on("back", cylinder(0.38, 0.4, (x, -5.82, z), light, 8, bevel=0.05))
    for z in (3.0, 10.4):
        on("back", box((1.95, 0.72, 0.36), (3.65, -5.88, z), "Mist", 0.06, "Mist Light"))
    wheel = [tube(0.72, 0.5, 0.18, (0, 0, 0), "Stone", 10, axis="front", bevel=0.04, edge="Stone Light"),
             box((1.2, 0.12, 0.18), (0, -0.01, 0), "Stone Dark"), box((0.18, 0.1, 1.2), (0, -0.01, 0), "Stone Dark"),
             cylinder(0.2, 0.24, (0, 0.01, 0), "Stone", 6, axis="front")]
    on("back", box((0.8, 0.6, 0.8), (3.2, -5.8, 6.85), "Clay", 0.08, "Clay Light"), Group(*wheel).spin(20, "Y").move(3.2, -6.14, 6.85))

    # --- 5. its right side (-X): the bread window ---
    on("left", panel(-2.38, 4.6), panel(2.38, 4.6), vent(7.4, 1.0, 2, 0, wall - 0.03, 6.98))
    hole = cut_rect(8.1, 3.6, 0.35)
    on("left", prism(cut_rect(9.0, 4.4, 0.6), 0.45, "Y", color="Clay").cut(prism(hole, 1, "Y", color="Clay Dark"))
       .bevel(0.07, "Clay Light", where=lambda p: p.y < -0.2).move(0, -5.68, mid))
    on("left", box((0.32, 0.3, 3.9), (0, -5.68, mid), "Clay", 0.05, "Clay Light"))
    floor, shelf = 8.9, 10.75
    on("left", box((8.3, 1.2, 0.2), (0, -4.95, shelf), "Mist"))
    for x in (-2, 2):
        for z in (floor, shelf + 0.1):
            on("left", box((3.6, 1.0, 0.14), (x, -4.98, z + 0.05), "Stone", 0.04, "Stone Light"))
    for k, x in enumerate((-2.95, -1.1, 1.05, 2.95)):
        on("left", loaf(1.65, 0.56, (x, -4.95, shelf + 0.17), (-6, 5, -4, 7)[k]))
    for x in (-3.2, -2.0, -0.85, 0.85, 2.0, 3.2):
        on("left", bun(0.54, (x, -4.98, floor + 0.08)))

    # --- 6. the chimney: a heat sink, built around its own origin ---
    chimney = m.part("chimney")
    parts = [slab(4.9, 0.7, 0, 0.6, "Stone", 0.12, "Stone Light", where=lambda p: p.z > 0.3)]
    neck = [(x, y, 0.5) for x, y in square(4.1, 0.8)] + [(x, y, 2.1) for x, y in square(2.9, 0.7)]
    parts.append(raw(neck, [tuple(reversed(range(8))), tuple(range(8, 16))] + [(k, (k + 1) % 8, (k + 1) % 8 + 8, k + 8) for k in range(8)], "Gunmetal"))
    for side in ("front", "right", "back", "left"):
        parts += [bolt((x, -4.5, 0.6), "top", r=0.2, h=0.1, top="Stone Light").face(side) for x in (-2.6, 0, 2.6)]
    core_top, thick, pitch, first = 12.6, 0.58, 1.15, 4.0
    parts.append(slab(2.6, 0.6, 1.9, core_top, "Gunmetal"))
    levels = [2.0] + [first + pitch * k for k in range(8)]
    for z in levels:
        parts.append(slab(5.3, 0.9, z, z + thick, "Stone Dark", 0.13, "Stone"))
    # heat pipes, bent over into the flue
    bend = 13.1
    for x in (-1.6, 1.6):
        tube_ = pipe([(x, -3.8, 0.4), (x, -3.8, bend), (x, -3.3, bend + 0.65), (x, -1.6, bend + 0.65)], 0.4, "Clay Dark", 8)
        parts += [tube_.copy().face(side) for side in ("front", "right", "back", "left")]
    # flue and rain cap
    parts.append(slab(2.3, 0.55, core_top - 0.1, 15.4, "Stone"))
    parts.append(slab(2.65, 0.6, 15.0, 15.6, "Stone Dark", 0.1, "Stone Light"))
    parts.append(slab(1.8, 0.4, 15.5, 16.7, "Gunmetal"))
    cap = [slab(3.3, 0.7, 0, 0.45, "Stone Dark", 0.1, "Stone Light")]
    cap.append(box((4.4, 4.4, 0.55), base=(0, 0, 0.4), color="Stone", taper=0.55))
    parts.append(Group(*cap).rotate(3, -3, 0).move(0, 0, 16.45))
    # somebody keeps bread warm on the lowest fin
    parts += [loaf(2.1, 0.56, (-3.0, -4.6, 2.55), 6), loaf(2.1, 0.56, (-0.5, -4.6, 2.55), -5), bun(0.6, (3.2, -4.55, 2.55))]
    parts += [bun(0.6, (-4.55, 2.6, 2.55)), bun(0.6, (-4.55, 1.0, 2.55))]
    for p in parts:
        chimney.add(p.move(0, 0, TOP))


run(MODEL, build)
