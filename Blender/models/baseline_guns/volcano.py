"""Volcano skin: the cartoony baseline guns made of basalt, obsidian and lava.

The base gun is built first and recolored. Its black slots and vents turn into glowing lava, and volcanic parts are added on top.
Everything here is in final centimeters (after the cartoon stretching), except where it says "base": A(f) and T(f, h) convert base points.
Lava is always in a Glow mesh (orange) or a Glow_Core mesh (yellow), named after the part it belongs to."""
import math
import random
from contextlib import contextmanager
from mathutils import Vector
import shapes
from shapes import *
from dragon import A, T, curve, sweep

BASALT, DARK, ASH, OBSIDIAN, SCORCH, COAL, CLOUD = "#433b3e", "#2c2629", "#85797a", "#30264a", "#6e2f24", "#1d191b", "#b5adab"
LAVA, CORE, EMBER = "#ff6a14", "#ffd23f", "#b5330f"
shapes.FLAT = shapes.FLAT + (LAVA, CORE, EMBER)
BASE = {METAL: BASALT, POLY: DARK, STEEL: ASH, BOLT: ASH, RUBBER: COAL, WHITE: CORE, GLASS: LAVA, HOLE: LAVA}


def rock_tone(color, up, edge):
    color = shapes.SKIN.get(color, color)
    if color in shapes.FLAT:
        return color
    k = (0.27 if up > 0.4 else 0.14) if edge else (0.1 if up > 0.4 else -0.2 if up < -0.4 else 0)
    return "#" + "".join("%02x" % round(v + (255 - v) * k if k > 0 else v * (1 + k)) for v in (int(color[i:i + 2], 16) for i in (1, 3, 5)))


shapes.tone = rock_tone


def glow(part, core=False):
    """Name of the lava mesh that belongs to a part."""
    return ("Glow_Core" if core else "Glow") + ("" if part in ("Body", "Handle") else "_" + part)


def cut(f0, f1, h0=-99, h1=99, parts=("Body", "Handle")):
    """Remove base pieces that lie completely inside this box (base coordinates), with their lava."""
    a, b, c, d = A(f0), A(f1), T(0, h0), T(0, h1)
    names = set(parts) | {glow(p) for p in parts}
    shapes.PIECES[:] = [p for p in shapes.PIECES if p[3] not in names or not all(a <= v[1] <= b and c <= v[2] <= d for v in p[0])]


@contextmanager
def stretched():
    """Use base coordinates for the shapes inside."""
    shapes.RAW = False
    yield
    shapes.RAW = True


def width(w):
    """Real half width at base position f. w: base half width, or [(f, half width), ...]."""
    def at(f):
        if isinstance(w, (int, float)):
            q = w
        else:
            s = sorted(w)
            f_ = min(max(f, s[0][0]), s[-1][0])
            for (a, p), (b, r) in zip(s, s[1:]):
                if a <= f_ <= b:
                    q = p + (r - p) * (f_ - a) / (b - a)
                    break
        return q * shapes.WIDE * grow(f)
    return at


# --- rock --------------------------------------------------------------------------

def crust(w, outline, size=2.6, part="Body", sides=(-1, 1), seed=1, high=0.62, gap=0.32, warp=None, rim_=0.5):
    """Cracked rock plates with lava in the cracks, on the side of the gun. outline: convex corners in base coordinates.
    warp: turns outline coordinates into base coordinates, for curved magazines."""
    warp, at = warp or (lambda u, v: (u, v)), width(w)

    def spot(side, p, off):
        f, h = warp(*p)
        return (side * (at(f) + off), A(f), T(f, h))

    def slab(side, rings, paint, name):
        skin([[spot(side, p, off) for p in ring] for ring, off in rings], paint, name, lambda k, i: k == len(rings) - 2, placed=True)
    for side in sides:
        rnd = random.Random(seed * 7 + side)
        rim, small = [], inset(outline, rim_)
        for p, q in zip(small, small[1:] + small[:1]):
            rim += [tuple(Vector(p).lerp(Vector(q), i / 6)) for i in range(6)]
        slab(side, [(rim, -0.3), (rim, 0.24)], LAVA, glow(part))
        lo, hi = ([f(p[i] for p in outline) for i in (0, 1)] for f in (min, max))
        cols, rows = max(1, round((hi[0] - lo[0]) / size)), max(1, round((hi[1] - lo[1]) / (size * 0.85)))
        sites = [Vector((lo[0] + (hi[0] - lo[0]) * (i + (0.75 if j % 2 else 0.25) + rnd.uniform(-0.26, 0.26)) / cols,
                         lo[1] + (hi[1] - lo[1]) * (j + 0.5 + rnd.uniform(-0.28, 0.28)) / rows)) for j in range(-1, rows + 1) for i in range(-1, cols + 1)]
        for a in sites:
            cell = [Vector(p) for p in outline]
            for b in sites:
                if b is a:
                    continue
                n = (b - a).normalized()
                far = (b - a).length / 2 - gap / 2
                side_, out = [(p - a).dot(n) - far for p in cell], []
                for k, p in enumerate(cell):
                    q, s, t = cell[(k + 1) % len(cell)], side_[k], side_[(k + 1) % len(cell)]
                    if s <= 0:
                        out.append(p)
                    if s * t < 0:
                        out.append(p.lerp(q, s / (s - t)))
                cell = out
                if len(cell) < 3:
                    break
            cell = [p for k, p in enumerate(cell) if (p - cell[k - 1]).length > 0.12]
            if len(cell) < 3 or abs(sum(cell[k - 1].x * p.y - p.x * cell[k - 1].y for k, p in enumerate(cell))) / 2 < size * size * 0.13:
                continue
            mid = sum(cell, Vector((0, 0))) / len(cell)
            top, color = high * rnd.uniform(0.8, 1.25), rnd.choice((BASALT, BASALT, DARK, "#514748"))
            small = [mid + (p - mid) * 0.76 for p in cell]
            slab(side, [(cell, -0.2), (cell, top * 0.62), (small, top)], lambda k, i: EMBER if k == 0 else color, part)


def boulder(p, r, part="Body", color=BASALT, seed=1, flat=(1, 1, 1), rough=0.16, smooth=False):
    """Rock with 20 faces around (x, f, h). smooth: 80 faces, for clouds."""
    rnd, g = random.Random(seed), (1 + 5 ** 0.5) / 2
    turn = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))).normalized().to_track_quat("Z", "Y")
    pts = [turn @ Vector(v).normalized() for v in ((-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1))]
    faces = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
             (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    if smooth:
        mids, small = {}, []
        for a, b, c in faces:
            m = []
            for q in ((a, b), (b, c), (c, a)):
                q = tuple(sorted(q))
                if q not in mids:
                    mids[q] = len(pts)
                    pts.append((pts[q[0]] + pts[q[1]]).normalized())
                m.append(mids[q])
            small += [(a, m[0], m[2]), (m[0], b, m[1]), (m[2], m[1], c), tuple(m)]
        faces = small
    verts = [tuple(p[i] + v[i] * r * flat[i] * k for i in range(3)) for v, k in ((v, 1 + rnd.uniform(-rough, rough)) for v in pts)]
    colors = []
    for n, f in enumerate(faces):
        up = sum((pts[i] for i in f), Vector()).normalized().z
        colors.append(rock_tone(color, up, n % 4 == 0 and not smooth))
    shapes.PIECES.append((verts, faces, colors, part))


def rubble(spots, part="Body", seed=3, colors=(BASALT, DARK, ASH)):
    """Rocks from (x, f, h, radius), on both sides when x is not 0."""
    for n, (x, f, h, r) in enumerate(spots):
        for s in ((-1, 1) if x else (1,)):
            boulder((s * x, f, h), r, part, colors[n % len(colors)], seed + n * 5 + s)


def pillar(x, f, h0, h1, r, part="Body", color=BASALT):
    """Six-sided basalt column."""
    ring = lambda h, k: [(x + r * k * math.sin(a), f + r * k * math.cos(a), h) for a in (math.pi / 3 * i for i in range(6))]
    skin([ring(h0, 0.8), ring(h0 + 0.35, 1), ring(h1 - 0.35, 1), ring(h1, 0.8)], color, part, lambda k, i: k != 1, placed=True)


def causeway(f0, f1, top, low, r=1.75, part="Body", seed=5):
    """Stock of upright basalt columns with lava between them. top, low: heights as functions of 0 (front) to 1 (back)."""
    rnd, n = random.Random(seed), int(abs(f1 - f0) / (r * 1.75)) + 1
    for i in range(n):
        k = i / (n - 1)
        f = f0 + (f1 - f0) * k
        for x in ((-0.87 * r, 0.87 * r) if i % 2 == 0 else (0,)):
            wide = 1.0 if i % 2 == 0 else 1.15
            pillar(x, f, low(k) + rnd.uniform(-0.9, 0.9), top(k) + rnd.uniform(-0.6, 0.6), r * 0.93 * wide, part, rnd.choice((BASALT, DARK, "#514748")))
    a, b = (f0, 0.0), (f1, 1.0)
    prism([(f, top(k) - 1.3) for f, k in (a, b)] + [(f, low(k) + 1.5) for f, k in (b, a)], r * 0.83, LAVA, glow(part), 0.1)


def shard(p, q, r, part="Body", color=OBSIDIAN, seed=1, n=6, base=0.7):
    """Obsidian crystal from p to its point q."""
    rnd, p, q = random.Random(seed), Vector(p), Vector(q)
    d = (q - p).normalized()
    u = d.cross(Vector((0, 0, 1)) if abs(d.z) < 0.9 else Vector((0, 1, 0))).normalized()
    v, long = d.cross(u), (q - p).length
    jag = [rnd.uniform(0.82, 1.15) for _ in range(n)]
    ring = lambda t, k: [tuple(p + d * long * t + (u * math.cos(a) + v * math.sin(a)) * r * k * jag[i]) for i, a in ((i, 2 * math.pi * (i + 0.5) / n) for i in range(n))]
    skin([ring(0, base), ring(0.3, 1), ring(rnd.uniform(0.6, 0.72), 0.86), ring(1, 0.06)], lambda k, i: color if (i + k) % 3 else "#463a68", part, lambda k, i: i % 3 == 1, placed=True)


# --- lava --------------------------------------------------------------------------

def drip(x, f, h, long, r=0.42, part="Body", core=False, lean=0.0):
    """Drop of lava running down from (x, f, h)."""
    sweep([Vector((x, f, h + 0.3, r * 1.1)), Vector((x + lean * 0.4, f, h - long * 0.45, r * 0.72)), Vector((x + lean, f, h - long * 0.82, r * 1.15)), Vector((x + lean, f, h - long, r * 0.35))],
          CORE if core else LAVA, glow(part, core), 6)


def drips(f0, f1, x, h, long=(0.8, 3.0), part="Body", seed=2, step=1.35, r=0.42, sides=(-1, 1), skip=None):
    """Row of drops along the gun. skip: (from, to, side) stays free."""
    rnd, f, i = random.Random(seed), f0, 0
    while f <= f1:
        for s in sides:
            if not (skip and s == skip[2] and skip[0] < f < skip[1]):
                drip(s * x, f + rnd.uniform(-0.25, 0.25), h, rnd.uniform(*long), r * rnd.uniform(0.85, 1.2), part, i % 4 == 2)
            i += 1
        f += step


def flow(f0, f1, w, low, top, long=(0.8, 3.2), part="Body", seed=2, skip=None, round_=1.2, rocks=True):
    """Lava poured over the top, dripping down both sides (base coordinates)."""
    x, a, b = w * shapes.WIDE + 0.16, T(0, low), T(0, top) + 0.34
    loft([(A(f0), x * 0.9, a, b - 0.15, round_), (A(f0) + 1.2, x, a - 0.1, b, round_), (A(f1) - 1.2, x, a - 0.1, b, round_), (A(f1), x * 0.9, a, b - 0.15, round_)], LAVA, glow(part), 0.3, 3)
    drips(A(f0) + 0.8, A(f1) - 0.6, x - 0.12, a + 0.1, long, part, seed, skip=skip)
    rnd = random.Random(seed)
    for i in range(int((f1 - f0) / 2.2) if rocks else 0):
        boulder((x * rnd.uniform(0.1, 0.55) * (1 if i % 2 else -1), A(f0) + 1.4 + i * 2.2 + rnd.uniform(-0.4, 0.4), b - 0.05), rnd.uniform(0.75, 1.15), part, BASALT if i % 3 else DARK, seed + i, (1, 1.15, 0.42))


def round_piece(o, axis, steps, color, part, n=14, ragged=None, closed=False, oval=(1, 1)):
    """Turned shape around an axis ("f": forward, "h": up) from (distance, radius) steps. closed: a ring with a hole."""
    u, v, d = (Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0, 1, 0))) if axis == "f" else (Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1)))
    turn = [2 * math.pi * (j + 0.5) / n for j in range(n)]
    ragged = ragged or [1] * n
    rings = [[tuple(Vector(o) + d * t + (u * math.cos(a) * oval[0] + v * math.sin(a) * oval[1]) * r * ragged[j]) for j, a in enumerate(turn)] for t, r in steps]
    if not closed:
        skin(rings, color, part, lambda k, i: False, placed=True)
        return
    m, verts, faces = len(steps), [p for ring in rings for p in ring], []
    for k in range(m):
        faces += [(k * n + i, k * n + (i + 1) % n, (k + 1) % m * n + (i + 1) % n, (k + 1) % m * n + i) for i in range(n)]
    shapes.PIECES.append((verts, faces, [color] * len(faces), part))


def volcano(o, long, r0, r1, part="Body", axis="f", bore=1.0, streams=7, splash=5, seed=1, n=14, oval=(1, 1), free_top=False, reach=(0.12, 0.6), curve_=2.3):
    """Mountain with its crater at the far end, lava running down its slopes. bore: radius of the barrel in the crater, 0 for a full crater."""
    rnd, o = random.Random(seed), Vector(o)
    slope = lambda t: r1 + (r0 - r1) * (1 - min(t, 1)) ** curve_
    ragged = [(1.05 if j % 2 else 0.95) + rnd.uniform(-0.03, 0.03) for j in range(n)]
    steps = [(0, r0 * 0.78), (long * 0.05, r0)] + [(long * t, slope(t)) for t in (0.18, 0.4, 0.7, 0.94)] + [(long, r1 * 0.92), (long, r1 * 0.76), (long - 1.3, r1 * 0.7)]
    bands = (DARK, BASALT, BASALT, "#4f3a39", SCORCH, SCORCH, SCORCH, EMBER)
    round_piece(o, axis, steps, lambda k, i: bands[min(k, 7)] if i % 2 or k > 4 else (DARK if k < 3 else BASALT), part, n, ragged, oval=oval)
    # lava lake, with the barrel sticking out
    if bore:
        round_piece(o, axis, [(long - 1.6, r1 * 0.74), (long - 0.2, r1 * 0.76), (long - 0.05, r1 * 0.6), (long - 0.05, bore + 0.15), (long - 1.6, bore + 0.15)], CORE, glow(part, True), n, closed=True, oval=oval)
        lathe([(o.y + long - 2.2, bore + 0.3), (o.y + long + 0.3, bore + 0.3), (o.y + long + 0.45, bore + 0.15), (o.y + long + 0.45, bore), (o.y + long - 1.0, bore)], o.z, ASH, part, 12, x=o.x, bore=True)
    else:
        round_piece(o, axis, [(long - 1.6, r1 * 0.74), (long - 0.3, r1 * 0.76), (long + 0.1, r1 * 0.5)], CORE, glow(part, True), n, oval=oval)
    u, v, d = (Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0, 1, 0))) if axis == "f" else (Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1)))
    size = 0.24 + r1 * 0.09

    def spot(a, t, r):
        return o + d * long * t + (u * math.cos(a) * oval[0] + v * math.sin(a) * oval[1]) * r
    for i in range(streams):
        a = 2 * math.pi * (i + 0.5) / streams + rnd.uniform(-0.18, 0.18)
        if free_top and abs(math.sin(a) - 1) < 0.2:
            continue
        end, bend = rnd.uniform(*reach), rnd.uniform(-0.16, 0.16)
        line = [Vector((*spot(a, 0.985, r1 * 0.72), size)), Vector((*spot(a, 1.0 + 0.12 / long, r1 * 0.95), size * 1.1)), Vector((*spot(a, 0.93, slope(0.93) + 0.06), size * 1.1))]
        for k in (0.3, 0.55, 0.8, 1.0):
            t = 0.93 + (end - 0.93) * k
            line.append(Vector((*spot(a + bend * k, t, slope(t) + 0.05), size * (0.95 if k < 1 else 1.3))))
        t = end - 0.7 / long
        line.append(Vector((*spot(a + bend, t, slope(t)), size * 0.4)))
        sweep(line, CORE if i % 3 == 1 else LAVA, glow(part, i % 3 == 1), 6)
    for i in range(splash):
        a = 2 * math.pi * (i + 0.25) / splash + rnd.uniform(-0.2, 0.2)
        if free_top and math.sin(a) > 0.75:
            continue
        up = rnd.uniform(1.4, 2.6) * (0.5 + r1 * 0.2)
        sweep(curve([(*spot(a, 1 - 0.5 / long, r1 * 0.66), 0.42), (*spot(a, 1 + up * 0.45 / long, r1 * 0.8), 0.5), (*spot(a + 0.1, 1 + up / long, r1 * 1.12), 0.05)], 2), LAVA if i % 2 else CORE, glow(part, i % 2 == 0), 5)


def magazine_warp(f, h, length, bend, lean):
    """Follows curved_magazine: (distance down, distance forward) to base coordinates."""
    line, p, a = [], Vector((f, h)), lean
    for i in range(13):
        d = Vector((math.sin(math.radians(a)), -math.cos(math.radians(a))))
        line.append((p.copy(), Vector((-d.y, d.x))))
        p += d * length / 12
        a += bend / 12

    def warp(u, v):
        t = min(max(u / length * 12, 0), 11.999)
        (p, s), (q, r) = line[int(t)], line[int(t) + 1]
        return tuple(p.lerp(q, t % 1) + s.lerp(r, t % 1) * v * (1 + 0.22 * t / 12))
    return warp


# --- the eight guns ------------------------------------------------------------------

def ak47():
    """Eruption: a volcano for a muzzle and a stock of basalt columns."""
    cut(-99, -11.5), cut(51.5, 99)
    volcano((0, 40.0, 0), 7.6, 5.3, 2.4, bore=1.05, seed=4)
    causeway(-13.2, -29.0, lambda k: 0.9 - 2.6 * k, lambda k: -5.0 - 10.5 * k)
    crust(1.55, [(-12, -3.8), (14, -3.8), (14, 0.15), (-12, 0.15)], sides=(1,), seed=2)
    crust(1.55, [(-12, -3.8), (-5.4, -3.8), (-5.4, 0.15), (-12, 0.15)], sides=(-1,), seed=3)
    crust(1.55, [(8.3, -3.8), (14, -3.8), (14, 0.15), (8.3, 0.15)], sides=(-1,), seed=5)
    flow(-11.6, 0.4, 1.48, 1.7, 3.05, (0.8, 2.6), seed=8)
    crust(1.25, [(3.0, -3.0), (17.6, -3.0), (17.6, 3.0), (3.0, 3.0)], 2.9, "Magazine", seed=6, warp=magazine_warp(10.0, -3.4, 19.5, 40, 5))
    drips(17.6, 23, 1.9, -4.1, (1.0, 2.2), seed=3, step=1.8)
    rubble([(2.4, 27.0, -1.8, 1.5), (2.2, 28.0, 0.6, 1.2), (1.6, 27.4, 3.4, 1.2), (0, 27.4, -4.0, 1.5)])


def m4_silenced():
    """Sleeping giant: the silencer is a whole mountain with ash clouds around its foot."""
    cut(-999, 999, parts=("Silencer",))
    volcano((0, 32.0, 0), 11.8, 5.9, 2.6, "Silencer", bore=1.1, streams=9, splash=0, seed=7, n=16, curve_=2.0)
    for i in range(9):
        a = 2 * math.pi * (i + 0.5) / 9
        boulder((4.45 * math.cos(a), 33.4 + 0.9 * (i % 2), 4.45 * math.sin(a)), 1.3 + 0.2 * (i % 3), "Silencer", CLOUD, 40 + i, rough=0.03, smooth=True)
    with stretched():
        lathe([(13.7, 2.4), (13.8, 2.57), (29.4, 2.24), (29.6, 2.1)], 0, LAVA, "Glow", 16)
    crust(1.55, [(-8.7, -1.1), (11.5, -1.1), (11.5, 2.2), (-8.7, 2.2)], 2.3, sides=(1,), seed=2)
    crust(1.55, [(-8.7, -1.1), (-4.9, -1.1), (-4.9, 2.2), (-8.7, 2.2)], 2.3, sides=(-1,), seed=3)
    crust(1.55, [(9.0, -1.1), (11.6, -1.1), (11.6, 2.2), (9.0, 2.2)], 2.3, sides=(-1,), seed=4)
    crust(1.75, [(-19.8, -1.7), (-32.0, -2.0), (-32.0, 1.4), (-19.8, 1.4)], 2.0, seed=5)
    drips(A(-31.6), A(-21), 1.5, T(-25, -2.4), (1.4, 4.4), seed=6, step=1.7)
    crust(1.18, [(4.6, -2.7), (14.2, -2.7), (14.2, 2.7), (4.6, 2.7)], 2.7, "Magazine", seed=9, warp=magazine_warp(8.5, -5.0, 15.5, 16, -1))


def mp5():
    """Lava lamp: glowing bubbles in the magazine and a stock of floating rocks."""
    cut(-99, -14), cut(-6, 6, 2.85, 3.6)
    volcano((0, 24.8, 0), 6.0, 4.3, 2.1, bore=0.9, seed=3, streams=7)
    # stock: boulders on a string of lava
    top = curve([(0, -13.5, 0.8, 1.7), (0, -20, 0.9, 1.5), (0, -27, 0.4, 1.5), (0, -31.2, -1.6, 1.5), (0, -32, -6, 1.5), (0, -31.2, -10.4, 1.3)], 3)
    low = curve([(0, -13.5, -1.4, 1.1), (0, -20, -3.6, 1.0), (0, -26, -6.8, 1.0), (0, -31.4, -9.6, 1.1)], 3)
    for line in (top, low):
        sweep(line, LAVA, "Glow", 8)
    for i, (f, h, r) in enumerate(((-16.6, 0.8, 2.6), (-20.8, 0.9, 2.35), (-25.0, 0.7, 2.5), (-29.4, -0.4, 2.8), (-31.8, -4.4, 2.5), (-31.8, -9.4, 3.0), (-18.0, -2.9, 1.7), (-22.6, -5.0, 1.75), (-27.0, -7.4, 1.8))):
        boulder((0, f, h), r, "Body", (BASALT, DARK, "#514748")[i % 3], 11 + i, (1.12, 1, 1), 0.12)
    flow(-6.4, 8.8, 1.55, 2.2, 3.2, (0.7, 2.6), seed=4, skip=(-0.6, 7.6, -1))
    crust(2.05, [(12.2, -3.2), (22.4, -3.2), (22.4, 1.1), (12.2, 1.1)], 2.6, seed=7)
    # lava lamp
    warp, at = magazine_warp(8.5, -3.2, 20.5, 17, 1), width(1.02)
    for s in (-1, 1):
        ring = [warp(u, v) for u, v in [(4.6 + i * 1.65, -1.35) for i in range(9)] + [(17.8 - i * 1.65, 1.35) for i in range(9)]]
        side = lambda off, pts: [(s * (at(f) + off), A(f), T(f, h)) for f, h in pts]
        skin([side(-0.3, ring), side(0.3, ring)], LAVA, "Glow_Magazine", lambda k, i: False, placed=True)
        for i, (u, v, r) in enumerate(((5.9, 0.3, 0.75), (7.7, -0.5, 1.05), (9.9, 0.5, 0.8), (11.9, -0.3, 1.25), (14.2, 0.55, 0.85), (16.3, -0.1, 1.45))):
            f, h = warp(u, v)
            boulder((s * (at(f) + 0.2), A(f), T(f, h)), r, "Glow_Core_Magazine", CORE, 60 + i, (0.5, 1, 1), 0.04)
        for v in (-1.75, 1.75):
            strip_ = [warp(3.9 + i * 1.85, v) for i in range(9)]
            sweep([Vector((s * (at(f) + 0.1), A(f), T(f, h), 0.5)) for f, h in strip_], ASH, "Magazine", 6)


def shotgun():
    """Twin peaks: a crater for the barrel and one for the magazine tube."""
    volcano((0, 39.6, 0), 6.6, 3.55, 2.7, bore=1.6, seed=5, streams=8, free_top=True)
    volcano((0, 34.8, -4.3), 6.6, 3.9, 2.0, bore=0.8, seed=9, streams=7, splash=4)
    crust(1.6, [(-3.6, -3.5), (13.0, -3.5), (13.0, 1.5), (-3.6, 1.5)], 2.8, sides=(1,), seed=2)
    crust(1.6, [(-3.6, -3.5), (13.0, -3.5), (13.0, -1.4), (-3.6, -1.4)], 1.5, sides=(-1,), seed=3)
    with stretched():
        loft([(25.4, 2.0, -4.9, -1.12, 1.1), (38.4, 2.0, -4.9, -1.12, 1.1)], LAVA, "Glow_Pump", 0.1, 3)
    for i in range(3):
        for s in (-1, 1):
            shard((s * 3.0, 27.4 - i * 3.1, -3.6), (s * 5.4, 23.4 - i * 3.1, -2.8), 0.95, "Pump", seed=i + 3)
    crust([(-17.6, 1.45), (-24, 1.62), (-36.6, 1.75)], [(-17.6, -7.0), (-35.8, -12.4), (-35.8, -2.8), (-17.6, -2.2)], 3.3, "Handle", seed=6)


def lmg():
    """Magma feed: the ammo box is a volcano that pumps a belt of lava into the gun."""
    cut(-999, 999, parts=("Magazine",)), cut(59, 99), cut(-34, -27, -5, -2)
    volcano((0, 41.8, 0), 9.2, 6.0, 2.9, bore=1.45, seed=2, streams=9, n=16)
    # ammo volcano
    M, o = "Magazine", (0.4, 10.6, -18.4)
    volcano(o, 10.4, 7.6, 3.2, M, "h", 0, 8, 0, 6, 16, (0.9, 1), reach=(0.1, 0.6), curve_=1.9)
    sweep(curve([(0.2, 10.4, -9.0, 2.5), (0.2, 10.4, -7.0, 1.5), (0.2, 10.4, -5.4, 1.45), (0.2, 10.4, -4.0, 1.9)], 2), CORE, "Glow_Core_Magazine", 10)
    rubble([(5.0, 6.6, -17.8, 1.6), (5.6, 13.4, -17.9, 1.5), (3.0, 16.4, -17.9, 1.5), (2.2, 4.4, -17.9, 1.3)], M, 21)
    box(6.8, 14.2, -5.9, -4.3, 2.9, DARK, M, 0.3)
    # lava belt with obsidian rounds
    belt = [(1.4, -8.6), (4.3, -5.8), (5.1, -2.6), (4.9, 0.0), (4.4, 2.0)]
    rings = [[(x + dx, f, h + dh) for dx, dh, f in ((-0.35, 0.2, 8.0), (0.35, -0.2, 8.0), (0.35, -0.2, 12.2), (-0.35, 0.2, 12.2))] for x, h in belt]
    skin(rings, LAVA, "Glow_Magazine", lambda k, i: False, placed=True)
    for i in range(6):
        t = 0.75 + i * 0.6
        (x, h), (y, g) = belt[int(t)], belt[min(int(t) + 1, 4)]
        x, h = x + (y - x) * (t % 1) + 0.35, h + (g - h) * (t % 1)
        rod((x, 6.9, h), (x, 11.4, h), 0.62, OBSIDIAN, M)
        rod((x, 11.2, h), (x, 13.7, h), 0.48, CORE, "Glow_Core_Magazine", 8, 0.12)
    crust(2.0, [(-13.8, -3.3), (4.0, -3.3), (4.0, 1.3), (-13.8, 1.3)], 2.8, sides=(1,), seed=3)
    crust(2.0, [(-13.8, -3.3), (5.4, -3.3), (5.4, -0.9), (-13.8, -0.9)], 1.7, sides=(-1,), seed=4)
    crust([(-21, 1.5), (-29, 1.65), (-36.8, 1.75)], [(-21.5, -3.2), (-29, -8.0), (-36, -9.8), (-36, 0.9), (-21.5, 0.8)], 3.3, seed=5)
    crust(2.24, [(22.4, -5.0), (35.8, -5.0), (35.8, -1.9), (22.4, -1.9)], 2.1, seed=8)
    flow(1.0, 16.0, 2.1, 3.5, 4.3, (0.7, 2.0), seed=6, round_=1.0, rocks=False)


def sniper():
    """Obsidian lance: black glass crystals around a glowing barrel."""
    cut(67, 99), cut(-99, -11.3), cut(-27, -8, -14.5, -9)
    h = 0
    with stretched():
        lathe([(21.4, 1.3), (21.6, 1.42), (68.6, 1.22), (68.8, 1.1)], 0, LAVA, "Glow", 14)
    for row, (f, r, long, n) in enumerate(((20.5, 2.0, 9.5, 6), (28.5, 2.0, 9.5, 6), (36.5, 2.1, 9.5, 6))):
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * (row % 2)) / n
            q = long * (1 if i % 2 else 0.78)
            shard((math.cos(a) * (r - 0.4), f, h + math.sin(a) * (r - 0.4)), (math.cos(a) * (r + 1.5), f + q, h + math.sin(a) * (r + 1.5)), 1.15, seed=row * 9 + i)
    # crown around the muzzle
    lathe([(42.0, 1.9), (42.3, 2.1), (48.2, 2.1), (48.5, 1.9), (48.5, 1.05), (47.0, 1.05)], 0, ASH, "Body", 12, bore=True)
    round_piece((0, 0, 0), "f", [(43.2, 2.0), (43.2, 2.5), (45.4, 2.5), (45.4, 2.0)], CORE, "Glow_Core", 12, closed=True)
    # stock: a fan of crystals
    for i, (p, q, r) in enumerate((((0, -9.5, -1.6), (0, -33.0, -0.6), 2.9), ((0, -11.0, -3.0), (0, -31.5, -9.4), 2.7), ((0, -12.0, -3.6), (0, -25.0, -14.0), 2.0),
                                   ((1.8, -10.5, -2.2), (3.4, -26.5, -4.6), 1.6), ((-1.8, -10.5, -2.2), (-3.4, -26.5, -4.6), 1.6), ((1.5, -11, -3.4), (2.6, -22.0, -9.6), 1.3), ((-1.5, -11, -3.4), (-2.6, -22.0, -9.6), 1.3))):
        shard(p, q, r, seed=30 + i)
    boulder((0, -12.6, -2.6), 3.3, "Glow", LAVA, 5, (0.95, 1, 1), 0.05)
    crust([(-12, 2.05), (14, 2.22), (15.6, 2.21)], [(-11, -4.3), (15.6, -4.1), (15.6, -0.9), (-11, -0.9)], 2.1, seed=4)
    # lava runs out of the scope
    s = T(0, 5.9)
    for i in range(7):
        a = math.radians(-90 + (i - 3) * 34)
        k = lambda f, q: (math.cos(a) * q, f, s + math.sin(a) * q)
        long = 4.6 if i % 2 else 2.8
        sweep([Vector((*k(A(25.6), 3.7), 0.4)), Vector((*k(A(25.8) + 0.1, 4.25), 0.45)), Vector((*k(A(23), 4.35), 0.45)), Vector((*k(A(20) - (long - 3), 4.2), 0.55)), Vector((*k(A(20) - (long - 2.4), 4.05), 0.2))],
              CORE if i % 3 == 1 else LAVA, glow("Body", i % 3 == 1), 6)


def pistol():
    """Hot vent: glowing slide and a chimney for a silencer."""
    cut(-999, 999, parts=("Silencer",))
    b = T(0, 0.4)
    volcano((0, 8.5, b), 13.6, 2.2, 1.75, "Silencer", bore=0.85, streams=9, splash=0, seed=5, free_top=True, reach=(0.2, 0.75), curve_=2.0)
    crust(1.3, [(-2.9, -0.7), (6.5, -0.7), (6.5, 1.45), (-2.9, 1.45)], 1.35, "Slide", (1,), 2, 0.4, 0.24, rim_=0.3)
    crust(1.3, [(-2.9, -0.7), (6.5, -0.7), (6.5, 0.4), (-2.9, 0.4)], 1.2, "Slide", (-1,), 3, 0.4, 0.24, rim_=0.3)
    with stretched():
        box(0.95, 4.35, 0.85, 2.12, (-1.5, 0.4), ASH, "Barrel", 0.05)
    low = T(0, -12.9)
    rubble([(1.4, A(-4.4), low + 0.5, 1.0), (1.5, A(-9.2), low + 0.5, 1.0), (0, A(-3.9), low + 0.4, 1.0), (0, A(-9.9), low + 0.4, 1.0)], "Magazine", 8)
    drips(A(-8), A(-5), 0.9, low + 0.2, (0.9, 1.8), "Magazine", 4, 1.5)


def desert_eagle():
    """Heavy caldera: the biggest crater of all, with obsidian spikes on the barrel."""
    B = "Barrel"
    b = T(0, 0.7)
    volcano((0, 11.2, b), 7.4, 3.45, 2.45, B, bore=1.2, seed=8, streams=7, free_top=True, n=16)
    for i in range(3):
        for s in (-1, 1):
            shard((s * 1.9, 8.6 - i * 2.7, 1.7), (s * 4.3, 5.2 - i * 2.7, 3.3), 0.95, B, seed=i * 2 + s)
    crust(1.46, [(-8.4, -2.7), (6.0, -3.2), (12.4, -3.1), (12.4, -1.3), (-8.4, -1.3)], 1.25, seed=3, high=0.45, gap=0.24, rim_=0.3)
    with stretched():
        box(1.3, 4.1, 1.25, 2.74, (-1.44, 0.3), ASH, "Barrel", 0.1)
    low = T(0, -14.1)
    rubble([(1.7, A(-5.2), low + 0.6, 1.2), (1.8, A(-10.0), low + 0.6, 1.2), (0, A(-4.6), low + 0.4, 1.2), (0, A(-10.6), low + 0.4, 1.2)], "Magazine", 14)
    drips(A(-9), A(-6), 1.0, low + 0.2, (1.0, 2.0), "Magazine", 4, 1.6)


DRESS = {"ak47": ak47, "m4_silenced": m4_silenced, "mp5": mp5, "shotgun": shotgun, "lmg": lmg, "sniper": sniper, "pistol": pistol, "desert_eagle": desert_eagle}
COLORS = {"sniper": {STEEL: "#463a68"}}


def dress(name, build):
    def volcanic():
        shapes.RAW = False
        shapes.SKIN = {**BASE, **COLORS.get(name, {})}
        build()
        # slots, vents and grooves are full of lava
        shapes.PIECES[:] = [(v, f, c, glow(part) if part != "Lens" and set(c) == {LAVA} else part) for v, f, c, part in shapes.PIECES]
        shapes.RAW = True
        DRESS[name]()
        shapes.RAW = False
    return volcanic
