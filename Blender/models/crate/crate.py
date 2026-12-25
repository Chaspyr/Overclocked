"""crate: a heavy metal equipment case with corner guards, used as low cover."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

MODEL = Model(
    name="crate",
    kind="medium prop",
    size=(4, 4, 4),
    max_triangles=2000,
    colors=["Sand", "Mist", "Teal"],
    request="Blender/requests/001-style-test.md",
    closeups=[
        Closeup("latch, front", at=(0, -1.9, 2.8), size=2.2, view=(-0.5, -1, 0.35)),
        Closeup("vent, +X side", at=(1.9, 0, 1.75), size=2.9, view=(1, -0.5, 0.3)),
        Closeup("hinges and patch, back", at=(0, 1.9, 2.1), size=3.2, view=(0.5, 1, 0.35)),
        Closeup("handle, -X side", at=(-1.9, 0, 1.75), size=2.9, view=(-1, -0.4, 0.4)),
        Closeup("corner guard", at=(-1.8, -1.8, 3.6), size=2.0, view=(-1, -0.8, 0.8)),
        Closeup("top", at=(0, 0, 4), size=4.6, view=(-0.4, -1, 1.4)),
    ],
    known_problems=[],
    rounds=3,
)

# Half widths, from the inside out. Bolts and latch end at 2.0, the edge of the 4 x 4 x 4 shape
SEAL, BODY, LID, GUARD, LIMIT = 1.60, 1.76, 1.83, 1.92, 2.0
SEAM_LOW, SEAM_HIGH = 2.80, 2.94     # the gap between body and lid
LID_TOP = 3.94                       # the guards reach 4.0
GUARD_SIZE, GUARD_CUT = 0.97, 0.55   # length along an edge, and where its corner is cut off
MID = 1.78                           # height of the main detail on each side


def octagon(w, h, cut):
    """A rectangle with cut corners, around (0, 0)."""
    x, y = w / 2, h / 2
    return [(-x + cut, -y), (x - cut, -y), (x, -y + cut), (x, y - cut),
            (x - cut, y), (-x + cut, y), (-x, y - cut), (-x, -y + cut)]


def stamp(w, h, cut, depth, slope=0.09):
    """A tool that presses a panel with sloping sides into a wall at y = 0, facing the front."""
    s = prism(octagon(w + 2 * slope, h + 2 * slope, cut + slope), 2 * depth, color="Sand Dark")
    kx, kz = (w - 2 * slope) / (w + 2 * slope), (h - 2 * slope) / (h + 2 * slope)
    for p in s.v:
        if p.y > 0:
            p.x, p.z = p.x * kx, p.z * kz
    return s.paint("Sand Light", "back")


def corner_guard():
    """The lower guard at the front and -X, with its outer corner at (-GUARD, -GUARD, 0)."""
    g, c = GUARD_SIZE, GUARD_CUT
    v = [(0, 0, 0), (g, 0, 0), (0, g, 0), (0, 0, g),
         (g, c, 0), (c, g, 0), (0, g, c), (0, c, g), (c, 0, g), (g, 0, c)]
    f = [(0, 2, 5, 4, 1), (0, 1, 9, 8, 3), (0, 3, 7, 6, 2),
         (1, 4, 9), (2, 6, 5), (3, 8, 7), (4, 5, 6, 7, 8, 9)]
    s = raw(v, f, "Mist")
    s.bevel(0.12, "Mist Light", where=lambda p: sum(abs(x) < 1e-4 for x in p) == 2)
    return s.move(-GUARD, -GUARD, 0)


def vent(w, h, depth=0.45, rim=0.15, count=4):
    """Like louvers(), but with thicker, shorter slats close to the front. Players look down on this one,
    and from above the slats of louvers() close up into a flat plate."""
    frame = box((w, depth, h), (0, -depth / 2, 0), "Teal", 0.05, "Teal Light")
    frame.panel("front", rim, depth * 0.7, color="Teal Dark", side="Teal Dark")
    pitch = (h - 2 * rim) / count
    slat = box((w - 2 * rim + 0.06, 0.09, pitch * 0.68), color="Teal").paint("Teal Light", "front")
    slat.rotate(x=-35).move(0, -depth + 0.15, (1 - count) / 2 * pitch)
    return Group(frame, slat.array(count, (0, 0, pitch)))


def build(m):
    crate = m.part()

    # 1. the big shape: a body, a slightly wider lid, and a dark gap between them
    body = box((2 * BODY, 2 * BODY, SEAM_LOW - 0.1), base=(0, 0, 0.1), color="Sand", bevel=0.13, edge="Sand Light")
    lid = box((2 * LID, 2 * LID, LID_TOP - SEAM_HIGH), base=(0, 0, SEAM_HIGH), color="Sand", bevel=0.13, edge="Sand Light")
    crate.add(box((3.3, 3.3, 0.3), base=(0, 0, 0.03), color="Mist Dark"))
    crate.add(box((2 * SEAL, 2 * SEAL, 0.4), at=(0, 0, 2.87), color="Mist Dark"))

    # sunk panel on the front
    body.cut(stamp(2.2, 1.0, 0.25, 0.09).move(0, -BODY, 1.45))
    # room for the vent and the handle
    body.cut(box((0.8, 1.9, 1.1), at=(BODY, 0, MID), color="Mist Dark"))
    body.cut(box((0.8, 1.7, 0.8), at=(-BODY, 0, MID), color="Mist Dark"))
    crate.add(body)

    # flat top with a shallow tread to stand on
    lid.cut(stamp(2.4, 2.4, 0.5, 0.07).face("top").move(0, 0, LID_TOP))
    crate.add(lid)
    rib = box((1.7, 0.24, 0.14), at=(0, -0.55, LID_TOP - 0.05), color="Sand")
    crate.add(rib.array(3, (0, 0.55, 0)))

    # 2. medium parts
    low = corner_guard()
    low = Group(low, bolt((-GUARD + 0.44, -GUARD, 0.44), "front", 0.12, LIMIT - GUARD, "Mist Dark", "Mist Light"),
                bolt((-GUARD, -GUARD + 0.44, 0.44), "left", 0.12, LIMIT - GUARD, "Mist Dark", "Mist Light"))
    four = low.mirrored("X").mirrored("Y")
    crate.add(four.mirrored("Z", at=2))

    # +X: the vent
    crate.add(vent(2.1, 1.44).move(0, -1.48, MID).face("right"))

    # -X: a carrying handle in a sunk tray
    tray = box((1.9, 0.5, 1.0), at=(0, -1.63, MID), color="Mist", bevel=0.05, edge="Mist Light")
    tray.panel("front", 0.15, 0.36, color="Mist Dark", side="Mist Dark")
    grip = box((1.7, 0.24, 0.26), at=(0, -1.74, MID), color="Mist Light", bevel=0.06, edge="Mist")
    crate.add(Group(tray, grip).face("left"))

    # front: one big latch. The lever turns on the bar at the bottom and hooks over the plate on the lid
    crate.add(box((1.05, 0.18, 0.5), at=(0, -LID, 3.36), color="Mist Dark", bevel=0.05, edge="Mist"))
    crate.add(cylinder(0.14, 1.05, at=(0, -1.87, 2.4), color="Mist Dark", sides=8, axis="X"))
    lever = prism([(-0.36, 2.2), (0.36, 2.2), (0.36, 3.24), (0.22, 3.4), (-0.22, 3.4), (-0.36, 3.24)], 0.24,
                  at=(0, -1.84, 0), color="Mist", bevel=0.05, edge="Mist Light")
    lever.cut(box((0.3, 0.14, 0.46), at=(0, -1.96, 2.82), color="Mist Dark"))
    crate.add(lever)
    crate.add(box((0.44, 0.14, 0.13), at=(0, -1.93, 3.19), color="Mist Light"))

    # back: two hinges
    leaf_low = box((0.62, 0.14, 0.45), at=(-0.6, BODY + 0.03, 2.56), color="Mist", bevel=0.04, edge="Mist Light")
    leaf_high = box((0.62, 0.14, 0.45), at=(-0.6, LID + 0.03, 3.18), color="Mist", bevel=0.04, edge="Mist Light")
    barrel = cylinder(0.15, 0.72, at=(-0.6, 1.85, 2.87), color="Mist Dark", sides=8, axis="X")
    crate.add(Group(leaf_low, leaf_high, barrel).mirrored("X"))

    # 3. small accent: someone repaired a dent with a metal sticking plaster
    strip = prism(octagon(1.9, 0.62, 0.17), 0.14, at=(0, -BODY - 0.03, 0), color="Mist", bevel=0.03, edge="Mist Light")
    pad = box((0.6, 0.14, 0.44), at=(0, -BODY - 0.08, 0), color="Sand Light")
    dots = bolt((-0.62, -BODY - 0.1, 0), "front", 0.09, 0.07, "Mist Dark", "Mist Light").mirrored("X")
    plaster = Group(strip, pad, dots).rotate(y=-5).move(0, 0, 1.5)
    crate.add(plaster.face("back"))


run(MODEL, build)
