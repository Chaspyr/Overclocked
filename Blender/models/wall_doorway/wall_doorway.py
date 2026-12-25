"""wall_doorway: a wall like the outside of a computer case, with a port as its open doorway."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

MODEL = Model(
    name="wall_doorway",
    kind="building piece",
    size=(16, 2, 12),
    max_triangles=2500,
    colors=["Cream", "Clay", "Stone"],
    request="Blender/requests/001-style-test.md",
    closeups=[
        Closeup("port contacts", at=(0, -0.9, 8.6), size=5.5, view=(-0.4, -1, -0.25)),
        Closeup("vent panel", at=(-5.9, -0.8, 8.2), size=4.5, view=(-0.5, -1, 0.35)),
        Closeup("slot panel", at=(5.9, -0.8, 8.2), size=4.5, view=(0.5, -1, 0.35)),
        Closeup("foot of the frame", at=(4.6, -0.9, 1.0), size=4, view=(-0.6, -1, 0.5)),
        Closeup("end and roof fins", at=(7.6, -0.5, 11), size=3.5, view=(1, -0.9, 0.6)),
    ],
    known_problems=[],
    rounds=3,
)


def build(m):
    # --- measurements ---
    half = 8.0                              # the ends are at x = -8 and x = 8
    door, door_h = 3.0, 8.0                 # half the width of the opening, and its height
    cut_c = 0.7                             # the cut corners lie above the 6 x 8 opening
    frame_w, frame_y = 0.9, 0.92            # y values are measured from the middle of the wall
    wall_y, plinth_y, lip_y = 0.72, 0.86, 1.0
    plinth_h = 1.4
    lip_z, lip_top = 10.35, 10.85
    edge = door + frame_w                   # outside of the frame
    side_x = (edge + half) / 2              # middle of the wall beside the frame

    wall = m.part()

    def outline(w):
        """The port, seen from the front, w studs outside the opening."""
        k = w * 0.4142                      # keeps the frame equally wide around the cut corners
        x, z = door + w, door_h + k
        top_x, top_z = door - cut_c + k, door_h + cut_c + w
        return [(-x, 0), (-x, z), (-top_x, top_z), (top_x, top_z), (x, z), (x, 0)]

    # --- 1. big shapes. Everything that reaches the ends is stacked, never overlapping, and pushed straight along X ---
    hole = outline(frame_w / 2)             # its edge is hidden inside the frame
    hole[0], hole[-1] = (hole[0][0], plinth_h), (hole[-1][0], plinth_h)
    wall.add(prism([(-half, plinth_h), *hole, (half, plinth_h), (half, lip_z), (-half, lip_z)],
                   wall_y * 2, color="Cream"))

    profile = [(-plinth_y, 0), (plinth_y, 0), (plinth_y, plinth_h - 0.13), (plinth_y - 0.11, plinth_h),
               (-plinth_y + 0.11, plinth_h), (-plinth_y, plinth_h - 0.13)]
    plinth = prism(profile, half - edge, axis="X", at=(side_x, 0, 0), color="Stone")
    plinth.paint("Stone Light", lambda c, n: n.z > 0.3)
    wall.add(plinth.mirrored("X"))

    c = 0.13
    lip = prism([(-lip_y + c, lip_z), (lip_y - c, lip_z), (lip_y, lip_z + c), (lip_y, lip_top - c),
                 (lip_y - c, lip_top), (-lip_y + c, lip_top), (-lip_y, lip_top - c), (-lip_y, lip_z + c)],
                half * 2, axis="X", color="Clay")
    lip.paint("Clay Light", lambda _, n: 0.3 < n.z < 0.95)
    wall.add(lip)

    # heat sink along the top: a closed spine, so nobody sees through where bullets stop
    wall.add(box((half * 2, 1.1, 11.78 - lip_top), base=(0, 0, lip_top), color="Clay Dark"))
    fins = 12
    pitch = half * 2 / fins                 # the rhythm carries on over the joint between two copies
    fin = box((0.74, 1.8, 12 - lip_top + 0.05), base=(-half + pitch / 2, 0, lip_top - 0.05), color="Clay")
    fin.bevel(0.12, "Clay Light", where=lambda p: p.z > lip_top)
    wall.add(fin.array(fins, (pitch, 0, 0)))

    # --- 2. the port ---
    frame = prism(outline(frame_w) + outline(0)[::-1], frame_y * 2, color="Cream Light")
    frame.bevel(0.12, where=lambda p: abs(p.y) > frame_y - 0.01 and p.z > 0.01)
    wall.add(frame)

    # closes the part of the port above the 6 x 8 opening, with contacts like a network port
    wall.add(box((door * 2 + 0.4, 1.0, 1.1), base=(0, 0, door_h), color="Stone Dark"))
    pin = box((0.34, 0.24, 0.7), base=(-1.8, -0.55, door_h + 0.14), color="Clay Light")
    pins = pin.array(7, (0.6, 0, 0))

    # --- 3. details of one long side, used on both ---
    face = Group(pins)

    def bolt_at(x, z, y, r=0.18):
        return bolt((x, -y, z), r=r, h=0.08, color="Stone", top="Stone Light")

    def vent(w, h, count, x, y, z):
        """Like louvers(), but shallow: wedge-shaped slats with dark gaps, all behind the front of the rim."""
        rim, depth = 0.15, 0.17
        frame = box((w, depth, h), (0, -depth / 2, 0), "Stone", 0.03, "Stone Light")
        frame.panel("front", rim, 0.11, "Stone Dark", "Stone Dark")
        step = (h - 2 * rim) / count
        tall = step * 0.6
        slat = prism([(-0.03, 0), (-0.15, 0), (-0.09, tall), (-0.03, tall)], w - 2 * rim + 0.06, axis="X",
                     color="Stone Light")
        slat.move(0, 0, -h / 2 + rim + (step - tall) / 2)
        return Group(frame, slat.array(count, (0, 0, step))).move(x, y, z)

    # two raised case panels, above head height
    pw, ph, pc, pz = 3.1, 3.2, 0.45, 8.15
    py = wall_y + 0.13
    plate = prism([(-pw / 2, -ph / 2 + pc), (-pw / 2 + pc, -ph / 2), (pw / 2 - pc, -ph / 2), (pw / 2, -ph / 2 + pc),
                   (pw / 2, ph / 2 - pc), (pw / 2 - pc, ph / 2), (-pw / 2 + pc, ph / 2), (-pw / 2, ph / 2 - pc)],
                  0.2, color="Cream")
    plate.bevel(0.06, "Cream Light", where=lambda p: p.y < -0.09)
    for sx in (-side_x, side_x):
        face = Group(face, plate.copy().move(sx, -py + 0.1, pz))
        for dx in (-1, 1):
            for dz in (-1, 1):
                face = Group(face, bolt_at(sx + dx * (pw / 2 - 0.42), pz + dz * (ph / 2 - 0.42), py))

    # left: exhaust vent
    face = Group(face, vent(2.1, 1.6, 4, -side_x, -py + 0.025, pz))
    # right: expansion slots. Somebody lost one cover
    slots = box((2.1, 0.24, 1.6), (side_x, -py - 0.01, pz), "Stone", 0.03)
    slots.panel("front", 0.14, 0.1, "Stone Dark", "Stone Dark")
    for i in (0, 1, 3):
        face = Group(face, box((0.34, 0.14, 1.36), (side_x - 0.69 + i * 0.46, -py - 0.03, pz), "Stone Light"))
    face = Group(face, slots)

    # right: air intake along the ground
    face = Group(face, vent(2.6, 0.9, 2, side_x, -plinth_y + 0.03, 0.66))
    # frame bolts
    for s in (-1, 1):
        mid = frame_w / 2
        face = Group(face, bolt_at(s * (door + mid), 0.7, frame_y),
                     bolt_at(s * (door - cut_c / 2 + mid * 0.7071), door_h + cut_c / 2 + mid * 0.7071, frame_y))

    wall.add(face)
    wall.add(face.copy().face("back"))

    # --- collision: left, right and above the doorway ---
    solid = m.collision()
    for s in (-1, 1):
        solid.add(box((half - door, 2, 12), base=(s * (half + door) / 2, 0, 0)))
    solid.add(box((door * 2, 2, 12 - door_h), base=(0, 0, door_h)))


run(MODEL, build)
