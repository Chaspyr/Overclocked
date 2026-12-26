"""barrier_panels: the folded wall from Patch's belt, taken in the right hand."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from mathutils import Vector
from mathutils.geometry import convex_hull_2d
from oc import *
from oc.body import place
from oc.inhand import InHand

MODEL = Model(
    name="barrier_panels",
    kind="effect",
    size=(0.42, 0.46, 0.92),
    max_triangles=900,
    colors=["Gunmetal", "Patch", "Cream", "Leather", "Ink"],
    origin="custom",                             # the center of the full size
    palette="agent",
    request="Blender/requests/021-ability-objects.md",
    game=InHand("patch", (-0.054, -0.159, -0.133), (-99.2, -2.1, 22.3), view=((-0.95, -1.75, -0.70), (-22, 0, -16)), also=("ping",)),
    closeups=[
        Closeup("as the player sees it, from behind and above", at=(0, 0, 0.02), size=1.2, view=(0.45, 1, 0.8)),
        Closeup("front", at=(0, 0, 0), size=1.1, view=(-0.35, -1, 0.2)),
        Closeup("from above: the zigzag", at=(0, 0, 0.4), size=0.62, view=(0.02, 0.1, 1)),
        Closeup("top from the front", at=(0, 0, 0.28), size=0.62, view=(0.5, -1, 0.7)),
        Closeup("band on the left side", at=(0.18, 0.02, 0.13), size=0.55, view=(1, 0.35, 0.35)),
        Closeup("band and hinges from behind", at=(0, 0.2, 0.2), size=0.55, view=(0.25, 1, 0.35)),
        Closeup("hinge at the bottom, from behind", at=(0, 0.1, -0.33), size=0.55, view=(0.4, 1, 0.1)),
        Closeup("from below", at=(0, 0, -0.42), size=0.7, view=(0.3, -0.5, -1)),
    ],
    known_problems=[],
    notes=["**Hold:** the palm lies on the outer panel on Patch's right, below the band. The fingers go around the front, over the loose end and the first fold, and the thumb points up. "
           "The hands of Ping and Patch are the same, so the hold fits both."],
    rounds=6,
)

COUNT = 4                       # panels
TOP, LOW = 0.46, 0.395          # the top of the tall and of the low panels
END = 0.198                     # from the center to the end of a panel, to the front and to the back
THICK = 0.066                   # of a panel, measured along x
SEAM = 0.005                    # half the gap between two panels in a fold
BAND = (0.075, 0.205)           # height of the band


def prefer(at, palm, thumb):
    """The hand low, below the band, with the thumb up and the fingers around the folds in front."""
    return 5 * (1 - thumb.z) + 40 * max(at.z + 0.12, 0) + 60 * max(at.y + 0.02, 0) + 8 * max(palm.cross(thumb).y + 0.6, 0)


def build(m):
    parts = []
    pitch = (0.376 - THICK) / COUNT
    fold = [(i - COUNT / 2) * pitch for i in range(COUNT + 1)]                  # x of every fold and of the two loose ends
    side = lambda i: -1 if i % 2 == 0 else 1                                    # whether a fold lies behind (+Y) or in front
    half, plan = THICK / 2, []

    # 1. the panels: a wall that is folded to and fro. Seen from above, every fold is cut straight where two panels meet
    for i in range(COUNT):
        a, b, s = fold[i], fold[i + 1], side(i)                                 # from (a, s * END) to (b, -s * END)
        left = a + SEAM if i else a - half                                      # the first and last panel have one loose end
        right = b - SEAM if i < COUNT - 1 else b + half
        slope = (b - a) / (2 * END)
        pts = [(left, s * END), (a + half, s * END)]
        if i < COUNT - 1:
            pts.append((right, s * (END - (right - a - half) / slope)))
        pts += [(right, -s * END), (b - half, -s * END)]
        if i:
            pts.append((left, s * (END - (left - a + half) / slope)))
        plan += [pts[0], pts[1], pts[-1 if i == 0 else -2], pts[2 if i == COUNT - 1 else 3]]
        tall = i % 2 == 0                                                       # the player looks over a low panel at the tall ones behind it
        top, color = (TOP, "Gunmetal Light") if tall else (LOW, "Gunmetal")
        panel = prism(pts, top + 0.46, axis="Z", at=(0, 0, (top - 0.46) / 2), color=color)
        for e in (1, -1):                                                       # the cut upper corners
            wedge = prism([(e * (END - 0.105), top + 0.02), (e * (END + 0.05), top + 0.02), (e * (END + 0.05), top - 0.14), (e * (END - 0.105), top)], 1, axis="X", color=color)
            panel.cut(wedge)
        panel.bevel(0.014, "Gunmetal Light", angle=35)
        if i == COUNT - 1:                                                      # a sunken field on the outer side that the player sees
            face = Vector((2 * END, side(i) * (b - a), 0)).normalized()
            mid = Vector((right + left, 0, 0)) / 2 + Vector((0.5 * (a + b + THICK) - (right + left) / 2, 0, 0))
            field = prism([(-.105, -.170), (.105, -.170), (.135, -.140), (.135, .140), (.105, .170), (-.105, .170), (-.135, .140), (-.135, -.140)], 0.036, color="Gunmetal Light")
            panel.cut(place(field, (mid.x, mid.y, -0.225), face))
        parts.append(panel)

    # 2. hinges on the folds, above the band and at the bottom, clear of the hand
    for i in range(1, COUNT):
        x, y = fold[i], side(i) * (END - 0.004)
        for z, h in ((0.262, 0.062), (-0.385, 0.075)):
            parts.append(cylinder(0.031, h, at=(x, y, z), color="Ink", sides=6))
            parts.append(cylinder(0.017, h + 0.034, at=(x, y, z), color="Gunmetal Light", sides=6))

    # 3. the band around all of it, as tight as a real one: it runs straight across the grooves
    hull = [Vector(plan[i]) for i in convex_hull_2d([Vector(q) for q in plan])]
    if sum(a.cross(b) for a, b in zip(hull, hull[1:] + hull[:1])) < 0:
        hull.reverse()

    def ring(out, corner=0.03):
        """The outline of the panels, moved out, with its corners cut."""
        lines, pts = [], []
        n = len(hull)
        for a, b in zip(hull, hull[1:] + hull[:1]):
            d = (b - a).normalized()
            lines.append((a + Vector((d.y, -d.x)) * out, d))
        for k in range(n):
            (a, d), (b, e) = lines[k - 1], lines[k]
            q = a + d * ((b - a).cross(e) / d.cross(e))
            pts += [q - d * corner, q + e * corner]
        return pts
    z0, z1 = BAND
    rows = [ring(o) for o in (-0.012, 0.010, 0.020, 0.020, 0.010, -0.012)]
    n = len(rows[0])
    v = [(q.x, q.y, z) for r, z in zip(rows, (z0, z0, z0 + .010, z1 - .010, z1, z1)) for q in r]
    parts.append(raw(v, [(r * n + k, r * n + (k + 1) % n, (r + 1) % 6 * n + (k + 1) % n, (r + 1) % 6 * n + k) for r in range(6) for k in range(n)], "Patch"))

    # 4. Patch's own work: where the band is sewn shut, and a leather buckle
    outer = rows[2]
    zm = (z0 + z1) / 2

    def on_band(shape, k, t, z=0.0, turn=0):
        """Something flat on a straight piece of the band."""
        a, b = outer[k], outer[(k + 1) % n]
        d, q = (b - a).normalized(), a.lerp(b, t)
        parts.append(place(shape.rotate(y=turn), (q.x, q.y, zm + z), (d.y, -d.x, 0)))
    long = sorted((k for k in range(n) if (outer[(k + 1) % n] - outer[k]).length > 0.15), key=lambda k: max(outer[k].x + outer[(k + 1) % n].x, 0), reverse=True)
    middle = lambda k: (outer[k] + outer[(k + 1) % n]) / 2
    left, back, front = max(long, key=lambda k: middle(k).x), max(long, key=lambda k: middle(k).y), min(long, key=lambda k: middle(k).y)
    stitch = lambda: box((.048, .032, .024), at=(0, 0.002, 0), color="Cream")
    for t in (.15, .38, .61, .84):
        for z in (-.040, .040):
            on_band(stitch(), left, t, z, 4 if z > 0 else -3)
    for t in (.27, .73):
        for z in (-.040, .040):
            on_band(stitch(), front, t, z, -4 if z > 0 else 3)
    on_band(box((.160, .030, .078), at=(0, 0.003, 0), color="Leather", bevel=.010), back, .5)
    frame = lathe([(r / .7071, h) for r, h in ((.027, .002), (.050, .002), (.050, .032), (.027, .032))], 4, axis="front", ring=True, color="Gunmetal Light")
    on_band(frame.move(-.022, 0, 0), back, .5)
    on_band(box((.050, .030, .022), at=(-.022, -.007, 0), color="Ink"), back, .5)

    # the center of the full size is the origin
    low, high = Group(*parts).bounds()
    m.part().add(Group(*parts).move(*(-(low + high) / 2)))


if __name__ == "__main__":
    run(MODEL, build)
