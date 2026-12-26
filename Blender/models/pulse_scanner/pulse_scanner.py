"""pulse_scanner: the round scanner from Ping's belt, taken in the right hand. One large lens, like a friendly eye."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Vector
from oc import *
from oc.inhand import InHand

MODEL = Model(
    name="pulse_scanner",
    kind="effect",
    size=(0.6, 0.26, 0.6),
    max_triangles=900,
    colors=["Gunmetal", "Ping", "Ink", "Graphite", "Petrol", "Cream"],
    palette="agent",
    origin="custom",                             # the center of the full size
    request="Blender/requests/021-ability-objects.md",
    game=InHand("ping", (-0.022, -0.044, -0.228), (-7.6, -61.1, -113.4), view=((-0.95, -1.75, -0.75), (-59.2, 19.9, 76.5)),
                carry=((-0.65, -0.95, -0.35), (-20, 0, 15)), also=("patch",), wall=1.6),
    closeups=[
        Closeup("front", at=(0, 0, 0), size=0.8, view=(-0.25, -1, 0.2)),
        Closeup("lens", at=(0, -0.06, 0), size=0.42, view=(-0.5, -1, 0.45)),
        Closeup("grips and seam, from above", at=(0.05, 0, 0.2), size=0.6, view=(0.5, -0.7, 1)),
        Closeup("back", at=(0, 0.1, 0), size=0.8, view=(0.25, 1, 0.2)),
        Closeup("suction pads", at=(0.08, 0.12, 0.08), size=0.42, view=(0.7, 1, 0.5)),
        Closeup("the plain lower rim", at=(0, 0, -0.22), size=0.6, view=(-0.4, -0.7, -1)),
    ],
    notes=[
        "The lens looks to −Y, and the back is flat: the suction pads end at y = 0.13, exactly the full depth, so that side can lie against a wall.",
        "The green mark on top of the front half and the dark seam in the rim are only shape: nothing moves separately.",
    ],
    known_problems=[],
    rounds=4,
)

SIDES = 16
FLAT = math.cos(math.pi / SIDES)                 # from the middle of a flat side to a corner


def look(front, top):
    """In first person the lens looks at the player."""
    return 25 * max(0.65 - front.normalized().dot(Vector((0.43, 0.80, 0.34))), 0)


def prefer(at, palm, thumb):
    """The hand stays low, so that the fingertips end on the ring and leave the lens free."""
    return 80 * max(at.z + 0.232, 0)


def build(m):
    front, back = 0.130, 0.130                   # half the full depth
    case, grip = 0.295, 0.320                    # from the axis to a flat side, and to the outside of a grip
    plate = 0.104                                # the flat back of the case. The pads stand out from it
    ring_out, ring_in = 0.246, 0.154
    dome = [(0.122, 0.070), (0.086, 0.104), (0.046, 0.116)]     # the eye behind the glass: it bulges, but stays behind the ring
    p = m.part()

    # 1. case, ring and sunken lens in one turned shape, from the back to the front and into the lens
    outline = [                                  # (distance to a flat side, height towards the front), color of the ring after it
        (0.270, -plate, "Gunmetal Light"),
        (case, -0.083, "Gunmetal"),
        (case, -0.032, "Ink"),                   # a seam: the front half turns when it looks around
        (case - 0.016, -0.019, "Ink"),
        (case, -0.006, "Gunmetal"),
        (case, 0.052, "Gunmetal Light"),
        (0.272, 0.075, "Gunmetal"),
        (ring_out, 0.075, "Ping"),
        (ring_out - 0.008, 0.116, "Ping"),
        (ring_out - 0.024, front, "Ping"),
        (ring_in + 0.014, front, "Ping Dark"),
        (ring_in, 0.070, "Ink"),
        (*dome[0], "Petrol Dark"),
        (*dome[1], "Ink"),
        (*dome[2], None)]
    p.add(lathe([(r / FLAT, h) for r, h, _ in outline], SIDES, axis="front", colors=[c for *_, c in outline[:-1]])
          .paint("Gunmetal", "back").paint("Ink", lambda c, n: n.y < -0.99 and math.hypot(c.x, c.z) < 0.01))

    # 2. two light facets that lie on the dome, as in an eye that looks at you
    for angle, r, h, size in ((135, 0.078, 0.104, 0.030), (-45, 0.072, 0.104, 0.017)):
        a = math.radians(angle)
        out = Vector((math.cos(a) * 0.42, -1, math.sin(a) * 0.42)).normalized()
        spot = Vector((math.cos(a) * r, -h, math.sin(a) * r))
        p.add(cylinder(size, 0.056, at=spot + out * (0.010 - 0.028), color="Cream Light", sides=6, axis=out))

    # 3. rubber grips on the upper half of the rim. The lower half stays plain, because the hand lies there
    top = grip - case
    for angle in (0, 45, 135, 180):
        pad = prism([(-0.062, -0.030), (0.062, -0.030), (0.062, top - 0.016), (0.046, top), (-0.046, top), (-0.062, top - 0.016)], 0.112, color="Ink")
        p.add(pad.move(0, 0.016, case).rotate(y=90 - angle))
    # a mark on the front half, that shows which way it looks
    p.add(box((0.046, 0.040, 0.050), at=(0, -0.029, case - 0.013), color="Ping"))

    # 4. the back: three suction pads around a hub with a green ring
    for angle in (90, 210, 330):
        a = math.radians(angle)
        p.add(lathe([(0.066, plate - 0.045), (0.066, back - 0.007), (0.057, back), (0.036, back - 0.012)], 8, axis="back",
                    at=(0.182 * math.cos(a), 0, 0.182 * math.sin(a)), colors=["Ink", "Ink", "Graphite"]))
    p.add(lathe([(0.082, plate - 0.055), (0.082, back - 0.012), (0.070, back - 0.004), (0.048, back - 0.004), (0.040, back - 0.012)], 8, axis="back",
                colors=["Gunmetal Light", "Gunmetal Light", "Ping", "Ink"]))


if __name__ == "__main__":
    run(MODEL, build)