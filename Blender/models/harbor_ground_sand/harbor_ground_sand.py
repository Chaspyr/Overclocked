"""harbor_ground_sand: the promenade of the Quay. Wide stone slabs across the path, laid like the planks of a boardwalk."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *
from oc.recolor import recolored

# The seams are as wide as those of harbor_ground, so the pieces fit, but shallower and only just darker than the slabs.
GROUND = recolored("harbor_ground", SEAM="Clay Dark", DEEP=0.07)
paver, rect, bed, STREET, BORDER = GROUND.paver, GROUND.rect, GROUND.bed, GROUND.STREET, GROUND.BORDER

FLOOR = dict(out=0, top=0.1, exact=("left", "right", "front", "back", "top"))
DECK = 9.25

# --- the whole promenade, 14 x 76. +Y is south, where the wall with border_10 stands. From north (y = -38) to south ---
# a and b: as built, A and B: turned by 180 degrees
ORDER = "aBaAbAaB"


def decks(order=ORDER):
    return [(f"deck_{d.lower()}", (0, (i + 0.5) * DECK - 38, 0), 0 if d.islower() else 180) for i, d in enumerate(order)]


QUAY = [*decks(), *(("border_18", (x, (i + 0.5) * 2 * DECK - 38, 0), turn) for x, turn in ((6, -90), (-6, 90)) for i in range(4)),
        ("border_10", (0, 37, 0), 0)]

MODEL = Model(
    name="harbor_ground_sand",
    kind="building piece",
    size=None,
    max_triangles=0,
    origin="custom",
    colors=["Sand", "Clay", "Stone"],
    request="Blender/requests/011-quay.md",
    kit=Kit([
        Item("deck_a", (-5, -4.625, -0.5, 5, 4.625, 0), 1000, **FLOOR),
        Item("deck_b", (-5, -4.625, -0.5, 5, 4.625, 0), 1500, **FLOOR),
        Item("border_18", (-9.25, -1, -0.5, 9.25, 1, 0), 1000, **FLOOR),
        Item("border_10", (-5, -1, -0.5, 5, 1, 0), 1000, **FLOOR),
    ], show=[
        Show("the long line, looking south", QUAY, eye=((0, -36, 4.5), (0, 40, 3)), player=(1.5, 33, 0)),
        Show("the long line, looking north", QUAY, eye=((0, 36, 4.5), (0, -40, 3)), player=(-1.5, -33, 0)),
        Show("the whole promenade from above", QUAY, view=(-1, -0.02, 2.2), player=(2, 3, 0)),
        Show("four decks", [p for p in QUAY if abs(p[1][1]) < 19], view=(-0.7, -1, 1.1), player=(2, 3, 0)),
        Show("down at the slabs from a player's eyes", QUAY, eye=((-2, -16, 4.5), (1, 0, 0)), player=(3, 0, 0)),
        Show("the south end from a player's eyes", QUAY, eye=((-3, 22, 4.5), (3, 37, 0)), player=(2, 34, 0)),
    ]),
    closeups=[
        Closeup("deck_a: the step in the seam", piece="deck_a", at=(2.4, -0.1, 0), size=6, view=(-0.5, -1, 1)),
        Closeup("deck_b: the mooring plate", piece="deck_b", at=(-2.6, 0, 0), size=5, view=(-0.4, -1, 1)),
        Closeup("border_18: the middle stone", piece="border_18", at=(0, 0, 0), size=5, view=(-0.4, -1, 1)),
        Closeup("border_10: joint", piece="border_10", at=(1.7, 0, 0), size=5, view=(-0.4, -1, 1)),
    ],
    known_problems=[],
    notes=["Best order of the 8 decks, from north (A1) to south (a, b: as built, A, B: turned by 180 degrees): a B a A b A a B. "
           "Compared with four other orders. The three mooring plates then lie at plan (-107.4, -10.1), (-102.6, 17.6) and "
           "(-107.4, 45.4): clear of the fish stall, the crates and the place for an orb around (-102, 26).",
           "With plan x = -105 - x and plan z = y + 14, the decks have their middle at x = 0 and y = -33.375 + 9.25 per deck.",
           "border_18 has its wall at +Y and looks the same when turned. Each one lies along two decks, with its diamond where they meet.",
           "deck_a has two slabs of 4.1 to 5.2 deep instead of at most 4.5, because two slabs can't fill 9.25 otherwise. "
           "A third one adds a seam per deck, and the long view is calmer without it."],
    rounds=4,
)


def build(m):
    # Where a seam ends at the side of a deck, it stays at least a stud away from the joints of the border, also when the deck is turned.
    X, Y = 5, DECK / 2
    slab = lambda points: paver(points, STREET, cut=0.14)

    # --- two large slabs. The seam between them takes a step of 45 degrees, as only cut stone does ---
    a = m.part("deck_a")
    a.add(bed(2 * X, 2 * Y))
    left, right, x = -0.55, 0.35, 2.0
    step = [(-X, left), (x, left), (x + right - left, right), (X, right)]
    a.add(slab([(-X, -Y), (X, -Y), *step[::-1]]), slab([*step, (X, Y), (-X, Y)]))

    # --- three slabs, with a mooring plate that lies flush in the largest one ---
    b = m.part("deck_b")
    b.add(bed(2 * X, 2 * Y))
    low, high = -1.95, 2.0     # no slab of two stones: from far away, a joint along the path is a dark spot
    b.add(slab(rect(-X, -Y, X, low)), slab(rect(-X, high, X, Y)))
    x, y, r = -2.4, 0.0, 0.8
    large = slab(rect(-X, low, X, high))
    large.cut(cylinder(r + 0.1, 1, (x, y, 0), STREET, 12))
    plate = cylinder(r, 0.25, (x, y, -0.125), "Stone", 12)
    plate.cut(cylinder(0.46, 0.4, (x, y, 0.2 - 0.045), "Stone Dark", 8))
    b.add(large, plate, box((1.0, 0.2, 0.2), (x, y, -0.1), "Stone"))

    # --- along the wall and the railing: long stones, and where two decks meet a square one with the diamond of border_corner ---
    diamond = lambda r: [(r, 0), (0, r), (-r, 0), (0, -r)]
    p = m.part("border_18")
    p.add(bed(4 * Y, 2))
    for x0, x1 in ((-2 * Y, -1), (1, 2 * Y)):
        p.add(paver(rect(x0, -1, x1, 1), BORDER, cut=0.12))
    stone = paver(rect(-1, -1, 1, 1), BORDER, cut=0.12)
    stone.cut(prism(diamond(0.55), 0.4, axis="Z", at=(0, 0, 0.2 - 0.045), color=BORDER))
    p.add(stone, prism(diamond(0.4), 0.25, axis="Z", at=(0, 0, -0.125), color="Stone"))

    q = m.part("border_10")
    q.add(bed(2 * X, 2))
    for x0, x1 in ((-X, 1.7), (1.7, X)):
        q.add(paver(rect(x0, -1, x1, 1), BORDER, cut=0.12))


run(MODEL, build)
