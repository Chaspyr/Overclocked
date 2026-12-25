"""fan_windmill: a windmill with a computer cooling fan as its blades. Its motor runs hot, so it has a small fan of its own."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

HUB = (0, -4.6, 22)  # the rotor turns around the line through this point, along Y

MODEL = Model(
    name="fan_windmill",
    kind="landmark",
    size=(16, 11.2, 30),
    max_triangles=15000,
    colors=["Mist", "Stone", "Teal", "Sand"],
    request="Blender/requests/001-style-test.md",
    origin="custom",                             # the center of the tower base, the rotor sticks out in front
    moves=[Move("rotor", turn=26, axis=(0, -1, 0), label="rotor, half a blade further")],
    closeups=[
        Closeup("hub", at=(0, -5.5, 22), size=8, view=(-0.5, -1, 0.25)),
        Closeup("foot of a blade", at=(0, -4.6, 24.8), size=5, view=(0.5, -0.6, 0.6)),
        Closeup("small fan that cools the motor", at=(0, 2.4, 25), size=8, view=(-1, 0.55, 0.45)),
        Closeup("room between rotor and tower", at=(0, -3, 19.5), size=9, view=(-1, -0.12, 0.05)),
        Closeup("middle of the tower, front", at=(0, -2.7, 11.4), size=8, view=(-0.6, -1, 0.15)),
        Closeup("small fan, from behind", at=(0, 3.4, 25), size=8, view=(0.7, 1, 0.1)),
        Closeup("ladder and pipe, back", at=(-0.6, 2, 13.6), size=12, view=(-0.7, 1, 0.2)),
        Closeup("base", at=(-1.5, -3.6, 3.6), size=9, view=(-0.6, -1, 0.3)),
    ],
    known_problems=[],
    rounds=4,
)


def fan_blade(tip, root, depth, thick, width, sweep, rows, columns, stripe=1):
    """One curved blade pointing up, around (0, 0, 0), facing the front. It is made to turn counterclockwise
    seen from the front: that edge lies in front. Every point of the tip lies on the same circle, so the fan
    keeps its size while it turns. depth: how far it reaches along the axis. width and sweep in degrees."""
    front, back = [], []
    for i in range(rows + 1):
        t = i / rows
        r = root + (tip - root) * t
        middle = 90 + sweep * t ** 1.3
        for j in range(columns + 1):
            c = j / columns - 0.5                # +0.5 is the leading edge
            a = math.radians(middle + width * (0.9 + 0.1 * t) * c)
            y = depth * (0.78 + 0.22 * t) * (0.16 * (1 - 4 * c * c) - c)
            half = thick / 2 * (0.8 + 0.6 * (1 - t) ** 3)  # thicker at the foot
            front.append((r * math.cos(a), y - half, r * math.sin(a)))
            back.append((r * math.cos(a), y + half, r * math.sin(a)))
    n, w = len(front), columns + 1
    faces, colors = [], []
    for i in range(rows):
        for j in range(columns):
            a = i * w + j
            light = j >= columns - stripe
            faces.append((a, a + 1, a + w + 1, a + w))
            colors.append("Teal Light" if light else "Teal")
            faces.append((n + a, n + a + w, n + a + w + 1, n + a + 1))
            colors.append("Teal Dark" if light else "Teal")
    rim = [j for j in range(w)] + [i * w + columns for i in range(1, rows + 1)]
    rim += [rows * w + j for j in range(columns - 1, -1, -1)] + [i * w for i in range(rows - 1, 0, -1)]
    for a, b in zip(rim, rim[1:] + rim[:1]):
        faces.append((b, a, n + a, n + b))
        colors.append("Teal Light")
    return raw(front + back, faces, colors)


def cut_square(half, cut):
    """The corner points of a square with cut corners."""
    a = half - cut
    return [(-a, -half), (a, -half), (half, -a), (half, a), (a, half), (-a, half), (-half, a), (-half, -a)]


def cut_frame(w, h, cut):
    x, z = w / 2, h / 2
    return [(-x + cut, -z), (x - cut, -z), (x, -z + cut), (x, z - cut), (x - cut, z), (-x + cut, z), (-x, z - cut), (-x, -z + cut)]


def build(m):
    # --- measurements
    low, high = 0.5, 19.9                        # the tapered tower runs between these heights
    wide, narrow = 3.75, 1.9                     # half its width there
    corner = 0.28                                # cut corner, as part of the half width
    belt_1, belt_2 = 8.75, 14.6                  # everything below belt 1 stays calm: players take cover there
    blades = 7
    slope = math.degrees(math.atan((wide - narrow) / (high - low)))
    half = lambda z: wide - (wide - narrow) * (z - low) / (high - low)

    tower = m.part("tower")
    rotor = m.part("rotor", origin=HUB)

    def on_wall(item, side, z):
        """Put something that is built facing the front, with its back at y = 0, on a sloping wall."""
        return tower.add(item.rotate(-slope, 0, 0).move(0, -half(z), z).face(side))

    # --- 1. the tower
    tower.add(prism(cut_square(4, 1.1), 0.9, "Z", at=(0, 0, 0.45), color="Stone", bevel=0.14, edge="Stone Light"))
    heights = [low, belt_1, belt_2, high]
    points = [(x, y, z) for z in heights for x, y in cut_square(half(z), half(z) * corner)]
    faces = [tuple(reversed(range(8))), tuple(range(24, 32))]
    colors = ["Mist", "Mist"]
    for s in range(3):
        for i in range(8):
            j = (i + 1) % 8
            faces.append((s * 8 + i, s * 8 + j, s * 8 + 8 + j, s * 8 + 8 + i))
            colors.append("Mist Light" if i % 2 else "Mist")
    body = raw(points, faces, colors)
    main_wall = lambda c, n: abs(n.z) < 0.5 and max(abs(n.x), abs(n.y)) > 0.9
    body.panel(lambda c, n: main_wall(c, n) and c.z < belt_1, 0.62, 0.12, side="Mist Dark")
    tower.add(body)
    for z in (belt_1, belt_2):
        w = half(z) + 0.2
        tower.add(prism(cut_square(w, w * corner), 0.6, "Z", at=(0, 0, z), color="Stone", bevel=0.1, edge="Stone Light"))
        for side in ("front", "right", "back", "left"):
            for x in (-1, 1):
                tower.add(bolt((x * w * 0.56, -w, z), r=0.18, h=0.12, color="Stone", top="Stone Light").face(side))
    # thumbscrews of the side panels, like on a computer case
    for side in ("front", "right", "back", "left"):
        for z in (1.6, 7.75):
            for x in (-1, 1):
                on_wall(bolt((x * (half(z) * (1 - corner) - 0.33), 0, 0), r=0.2, h=0.13, top="Stone Light"), side, z)

    # --- 2. what sits on the walls above the belt
    on_wall(louvers(2.7, 2.7, 0.35, 5, "Teal", "Teal Dark", rim=0.26, bevel=0.06).move(0, 0.03, 0), "front", 11.6)

    def port(w, h):
        frame = prism(cut_frame(w, h, 0.4), 0.4, "Y", at=(0, -0.1, 0), color="Mist Light", bevel=0.05)
        return frame.panel("front", 0.26, 0.2, color="Stone Dark", side="Stone")

    on_wall(port(1.7, 2.6), "right", 11.6)
    on_wall(port(1.3, 1.9), "right", 17.0)
    # ladder, too high to climb
    ladder = []
    for x in (-0.8, 0.8):
        ladder.append(box((0.28, 0.3, 9.4), (x, -0.55, 0), "Stone", bevel=0.05, edge="Stone Light"))
        ladder += [box((0.4, 0.6, 0.4), (x, -0.25, z), "Stone Dark") for z in (-4.2, 1.6, 4.2)]
    ladder += [cylinder(0.13, 1.6, (0, -0.55, -4.2 + 0.84 * i), "Stone Light", sides=6, axis="X") for i in range(11)]
    on_wall(Group(*ladder), "back", 14.5)
    # power pipe from the motor to a junction box
    pipe_x = 0.45
    line = [pipe([(pipe_x, -0.42, -3.2), (pipe_x, -0.42, 6.6)], 0.27, "Stone", 8),
            box((1.5, 0.75, 1.7), (pipe_x, -0.3, -3.7), "Stone", bevel=0.1, edge="Stone Light"),
            box((1.0, 0.1, 1.1), (pipe_x, -0.7, -3.7), "Teal", bevel=0.04, edge="Teal Light")]
    line += [box((0.95, 0.72, 0.36), (pipe_x, -0.34, z), "Mist Dark", bevel=0.05, edge="Mist Light") for z in (-0.6, 3.4)]
    on_wall(Group(*line), "left", 14.0)

    # --- 3. the motor housing on top
    tower.add(cylinder(2.55, 0.7, (0, 0, 19.75), "Stone", sides=12, bevel=0.12, edge="Stone Light"))
    front, back, top = -2.3, 3.1, 24.1
    x, z, c = 2.3, 2.1, 0.85
    shape = [(-x + c, -z), (x - c, -z), (x, -z + c), (x, z - c), (x - c, z), (-x + c, z), (-x, z - c), (-x, -z + c)]
    tower.add(prism(shape, back - front, "Y", at=(0, (front + back) / 2, 22), color="Mist", bevel=0.15, edge="Mist Light"))
    k = 1.05
    tower.add(prism([(a * k, b * k) for a, b in shape], 0.5, "Y", at=(0, 2.1, 22), color="Stone", bevel=0.05, edge="Stone Light"))
    for side in (-1, 1):
        vent = louvers(2.7, 1.9, 0.3, 4, "Teal", "Teal Dark", rim=0.22, bevel=0.05).move(0, 0.03, 0)
        tower.add(vent.rotate(z=90 * side).move(side * x, 0, 22))
    tower.add(louvers(2.3, 1.7, 0.3, 4, "Stone", "Stone Dark", rim=0.22, bevel=0.05).move(0, 0.03, 0).rotate(z=180).move(0, back, 21.4))
    # heat sink
    tower.add(box((3.1, 3.7, 0.3), (0, -0.15, top + 0.1), "Stone", bevel=0.05, edge="Stone Light"))
    fin = box((0.3, 3.5, 1.35), (-1.3, -0.15, top + 0.8), "Mist", bevel=0.05, edge="Mist Light")
    tower.add(fin.array(5, (0.65, 0, 0)))
    # bearing and shaft
    tower.add(cylinder(1.75, 0.6, (0, front - 0.15, 22), "Stone", sides=12, axis="front", bevel=0.1, edge="Stone Light"))
    tower.add(cylinder(0.95, 1.6, (0, -2.9, 22), "Stone Dark", sides=10, axis="front"))

    # --- 4. the joke: the motor of this giant fan runs hot, so somebody clipped a small fan on it
    small = 3.6
    frame = prism(cut_square(small / 2, 0.35), 0.8, "Y", color="Mist Light", bevel=0.07)
    frame = frame.cut(cylinder(1.56, 2, color="Stone Dark", sides=16, axis="front"))
    fan = [frame, box((3.3, 0.2, 0.26), (0, 0.22, 0), "Stone"), box((0.26, 0.2, 3.3), (0, 0.22, 0), "Stone"),
           cylinder(0.56, 0.8, (0, 0.02, 0), "Sand", sides=10, axis="front", bevel=0.08, edge="Sand Light")]
    fan += fan_blade(1.43, 0.46, 0.42, 0.13, 50, 18, 2, 2).radial(5, "front").shells
    fan += [bolt((a * 1.42, y, b * 1.42), side, r=0.13, h=0.08, top="Stone Light")
            for a in (-1, 1) for b in (-1, 1) for side, y in (("front", -0.4), ("back", 0.4))]
    fan = Group(*fan).rotate(0, 7, 0).rotate(30, 0, 6).move(0.1, 3.5, 26.9)
    tower.add(fan)
    tower.add(pipe([(0, 2.8, 23.5), (0, 3.7, 23.6), (0, 4.25, 24.2), (0, 4.3, 25.5)], 0.24, "Stone", 8))
    tower.add(box((1.0, 0.7, 0.9), (0, 3.2, 23.5), "Stone Dark", bevel=0.08, edge="Stone Light"))

    # its cable is plugged into the housing
    tower.add(pipe([(1.05, 3.95, 25.55), (1.2, 4.3, 24.7), (1.45, 4.25, 23.7), (1.5, 3.75, 23.05), (1.5, 3.0, 22.9)], 0.13, "Stone Dark", 6))
    tower.add(box((0.6, 0.45, 0.5), (1.5, 3.25, 22.9), "Sand", bevel=0.06, edge="Sand Light"))

    # --- 5. the rotor
    r = [(2.3, -1.3), (2.6, -1.0), (2.6, 0.85), (2.25, 1.2), (1.55, 1.2), (1.45, 1.0), (1.05, 1.0), (0.95, 1.45), (0.7, 1.65)]
    rotor.add(lathe(r, 14, axis="front", at=HUB, colors=[
        "Sand Dark", "Sand", "Sand Light", "Sand", "Sand Dark", "Sand Dark", "Sand", "Sand Light"]))
    blade = fan_blade(8, 2.35, 2.0, 0.4, 37, 20, 7, 4)
    screw = bolt((0, -1.18, 1.9), r=0.18, h=0.13, top="Stone Light")
    rotor.add(Group(blade, screw).radial(blades, "front").move(*HUB))


run(MODEL, build)
