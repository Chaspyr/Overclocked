"""packet_loss_antenna: the small sister of the radio on Ping's back, with three bars that rise like those of a phone. It rests in the right hand."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.body import loft
from oc.inhand import InHand

MODEL = Model(
    name="packet_loss_antenna",
    kind="effect",
    size=(0.5, 0.24, 0.55),
    max_triangles=900,
    colors=["Gunmetal", "Ink", "Ping"],
    origin="custom",                            # the center of the full size
    palette="agent",
    request="Blender/requests/021-ability-objects.md",
    game=InHand("ping", (-0.118, -0.074, -0.154), (-105.5, -88.0, 20.6), view=((-0.92, -1.6, -0.60), (0, 0, -20)), also=("patch",)),
    closeups=[
        Closeup("as the player sees it, from behind and above", at=(0, 0, 0), size=0.9, view=(0.45, 1, 0.6)),
        Closeup("front", at=(0, 0, 0), size=0.85, view=(-0.35, -1, 0.3)),
        Closeup("sockets of the bars", at=(0.08, 0, -0.08), size=0.42, view=(0.5, -1, 0.8)),
        Closeup("knob and speaker at the back", at=(0.02, 0.1, -0.19), size=0.5, view=(0.35, 1, 0.35)),
        Closeup("top", at=(0, 0, 0), size=0.75, view=(-0.1, -0.35, 1)),
        Closeup("bottom", at=(0, 0, -0.27), size=0.75, view=(0.35, -0.6, -1)),
    ],
    notes=[
        "**The hand of Patch** fits the same hold: the numbers are equal, because both agents have the same hand.",
        "**The bars** rise from her left (+X) to her right (-X), the same order as on her back. The back has the knob and the speaker, because the player looks there.",
        "**The thin places in the warnings** are the four ribs of the speaker and the pointer of the knob: relief that is sunk into the base, so nothing thin sticks out.",
    ],
    known_problems=[],
    rounds=4,
)


def prefer(at, palm, thumb):
    """The palm looks up, below the base."""
    return 6 * (1 - palm.z)


def outline(z, x, y, cut, at=(0, 0)):
    """A rectangle with cut corners, seen from above, at one height. x and y: half the width and depth."""
    a, b = at
    return [(a + i, b + j, z) for i, j in ((-x + cut, -y), (x - cut, -y), (x, -y + cut), (x, y - cut), (x - cut, y), (-x + cut, y), (-x, y - cut), (-x, -y + cut))]


def build(m):
    low, top = -0.275, -0.115                   # the base
    front, back = -0.120, 0.094                 # the knob reaches 0.12
    middle, deep = (front + back) / 2, (back - front) / 2
    groove = (-0.232, -0.190)                   # the Ink strip
    p = m.part()

    # 1. the low base, with a sunken Ink strip all around
    levels = [(low, 0.014), (low + 0.014, 0), (groove[0], 0), (groove[0] + 0.006, 0.020), (groove[1] - 0.006, 0.020), (groove[1], 0), (top - 0.014, 0), (top, 0.014)]
    p.add(loft([outline(z, 0.25 - i, deep - i, 0.036 - 0.6 * i, (0, middle)) for z, i in levels],
               ["Gunmetal", "Gunmetal", "Ink", "Ink", "Ink", "Gunmetal", "Gunmetal Light"]).paint("Gunmetal", lambda c, n: abs(n.z) > 0.99))

    # 2. three bars in Ink sockets, low on her left (+X) and high on her right (-X)
    for x, high, tip in ((0.172, 0.000, 0.066), (0, 0.137, 0.090), (-0.172, 0.275, 0.130)):
        at = (x, middle)
        p.add(loft([outline(top - 0.03, 0.061, 0.073, 0.020, at), outline(top + 0.012, 0.061, 0.073, 0.020, at), outline(top + 0.022, 0.055, 0.067, 0.018, at)], "Ink"))
        p.add(loft([outline(top - 0.01, 0.050, 0.061, 0.016, at), outline(high - 0.03, 0.050, 0.061, 0.016, at)], "Gunmetal Light"))
        p.add(loft([outline(high - tip, 0.050, 0.062, 0.014, at), outline(high - tip + 0.009, 0.0585, 0.070, 0.018, at),
                    outline(high - 0.016, 0.0585, 0.070, 0.018, at), outline(high, 0.042, 0.054, 0.012, at)], ["Ping Dark", "Ping", "Ping"]))

    # 3. at the back, where the player looks: a knob and a small speaker, both in the strip
    z = sum(groove) / 2
    p.add(lathe([(0.056, back - 0.04), (0.056, back + 0.010), (0.046, back + 0.010), (0.046, 0.106), (0.040, 0.111)], 8, axis="back", at=(0.150, 0, z),
                colors=["Ink", "Ink", "Gunmetal Light", "Gunmetal Light"]))
    p.add(box((0.022, 0.06, 0.054), at=(0, 0.090, 0.010), color="Ink").rotate(y=-35).move(0.150, 0, z))
    p.add(box((0.022, 0.05, groove[1] - groove[0] + 0.02), at=(-0.075, back - 0.035, z), color="Gunmetal Light").array(4, (0.040, 0, 0)))

if __name__ == "__main__":
    run(MODEL, build)
