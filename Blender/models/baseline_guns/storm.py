"""Storm skin: the cartoony guns with exactly the same shape, painted from light purple (muzzle) to dark purple (stock) with lightning.

Every gun gets its own 1024x1024 texture with, from the bottom up: plain strips (gradient without lightning, and flat colors),
the side view and the top view in the normal color, and both again in a lighter color for edges and steel."""
import math
import random
import numpy as np
import shapes
from shapes import BOLT, GLASS, HOLE, PIECES, STEEL, WHITE, rbx

PX, PAD, ROW = 1024, 6, 16
FADE = [(0, "#d0b0ff"), (0.28, "#a262f5"), (0.58, "#5a1cb8"), (0.85, "#2c0c66"), (1, "#1c0645")]     # from the muzzle to the stock
AURA = [(0, "#6a1ff0"), (0.4, "#5a12d6"), (0.7, "#a54dff"), (1, "#9a45ff")]      # around the lightning: darker on light, lighter on dark
SPARK = "#fffaff"
FLATS = {HOLE: "#14062b", BOLT: "#bfa3f2", GLASS: "#7fe3ff", WHITE: "#ffffff"}
BASE, LIGHT = "#000001", "#000002"      # markers for the two gradient tones
SEEDS = {"lmg": 2}      # gun: other lightning
names, sheets = {}, []


def rgb(color):
    return np.array([int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)])


def ramp(stops, t):
    return np.stack([np.interp(t, [s for s, _ in stops], [rgb(c)[i] for _, c in stops]) for i in range(3)], axis=-1)


def tone(color, up, edge):
    return color if color in FLATS else LIGHT if edge or color == STEEL else BASE


# --- lightning --------------------------------------------------------------------

def zigzag(rng, p, q, wild, step):
    """Jagged line from p to q with sharp kinks."""
    p, q = np.array(p, float), np.array(q, float)
    long = np.linalg.norm(q - p)
    d = (q - p) / long
    side, n = np.array((-d[1], d[0])), max(3, round(long / step))
    way, out = rng.choice((-1, 1)), [p]
    for i in range(1, n):
        way = -way if rng.random() < 0.85 else way
        out.append(p + d * long * (i + rng.uniform(-0.28, 0.28)) / n + side * way * step * wild * rng.uniform(0.35, 1))
    return out + [q]


def strike(rng, p, q, w, wild=0.55, step=0.13, twigs=0.5, sharp=False):
    """Bolt with branches, as segments (from, to, half width, half width). It gets thinner towards the end. sharp: also starts in a point."""
    line = zigzag(rng, p, q, wild, step)
    n = len(line) - 1
    thick = [w * (1 - 0.7 * i / n) for i in range(n)] + [0.0]
    if sharp:
        thick[0] = 0.0
    out = [(line[i], line[i + 1], thick[i], thick[i + 1]) for i in range(n)]
    way = np.array(q, float) - np.array(p, float)
    turn = rng.choice((-1, 1))
    for i in range(1, n - 1):
        if rng.random() < twigs:
            turn, a = -turn, math.radians(rng.uniform(28, 50))
            c, s = math.cos(a), math.sin(a) * turn
            d = np.array((way[0] * c - way[1] * s, way[0] * s + way[1] * c)) * rng.uniform(0.22, 0.4) * (1 - 0.5 * i / n)
            if np.linalg.norm(d) > step * 0.8:
                out += strike(rng, line[i], line[i] + d, thick[i] * 0.6, wild, step * 0.7, 0)
    return out


def draw(bolts, wide, high, scale):
    """Three layers from 0 to 1: the white bolt, its outline and a soft glow. Point (0, 0) is the corner of the picture."""
    core, rim, glow = (np.zeros((high, wide)) for _ in range(3))
    for p, q, a, b in bolts:
        p, q, a, b = p * scale, q * scale, a * scale, b * scale
        m = 5.5 * max(a, b) + 4
        x0, x1 = (int(np.clip(v, 0, wide)) for v in (min(p[0], q[0]) - m, max(p[0], q[0]) + m))
        y0, y1 = (int(np.clip(v, 0, high)) for v in (min(p[1], q[1]) - m, max(p[1], q[1]) + m))
        if x0 >= x1 or y0 >= y1:
            continue
        y, x = np.mgrid[y0:y1, x0:x1] + 0.5
        d = q - p
        t = np.clip(((x - p[0]) * d[0] + (y - p[1]) * d[1]) / max(1e-9, d @ d), 0, 1)
        far, w = np.hypot(x - p[0] - t * d[0], y - p[1] - t * d[1]), a + (b - a) * t
        for layer, new in ((core, np.clip(w - far + 0.5, 0, 1)), (rim, np.clip(w * 1.5 + 1.6 - far, 0, 1)), (glow, np.exp(-(far / (w * 2.4 + 1.5)) ** 2))):
            np.maximum(layer[y0:y1, x0:x1], new, out=layer[y0:y1, x0:x1])
    return core, rim, glow


def colored(t, layers, light):
    """Gradient (t: 0 at the muzzle, 1 at the stock) with lightning on top."""
    core, rim, glow = (layer[..., None] for layer in layers)
    c = ramp(FADE, t)
    if light:
        c = c + (rgb("#d8b8ff") - c) * 0.3
    aura = ramp(AURA, t)
    c = c + (aura - c) * glow * 0.6
    c = c + (aura - c) * rim * 0.9
    return c + (rgb(SPARK) - c) * core


# --- one gun ----------------------------------------------------------------------

def outline(points, faces, f0, long, n=240):
    """Lowest and highest point of the gun along its length."""
    low, high = np.full(n + 1, np.inf), np.full(n + 1, -np.inf)
    for verts, faces_ in zip(points, faces):
        for face in faces_:
            for i, j in zip(face, face[1:] + face[:1]):
                (_, fa, ha), (_, fb, hb) = verts[i], verts[j]
                a, b = (fa - f0) / long * n, (fb - f0) / long * n
                for k in range(math.ceil(min(a, b)), math.floor(max(a, b)) + 1):
                    h = ha if a == b else ha + (hb - ha) * (k - a) / (b - a)
                    low[k], high[k] = min(low[k], h), max(high[k], h)
    return low, high


def paint(build, size):
    """Paint the texture of the gun in PIECES. Returns the function that lays its faces on that texture. All in studs."""
    points = [[(x * size, f * size, h * size) for x, f, h in p[0]] for p in PIECES]
    every = np.array([v for verts in points for v in verts])
    lo, hi = every.min(axis=0), every.max(axis=0)
    wide, long, high = hi - lo
    strips = ROW * (2 + len(FLATS))
    scale = min((PX - 2 * PAD) / long, (PX - strips - 8 * PAD - 4) / (2 * (wide + high)))
    side, top = math.ceil(high * scale) + 2 * PAD, math.ceil(wide * scale) + 2 * PAD

    name = names[build]
    rng = random.Random(name + str(SEEDS.get(name, "")))
    low, up = outline(points, [p[1] for p in PIECES], lo[1], long)
    flank, roof = [], []
    count = max(3, round(long / 0.52))
    w, lean = 0.014 if long < 2 else 0.019, rng.choice((-1, 1))
    for i in range(count):
        f = long * (i + 0.5 + rng.uniform(-0.18, 0.18)) / count
        k = min(240, round(f / long * 240))
        a, b = low[k] - lo[2], up[k] - lo[2]
        lean = -lean
        if b - a < 0.36:    # thin parts, such as a barrel: along instead of across
            r = 0.34 * long / count / 0.52
            flank += strike(rng, (f + r * 0.75, (a + b) / 2), (f - r * 0.75, (a + b) / 2), w * 0.8, 0.4, 0.12, 0.15, True)
            roof += strike(rng, (f + r * 0.6, wide / 2), (f - r * 0.6, wide / 2), w * 0.7, 0.35, 0.12, 0, True)
        else:
            tall = (b - a) * rng.uniform(0.85, 1.05)
            flank += strike(rng, (f, b + 0.03), (f + lean * tall * rng.uniform(0.25, 0.5), b - tall), w)
            roof += strike(rng, (f + rng.uniform(-0.03, 0.03), wide), (f, 0), w * 0.9, 0.5, 0.1, 0.35)
    part = "Handle" if long < 2 else "Magazine"      # one long bolt down the magazine, or the grip of a pistol
    ps = np.array([v for verts, p in zip(points, PIECES) if p[3] == part for v in verts] or [lo]) - lo
    b, a = ps[:, 2].max(), ps[:, 2].min()
    if b - a > 0.3:
        f1, f0 = (ps[abs(ps[:, 2] - h) < 0.12][:, 1].mean() for h in (b, a))
        flank += strike(rng, (f1, b), (f0, a + 0.04), w, 0.45, 0.13, 0.6, True)

    sheet, spark = np.zeros((PX, PX, 3)), np.zeros((PX, PX))
    along = 1 - np.clip((np.arange(PX) + 0.5 - PAD) / (long * scale), 0, 1)     # 0 at the muzzle
    none = [np.zeros((ROW, PX))] * 3
    start, y = {}, 0
    for key in (BASE, LIGHT):
        t = np.tile((np.arange(PX) + 0.5) / PX, (ROW, 1))
        sheet[y:y + ROW], start["strip", key] = colored(t, none, key == LIGHT), y + ROW / 2
        y += ROW
    for key, color in FLATS.items():
        sheet[y:y + ROW], start["strip", key] = rgb(color), y + ROW / 2
        y += ROW
    pictures = [(kind, tall, draw([(p + PAD / scale, q + PAD / scale, a, b) for p, q, a, b in bolts], PX, tall, scale))
                for kind, tall, bolts in (("side", side, flank), ("top", top, roof))]
    for key in (BASE, LIGHT):
        for kind, tall, layers in pictures:
            sheet[y:y + tall] = colored(np.tile(along, (tall, 1)), layers, key == LIGHT)
            spark[y:y + tall] = np.clip(layers[0] + layers[2] * 0.35, 0, 1)
            start[kind, key] = y + PAD
            y += tall
    page = len(sheets)
    sheets.append((sheet, spark))

    def unwrap(me, verts, faces, colors):
        verts = [np.array(v) * size - lo for v in verts]
        middle, uv = sum(verts) / len(verts), []
        for face, color in zip(faces, colors):
            ps = [verts[i] for i in face]
            c = sum(ps) / len(ps)
            no = np.abs(sum(np.cross(p - c, q - c) for p, q in zip(ps, ps[1:] + ps[:1])))
            if color in FLATS:
                a = [(0.5 + 0.004 * math.cos(2 * math.pi * i / len(ps)), start["strip", color] + 3 * math.sin(2 * math.pi * i / len(ps))) for i in range(len(ps))]
            elif no[0] >= max(no[1], no[2]) * 0.8:
                a = [((p[1] * scale + PAD) / PX, start["side", color] + p[2] * scale) for p in ps]
            elif no[2] > no[1] and c[2] > middle[2]:
                a = [((p[1] * scale + PAD) / PX, start["top", color] + p[0] * scale) for p in ps]
            else:   # front, back and bottom: only the gradient
                a = [(min(0.998, max(0.002, 1 - p[1] / long)), start["strip", color] + 4 * math.sin(2 * math.pi * i / len(ps))) for i, p in enumerate(ps)]
            uv += [(u, page + v / PX) for u, v in a]
        me.uv_layers.new(name="UVMap").data.foreach_set("uv", np.array(uv).ravel())
    return unwrap


# --- hand the textures to rbx -------------------------------------------------------

def save(name, pixels, path):
    image = shapes.bpy.data.images.new(name, pixels.shape[1], pixels.shape[0])
    image.pixels.foreach_set(np.dstack([pixels, np.ones(pixels.shape[:2])]).astype(np.float32).ravel())
    image.filepath_raw, image.file_format = str(path), "PNG"
    image.save()
    return image


def material(name, out):
    mat = swatches(name, out)
    pages.append(len(sheets))
    node = next(n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE")
    node.image = save(name + "_texture", np.vstack([s for s, _ in sheets]), out / f"{name}_colors.png")
    save(name + "_glow", np.repeat(np.vstack([g for _, g in sheets])[..., None], 3, axis=2), out / f"{name}_glow.png")
    sheets.clear()
    return mat


def place_uv(mesh):
    uv = np.empty(len(mesh.loops) * 2)
    mesh.uv_layers["UVMap"].data.foreach_get("uv", uv)
    uv[1::2] /= pages[-1]
    mesh.uv_layers["UVMap"].data.foreach_set("uv", uv)
    mesh.attributes.remove(mesh.attributes["swatch"])


pages, swatches = [], rbx._palette_material
rbx._palette_material, rbx._uv_to_swatches = material, place_uv
shapes.tone = tone
shapes.PAINTER.append(paint)


def dress(name, build):
    names[build] = name
    return build