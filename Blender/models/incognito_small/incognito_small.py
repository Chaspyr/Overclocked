"""incognito_small: Banner's dome in small, floating above her open hand. A striped tent with four ribs, a round cap and one
closed eye, on a thin metal ring. From below it is an umbrella."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

import bmesh
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt

GORES = 12                                      # flat panels around, in turn Wine Light and Wine. Gore 0 looks to -Y and has the eye
RIBS = (45, 135, 225, 315)                      # degrees from the front, on the corners between two gores
WALL = [(.262, -.165), (.284, -.098), (.250, .054), (.184, .118), (.100, .158)]     # (radius to the corners, height), from the ring to the cap
RING = .31 / math.cos(math.pi / GORES)          # the corners of the ring, so that it is 0.62 between two flat sides
EYE_AT = -.001                                  # the height of the zero point of the eye

MODEL = Model(
    name="incognito_small",
    kind="effect",
    size=(0.62, 0.62, 0.4),
    max_triangles=900,
    colors=["Wine", "Banner", "Cream", "Gunmetal"],
    request="Blender/requests/023-loop-banner-objects.md",
    origin="custom",
    palette="agent",
    game=InHand("banner", at=(0, 0.05, -0.47), turn=(-90, -80, 0),
                view=((-0.95, -1.9, -0.55), (0, 0, 0)), carry=((-0.6, -1, 0), (0, 0, 0)), above=0.4),
    closeups=[
        Closeup("the eye, from the front", at=(0, -.25, 0), size=.5, view=(0, -1, .3)),
        Closeup("from behind, as Banner sees it", at=(0, 0, 0), size=.72, view=(.45, 1, .3)),
        Closeup("the ring, and the foot of a rib", at=(-.2, -.2, -.13), size=.26, view=(-.8, -1, .45)),
        Closeup("the bottom", at=(0, 0, -.18), size=.72, view=(-.25, -.5, -1)),
        Closeup("the cap and the ribs, from above", at=(0, 0, .15), size=.42, view=(-.4, 1, 1.1)),
        Closeup("the end of the eye, and a rib", at=(.15, -.21, .02), size=.22, view=(.5, -1, .3)),
    ],
    notes=["The hold is the one of ABOVE_HAND with the hand 0.05 lower. With ABOVE_HAND itself nothing touches either, but in first person the ring hides two fingertips, so the dome seems to stand on them. View and Carry are those of ABOVE_HAND."],
    rounds=4,
)


def around(angle, r, z):
    """angle: degrees from the front (-Y), counterclockwise from above."""
    a = math.radians(angle - 90)
    return Vector((r * math.cos(a), r * math.sin(a), z))


def inside_of(p, polygon):
    odd = False
    for (ax, ay), (bx, by) in zip(polygon, polygon[1:] + polygon[:1]):
        if (ay > p[1]) != (by > p[1]) and p[0] < ax + (p[1] - ay) * (bx - ax) / (by - ay):
            odd = not odd
    return odd


def eye_outline():
    """The closed eye of incognito_dome in thicker lines, as one outline of (x, z), counterclockwise."""
    n, wide, line = 6, .100, []
    for i in range(n + 1):
        t = 2 * i / n - 1
        line.append(Vector((wide * t, EYE_AT + .043 - .062 * math.cos(t * math.pi / 2 * .92))))
    low, high = [], []
    for i, q in enumerate(line):
        d = (line[min(i + 1, n)] - line[max(i - 1, 0)]).normalized()
        up = Vector((-d.y, d.x)) * .0185
        low.append(q - up)
        high.append(q + up)
    parts = [[low[i], low[i + 1], high[i + 1], high[i]] for i in range(n)]
    for i, a, long in ((0, 54, .058), (1.5, 27, .066), (3, 0, .068), (4.5, -27, .066), (6, -54, .058)):
        q = line[int(i)].lerp(line[min(int(i) + 1, n)], i % 1)
        s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
        parts.append([q + Vector((x * c + z * s, z * c - x * s)) for x, z in ((-.0165, 0), (-.0155, -long), (.0155, -long), (.0165, 0))])
        if i in (0, 6):                                                 # fill the notch between the end of the line and its lash
            parts.append([q, high[i], parts[-1][3 if i else 0]])
    v, faces = weave(parts)                                             # melt the parts together
    keep = [f for f in faces if any(inside_of(center(v, f), p) for p in parts)]
    sides = {(f[i], f[(i + 1) % 3]) for f in keep for i in range(3)}
    after = {a: b for a, b in sides if (b, a) not in sides}
    walk = [min(after)]
    while after[walk[-1]] != walk[0]:
        walk.append(after[walk[-1]])
    assert len(walk) == len(after), "the eye is not one outline"
    ring = [v[i] for i in walk]
    while True:                                                         # leave out corners that are nearly straight or very close
        n = len(ring)
        ring = next((ring[:i] + ring[i + 1:] for i in range(n) if (ring[i] - ring[i - 1]).length < .006
                     or abs((ring[i] - ring[i - 1]).normalized().cross((ring[(i + 1) % n] - ring[i]).normalized())) < .03), ring)
        if len(ring) == n:
            return ring


def center(v, f):
    return sum((v[i] for i in f), Vector((0, 0))) / len(f)


def weave(polygons):
    """All corners and triangles of flat outlines that cross each other."""
    points, edges = [], []
    for poly in polygons:
        k = len(points)
        points += [Vector(p) for p in poly]
        edges += [(k + j, k + (j + 1) % len(poly)) for j in range(len(poly))]
    v, _, faces, *_ = delaunay_2d_cdt(points, edges, [], 0, 1e-5)
    return v, faces


def inset(ring, by):
    """The same outline, this much smaller on all sides."""
    out = []
    for p, q, r in zip(ring[-1:] + ring, ring, ring[1:] + ring[:1]):
        a, b = (q - p).normalized(), (r - q).normalized()
        a, b = Vector((-a.y, a.x)), Vector((-b.y, b.x))
        out.append(q + (a + b) * by / (1 + a.dot(b)))
    return out


def eye(out, deep, bevel):
    """The eye as one closed shell that follows the panels: out in front of them, and sunk in deep."""
    pieces = [[around(30 * g + a, *WALL[r + k]) for a, k in ((-15, 0), (15, 0), (15, 1), (-15, 1))]
              for g in (-1, 0, 1) for r in range(len(WALL) - 1)]
    outline = eye_outline()
    small = inset(outline, bevel)
    v, faces = weave([[(p.x, p.z) for p in piece] for piece in pieces] + [outline, small])
    spot, keep, high = {}, [], set()
    for f in faces:
        middle = center(v, f)
        if not inside_of(middle, outline):
            continue
        a, b, c, _ = next(p for p in pieces if inside_of(middle, [(q.x, q.z) for q in p]))
        n = (b - a).cross(c - a)
        for i in f:
            spot[i] = Vector((v[i].x, a.y - ((v[i].x - a.x) * n.x + (v[i].y - a.z) * n.z) / n.y, v[i].y))
        if inside_of(middle, small):
            high |= set(f)
        keep.append((f, inside_of(middle, small)))
    bm, to = bmesh.new(), Vector((0, -.94, .34))
    top = {i: bm.verts.new(p + to * (out if i in high else out - bevel * .8)) for i, p in spot.items()}
    for f, flat in keep:
        bm.faces.new([top[i] for i in f]).material_index = flat
    bm.normal_update()
    if sum(f.normal.dot(to) for f in bm.faces) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(1), verts=bm.verts, edges=bm.edges, delimit={"MATERIAL"})
    bm.verts.index_update()
    flat = [x.co.copy() for x in bm.verts]
    tops, colors = [tuple(x.index for x in f.verts) for f in bm.faces], ["Cream Light" if f.material_index else "Cream" for f in bm.faces]
    bm.free()
    sides = {(f[i], f[(i + 1) % len(f)]) for f in tops for i in range(len(f))}
    rim = {a: b for a, b in sides if (b, a) not in sides}
    back = {i: len(flat) + k for k, i in enumerate(rim)}
    walls = [(b, a, back[a], back[b]) for a, b in rim.items()]
    points = flat + [flat[i] - to * (out + deep) for i in rim]
    # the hidden back: triangles between the corners of the rim
    corner = [Vector((points[back[i]].x, points[back[i]].z)) for i in rim]
    order = {i: k for k, i in enumerate(rim)}
    v, _, faces, *_ = delaunay_2d_cdt(corner, [(order[a], order[b]) for a, b in rim.items()], [], 0, 1e-7)
    walk = [next(iter(rim))]
    while rim[walk[-1]] != walk[0]:
        walk.append(rim[walk[-1]])
    loop = [corner[order[i]] for i in walk]
    ids = list(back.values())
    backs = [tuple(ids[k] for k in reversed(f)) for f in faces if inside_of(center(v, f), loop)]
    return raw(points, tops + walls + backs, colors + ["Cream Dark"] * (len(walls) + len(backs)))

def rib(angle, wide, narrow, out, deep):
    """A bar with slanted sides along a corner between two gores, from the ring into the cap."""
    path = [Vector((r, z)) for r, z in WALL[:-1] + [(.066, .160)]]
    side = around(angle + 90, 1, 0)
    v, f, c = [], [], []
    for i, p in enumerate(path):
        d = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        n = Vector((d.y, -d.x))
        for w, h in ((-wide, -deep), (wide, -deep), (narrow, out), (-narrow, out)):
            q = p + n * h
            v.append(around(angle, q.x, q.y) + side * w / 2)
    for i in range(len(path) - 1):
        for k in range(4):
            f.append((4 * i + k, 4 * i + (k + 1) % 4, 4 * i + 4 + (k + 1) % 4, 4 * i + 4 + k))
            c.append("Banner" if k == 2 else "Banner Dark")
    f += [(3, 2, 1, 0), tuple(len(v) - 4 + k for k in range(4))]
    return raw(v, f, c + ["Banner Dark"] * 2)


def build(m):
    body = m.part()
    # 1. the dome with its hollow bottom
    dome = lathe([(0, -.130), (.250, -.172)] + WALL + [(0, .162)], GORES, colors=["Wine Dark"] * 2 + ["Wine"] * 4 + ["Wine Dark"])
    gore = lambda p: round(math.degrees(math.atan2(p.x, -p.y)) / (360 / GORES)) % 2
    dome.paint("Wine Light", lambda p, n: -.160 < p.z < .155 and p.xy.length > .1 and n.z > -.6 and not gore(p))
    body.add(dome)
    # 2. the ring
    b, high, low, hole = .012, -.148, -.2, .236
    body.add(lathe([(hole, low + b), (hole + b, low), (RING - b, low), (RING, low + b), (RING, high - b), (RING - b, high), (hole, high)],
                   GORES, ring=True, colors=["Gunmetal Light", "Gunmetal", "Gunmetal Light", "Gunmetal", "Gunmetal Light", "Gunmetal", "Gunmetal"]))
    # 3. the ribs, each in a foot on the ring
    for a in RIBS:
        body.add(rib(a, .036, .022, .018, .014))
        foot = box((.064, .06, .052), color="Gunmetal", taper=(.72, 1))
        foot.paint("Gunmetal Light", "top")
        body.add(foot.move(0, -.271, -.134).rotate(z=a))
    # 4. the cap with its button
    body.add(lathe([(.092, .135), (.092, .177), (.080, .189), (.044, .189), (.037, .2)], GORES,
                   colors=["Banner", "Banner", "Banner", "Banner Dark"]))
    # 5. the eye
    body.add(eye(.018, .014, .005))
    # 6. below: six spokes and a hub, as in an umbrella
    for a in range(0, 360, 60):
        body.add(prism([(-.022, .020), (.022, .020), (0, -.018)], .20, color="Gunmetal").rotate(x=9.5).move(0, -.145, -.152).rotate(z=a))
    body.add(lathe([(.032, -.180), (.048, -.168), (.048, -.12)], 8, colors=["Banner Dark", "Banner"]))

if __name__ == "__main__":
    run(MODEL, build)
