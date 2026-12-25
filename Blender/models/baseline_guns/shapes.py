"""Shapes for realistic guns, in centimeters.

f = forward from the trigger, h = height above the bore, x = sideways (the right side is -x). Guns point at -Y."""
import math
import sys
import tempfile
from pathlib import Path
import bpy
from mathutils import Vector
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / ".claude/skills/roblox-blender/scripts"))
import rbx

# Everything is black, in slightly different tones so the shapes stay readable
METAL, POLY, STEEL, BOLT, HOLE, RUBBER, GLASS, WHITE = (
    "#1c1d20", "#151618", "#282a2e", "#565b63", "#060607", "#0f1011", "#27343d", "#c9ccd0")
FLAT = (HOLE, GLASS, WHITE)

PIECES = []     # (verts, faces, colors, part)
PAINTER = []    # used by storm.py: a function that paints a texture for the whole gun


# --- cartoon proportions: short, thick and flared at both ends ----------------------

TOON = "--realistic" not in sys.argv
WIDE, HIGH, ROUND = (1.6, 1.25, 1.35) if TOON else (1, 1, 1)    # sideways, up, radius of round parts
SHAPE = {}
RAW, SKIN = False, {}       # used by dragon.py: draw without stretching, and other colors


def look(butt, back, front, tip, reach=0.65, flare=0.4):
    """Set per gun. Between back and front the length stays, outside it gets shorter (reach) and thicker (flare)."""
    SHAPE.update(butt=butt, back=back, front=front, tip=tip, reach=reach, flare=flare)


def grow(f):
    s = SHAPE
    if not TOON:
        return 1
    return 1 + s["flare"] * max(0, (f - s["front"]) / (s["tip"] - s["front"])) + 0.3 * max(0, (s["back"] - f) / (s["back"] - s["butt"]))


def along(f):
    s = SHAPE
    if not TOON:
        return f
    return min(max(f, s["back"]), s["front"]) + max(0, f - s["front"]) * s["reach"] - max(0, s["back"] - f) * 0.76


def height(f, h):
    """Above the bore everything scales evenly, so the sights stay level."""
    if not TOON or h >= 0:
        return h * HIGH
    return (HIGH * max(h, -5) + 0.8 * min(h + 5, 0)) * (1 + (grow(f) - 1) * 0.6)


def girth(f):
    """Scale of round parts."""
    return 1 if RAW else ROUND * grow(f)


def place(p):
    x, f, h = p
    if RAW:
        return x, f, h
    return x * WIDE * grow(f), along(f), height(f, h)


def tone(color, up, edge):
    """Edges catch some light, most of all from above."""
    if color in FLAT:
        return color
    add = ((38 if TOON else 30) if up > 0.4 else 7 if up < -0.4 else (24 if TOON else 18)) if edge else (7 if up > 0.4 else -5 if up < -0.4 else 0)
    return "#" + "".join("%02x" % max(0, min(255, int(color[i:i + 2], 16) + add)) for i in (1, 3, 5))


def skin(rings, color, part, edges, inner=None, placed=False):
    """Solid through rings of 3D points. edges(k, i): is this face a bevel? inner: color of the last ring and cap (a bore)."""
    if not placed:
        rings = [[place(p) for p in ring] for ring in rings]
    n, m = len(rings[0]), len(rings)
    verts = [tuple(p) for ring in rings for p in ring]
    paint = color if callable(color) else lambda k, i: color
    faces, colors = [tuple(range(n)), tuple(range((m - 1) * n, m * n))], [tone(paint(0, 0), 0, False), inner or tone(paint(m - 2, 0), 0, False)]
    for k in range(m - 1):
        mid = sum((Vector(p) for p in rings[k] + rings[k + 1]), Vector()) / (2 * n)
        for i in range(n):
            j = (i + 1) % n
            a, b, c, d = (Vector(p) for p in (rings[k][i], rings[k][j], rings[k + 1][j], rings[k + 1][i]))
            no = (c - a).cross(d - b)
            no = no.normalized() if no.length > 1e-9 else Vector((0, 0, 1))
            if no.dot((a + b + c + d) / 4 - mid) < 0:
                no = -no
            faces.append((k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i))
            colors.append(inner if inner and k == m - 2 else tone(paint(k, i), no.z, edges(k, i)))
    PIECES.append((verts, faces, colors, part))


# --- flat shapes: a side outline with thickness --------------------------------

def inset(points, c):
    n = len(points)
    way = 1 if sum(points[i - 1][0] * points[i][1] - points[i][0] * points[i - 1][1] for i in range(n)) > 0 else -1
    out = []
    for i in range(n):
        p, q, r = (Vector(points[(i + k) % n]) for k in (-1, 0, 1))
        a, b = (q - p).normalized(), (r - q).normalized()
        na, nb = Vector((-a.y, a.x)) * way, Vector((-b.y, b.x)) * way
        out.append(tuple(q + (na + nb) * (c / max(0.35, 1 + na.dot(nb)))))
    return out


def soften(points, c):
    """Cut the outer corners of an outline, and find the largest bevel that still fits."""
    size = min(max(p[i] for p in points) - min(p[i] for p in points) for i in (0, 1))
    n, out = len(points), []
    way = 1 if sum(points[i - 1][0] * points[i][1] - points[i][0] * points[i - 1][1] for i in range(n)) > 0 else -1
    for i in range(n):
        p, q, r = (Vector(points[(i + k) % n]) for k in (-1, 0, 1))
        a, b = p - q, r - q
        if size < 1.6 or (q - p).cross(r - q) * way < 0.45 * a.length * b.length:
            out.append(tuple(q))
            continue
        t = min(0.9, a.length * 0.3, b.length * 0.3)
        out += [tuple(q + a.normalized() * t), tuple(q + b.normalized() * t)]
    c = min(c * 2.2, 0.8, size * 0.3)
    for _ in range(20):
        small = inset(out, c)
        if all((Vector(small[i]) - Vector(small[i - 1])).dot(Vector(out[i]) - Vector(out[i - 1])) > 0.2 * (Vector(out[i]) - Vector(out[i - 1])).length_squared
               for i in range(len(out))):
            break
        c *= 0.8
    return out, c


def prism(points, x, color=METAL, part="Body", c=0.15, seg=1):
    """Outline of (f, h) points. x: half width or (from, to). c: bevel, rounder with seg=2."""
    x0, x1 = (-x, x) if isinstance(x, (int, float)) else x
    if TOON and color not in FLAT:
        points, c = soften(points, c)
    d = min(c, (x1 - x0) * 0.4)
    steps = [(d * (1 - math.cos(a)), c * (1 - math.sin(a))) for a in (math.pi / 2 * i / seg for i in range(seg + 1))]
    outline = [(o, inset(points, i) if i > 1e-6 else points) for o, i in steps]
    rings = [[(x0 + o, f, h) for f, h in ring] for o, ring in outline] + [[(x1 - o, f, h) for f, h in ring] for o, ring in outline[::-1]]
    skin(rings, color, part, lambda k, i: k != seg)


def both(points, x0, x1, color=METAL, part="Body", c=0.08, seg=1):
    """The same plate on the left and the right."""
    for s in (-1, 1):
        prism(points, tuple(sorted((s * x0, s * x1))), color, part, c, seg)


def box(f0, f1, h0, h1, x, color=METAL, part="Body", c=0.1, seg=1):
    prism([(f0, h0), (f1, h0), (f1, h1), (f0, h1)], x, color, part, c, seg)


def slot(f0, f1, h, tall, x, color=HOLE, part="Body", lean=0.0):
    """Long hole with pointed-round ends."""
    t, e = tall / 2, min(tall * 0.35, (f1 - f0) / 3)
    pts = [(f0, h - t + e), (f0 + e, h - t), (f1 - e, h - t), (f1, h - t + e), (f1, h + t - e), (f1 - e, h + t), (f0 + e, h + t), (f0, h + t - e)]
    prism([(f + (v - h) * lean, v) for f, v in pts], x, color, part, 0.03)


def strip(path, thick, x, color=METAL, part="Body", c=0.1):
    """Bent bar following a line, such as a trigger guard."""
    thick *= 1.5 if TOON else 1
    left, right, pts = [], [], [Vector(p) for p in path]
    for i, p in enumerate(pts):
        a = (p - pts[i - 1]).normalized() if i else (pts[1] - p).normalized()
        b = (pts[i + 1] - p).normalized() if i < len(pts) - 1 else a
        m = Vector((-(a + b).y, (a + b).x)).normalized() * thick / 2 / max(0.5, math.sqrt((1 + a.dot(b)) / 2))
        left.append(tuple(p + m))
        right.append(tuple(p - m))
    prism(left + right[::-1], x, color, part, c)


# --- rounded shapes: cross-sections along the gun, or down a grip ----------------

def rounded(w, a, b, r, k, top):
    r = max(0.03, min(r, (b - a) / 2 - 0.02, w - 0.02, top - 0.02))
    corners = ((w - r, a + r, -90), (top - r, b - r, 0), (r - top, b - r, 90), (r - w, a + r, 180))
    return [(u + r * math.cos(math.radians(t + 90 * i / k)), v + r * math.sin(math.radians(t + 90 * i / k)))
            for u, v, t in corners for i in range(k + 1)]


def loft(stations, color=METAL, part="Body", c=0.2, k=2):
    """Rounded box through (f, half width, bottom, top, corner radius[, half width at the top])."""
    rows = [(*s, s[1]) if len(s) == 5 else s for s in stations]
    if TOON:
        rows = [(f, w, a, b, r * 1.4, t) for f, w, a, b, r, t in rows]
        c = min(c * 2, abs(rows[-1][0] - rows[0][0]) * 0.3, min(min(w, t, (b - a) / 2) for f, w, a, b, r, t in rows) * 0.4)

    def end(s, way):
        f, w, a, b, r, t = s
        return [(f, w - c, a + c, b - c, max(0.05, r - c), t - c), (f + way * c, w, a, b, r, t)]
    way = 1 if rows[-1][0] > rows[0][0] else -1
    rows = end(rows[0], way) + rows[1:-1] + end(rows[-1], -way)[::-1]
    rings = [[(u, f, v) for u, v in rounded(w, a, b, r, k, t)] for f, w, a, b, r, t in rows]
    skin(rings, color, part, lambda n, i: n in (0, len(rings) - 2) or i % (k + 1) < k)


def column(stations, color=POLY, part="Handle", r=0.7, c=0.25, k=2, lines=0, span=(0.25, 0.9), fat=0.32):
    """Grip from top to bottom through (h, back, front, half width). lines: ribs on both sides. fat: cartoon grips swell towards the bottom."""
    def section(h, a, b, w, e=0.0):
        return [(u, v, h) for u, v in rounded(w - e, a + e, b - e, max(0.05, r - e), k, w - e)]
    rows = list(stations)
    if TOON:
        r, c, lines = r * 1.35, c * 1.8, (lines + 1) // 2
        for i, (h, a, b, w) in enumerate(rows):
            t = (h - stations[0][0]) / (stations[-1][0] - stations[0][0])
            m, half = (a + b) / 2, (b - a) / 2 * (1 + fat * (0.3 + 0.7 * t))
            rows[i] = (h, m - half, m + half, w * (1 + fat * 0.4 * t))
    rib = 0.3 if TOON else 0.13
    first, last = rows[0], rows[-1]
    rings = [section(*first, c), section(first[0] - c, *first[1:])] + [section(*s) for s in rows[1:-1]]
    rings += [section(last[0] + c, *last[1:]), section(*last, c)]
    skin(rings, color, part, lambda n, i: n in (0, len(rings) - 2) or i % (k + 1) < k)
    for i in range(lines):
        h = first[0] + (last[0] - first[0]) * (span[0] + (span[1] - span[0]) * (i + 0.5) / lines)
        for s, t in zip(rows, rows[1:]):
            if t[0] <= h <= s[0]:
                q = (s[0] - h) / (s[0] - t[0])
                a, b, w = (s[n] + (t[n] - s[n]) * q for n in (1, 2, 3))
                box(a + r * 0.9, b - r * 0.9, h - rib, h + rib, w + 0.08, color, part, 0.07)
                break


def lathe(steps, h=0.0, color=STEEL, part="Body", n=12, x=0.0, bore=False, slant=0.0):
    """Round part along the bore from (f, radius) steps. bore: the last step is the bottom of a hole. slant: cuts the front at an angle."""
    rings = []
    for i, (f, r) in enumerate(steps):
        mx, mf, mh = place((x, f, h))
        r *= girth(f)
        rings.append([(mx + r * math.cos(a), mf + (slant * r * math.sin(a) if slant and i >= len(steps) - 4 else 0), mh + r * math.sin(a))
                      for a in (2 * math.pi * (j + 0.5) / n for j in range(n))])
    skin(rings, color, part, lambda k, i: steps[k][1] != steps[k + 1][1] and abs(steps[k][0] - steps[k + 1][0]) < 0.7,
         HOLE if bore else None, True)


def tube(f0, f1, r, h=0.0, color=STEEL, part="Body", n=12, bore=0.0, c=0.15, x=0.0):
    lathe([(f0, r - c), (f0 + c, r), (f1 - c, r), (f1, r - c)] + ([(f1, bore), (f1 - 1.2, bore)] if bore else []), h, color, part, n, x, bool(bore))


def hoop(f0, f1, r, hole, h, color=METAL, part="Body", n=14, x=0.0, c=0.12):
    """Ring you can look through."""
    steps = [(f0, hole), (f0, r - c), (f0 + c, r), (f1 - c, r), (f1, r - c), (f1, hole)]
    turn = [2 * math.pi * (j + 0.5) / n for j in range(n)]
    mx, _, mh = place((x, f0, h))
    k = 1 if RAW else ROUND
    verts = [(mx + q * k * math.cos(a), place((0, f, 0))[1], mh + q * k * math.sin(a)) for f, q in steps for a in turn]
    faces, colors, m = [], [], len(steps)
    for k in range(m):
        for i in range(n):
            faces.append((k * n + i, k * n + (i + 1) % n, (k + 1) % m * n + (i + 1) % n, (k + 1) % m * n + i))
            up = math.sin(2 * math.pi * (i + 1) / n) * (-1 if k == m - 1 else 1)
            colors.append(tone(color, up, k in (1, 3)))
    PIECES.append((verts, faces, colors, part))


def rod(p, q, r, color=STEEL, part="Body", n=8, tip=None):
    """Round bar between two (x, f, h) points. tip: radius at the far end."""
    thick = girth((p[1] + q[1]) / 2)
    r, tip = r * thick, None if tip is None else tip * thick
    p, q = Vector(place(p)), Vector(place(q))
    d = (q - p).normalized()
    u = d.cross(Vector((0, 0, 1)) if abs(d.z) < 0.9 else Vector((0, 1, 0))).normalized()
    v, c, t = d.cross(u), min(r * 0.3, 0.18), r if tip is None else tip
    rings = [[tuple(o + (u * math.cos(a) + v * math.sin(a)) * s) for a in (2 * math.pi * (i + 0.5) / n for i in range(n))]
             for o, s in ((p, r - c), (p + d * c, r), (q - d * min(c, t * 0.6), t), (q, t * 0.6))]
    skin(rings, color, part, lambda k, i: k != 1, placed=True)


# --- parts that every gun has ----------------------------------------------------

def pins(x, *points, r=0.3, color=STEEL, n=8):
    if TOON:
        points, r = points[::2] if len(points) > 2 else points, r * 1.4
    for f, h in points:
        rod((-x, f, h), (x, f, h), r, color, n=n)


def screw(x, f, h, r=0.45, part="Body"):
    """Slotted screw on both sides."""
    rod((-x, f, h), (x, f, h), r, STEEL, part, 10)
    prism([(f - r * 0.7, h - r * 0.45), (f - r * 0.45, h - r * 0.7), (f + r * 0.7, h + r * 0.45), (f + r * 0.45, h + r * 0.7)], x + 0.03, HOLE, part, 0.02)


def rail(f0, f1, h, x=1.0, color=METAL):
    """Picatinny rail."""
    prism([(f0, h - 0.2), (f1, h - 0.2), (f1, h + 0.4), (f0, h + 0.4)], x * 0.72, color, c=0.08)
    n = round((f1 - f0) / (2.4 if TOON else 1.2))
    w = (f1 - f0) / n
    for i in range(n):
        box(f0 + (i + 0.22) * w, f0 + (i + 0.8) * w, h + 0.2, h + 0.88, x, color, c=0.12)


def serrations(f0, f1, n, h0, h1, x, lean=0.0, color=HOLE, part="Slide"):
    n = (n + 1) // 2 if TOON else n
    w = (f1 - f0) / n
    for i in range(n):
        a = f0 + i * w
        prism([(a, h0), (a + w * 0.45, h0), (a + w * 0.45 + lean, h1), (a + lean, h1)], x, color, part, 0.03)


def trigger(f, h, long=3.2, x=0.36):
    """Curved trigger hanging from (f, h)."""
    strip([(f + 0.3, h + 0.6), (f - 0.1, h - long * 0.3), (f - 0.05, h - long * 0.62), (f + 0.6, h - long)], 0.55, x, STEEL, "Trigger", 0.12)


def port(f0, f1, h0, h1, x, lean=0.4):
    """Ejection port on the right with the bolt inside."""
    prism([(f0, h0), (f1, h0), (f1, h1), (f0 + lean, h1)], (-x - 0.05, -x + 0.7), HOLE, c=0.04)
    box(f0 + 0.5, f1 - 0.25, h0 + 0.22, h1 - 0.22, (-x - 0.13, -x + 0.5), BOLT, "Bolt", 0.08)
    box(f0 + 1.1, f0 + 1.5, h0 + 0.3, h1 - 0.3, (-x - 0.19, -x + 0.4), STEEL, "Bolt", 0.04)


def curved_magazine(f, h, depth, length, bend, x, lean=0.0, ribs=(-0.28, 0.05, 0.38), start=0.3, plate=0.9, cross=0, color=METAL):
    """bend: degrees it curves forward, lean: the angle it starts at. ribs: lines along it, cross: lines across it."""
    n, line, p, a = 12, [], Vector((f, h)), lean
    for i in range(n + 1):
        d = Vector((math.sin(math.radians(a)), -math.cos(math.radians(a))))
        line.append((p.copy(), Vector((-d.y, d.x)) * depth / 2, d))
        p += d * length / n
        a += bend / n
    if TOON:
        line, plate = [(p, s * (1 + 0.22 * i / n), d) for i, (p, s, d) in enumerate(line)], plate * 1.7
    prism([tuple(p + s) for p, s, _ in line] + [tuple(p - s) for p, s, _ in line[::-1]], x, color, "Magazine", 0.28, 2)
    low = line[int(n * start):-1]
    for k in ribs:
        strip([tuple(p + s * 2 * k) for p, s, _ in low], depth * 0.07, x + 0.1, color, "Magazine", 0.08)
    for i in range(cross):
        p, s, d = low[(i + 1) * len(low) // (cross + 1)]
        strip([tuple(p - s * 0.8), tuple(p + s * 0.8)], 0.35, x + 0.12, color, "Magazine", 0.08)
    p, s, d = line[-1]
    strip([tuple(p - s * 1.1), tuple(p + s * 1.12)], plate, x + 0.16, STEEL, "Magazine", 0.15)
    rod((0, f - depth * 0.34, h + 0.2), (0, f + depth * 0.34, h + 0.2), 0.42, BOLT, "Magazine", 8, 0.2)


# --- building and pictures ---------------------------------------------------------

def make(build, size, shift=(0, 0), hide=()):
    """Build one gun as Blender meshes, centered and standing on Z=0. Returns its depth and height in studs."""
    PIECES.clear()
    build()
    unwrap = PAINTER[0](build, size) if PAINTER else None
    PIECES[:] = [p for p in PIECES if p[3] not in hide]
    points = [v for piece in PIECES for v in piece[0]]
    lo, hi = ([f(v[i] for v in points) for i in range(3)] for f in (min, max))
    mid = (lo[1] + hi[1]) / 2
    for verts, faces, colors, part in PIECES:
        me = bpy.data.meshes.new(part)
        me.from_pydata([(x * size, -(f - mid) * size + shift[0], (h - lo[2]) * size + shift[1]) for x, f, h in verts], [], faces)
        o = bpy.data.objects.new(part, me)
        bpy.context.scene.collection.objects.link(o)
        ids = {}
        for color in dict.fromkeys(colors):
            rbx.paint(o, color, part)
            ids[color] = me.attributes["swatch"].data[0].value
        me.attributes["swatch"].data.foreach_set("value", [ids[c] for c in colors])
        if unwrap:
            unwrap(me, verts, faces, colors)
    print("MUZZLE %.2f studs in front of the center, bore %.2f above the bottom, trigger %.3f studs behind the center" % ((hi[1] - mid) * size, -lo[2] * size, mid * size))
    return (hi[1] - lo[1]) * size, (hi[2] - lo[2]) * size


def picture(columns, path, gap=0.4):
    """Guns side by side at the same scale, from the right and the left. columns: lists of (build, size, hidden parts)."""
    rbx.reset()
    y, wide_all = 0, []
    for column_ in columns:
        z, wide = 0, 0
        for build, size, hide in column_[::-1]:
            deep, high = make(build, size, (y, z), hide)
            z, wide = z + high + gap, max(wide, deep)
        wide_all.append(wide)
        y += wide + gap
    rbx._render_sheets = lambda parts, out: None
    rbx._check = lambda parts: True     # all guns joined together: only for the picture
    rbx.finish("picture", tempfile.mkdtemp())
    scene = bpy.context.scene
    scene.render.engine, scene.eevee.taa_render_samples = "BLENDER_EEVEE", 32
    scene.view_settings.view_transform = "Standard"
    world = scene.world = bpy.data.worlds.new("Sky")
    world.use_nodes = True
    next(n for n in world.node_tree.nodes if n.type == "BACKGROUND").inputs["Color"].default_value = (0.5, 0.54, 0.6, 1)
    cam = scene.camera = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN"))
    sun.data.energy = 4
    for o in (cam, sun):
        scene.collection.objects.link(o)
    lo, hi = rbx._bounds([o for o in scene.objects if o.type == "MESH"])
    cam.data.sensor_fit = "HORIZONTAL"
    cam.data.type, cam.data.ortho_scale = "ORTHO", (hi.y - lo.y) * 1.06
    scene.render.resolution_x = 1600
    scene.render.resolution_y = int(1600 * (hi.z - lo.z + 0.5) / ((hi.y - lo.y) * 1.06))
    for side, d in (("right", (-1, -0.16, 0.14)), ("left", (1, -0.16, 0.14))):
        d = Vector(d).normalized()
        cam.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        cam.location = (lo + hi) / 2 + d * 30
        sun.rotation_euler = (d + Vector((0, -0.5, 1.0))).to_track_quat("Z", "Y").to_euler()
        scene.render.filepath = str(path).replace("SIDE", side)
        bpy.ops.render.render(write_still=True)
