"""Building blocks for natural shapes: bodies, limbs, clothes, hair, and things that lie on them."""
import math

from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from .shapes import pipe, raw


def sec(z, w, d, x=0.0, y=0.0, c=0.55, front=None, back=None, tilt=0.0):
    """A flat cross-section with cut corners: half width w, half depth d. front/back: an extra point that sticks out
    in the middle of that side. tilt: how much higher the back lies than the front, per stud."""
    k = c * min(w, d)
    pts = [(w - k, -d), (w, -d + k), (w, d - k), (w - k, d), (-w + k, d), (-w, d - k), (-w, -d + k), (-w + k, -d)]
    if front is not None:
        pts = [(0, -d - front)] + pts[:4] + [(0, d + (back or 0))] + pts[4:]
    return [Vector((x + a, y + b, z + b * tilt)) for a, b in pts]


def slab(y, w, lo, hi, x=0.0, c=0.4):
    """A cross-section that faces the front, for feet: half width w, from height lo to hi."""
    k = c * min(w, (hi - lo) / 2)
    return [Vector((x + a, y, b)) for a, b in ((-w + k, lo), (w - k, lo), (w, lo + k), (w, hi - k), (w - k, hi),
                                               (-w + k, hi), (-w, hi - k), (-w, lo + k))]


def loft(rings, color):
    """A closed skin over cross-sections, each with the same number of points in the same order. The rings may have any
    shape, so you can write the points of a face yourself. color: one name, one per band, or color(band, side)."""
    n, v = len(rings[0]), [Vector(p) for r in rings for p in r]
    if any(len(r) != n for r in rings):
        raise ValueError("loft(): every cross-section needs the same number of points")
    pick = (lambda b, s: color) if isinstance(color, str) else color if callable(color) else (lambda b, s: color[b])
    f, c = [tuple(reversed(range(n)))], [pick(0, 0)]
    for b in range(len(rings) - 1):
        for i in range(n):
            f.append((b * n + i, b * n + (i + 1) % n, (b + 1) * n + (i + 1) % n, (b + 1) * n + i))
            c.append(pick(b, i))
    f.append(tuple(range(len(v) - n, len(v))))
    c.append(pick(len(rings) - 2, 0))
    return raw(v, f, c)


def cap(joint, r, up, ry=None):
    """The rounded end of a limb around a joint, as cross-sections from low to high."""
    x, y, z = joint
    ry = ry or r
    out = [sec(z + (h if up else -h) * r, w * r, w * ry, x, y) for h, w in ((0.5, 0.87), (0.86, 0.5))]
    return out if up else out[::-1]


def place(shape, at, facing, up=(0, 0, 1)):
    """Put something built around (0, 0, 0) and facing the front onto a surface."""
    y = -Vector(facing).normalized()
    z = Vector(up)
    z = (z - y * z.dot(y)).normalized()
    x = y.cross(z)
    return shape.transform(Matrix.Translation(Vector(at)) @ Matrix((x, y, z)).transposed().to_4x4())


def surface(shape, start, toward):
    """The point and the direction of the surface of a shape that is hit by a ray. Use it with place()."""
    p, n, _, _ = BVHTree.FromPolygons(shape.v, shape.f).ray_cast(Vector(start), Vector(toward).normalized())
    if p is None:
        raise ValueError(f"No surface from {start} toward {toward}")
    return p, n


def strap(rows, color):
    """A band around a limb with sunk edges. rows: (z, w, d, x, y, tilt) of the lower and the upper edge."""
    (z0, w0, d0, x0, y0, t0), (z1, w1, d1, x1, y1, t1) = rows
    return loft([sec(z0, w0 - 0.045, d0 - 0.045, x0, y0, tilt=t0), sec(z0 + 0.012, w0, d0, x0, y0, tilt=t0),
                 sec(z1 - 0.012, w1, d1, x1, y1, tilt=t1), sec(z1, w1 - 0.045, d1 - 0.045, x1, y1, tilt=t1)], color)


def coil(center, r, wire, low, high, turns, color="Gunmetal", steps=8, sides=5):
    """A spring that stands up around center (x, y)."""
    n = round(turns * steps)
    return pipe([(center[0] + r * math.cos(2 * math.pi * i / steps), center[1] + r * math.sin(2 * math.pi * i / steps),
                  low + (high - low) * i / n) for i in range(n + 1)], wire, color, sides)
