"""barrier_wall: the folded panels of Patch, folded out into a wall. Whole, damaged and nearly broken."""
import math
import os
import random
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bmesh
from mathutils import Matrix, Vector
from oc import *
from oc.barrier import Barrier

MODEL = Model(
    name="barrier_wall",
    kind="effect",
    size=(6, 0.8, 10),
    max_triangles=2400,
    colors=["Gunmetal", "Gunmetal Light", "Ink", "Patch", "Cream", "Leather"],
    origin="custom",                            # the middle of the wall, at the height of the floor
    palette="agent",
    request="Blender/requests/022-barrier-wall.md",
    states=("whole", "damaged", "broken"),
    game=Barrier(folds=((-1.5, 0.28), (0, -0.28), (1.5, 0.28))),
    closeups=[
        Closeup("whole: band, stitches and buckle", at=(-0.75, -0.3, 6.8), size=2.6, view=(-0.4, -1, 0.25), piece="whole"),
        Closeup("whole: upper hinge, front", at=(0, -0.3, 7.3), size=1.5, view=(-0.6, -1, 0.5), piece="whole"),
        Closeup("whole: upper hinge, back", at=(1.5, 0.3, 7.3), size=1.5, view=(0.6, 1, 0.5), piece="whole"),
        Closeup("whole: low part", at=(0, -0.3, 1.5), size=6.4, view=(-0.35, -1, 0.25), piece="whole"),
        Closeup("damaged: crack over two panels", at=(-1.5, -0.3, 4.9), size=3.2, view=(-0.4, -1, 0.2), piece="damaged"),
        Closeup("damaged: loose stitches, crack and dent", at=(1.4, -0.3, 5.8), size=3.2, view=(0.4, -1, 0.2), piece="damaged"),
        Closeup("broken: torn band", at=(0.8, -0.3, 6.3), size=2.8, view=(-0.3, -1, 0.2), piece="broken"),
        Closeup("broken: loose hinge and bent corner", at=(1.9, -0.3, 7.2), size=2.2, view=(0.5, -1, 0.4), piece="broken"),
        Closeup("broken: low part", at=(0, -0.3, 1.8), size=6.4, view=(-0.35, -1, 0.25), piece="broken"),
        Closeup("broken: cracks from behind", at=(0, 0.3, 4.6), size=5.2, view=(0.4, 1, 0.15), piece="broken"),
    ],
    known_problems=[
        "The palette has no metal tone lighter than Gunmetal Light. So on panels 1 and 3 the lighter edge of a crack has the color of the panel itself, and only stands out by its slope and the light on it. On panels 2 and 4 it really is lighter.",
        "The dents are visible from 50 studs, but soft. The cracks carry the difference between the steps, because Ink is the only much darker tone.",
        "Folded together completely, what stands out near a fold line (band, stitches, raised part: up to 0.11 past the line) cuts into the neighbor: by calculation up to about 0.6 studs from the fold for band and stitches, 0.2 when a quarter is unfolded, and less than 0.1 from half on.",
    ],
    notes=[
        "**Hinges:** seam 1 belongs to panel 1 and seam 2 to panel 2. The upper hinge of seam 3 belongs to panel 4 and the lower one to panel 3. There are knuckles on both sides of every seam, so both sides look the same. The ones on the side that opens swing along with their panel.",
        "**The outer edges stay whole** in all three steps: cracks end in a point about 0.2 before x = -3 and x = 3. At the inner seams they run on into the next panel.",
        "**Smaller cracks** that branch off have no lighter edge, to stay below 600 triangles per mesh.",
    ],
    rounds=9,
)

LIGHT, DARK = "Gunmetal Light", "Gunmetal"
WIDE = 1.5                      # of a panel
PLATE, SLAB = 0.28, 0.33        # how far the plate, and the raised part with cut corners on it, lie from the middle of the wall
EDGE = 0.27                     # where the lighter edge of a crack stops and the Ink begins
TOOL = 0.36                     # the end of every tool, outside the surface
MARGIN = 0.07                   # from the seam to the raised part
BAND = (6.4, 7.0)
BACK_OF_BAND, FRONT_OF_BAND = 0.30, 0.36
HINGE_R, PIN_R = 0.11, 0.06


# --- shapes on the front. A point is (x, z), and `out` counts from the middle of the wall to the player ---

def offset(points, d):
    """The outline moved in by d. The points run counterclockwise."""
    out, n = [], len(points)
    for i in range(n):
        a, b, c = (Vector(points[(i + k) % n]) for k in (-1, 0, 1))
        u, v = (b - a).normalized(), (c - b).normalized()
        p, q = Vector((-u.y, u.x)), Vector((-v.y, v.x))
        m = p + q
        out.append(tuple(b + m * (d / m.dot(p))))
    return out


def loft(points, levels, colors, cap, floor=None):
    """An outline pushed from the first level to the last. levels: (out, inset). colors: one per band."""
    if sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(points, points[1:] + points[:1])) < 0:
        points = points[::-1]
    n, v = len(points), []
    for out, inset in levels:
        v += [(x, -out, z) for x, z in (offset(points, inset) if inset else points)]
    f, c = [tuple(reversed(range(n)))], [floor or cap]
    for k in range(len(levels) - 1):
        for i in range(n):
            j = (i + 1) % n
            f.append((k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i))
            c.append(colors[k])
    f.append(tuple(range(len(v) - n, len(v))))
    c.append(cap)
    return raw(v, f, c)


def rect(x0, z0, x1, z1, cut=0.0):
    """cut: one size for all corners, or (low left, low right, top right, top left)."""
    a, b, c, d = cut if isinstance(cut, tuple) else (cut,) * 4
    pts = [(x0, z0 + a), (x0 + a, z0), (x1 - b, z0), (x1, z0 + b), (x1, z1 - c), (x1 - c, z1), (x0 + d, z1), (x0, z1 - d)]
    return [p for i, p in enumerate(pts) if (Vector(p) - Vector(pts[i - 1])).length > 1e-6]


def turned(points, angle, around):
    m = Matrix.Rotation(math.radians(angle), 2)
    return [tuple(m @ (Vector(p) - Vector(around)) + Vector(around)) for p in points]


def crack(points, rim=0.07, edge=LIGHT):
    """A tool: a groove with two sloping Ink sides and a lighter, bevelled edge. points: (x, z, width)."""
    points, v, n = list(points), [], len(points)
    for e, near in ((0, 1), (n - 1, n - 2)):                                # over a seam: go on well past it
        if not 0 < points[e][0] < WIDE:
            q = Vector(points[e][:2])
            points[e] = (*(q + (q - Vector(points[near][:2])).normalized() * 0.25), points[e][2])
    for i, (x, z, w) in enumerate(points):
        p = Vector((x, z))
        before = (p - Vector(points[i - 1][:2])).normalized() if i else None
        after = (Vector(points[i + 1][:2]) - p).normalized() if i < n - 1 else None
        d = ((before or after) + (after or before)).normalized()
        side = Vector((-d.y, d.x)) * (1 / max(d.dot(after or before), 0.75))
        r = min(rim, 0.02 + w * 0.5) * (TOOL - EDGE) / (SLAB - EDGE)
        low = EDGE - min(0.12, 0.02 + 0.5 * w) + (0 if i or rim else 0.05)   # a branch begins inside the hollow of the crack
        grow = (TOOL - low) / (SLAB - low)
        cross = (((w / 2 + r, TOOL), (w / 2, EDGE), (0, low), (-w / 2, EDGE), (-w / 2 - r, TOOL)) if rim
                 else ((w / 2 * grow, TOOL), (0, low), (-w / 2 * grow, TOOL)))
        for k, out in cross:
            q = p + side * k
            v.append((q.x, -out, q.y))
    s = 5 if rim else 3
    f, c = [tuple(range(s)), tuple(reversed(range(s * n - s, s * n)))], ["Ink", "Ink"]
    for i in range(n - 1):
        for k in range(s):
            a, b = i * s + k, i * s + (k + 1) % s
            f += [(a, a + s, b), (b, a + s, b + s)]
            c += [(edge, "Ink", "Ink", edge, "Ink")[k] if rim else "Ink"] * 2
    return raw(v, f, c)


def dent(x, z, r, floor=DARK, deep=0.06, sides=7, seed=1, flat=1.12, lean=0.12):
    """A tool: a hit in the metal. The outline is uneven but bulges outward everywhere: with inward corners it looks like a star.
    What looks down is dark, what looks up is light, and the middle has the other tone than the panel. It lies off-center, to
    one side (lean) and away from the slope with its own tone. Then that slope is wide, and together they make one calm shape."""
    rand = random.Random(seed)
    corners = [math.radians(360 * (i + rand.uniform(-0.28, 0.28)) / sides) for i in range(sides)]
    size, up = 0.52, 1 if floor == LIGHT else -1
    shift = (lean * r, 0.30 * r * up)
    v = []
    for k in (-(TOOL - SLAB) / deep, 1):                                    # 0 is the surface, 1 the flat middle. Every slope is one flat face
        v += [(x + k * shift[0] + math.cos(a) * r * (1 - k * (1 - size)), -(SLAB - k * deep),
               z + k * shift[1] + math.sin(a) * r * flat * (1 - k * (1 - size))) for a in corners]
    n = sides
    f, c = [tuple(range(n)), tuple(reversed(range(n, 2 * n)))], [floor, floor]
    for i in range(n):
        j = (i + 1) % n
        f.append((i, n + i, n + j, j))
        c.append(DARK if math.cos(corners[i]) - math.cos(corners[j]) > 0.35 * up else LIGHT)      # the upper side runs to -x
    return raw(v, f, c)

def sunk(points, color, wall=LIGHT, floor=0.29, slope=0.03):
    """A tool: a field or a missing piece of the raised part."""
    grow = -slope * (TOOL - floor) / (SLAB - floor)
    return loft(points, [(TOOL, grow), (floor, 0)], [wall], color)


def flap(points, color, back=0.26, side="Ink"):
    """A bent plate. points: (x, z, out), so every corner stands out as far as you like."""
    n = len(points)
    v = [(x, -back, z) for x, z, _ in points] + [(x, -o, z) for x, z, o in points]
    f = [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    return raw(v, f, [side, color] + [side] * n)


def hinge(z, h=0.5, pin=0.74, tilt=0, at=0.0, slip=0.0):
    """Around x = at, on the fold line. slip: how far the pin has moved up."""
    return Group(cylinder(HINGE_R, h, at=(at, -PLATE, z), color="Ink", sides=6),
                 cylinder(PIN_R * 1.15, pin, at=(at, -PLATE, z + slip), color=LIGHT, sides=4, spin=45)).spin(tilt, "Y", (at, -PLATE, z - h / 2))


def stitch(x, z, turn=0, w=0.36, h=0.13):
    return box((w, 0.07, h), at=(x, -0.355, z), color="Cream", rot=(0, turn, 0))


def bolt_head(x, z, base, h=0.05, r=0.10, color=LIGHT):
    return cylinder(r, h + 0.05, at=(x, -(base + (h - 0.05) / 2), z), r2=r * 0.75, color=color, sides=4, axis="front")


def band(points):
    return loft(points, [(BACK_OF_BAND, 0), (FRONT_OF_BAND, 0.035)], ["Patch"], "Patch")


def tidy(shell, angle=4):
    """Melt faces of one color that lie in (nearly) one plane together, so that cuts don't leave needless triangles."""
    bm, layer = shell._to_bm()
    for f in bm.faces:
        f.material_index = f[layer]
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(angle), use_dissolve_boundaries=False, verts=bm.verts, edges=bm.edges, delimit={"MATERIAL"})
    return shell._from_bm(bm)


# --- the panels. x runs from 0 to 1.5 within each panel ----------------------------------------

COLOR = {1: LIGHT, 2: DARK, 3: LIGHT, 4: DARK}
OTHER = {LIGHT: DARK, DARK: LIGHT}
# the raised part: its top and its cut corners, a little different every time, because it is made by hand
OUTLINE = {1: (7.92, (0, 0, .36, .44)), 2: (7.66, (0, 0, .40, .34)), 3: (7.92, (0, 0, .44, .38)), 4: (7.62, (0, 0, .42, .36))}

CRACKS = {
    "damaged": {
        1: [[(1.56, 5.22, .22), (1.10, 4.95, .24), (.80, 4.35, .17), (.34, 4.10, .04)],
            [(.86, 4.42, .15), (.95, 3.85, .10), (.74, 3.40, .03)]],
        2: [[(-.06, 5.17, .22), (.42, 5.45, .17), (.66, 5.98, .05)]],
        3: [[(.92, 6.6, .22), (.70, 5.72, .24), (.98, 5.0, .17), (.84, 4.30, .04)],
            [(.72, 5.70, .16), (.24, 5.30, .04)]],
        4: [[(1.31, 2.58, .04), (1.05, 2.98, .24), (.78, 3.55, .18), (.90, 4.05, .04)]],
    },
    "broken": {
        1: [[(1.56, 5.22, .32), (1.10, 4.95, .34), (.80, 4.35, .30), (.36, 4.10, .22), (.19, 3.60, .04)],
            [(.86, 4.42, .24), (.98, 3.75, .22), (.70, 3.05, .16), (.82, 2.45, .04)],
            [(1.08, 4.98, .20), (.78, 5.95, .04)]],
        2: [[(-.06, 5.17, .32), (.42, 5.45, .32), (.66, 5.98, .22), (.62, 6.6, .18)],
            [(.44, 5.40, .26), (.86, 4.62, .26), (.60, 3.75, .22), (.84, 2.85, .05)]],
        3: [[(.92, 6.6, .30), (.70, 5.72, .34), (.98, 5.0, .32), (.80, 4.10, .26), (1.02, 3.30, .20), (.84, 2.55, .05)],
            [(.72, 5.70, .26), (.36, 5.10, .20), (.26, 4.40, .05)]],
        4: [[(1.31, 2.58, .04), (1.05, 2.98, .32), (.78, 3.55, .28), (.98, 4.45, .22), (.70, 5.2, .16), (.84, 5.95, .04)],
            [(.80, 3.50, .24), (.40, 3.10, .18), (.50, 2.45, .05)]],
    },
}
DENTS = {
    "damaged": {2: [(.82, 3.72, .43, 5, .14)], 3: [(.70, 3.40, .40, 8, -.12)], 4: [(.66, 5.02, .42, 11, -.14, 6)]},
    "broken": {2: [(.82, 3.72, .43, 5, .14)], 3: [(.70, 3.40, .40, 8, -.12)], 4: [(.66, 5.02, .42, 11, -.14, 6)]},
}


def panel(state, i):
    """The shapes of one side, facing the front, and the body that is cut on both sides."""
    whole, damaged, broken = (state == s for s in MODEL.states)
    color, other = COLOR[i], OTHER[COLOR[i]]
    rand = random.Random(40 + i)
    out, tools = [], []

    # 1. the plate, with the raised part on both sides
    top, cuts = OUTLINE[i]
    body = box((WIDE, 2 * PLATE, 10), at=(WIDE / 2, 0, 3), color=color)
    slab = loft(rect(MARGIN, .10, WIDE - MARGIN, top, cuts), [(.25, -.024), (SLAB, .04)], [LIGHT], color)
    body.join(slab).join(slab.copy().mirror("Y"))
    back = box((WIDE - .05, .60, 1.26), at=(WIDE / 2, 0, 7.33), color="Ink")   # dark behind the cut corners, so they show

    # 2. low down, every panel is different
    if i == 2:                                                              # a strip of scrap, put on at an angle
        turn = -38 if not broken else -58
        out.append(loft(turned(rect(.12, 1.38, 1.44, 1.70), turn, (.40, 1.55)), [(.28, 0), (.365, .02)], [LIGHT], LIGHT))
        for x in (.38, 1.14) if not broken else (.38,):
            p, = turned([(x, 1.55)], turn, (.40, 1.55))
            out.append(bolt_head(*p, .365, h=.027, color="Ink"))
    if i == 4:
        tools.append(sunk(rect(.30, .50, 1.16, 2.05, .2), other))
    if i == 3:                                                              # a mended place
        turn, y = (4, .365) if not broken else (-24, .365)
        plate = turned(rect(.28, .95, 1.22, 2.15), turn, (.42, 2.0))
        out.append(loft(plate, [(.28, 0), (.34, 0), (y, .03)], [other, LIGHT], other))
        for x, z in ((.42, 1.10), (1.08, 1.10), (1.08, 2.0), (.42, 2.0)):
            p, = turned([(x, z)], turn, (.42, 2.0))
            if whole or (damaged and (x, z) != (1.08, 1.10)) or (broken and (x, z) == (.42, 2.0)):
                out.append(bolt_head(*p, y, h=.025))

    # 3. hinges. Each belongs to one panel: seam 1 to panel 1, seam 2 to panel 2, seam 3 to panel 4 above and to panel 3 below
    if i != 3:
        at = 0.0 if i == 4 else WIDE
        if broken and i == 4:
            out.append(hinge(7.22, tilt=-28, at=.06, slip=.16))
        else:
            out.append(hinge(7.40, at=at))
    if i != 4:                                                              # low down, seam 3 belongs to panel 3
        out.append(hinge(.85, at=WIDE))

    # 4. the band
    z0, z1 = BAND
    spots = [(x, z, rand.uniform(-5, 5)) for z in (z0 + .125, z1 - .125) for x in (.39, 1.11)]
    if broken and i == 3:                                                   # torn, with an end that hangs down
        out.append(band([(0, z0), (.18, z0), (.26, z0 + .22), (.20, z0 + .32), (.42, z1), (0, z1)]))
        end = turned([(.48, z0 + .02), (1.42, z0 + .02), (1.42, z1), (.62, z1), (.52, z0 + .40), (.58, z0 + .28), (.42, z0 + .16)], 40, (1.36, z1 - .08))
        out.append(band(end))
        p, = turned([(1.08, z1 - .13)], 40, (1.36, z1 - .08))
        out.append(stitch(*p, -40))
    else:
        out.append(band(rect(0, z0, WIDE, z1)))
        if damaged and i == 3:
            spots = [spots[0], (1.12, z0 + .06, 32), (.42, z1 - .1, -24)]
        if damaged and i == 4:
            spots = [spots[1], spots[2], (1.12, z1 - .16, 28)]
        if damaged and i == 1:
            spots = [spots[0], spots[2], spots[3]]
        if broken:
            spots = {1: [(.62, z1 - .17, -32)], 2: [], 4: [(.55, z0 + .1, 35)]}[i]
        if i != 2:
            out += [stitch(*s) for s in spots]
    if i == 2:                                                              # a leather piece with a buckle holds the band together
        turn = 0 if whole else 5 if damaged else 24
        around = (.45, 6.7)
        strap = [(.20, 6.5), (1.12, 6.5), (1.28, 6.6), (1.22, 6.9), (.24, 6.9)]
        out.append(loft(turned(strap, turn, around), [(.32, 0), (.378, 0)], ["Leather"], "Leather"))
        out.append(loft(turned(rect(.40, 6.42, .76, 6.98), turn, around), [(.33, 0), (.398, .03)], [LIGHT], LIGHT))

    # 5. damage
    if not whole:
        tools += [dent(x, z, r, other, seed=s, lean=e, sides=n[0] if n else 7) for x, z, r, s, e, *n in DENTS[state].get(i, ())]
        tools += [crack(c, rim=0 if k else .07) for k, c in enumerate(CRACKS[state].get(i, ()))]
    if broken and i == 4:                                                   # the upper corner is bent to the front, and it is dark behind it
        tools.append(sunk([(.62, 7.8), (.76, 7.50), (1.40, 7.04), (1.438, 7.04), (1.438, 7.8)], "Ink", "Ink", .26, .01))
        out.append(flap([(.80, 7.45, .325), (1.36, 7.05, .325), (1.44, 7.34, .395), (1.10, 7.66, .395)], LIGHT, .22))
    if broken and i == 1:                                                   # and so is a lower one
        tools.append(sunk([(.062, .03), (1.0, .03), (.90, .16), (.10, 1.26), (.062, 1.3)], "Ink", "Ink", .26, .01))
        out.append(flap([(.12, 1.20, .325), (.05, .62, .395), (.44, .08, .395), (.84, .20, .325)], LIGHT, .22))
    for t in tools:
        body.cut(Group(t, t.copy().mirror("Y")))
    tidy(body)
    return Group(body, back), out


def build(m):
    for state in MODEL.states:
        for i in range(1, 5):
            body, out = panel(state, i)
            both = Group(body, *out, *(s.copy().mirror("Y") for s in out))
            m.part(f"{state}_{i}").add(both.move(-3 + (i - 1) * WIDE))


if __name__ == "__main__":
    run(MODEL, build)
