"""popup_sign: the hand-painted shop sign that Banner puts up. A mustard sun, no words, and a cross to shoot."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

import math

from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt

MODEL = Model(
    name="popup_sign",
    kind="effect",
    size=(14, 0.5, 12),                          # with the cross, which sticks out 0.1 on both sides
    max_triangles=1500,
    colors=["Graphite", "Mustard", "Banner", "Cream", "Ink"],
    request="Blender/requests/023-loop-banner-objects.md",
    origin="custom",                             # in the middle, at the height of the floor
    palette="agent",
    game=Sign(),
    closeups=[
        Closeup("the cross, from the front", at=(-5.6, -0.2, 8.6), size=3.4, view=(0.35, -1, 0.15)),
        Closeup("the cross, from behind", at=(-5.6, 0.2, 8.6), size=3.4, view=(0.35, 1, 0.15)),
        Closeup("top corner without the cross", at=(5.3, -0.15, 8.3), size=3.6, view=(-0.35, -1, 0.2)),
        Closeup("curl beside the top ray", at=(2.4, -0.15, 8.6), size=3.6, view=(-0.4, -1, 0.3)),
        Closeup("middle of the picture", at=(0, -0.15, 5), size=6, view=(-0.3, -1, 0.15)),
        Closeup("tips of the rays on the side", at=(4.3, -0.15, 5.2), size=4, view=(0.5, -1, 0.2)),
        Closeup("bottom edge at the floor", at=(4.8, -0.15, 0.9), size=4, view=(-0.4, -1, 0.3)),
        Closeup("the edge of the sign", at=(-7, 0, 8.6), size=3, view=(-1, -0.7, 0.4)),
    ],
    known_problems=["Dark clothes in front of the Graphite field differ little in brightness: in gray, the head, the hands and the color of the clothes give a player away, not the outline of the legs."],
    rounds=3,
)

W, BELOW, TOP, HALF = 7.0, -2.0, 10.0, 0.15      # half the width, lowest and highest point, half the thickness
BORDER, LIP = 0.4, 0.1                           # the border, of which the inner part slopes down to the field
FIELD, DEEP = 0.018, 0.05                        # how deep the field and the bottom of the carved lines lie
SUN = 5.0                                        # height of the middle of the sun


class Face:
    """One side of the sign as a carved relief: areas with a color, and corners with a depth. The surface is one
    closed skin without steps, so everything painted is a shallow V that catches the light on one side."""

    def __init__(self, ground):
        self.ground, self.points, self.index, self.edges, self.areas = ground, [], {}, set(), []

    def point(self, x, z, depth):
        key = round(x, 4), round(z, 4)
        if key not in self.index:
            self.index[key] = len(self.points)
            self.points.append((*key, depth))
        return self.index[key]

    def area(self, corners, color):
        """corners: (x, z, depth). A later area lies on top of an earlier one."""
        ids = [self.point(*c) for c in corners]
        ids = [a for a, b in zip(ids, ids[1:] + ids[:1]) if a != b]
        self.edges |= {tuple(sorted(e)) for e in zip(ids, ids[1:] + ids[:1])}
        self.areas.append(([self.points[i][:2] for i in ids], color))

    def ring(self, outer, inner, color):
        """The area between two outlines with the same number of corners."""
        n = len(outer)
        for i in range(n):
            j = (i + 1) % n
            self.area([outer[i], outer[j], inner[j], inner[i]], color)

    def stroke(self, line, widths, left, right, base=FIELD, deep=DEEP, ridge=0.0):
        """A carved brush stroke along a line, half its width at every point. Width 0 is a pointed end.
        ridge: moves the bottom of the V to one side, as a part of the width."""
        p = [Vector(q) for q in line]
        a, b, c = [], [], []
        for i, (q, w) in enumerate(zip(p, widths)):
            along = ((p[min(i + 1, len(p) - 1)] - q).normalized() * (i < len(p) - 1) + (q - p[max(i - 1, 0)]).normalized() * (i > 0)).normalized()
            side = Vector((-along.y, along.x))
            if w == 0:
                for s in (a, b, c):
                    s.append((*q, base))
            else:
                a.append((*(q + side * w), base))
                b.append((*(q - side * w), base))
                c.append((*(q + side * w * ridge), deep if 0 < i < len(p) - 1 else base))
        self.area(a + c[::-1], left)
        self.area(c + b[::-1], right)

    def triangles(self):
        flat = [Vector(p[:2]) for p in self.points]
        v, _, tri, _, _, _ = delaunay_2d_cdt(flat, sorted(self.edges), [], 0, 1e-5)
        if len(v) != len(flat):
            raise ValueError(f"Lines cross or touch: {[tuple(round(x, 2) for x in q) for q in v if min((q - p).length for p in flat) > 1e-4]}")
        near = [min(range(len(flat)), key=lambda i: (flat[i] - q).length) for q in v]
        out = []
        for t in tri:
            a, b, c = (near[i] for i in t)
            if (flat[b] - flat[a]).cross(flat[c] - flat[a]) < 0:
                b, c = c, b
            out.append(((a, b, c), self.color((flat[a] + flat[b] + flat[c]) / 3)))
        return out

    def color(self, p):
        for corners, color in reversed(self.areas):
            inside = False
            for (x0, z0), (x1, z1) in zip(corners, corners[1:] + corners[:1]):
                if (z0 > p.y) != (z1 > p.y) and p.x < (x1 - x0) * (p.y - z0) / (z1 - z0) + x0:
                    inside = not inside
            if inside:
                return color
        return self.ground


def slab(face, half, at=(0, 0), side=lambda x, z: "Graphite"):
    """The same face on the front and the back, joined around the edge. Both have everything at the same x."""
    n, tri = len(face.points), face.triangles()
    v = [(x + at[0], -half + d, z + at[1]) for x, z, d in face.points] + [(x + at[0], half - d, z + at[1]) for x, z, d in face.points]
    f, c = [], []
    for t, color in tri:
        f += [t, tuple(i + n for i in reversed(t))]
        c += [color, color]
    used = {(t[i], t[(i + 1) % 3]) for t, _ in tri for i in range(3)}
    for a, b in sorted(used):
        if (b, a) not in used:
            f.append((b, a, a + n, b + n))
            c.append(side(*((face.points[a][k] + face.points[b][k]) / 2 for k in (0, 1))))
    return raw(v, f, c)


def rect(x0, z0, x1, z1, depth):
    return [(x0, z0, depth), (x1, z0, depth), (x1, z1, depth), (x0, z1, depth)]


def circle(r, depth, sides=16, turn=0.5):
    return [(r * math.cos(a), SUN + r * math.sin(a), depth) for a in ((i + turn) * 2 * math.pi / sides for i in range(sides))]


def picture():
    s = Face("Graphite")
    # the whole rectangle, and the border around the part above the floor
    s.area([(-W, BELOW, 0), (W, BELOW, 0), (W, 0, 0), (-W, 0, 0)], "Graphite")
    outer, lip, inner = (rect(-W + k, k, W - k, TOP - k, d) for k, d in ((0, 0), (BORDER - LIP, 0), (BORDER, FIELD)))
    s.ring(outer, lip, "Banner")
    s.ring(lip, inner, "Banner Dark")

    # the sun: a disc in a carved ring, with straight rays and flames in turn
    rim, groove, disc = circle(1.98, FIELD), circle(1.83, DEEP), circle(1.66, 0)
    s.ring(rim, groove, "Mustard")
    s.ring(groove, disc, "Mustard Dark")
    s.area(disc, "Mustard Light")
    # the shaded side of the disc, one broad brush stroke along its lower right edge
    shade = [disc[k % 16] for k in range(10, 18)]
    thick = [1 - 0.36 * math.sin(math.pi * k / 7) for k in range(1, 7)]
    s.area(shade + [(x * k, SUN + (z - SUN) * k, 0) for (x, z, _), k in zip(shade[1:-1], thick)][::-1], "Mustard")
    for i in range(16):
        turn = i * math.pi / 8
        out, side = Vector((math.cos(turn), math.sin(turn))), Vector((-math.sin(turn), math.cos(turn)))
        reach = 1 / math.hypot(out.x / 5.2, out.y / 3.75)
        at = lambda r, off=0: (Vector((0, SUN)) + out * r + side * off)[:]
        if i % 2 == 0:
            reach *= (0.86, 0.88, 0.87, 0.85)[i // 4] if i % 4 else 1
            s.stroke([at(2.14), at(2.9), at(reach)], [0.32, 0.47, 0], "Mustard Light", "Mustard")
        else:
            reach *= (0.82, 0.90, 0.87, 0.85, 0.80, 0.91, 0.88, 0.84)[i // 2]      # by hand, so never quite the same
            step = (reach - 2.14) / 3
            s.stroke([at(2.14), at(2.14 + step, 0.15 * step), at(2.14 + 2 * step, -0.15 * step), at(reach, 0.2 * step)], [0.24, 0.32, 0.21, 0], "Mustard Light", "Mustard")

    # a thin line that steps around the corners. It stays out of the heights where heads appear
    x, z, sx, sz, t = 6.35, 4.18, 4.42, 2.42, 0.07
    for up in (1, -1):
        a, b = [], []
        for px, pz in ((-sx, sz), (-sx, z), (sx, z), (sx, sz)):
            ox = t if px < 0 else -t
            a.append((px - ox, SUN + up * (pz + t), FIELD))
            b.append((px + ox, SUN + up * (pz - t), FIELD))
        s.area([(-x, SUN + up * sz, FIELD)] + a + [(x, SUN + up * sz, FIELD)] + b[::-1], "Cream Dark")

    # above: a pair of curls with a leaf. Below, where legs are: one calm stroke on each side
    for way in (1, -1):
        def put(line, widths):
            s.stroke([(way * px, pz) for px, pz in line], widths, "Banner", "Banner Dark")
        put([(1.5, 8.5), (2.2, 8.76), (2.95, 8.82), (3.58, 8.68), (3.87, 8.29), (3.62, 7.92), (3.18, 7.99), (3.28, 8.36)],
            [0, 0.12, 0.18, 0.19, 0.18, 0.16, 0.13, 0])
        put([(2.85, 8.5), (2.4, 8.36), (1.95, 8.05)], [0, 0.13, 0])
        put([(1.4, 1.34), (2.25, 1.16), (3.2, 1.2), (4.05, 1.62)], [0, 0.13, 0.17, 0])
    # leaves in the corners. The cross has the fourth corner
    for dx, dz in ((1, 1), (1, -1), (-1, -1)):
        root = Vector((dx * 4.85, SUN + dz * 2.85))
        for angle, length, wide in ((45, 1.75, 0.27), (12, 1.15, 0.2), (78, 1.15, 0.2)):
            d = Vector((dx * math.cos(math.radians(angle)), dz * math.sin(math.radians(angle))))
            s.stroke([root + d * 0.22, root + d * (0.22 + length * 0.45), root + d * length], [0, wide, 0], "Banner", "Banner Dark")
    return s


def cross():
    size, edge, reach, arm = 0.9, 0.08, 0.60, 0.23
    s = Face("Cream Light")
    s.ring(rect(-size, -size, size, size, edge * 0.6), rect(-size + edge, -size + edge, size - edge, size - edge, 0), "Cream Dark")
    def shape(arm, reach, depth):
        k, r2 = arm * math.sqrt(2), math.sqrt(0.5)
        corners = []
        for i in range(4):
            turn = i * math.pi / 2
            for px, pz in ((k, 0), (reach + arm * r2, reach - arm * r2), (reach - arm * r2, reach + arm * r2)):
                corners.append((px * math.cos(turn) - pz * math.sin(turn), px * math.sin(turn) + pz * math.cos(turn), depth))
        return corners
    top, bottom = shape(arm, reach, 0), shape(arm - 0.035, reach - 0.025, 0.045)
    s.ring(top, bottom, "Ink")
    s.area(bottom, "Ink")
    return s


def build(m):
    sign = m.part()
    sign.add(slab(picture(), HALF, side=lambda x, z: "Banner" if z > 0 else "Graphite"))
    target = m.part("cross", origin=(0, 0, 0))
    target.add(slab(cross(), 0.25, at=(-5.7, 8.7), side=lambda x, z: "Cream Dark"))


if __name__ == "__main__":
    run(MODEL, build)
