"""Dragon skin: every cartoony baseline gun turned into its own dragon.

The base gun is built first and recolored, the stock, muzzle and sights are cut away, and dragon parts take their place.
Everything in this file is in final centimeters (after the cartoon stretching): A(f) and T(f, h) give the place of a base-gun point."""
import math
from mathutils import Vector
import shapes
from shapes import *

GREEN, DEEP, CREAM, GOLD, BONE, WEB, IRON, WOOD = (
    "#23916a", "#155446", "#ecd9a4", "#dea226", "#f2e8cf", "#d9482b", "#23292d", "#7a4526")
MAW, TONGUE, FIRE, CORE, SLIT, GEM = "#5a1420", "#e0566c", "#ff7a1a", "#ffd84a", "#0c0d0e", "#e8323c"
shapes.FLAT = shapes.FLAT + (MAW, TONGUE, FIRE, CORE, SLIT, GEM)
BASE = {METAL: DEEP, POLY: GREEN, STEEL: GOLD, BOLT: GOLD, RUBBER: IRON, WHITE: BONE}

A = along


def T(f, h):
    return height(f, h)


def dragon_tone(color, up, edge):
    color = shapes.SKIN.get(color, color)
    if color in shapes.FLAT:
        return color
    k = (0.3 if up > 0.4 else 0.13) if edge else (0.09 if up > 0.4 else -0.16 if up < -0.4 else 0)
    return "#" + "".join("%02x" % round(v + (255 - v) * k if k > 0 else v * (1 + k)) for v in (int(color[i:i + 2], 16) for i in (1, 3, 5)))


shapes.tone = dragon_tone


def cut(f0, f1, h0=-99, h1=99, parts=("Body", "Handle")):
    """Remove base pieces that lie completely inside this box (base-gun coordinates)."""
    a, b, c, d = A(f0), A(f1), T(0, h0), T(0, h1)
    shapes.PIECES[:] = [p for p in shapes.PIECES if p[3] not in parts or not all(a <= v[1] <= b and c <= v[2] <= d for v in p[0])]


# --- organic shapes ---------------------------------------------------------------

def curve(points, m=3):
    """Smooth line through (x, f, h, radius) points."""
    pts = [Vector(p) for p in points]
    pts = [pts[0] * 2 - pts[1]] + pts + [pts[-1] * 2 - pts[-2]]
    out = []
    for a, b, c, d in zip(pts, pts[1:], pts[2:], pts[3:]):
        for i in range(m):
            t = i / m
            out.append(b + (c - a) * (t / 2) + (a * 2 - b * 5 + c * 4 - d) * (t * t / 2) + (b * 3 - a - c * 3 + d) * (t ** 3 / 2))
    out.append(pts[-2])
    for i, p in enumerate(out):
        p[3] = max(p[3], 0.05)
    return out


def sweep(line, color=GREEN, part="Body", n=8, saw=0.0, belly=None, second=None, flat=1.0):
    """Tube along a line. saw: overlapping rings like armor. belly: color of the underside. flat: sideways stretch.
    Returns (point, direction, up) for every point, to place spines on."""
    frames, up = [], None
    for i, p in enumerate(line):
        t = (line[min(i + 1, len(line) - 1)].xyz - line[max(i - 1, 0)].xyz).normalized()
        if up is None:
            up = Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((0, 1, 0))
        up = (up - t * up.dot(t)).normalized()
        frames.append((p.xyz, t, up))

    def ring(i, k=1.0):
        p, t, u = frames[i]
        s, r = t.cross(u), line[i].w * k
        return [tuple(p + s * (r * flat * math.cos(a)) + u * (r * math.sin(a))) for a in (2 * math.pi * (j + 0.5) / n for j in range(n))]
    rings, tint = [], []
    for i in range(len(line) - 1):
        if saw:
            rings += [ring(i), ring(i + 1, 1 + saw)]
            tint += [second if second and i % 2 else color, DEEP if color == GREEN else color]
        else:
            rings.append(ring(i))
            tint.append(color)
    if not saw:
        rings.append(ring(len(line) - 1))
    under = [math.sin(2 * math.pi * (i + 1) / n) < -0.6 for i in range(n)]
    skin(rings, lambda k, i: belly if belly and under[i] else tint[min(k, len(tint) - 1)], part, lambda k, i: False, placed=True)
    return frames


def horn(points, color=GOLD, part="Body", n=6, saw=0.1, m=2):
    return sweep(curve(points, m), color, part, n, saw)


def fin(p, t, u, long, tall, color=WEB, part="Body", x=0.32):
    """Back spine standing on point p, leaning backwards. t: direction of the body, u: outwards."""
    t, u, p = Vector((t.y, t.z)), Vector((u.y, u.z)), Vector((p.y, p.z))
    pts = [p + t * long * 0.55 - u * 0.5, p + t * long * 0.2 + u * tall * 0.55, p - t * long * 0.6 + u * tall, p - t * long * 0.35 + u * tall * 0.35, p - t * long * 0.5 - u * 0.5]
    prism([tuple(q) for q in pts], x, color, part, 0.1)


def crest(f0, f1, h0, h1, n, tall, long=2.6, part="Body", color=WEB):
    """Row of spines on a straight back, smaller at the ends."""
    for i in range(n):
        k = (i + 0.5) / n
        size = 0.65 + 0.35 * math.sin(math.pi * k)
        fin(Vector((0, f0 + (f1 - f0) * k, h0 + (h1 - h0) * k)), Vector((0, 1, 0)), Vector((0, 0, 1)), long * size, tall * size, color, part)


def fan(root, tips, part="Body", color=WEB, bone=GREEN, r=0.45, thick=0.16, dip=0.8):
    """Webbed skin between spokes: wings, ears and frills."""
    root, tips = Vector(root), [Vector(t) for t in tips]
    rim = [tips[0]]
    for a, b in zip(tips, tips[1:]):
        rim += [root + ((a + b) / 2 - root) * dip, b]
    no = (tips[0] - root).cross(tips[-1] - root).normalized() * thick
    n = len(rim)
    verts = [tuple(root + no)] + [tuple(p + no * 0.6) for p in rim] + [tuple(root - no)] + [tuple(p - no * 0.6) for p in rim]
    faces, colors, m = [], [], n + 1
    for i in range(1, n):
        faces += [(0, i, i + 1), (m, m + i + 1, m + i), (i, m + i, m + i + 1, i + 1)]
        colors += [dragon_tone(color, 0.5 if i % 4 < 2 else 0, False)] * 2 + [dragon_tone(color, 0, True)]
    faces += [(0, m, m + 1, 1), (0, n, m + n, m)]
    colors += [dragon_tone(color, 0, True)] * 2
    shapes.PIECES.append((verts, faces, colors, part))
    for t in tips:
        d = t - root
        sweep([Vector((*root, r)), Vector((*(root + d * 0.55), r * 0.75)), Vector((*(root + d * 1.06), 0.08))], bone, part, 5)


def wing(side, root, k=1.0, part="Body", tilt=30, back=8):
    """Half-folded wing pointing backwards. root: (x, f, h)."""
    a, b = math.radians(tilt), math.radians(back)

    def at(u, v):
        return (side * (root[0] + k * (v * math.sin(a) + u * math.sin(b))), root[1] - k * u * math.cos(b), root[2] + k * v * math.cos(a))
    wrist = at(1.6, 5.4)
    fan(wrist, [at(10.6, 8.2), at(12.2, 4.4), at(9.8, 0.9), at(5.0, -1.0), at(0.4, -0.6)], part, r=0.45 * k + 0.08, thick=0.18)
    sweep(curve([(*at(0, -0.8), 1.0 * k), (*at(-0.6, 2.2), 0.95 * k), (*wrist, 0.8 * k)], 2), GREEN, part, 6)
    horn([(*wrist, 0.62 * k), (*at(0.4, 6.6), 0.5 * k), (*at(0.9, 8.0), 0.05)], GOLD, part, 5, 0)


def scales(side, x, f0, f1, h0, h1, size=1.5, part="Body", colors=(GREEN, GREEN, DEEP), high=0.34):
    """Raised scales on a side surface. x: half width there, or a function of f."""
    row, h = 0, h0 + size * 0.45
    while h <= h1 - size * 0.4:
        f, i = f0 + size * (0.6 if row % 2 else 1.15), 0
        while f <= f1 - size * 0.5:
            sx = x(f) if callable(x) else x
            a, b = size * 0.56, size * 0.5
            ring = [(f + a, h), (f, h + b), (f - a * 1.15, h), (f, h - b)]
            verts = [(side * (sx - 0.15), p, q) for p, q in ring] + [(side * (sx + high), f - a * 0.45, h)]
            c = colors[(i + row * 2) % len(colors)]
            shapes.PIECES.append((verts, [(3, 2, 1, 0), (0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)],
                                  [dragon_tone(c, 0, False), dragon_tone(c, 0.5, True), dragon_tone(c, 0, False), dragon_tone(c, -0.5, False), dragon_tone(c, 0, True)], part))
            f, i = f + size * 1.1, i + 1
        h, row = h + size * 0.5, row + 1


def scutes(points, x, thick=0.9, part="Body", color=CREAM):
    """Belly plates between (f, h) points."""
    for (a, b), (c, d) in zip(points, points[1:]):
        t = Vector((c - a, d - b))
        n = Vector((-t.y, t.x)).normalized() * thick / 2
        p, q = Vector((a, b)) + t * 0.04, Vector((a, b)) + t * 0.9
        prism([tuple(p + n), tuple(q + n * 1.35), tuple(q - n * 1.35), tuple(p - n)], x, color, part, 0.14)


# --- body parts -------------------------------------------------------------------

def spade(p, t, size, part="Body", color=WEB):
    """Tip of the tail."""
    t = Vector((t.y, t.z)).normalized()
    u, q = Vector((-t.y, t.x)), Vector((p.y, p.z))
    pts = [(-0.35, 0.18), (-0.5, 0.75), (0.25, 0.62), (1.35, 0), (0.25, -0.62), (-0.5, -0.75), (-0.35, -0.18)]
    prism([tuple(q + t * a * size + u * b * size) for a, b in pts], (p.x - 0.55, p.x + 0.55), color, part, 0.2)


def tail(points, part="Body", m=3, tip=2.6, tall=1.9, flat=1.0, skip=2, every=2, saw=0.09):
    line = curve(points, m)
    frames = sweep(line, GREEN, part, 8, saw, CREAM, None, flat)
    for i in range(skip, len(frames) - 2, every):
        p, t, u = frames[i]
        r = line[i].w
        fin(p + u * r * 0.95, -t, u, 1.1 + r * 0.6, tall * (0.45 + 0.2 * r), part=part)
    if tip:
        p, t, _ = frames[-1]
        spade(p, t, tip, part)


def leg(path, toes, claw, part="Body", r=0.62, spread=1.25, axis=(0, 1, 0)):
    """Leg with three toes. toes and claw: steps (x, f, h) from the paw. axis: direction in which the toes stand side by side."""
    sweep(curve(path, 2), GREEN, part, 7, 0.08)
    p, axis, toes, claw = Vector(path[-1][:3]), Vector(axis), Vector(toes), Vector(claw)
    for i in (-1, 0, 1):
        a = p + axis * i * spread * 0.6
        b = p + axis * i * spread + toes
        sweep([Vector((*a, r * 1.1)), Vector((*((a + b) / 2), r * 1.15)), Vector((*b, r))], GREEN, part, 6)
        horn([(*(b - toes * 0.12), r * 0.72), (*(b + claw * 0.5), r * 0.5), (*(b + claw), 0.05)], GOLD, part, 5, 0)


def grab(x, f, h, part="Body", up=(1.0, 3.5, 5.5), r=1.5):
    """Front paws on both sides holding the magazine at (f, h)."""
    for s in (-1, 1):
        leg([(s * (x - 0.4), f + up[1], h + up[2], r), (s * (x + up[0] + 0.5), f + up[1] * 0.45, h + up[2] * 0.55, r * 0.85), (s * (x + 0.7), f, h, r * 0.78)],
            (s * -0.15, 0.25, -1.9), (s * -0.7, 0.2, -1.5), part)


def flames(f0, f1, h, r, part="", angles=(-32, 2, 36)):
    """Fire along both sides of the barrel."""
    for s in (-1, 1):
        for i, a in enumerate(angles):
            long = (f1 - f0) * (1 - 0.16 * abs(i - 1))
            c, d = math.cos(math.radians(a)) * s, math.sin(math.radians(a))
            pts = [(c * r, f0, h + d * r, 0.85), (c * (r + 0.55), f0 + long * 0.35, h + d * (r + 0.7) + 0.15, 0.8), (c * (r + 0.35), f0 + long * 0.7, h + d * (r + 0.9) - 0.1, 0.45),
                   (c * (r + 0.75), f0 + long, h + d * (r + 1.1) + 0.3, 0.05)]
            sweep(curve(pts, 2), CORE if i == 1 else FIRE, ("Glow_Core" if i == 1 else "Glow") + part, 5)


def muzzle(f0, tip, h, r, part="Body", crown=GOLD):
    """Barrel with a gold crown."""
    lathe([(f0, r - 0.1), (f0 + 0.1, r), (tip - 0.5, r)], h, IRON, part, 12)
    lathe([(tip - 2.6, r - 0.1), (tip - 2.3, r + 0.35), (tip - 0.5, r + 0.6), (tip, r + 0.3), (tip, r * 0.66), (tip - 1.3, r * 0.66)], h, crown, part, 12, bore=True)


def rear_sight(f, h0, h, part="Body", ears=1.25):
    """Ring to look through, between two small horns."""
    hoop(f - 0.35, f + 0.35, 0.95, 0.5, h, GOLD, part, 10, c=0.1)
    box(f - 0.4, f + 0.4, h0 - 0.4, h - 0.65, 0.4, GOLD, part)
    for s in (-1, 1):
        horn([(s * ears * 0.8, f + 0.6, h0 - 0.3, 0.6), (s * ears * 1.15, f + 0.2, (h0 + h) / 2, 0.45), (s * ears * 1.1, f - 0.5, h + 0.45, 0.05)], GOLD, part, 5, 0)


def head(f0, h0, g, s=1.0, w=1.0, v=1.0, part="Body", jaw="Body", sight=None, eye=1.0, horns=1.0, ears=False, fire=True, glow="", angry=1.0, tongue=False, spikes=True, fangs=1.0):
    """Dragon head, about 11 * s long, around a barrel at height h0. g: how far the mouth is open above and below the barrel.
    sight: height of the nose horn, which is the front sight."""
    F = lambda f: f0 + f * s
    U = lambda h: h0 + g + h * v
    D = lambda h: h0 - g - h * v
    # skull, snout and lower jaw
    loft([(F(-0.6), 2.3 * w, D(1.1), U(2.6), 1.2), (F(1.4), 3.0 * w, D(1.9), U(3.5), 1.3), (F(3.3), 2.95 * w, D(1.7), U(3.6), 1.2)], GREEN, part, 0.3)
    box(F(3.1), F(3.55), D(0.5), U(0.5), 2.45 * w, MAW, part, 0.05)
    loft([(F(2.7), 2.88 * w, U(0), U(3.5), 1.0), (F(4.8), 2.7 * w, U(0.0), U(3.1), 0.95), (F(6.7), 2.2 * w, U(0.15), U(2.0), 0.7), (F(9.2), 2.1 * w, U(0.0), U(1.95), 0.7),
          (F(10.5), 1.8 * w, U(0.1), U(1.75), 0.65), (F(11), 1.35 * w, U(0.3), U(1.4), 0.5)], GREEN, part, 0.15)
    box(F(3.4), F(10.2), U(-0.12), U(0.4), 1.7 * w, MAW, part, 0.05)
    loft([(F(2.6), 2.75 * w, D(2.0), D(0), 0.9), (F(6), 2.3 * w, D(2.35), D(0.45), 0.8), (F(9), 1.9 * w, D(2.4), D(0.95), 0.7), (F(10.1), 1.4 * w, D(2.15), D(1.15), 0.5)], CREAM, jaw, 0.15)
    for i, (f, h) in enumerate(((9.4, 2.35), (7.2, 2.35), (5.0, 2.2))):
        horn([(0, F(f), D(h - 0.5), 0.5 * v), (0, F(f - 0.6), D(h + 0.5), 0.35 * v), (0, F(f - 1.4), D(h + 1.4 - 0.15 * i), 0.05)], GOLD, jaw, 5, 0)
    for k in (-1, 1):
        X = lambda x: k * x * w
        # teeth
        for f, x, long, r in ((5.0, 2.45, 1.0, 0.36), (6.4, 2.1, 0.9, 0.34), (7.7, 1.95, 1.0, 0.36), (9.4, 1.8, 1.9 * fangs, 0.5)):
            sweep([Vector((X(x), F(f), U(0.4), r * v ** 0.5)), Vector((X(x + 0.05), F(f), U(-0.3 * long), r * 0.8 * v ** 0.5)), Vector((X(x - 0.05), F(f - 0.25), U(-long), 0.05))], BONE, part, 5)
        for f, x, low, long, r in ((5.7, 2.1, 0.5, 0.9, 0.34), (7.1, 1.9, 0.7, 0.9, 0.34), (8.6, 1.65, 0.9, 1.7 * fangs, 0.45)):
            sweep([Vector((X(x), F(f), D(low + 0.35), r * v ** 0.5)), Vector((X(x), F(f), D(low - 0.3 * long), r * 0.8 * v ** 0.5)), Vector((X(x), F(f - 0.2), D(low - long), 0.05))], BONE, jaw, 5)
        # eye with slit, brow, nostril
        rod((X(1.5), F(4.3), U(1.75)), (X(2.78) + k * 0.18, F(4.3), U(1.75)), 1.12 * eye * min(s, v), CORE, "Glow_Core" + glow, 10)
        e, o = 0.78 * eye * v, 0.24 * eye * s
        prism([(F(4.4) - o, U(1.75)), (F(4.4), U(1.75) - e), (F(4.4) + o, U(1.75)), (F(4.4), U(1.75) + e)], tuple(sorted((X(2.4), X(2.78) + k * 0.27))), SLIT, part, 0.02)
        lift = 0.25 + 0.55 * (eye - 1) + 0.5 * (1 - angry)
        sweep(curve([(X(2.0), F(6.5), U(1.95 + lift), 0.32 * v), (X(2.75), F(5.0), U(2.55 + lift), 0.62 * v), (X(3.0), F(3.3), U(3.2 + lift * 0.8), 0.68 * v), (X(2.9), F(1.2), U(3.9), 0.2 * v)], 2), DEEP, part, 6)
        sweep([Vector((X(0.85), F(8.6), U(1.75), 0.3 * v)), Vector((X(1.0), F(9.7), U(1.95), 0.62 * v)), Vector((X(1.0), F(10.45), U(1.65), 0.4 * v))], GREEN, part, 6)
        rod((X(1.05), F(10.1), U(1.75)), (X(1.25), F(10.78), U(1.7)), 0.26 * v, SLIT, part, 6)
        scales(k, 2.98 * w, F(1.0), F(3.2), D(0.9), U(2.3), 1.15 * v ** 0.5, part, high=0.24)
        # horns, cheeks
        if horns:
            q = horns
            horn([(X(1.7), F(1.8), U(2.9), 1.0 * v), (X(2.3), F(1.8 - 2.6 * q), U(3.4 + 1.2 * q), 0.95 * v), (X(3.0), F(1.8 - 5.6 * q), U(3.2 + 2.0 * q), 0.66 * v), (X(3.1), F(1.8 - 8.4 * q), U(3.0 + 3.6 * q), 0.05)], GOLD, part, 7, 0.1, 3)
        if ears:
            fan((X(2.7), F(1.6), h0 + 0.6), [(X(4.6), F(-2.2), U(4.6)), (X(5.3), F(-4.6), U(2.0)), (X(5.0), F(-4.6), D(0.6)), (X(4.0), F(-2.6), D(2.8))], part, r=0.4 * v)
        elif spikes:
            for h, long in ((U(0.9), 1.0), (h0 - 0.2, 1.2), (D(1.0), 0.9)):
                horn([(X(2.4), F(1.6), h, 0.62 * v), (X(3.4), F(0), h + 0.1, 0.48 * v), (X(3.9), F(1.6 - 3.8 * long), h + 0.5 * v, 0.05)], BONE, part, 5, 0)
    if sight:
        horn([(0, F(9.0), U(1.4), 0.85 * v), (0, F(8.7), (U(1.6) + sight) / 2, 0.6 * v), (0, F(7.9), sight, 0.14)], GOLD, part, 6, 0.08)
    crest(F(6.3), F(0), U(2.3), U(3.5), 3, 1.0 * v, 2.0 * s, part)
    if tongue:
        sweep(curve([(0, F(3.6), D(0.2), 0.7), (0, F(7.5), D(0.5), 0.75), (0.2, F(10.8), D(1.0), 0.6), (0.5, F(12.6), D(0.3), 0.25)], 2), TONGUE, jaw, 6, flat=1.7)
    if fire:
        flames(F(3.3), F(3.3) + 6.6 * s, h0, g * 0.95, glow)


# --- the eight dragons ----------------------------------------------------------------

def ak47():
    """The classic: wings, big horns and a tail that curls into the stock."""
    cut(-99, -11.5), cut(30.9, 99)
    muzzle(24, 44.5, 0, 1.55)
    head(28, 0, 1.55, 1.08, 1.05, 0.98, sight=T(0, 5.6))
    for s in (-1, 1):
        wing(s, (3.0, 25.5, 0.6), 0.88)
        scales(s, 2.47, -11.4, 6.0 if s < 0 else 12.5, -4.7, -1.4 if s < 0 else 0.4)
    crest(9, -11, 3.7, 3.7, 6, 2.0, 3.0)
    tail([(0, -10.5, -0.8, 3.0), (0, -17, -0.8, 3.1), (0, -23.5, -2.2, 2.9), (0, -28, -6.5, 2.5), (0, -28, -12, 2.05), (0, -24, -15, 1.6), (0, -19.3, -13.6, 1.15), (0, -18.6, -10.6, 0.7)])
    grab(2.1, 10.6, -7.2)
    scutes([(13.5, -6.0), (14.0, -8.6), (14.9, -11.0), (16.2, -13.2), (17.8, -15.0)], 1.5, 1.1, "Magazine")


def m4_silenced():
    """Frilled dragon that breathes its own silencer."""
    cut(-99, -16.5), cut(31.3, 43.2)
    head(20.6, 0, 2.0, 1.0, 1.12, 0.95, sight=T(0, 5.6), ears=True, horns=0.85, fire=False)
    cut_rings = [A(f) for f in (47.5, 58.6)]
    for f in cut_rings:
        r = 1.8 * shapes.ROUND * grow(47 + (f - A(47)) / 0.62)
        lathe([(f, r - 0.2), (f + 0.1, r + 0.3), (f + 0.9, r + 0.3), (f + 1.0, r - 0.2)], 0, GOLD, "Silencer", 16)
    for i in range(7):
        a = 2 * math.pi * (i + 0.5) / 7
        p = lambda f, r, turn, w: (r * math.cos(a + turn), f, r * math.sin(a + turn), w)
        sweep(curve([p(32.6, 2.6, 0, 0.7), p(35.0, 2.9, 0.18, 0.85), p(38.2, 3.05, 0.42, 0.6), p(41.6 if i % 2 else 40.0, 3.45, 0.6, 0.05)], 2), FIRE if i % 2 else CORE, "Glow_Silencer" if i % 2 else "Glow_Core_Silencer", 5)
    scutes([(20.5 - i * 1.7, -3.75 + i * 0.05) for i in range(6)], 1.7, 1.2)
    for s in (-1, 1):
        scales(s, 2.47, -8.6, 11.4 if s > 0 else -2.4, -1.2 if s > 0 else 0.7, 2.7, 1.45)
    scales(-1, 2.47, 8.6, 11.9, -1.2, 2.7, 1.45)
    tail([(0, -12.5, 0, 2.7), (0, -18, 0.2, 3.1), (0, -24, -1.2, 2.9), (0, -27.8, -5.6, 2.45), (0, -27.4, -11, 2.0), (0, -23.2, -13.2, 1.55), (0, -19.6, -10.8, 1.15), (0, -20.8, -7.4, 0.7)], tip=2.2)
    grab(2.75, 9.4, -8.4, r=1.4)


def mp5():
    """Hatchling: big eyes, tiny horns, stubby wings and its tongue out."""
    cut(-99, -15.5), cut(23.9, 99)
    muzzle(22, 33.4, 0, 1.45)
    head(20.6, 0, 1.6, 0.98, 1.32, 1.02, sight=T(0, 5.1), eye=1.38, horns=0.5, angry=0.0, tongue=True, spikes=False)
    for s in (-1, 1):
        wing(s, (2.7, -2.4, 2.0), 0.62, tilt=38)
        horn([(s * 3.4, 22.2, 2.2, 0.9), (s * 5.0, 20.6, 3.0, 0.7), (s * 6.0, 18.4, 3.0, 0.05)], WEB, m=2, saw=0)
        scales(s, 2.5, -13.4, 0.2 if s < 0 else 8.4, 0.5, 2.5, 1.35)
    crest(7, -6, 3.9, 3.9, 4, 1.5, 2.8)
    crest(-13, -15, 3.9, 3.9, 1, 1.5, 2.8)
    tail([(0, -13, 0.5, 3.3), (0, -19, 0.3, 3.4), (0, -25, -1.4, 3.1), (0, -29.4, -5.6, 2.6), (0, -29.2, -11, 2.1), (0, -25.2, -14, 1.6), (0, -20.8, -13, 1.1), (0, -20, -10.6, 0.7)], tip=2.9)
    grab(2.4, 9.0, -8.2, r=1.35)
    scutes([(10.8, -10.4), (11.1, -12.5), (11.55, -14.5), (12.2, -16.4)], 1.2, 0.9, "Magazine")


def shotgun():
    """Roaring brute: both barrels between its jaws, tail wrapped around the stock."""
    cut(46, 99), cut(-3.6, -0.4, 2.65, 9)
    muzzle(33, 45, 0, 2.0)
    muzzle(33, 40.6, -4.3, 1.7, crown=IRON)
    head(30.6, -2.1, 4.35, 1.12, 1.15, 0.98, sight=7.4, fire=False, fangs=1.35, ears=True)
    flames(34.5, 42.0, -2.0, 2.2, angles=(-52, 2, 48))
    rear_sight(-2.0, 3.6, 7.3)
    crest(6.8, -0.6, 3.3, 3.3, 3, 1.7, 2.6)
    for s in (-1, 1):
        scales(s, 2.56, -4, 2.3 if s < 0 else 12.6, -4.2 if s < 0 else -2.0, -1.6 if s < 0 else 1.8, 1.6)
        for i in range(3):
            horn([(s * 3.2, 27 - i * 3.2, -3.6, 0.8), (s * 4.7, 25.8 - i * 3.2, -3.2, 0.6), (s * 5.2, 23.6 - i * 3.2, -2.6, 0.05)], GOLD, "Pump", 5, 0)
    # tail around the stock
    line = []
    for i in range(19):
        k = i / 18
        a, f = math.radians(80) - k * 2.28 * 2 * math.pi, -6.5 - 18.5 * k
        mid, tall, wide = -1.6 - 7.0 * k, 3.6 + 2.5 * k, 2.6 + 0.9 * k
        line.append((math.cos(a) * (wide + 0.5), f, mid + math.sin(a) * (tall + 0.4), 1.9 - 1.2 * k))
    line = curve(line, 2)
    frames = sweep(line, GREEN, "Handle", 8, 0.08)
    spade(frames[-1][0], Vector((0, -1, -0.25)), 2.6, "Handle")
    for i in range(3, len(line) - 4, 3):
        p = frames[i][0]
        out = Vector((p.x * 1.3, 0, p.z - (-1.6 - 7.0 * i / (len(line) - 1)))).normalized()
        horn([(*(p + out * line[i].w * 0.7), 0.55), (*(p + out * (line[i].w + 1.3) - Vector((0, 0.9, 0))), 0.05)], WEB, "Handle", 5, 0, 1)


def lmg():
    """Hoarder: sits on its treasure chest and shoots gold."""
    cut(42, 99), cut(20, 34, 2.6, 9), cut(20, 24, 0.5, 9)
    cut(-99, 99, parts=("Bipod",)), cut(-99, -14), cut(0, 30, -99, -4.5, ("Magazine",))
    muzzle(33, 50.5, 0, 2.0)
    head(34, 0, 2.0, 1.22, 1.22, 1.08, sight=T(0, 5.9), horns=1.0)
    for s in (-1, 1):
        wing(s, (4.2, 31.5, 1.2), 0.98, tilt=34)
        scales(s, 3.2, -14, 5 if s > 0 else -5.6, -4.4, 1.9, 1.9)
        leg([(s * 2.9, 34.6, -2.6, 1.8), (s * 5.3, 30.8, -5.4, 1.5), (s * 5.2, 26, -7.0, 1.15)], (0, -2.3, -0.5), (0, -1.9, -0.9), "Bipod", 0.68, 1.3, (0.75, 0, 0))
    tail([(0, -12.6, -0.8, 3.7), (0, -19, -0.8, 3.7), (0, -25.5, -2.4, 3.4), (0, -30.2, -6.8, 2.9), (0, -30.2, -12.4, 2.35), (0, -26, -15.6, 1.8), (0, -21, -14.4, 1.25), (0, -20.2, -11.4, 0.75)], tip=3.0, tall=2.1)
    # treasure chest
    M, mid = "Magazine", 0.6
    loft([(5.0, 5.6, -15.6, -10.6, 0.5), (16.8, 5.6, -15.6, -10.6, 0.5)], WOOD, M, 0.2)
    loft([(4.7, 5.8, -10.2, -5.9, 3.0), (17.1, 5.8, -10.2, -5.9, 3.0)], WOOD, M, 0.25, 3)
    box(5.3, 16.5, -10.9, -9.9, 5.3, GOLD, M)
    for f in (5.6, 14.6):
        loft([(f, 5.95, -15.9, -10.8, 0.5), (f + 1.6, 5.95, -15.9, -10.8, 0.5)], GOLD, M, 0.15)
        loft([(f, 6.1, -10.0, -5.6, 3.1), (f + 1.6, 6.1, -10.0, -5.6, 3.1)], GOLD, M, 0.15, 3)
    for s in (-1, 1):
        prism([(9.4, -11.9), (12.4, -11.9), (12.6, -9.6), (12.0, -8.4), (9.8, -8.4), (9.2, -9.6)], tuple(sorted((s * 5.3, s * 6.2))), GOLD, M, 0.15)
        prism([(10.9, -11.3), (11.8, -10.2), (10.9, -9.1), (10.0, -10.2)], tuple(sorted((s * 5.9, s * 6.5))), GEM, M, 0.02)
        for i, (f, h) in enumerate(((7.7, -10.2), (8.6, -10.6), (13.6, -10.3))):
            rod((s * 5.2, f, h), (s * (5.95 + 0.1 * i), f, h - 0.2), 0.75, GOLD, M, 9)


def sniper():
    """Long wyrm: coiled around the barrel, with the scope as its dragon eye."""
    cut(67, 99), cut(-99, -11.3), cut(-27, -8, -14.5, -9), cut(-99, 99, parts=("Bipod",))
    muzzle(38, 53.6, 0, 1.75)
    head(39.6, 0, 1.75, 1.0, 0.98, 0.92, horns=1.05)
    for s in (-1, 1):
        sweep(curve([(s * 1.8, 49.4, 3.0, 0.32), (s * 4.0, 48.6, 3.4, 0.28), (s * 5.4, 45, 2.0, 0.22), (s * 5.6, 41, 3.0, 0.05)], 2), WEB, n=5)
        scales(s, lambda f: 3.3 * (1 + 0.155 * (f + 12) / 39.4), -10.5, 22, -5.2, -1.2, 1.7)
        leg([(s * 2.6, 20.5, -3.6, 1.4), (s * 4.3, 23.6, -5.4, 1.25), (s * 3.9, 27.6, -5.0, 0.95)], (0, 2.1, -0.3), (0, 1.7, -0.7), "Bipod", 0.58, 1.15, (0.75, 0, 0))
    # coils
    line = []
    for i in range(41):
        k = i / 40
        a = math.radians(-90) + k * 2.5 * 2 * math.pi
        r = 3.2 * min(1, 0.55 + 3 * k, 0.55 + 3 * (1 - k))
        line.append((math.cos(a) * r, 24.5 + 16 * k, math.sin(a) * r * 1.02 - 0.2, 1.15 + 0.45 * k))
    sweep([Vector(p) for p in line], GREEN, n=8, saw=0.07, second=DEEP)
    # the tail runs back into the grip
    tail([(0, -9.5, -2.4, 2.5), (0, -16, -1.8, 2.7), (0, -22.5, -2.0, 3.0), (0, -28.6, -3.8, 2.9), (0, -31.8, -8.6, 2.5), (0, -29.6, -13.6, 2.1), (0, -23.6, -15.2, 1.7), (0, -17, -14.2, 1.4), (0, -11.8, -12.4, 1.2)], tip=0, skip=5)
    # eye in the scope, claws as scope rings
    h, f = T(0, 5.9), A(24.7)
    for a, b, part, color in ((0.62, 2.5, "Lens", SLIT),):
        ring = lambda p, k: [(a * k * math.cos(t), p, h + b * k * math.sin(t)) for t in (2 * math.pi * i / 8 for i in range(8))]
        skin([ring(f - 0.3, 1), ring(f + 0.12, 1), ring(f + 0.2, 0.8)], color, part, lambda k, i: False, placed=True)
    for base in (-3.4, 8.6):
        for s in (-1, 1):
            horn([(s * 1.7, base, 3.6, 0.75), (s * 2.9, base, 5.6, 0.7), (s * 2.5, base, 8.4, 0.5), (s * 1.0, base, 9.9, 0.05)], GOLD, m=2, saw=0.06)
    for i in range(6):
        t = math.radians(30 + i * 24)
        horn([(3.3 * math.cos(t), A(22.4), h + 3.3 * math.sin(t), 0.6), (4.0 * math.cos(t), A(20.4), h + 4.0 * math.sin(t), 0.4), (4.5 * math.cos(t), A(17.4), h + 4.5 * math.sin(t), 0.05)], WEB, n=5, saw=0, m=2)


def pistol():
    """Young drake: the slide is its head, so it bites when it fires."""
    S = "Slide"
    cut(-9, 12, -3, 9, (S,))
    cut(7, 99, parts=(S,))
    b = T(0, 0.4)
    loft([(-8.4, 2.15, -1.25, 2.45, 0.6), (2.6, 2.3, -1.25, 2.55, 0.6)], GREEN, S, 0.2)
    prism([(-1.4, 0.7), (2.2, 0.7), (2.2, 2.62), (-1.4, 2.62)], (-2.36, 0.9), HOLE, S, 0.03)
    head(2.3, b, 1.12, 0.575, 0.9, 0.62, S, "Body", sight=4.6, ears=True, horns=0.72, fire=False, eye=1.15, glow="_Slide")
    tube(2.5, 6.5, 0.98, b, GOLD, "Barrel")
    box(-1.1, 1.9, 0.95, 2.74, (-2.45, 0.75), GOLD, "Barrel")
    rear_sight(-7.2, 2.6, 4.5, S, 1.15)
    crest(-2, -6.2, 2.4, 2.4, 3, 1.1, 1.8, S)
    for s in (-1, 1):
        scales(s, 2.2, -7.9, -1.6, -0.9, 1.7, 1.15, S, high=0.26)
        scales(s, 2.08, -7.4, 0.4, -3.2, -1.3, 1.1, high=0.24)
    scales(1, 2.24, -1.8, 2.0, -0.9, 1.7, 1.15, S, high=0.26)
    tail([(0, -7.6, -2.2, 1.35), (0, -9.8, -1.8, 1.05), (0, -11.8, -0.6, 0.7), (0, -12.6, 1.2, 0.4)], tip=1.5, tall=1.2, skip=2, saw=0.1)
    claw_foot(A(-10.3), A(-3.5) - 0.1, T(0, -12.5))
    # silencer: a blast of fire held by gold rings
    for f in (12.0, 19.8):
        r = 1.62 * shapes.ROUND * 1.1
        lathe([(f, r - 0.2), (f + 0.1, r + 0.28), (f + 0.8, r + 0.28), (f + 0.9, r - 0.2)], b, GOLD, "Silencer", 16)
    for i in range(6):
        a = 2 * math.pi * (i + 0.5) / 6
        p = lambda f, r, t, w: (r * math.cos(a + t), f, b + r * math.sin(a + t), w)
        sweep(curve([p(9.4, 1.7, 0, 0.5), p(11.4, 2.25, 0.2, 0.62), p(14.4, 2.3, 0.45, 0.45), p(18.6 if i % 2 else 16.8, 2.55, 0.7, 0.05)], 2), FIRE if i % 2 else CORE, "Glow_Silencer" if i % 2 else "Glow_Core_Silencer", 5)


def claw_foot(back, front, h, part="Magazine", x=1.5):
    """Gold claws under the magazine."""
    for s in (-1, 0, 1):
        horn([(s * x * 0.75, front - 1.2, h, 0.62), (s * x, front + 0.5, h - 0.1, 0.5), (s * x * 1.1, front + 1.7, h - 1.1, 0.05)], GOLD, part, 5, 0)
    horn([(0, back + 1.2, h, 0.62), (0, back - 0.4, h - 0.1, 0.5), (0, back - 1.4, h - 1.1, 0.05)], GOLD, part, 5, 0)


def desert_eagle():
    """Heavy drake: the whole barrel is its head, with small wings on the slide."""
    B, S = "Barrel", "Slide"
    cut(3, 99, parts=(B,)), cut(3.4, 99, parts=(S,)), cut(-9, -5, 2.0, 9, (S,))
    b = T(0, 0.7)
    muzzle(1.5, 17.4, b, 1.7, B)
    head(2.9, b, 1.62, 1.1, 1.02, 0.86, B, "Body", sight=6.7, horns=0.72, glow="", fangs=1.1)
    rear_sight(-7.4, 2.8, 6.6, S, 1.3)
    crest(-1.6, -6, 2.6, 2.6, 2, 1.3, 2.2, S)
    for s in (-1, 1):
        wing(s, (2.5, -2.6, 0.6), 0.5, S, 40)
        scales(s, lambda f: 2.36 * grow(f / 0.88 + 1.6), -8.6, 11.5, -4.2, -1.4, 1.5, high=0.3)
    claw_foot(A(-11.0), A(-4.3) - 0.1, T(0, -13.9), x=1.8)
    tail([(0, -8.2, -2.6, 1.6), (0, -11, -2.4, 1.25), (0, -13.4, -1.2, 0.85), (0, -14.4, 0.8, 0.45)], tip=1.9, tall=1.3, skip=2, saw=0.1)


DRESS = {"ak47": ak47, "m4_silenced": m4_silenced, "mp5": mp5, "shotgun": shotgun, "lmg": lmg, "sniper": sniper, "pistol": pistol, "desert_eagle": desert_eagle}
COLORS = {"shotgun": {RUBBER: GOLD, POLY: WOOD}, "sniper": {GLASS: CORE}}


def dress(name, build):
    def dragon():
        shapes.RAW = False
        shapes.SKIN = {**BASE, **COLORS.get(name, {})}
        build()
        shapes.RAW = True
        DRESS[name]()
        shapes.RAW = False
    return dragon
