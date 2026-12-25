"""bomb_blast: the four shapes of a cartoon explosion, a burst, a smoke puff, a spark and the ring of a shock wave."""
import math
import os
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

# Where each mesh has its origin, which is the center of its bounding box
BURST, PUFF, SPARK, RING = (-3.1, 0, 0), (-0.5, 0, 0), (1.3, 0, 0), (3.1, 0, 0)


# --- helpers -------------------------------------------------------------------------

def unit(p):
    p = np.asarray(p, float)
    return p / np.linalg.norm(p, axis=-1, keepdims=True)


def hull(points):
    """The triangles around a small cloud of points, facing out. Points on a ball get regular (Delaunay) triangles."""
    p, faces = np.asarray(points, float), []
    for a, b, c in combinations(range(len(p)), 3):
        n = np.cross(p[b] - p[a], p[c] - p[a])
        side = (p - p[a]) @ n
        side[[a, b, c]] = 0
        if side.max() <= 1e-12:
            faces.append((a, b, c))
        elif side.min() >= -1e-12:
            faces.append((a, c, b))
    return faces


def fitted(verts, size):
    """Stretched a little, so that the bounding box has exactly this size and lies around (0, 0, 0)."""
    v = np.asarray(verts, float)
    low, high = v.min(0), v.max(0)
    return (v - (low + high) / 2) / (high - low) * np.array(size, float)


# --- burst: every point is a pyramid with its top cut off, so all its sides are flat -------------

def burst(count, seed, limit, valley=0.65, apex=1.22):
    """count: how many points. limit: triangles. valley: how far the bottoms lie from the center. apex: where the sides
    of a point would meet if its tip was not cut off."""
    rand = np.random.default_rng(seed)
    wide = 1 + 0.045 * np.linspace(1, -1, count)          # broad points and slimmer ones
    d = unit(rand.normal(size=(count, 3)))
    for _ in range(600):                                  # push the points apart, the broad ones more
        way = d[:, None] - d
        far = np.linalg.norm(way, axis=-1) + np.eye(count)
        push = (way / far[..., None] ** 4 * (wide[:, None] * wide)[..., None] ** 6).sum(1)
        d = unit(d + 0.01 * push)
    d = unit(d + rand.uniform(-0.05, 0.05, d.shape))
    long = 1 + rand.permutation(np.linspace(-0.11, 0.03, count)) + (wide - 1)

    # the bottoms lie between three neighbors
    faces = hull(d * wide[:, None])
    p = d * wide[:, None]
    low = np.array([unit(np.cross(p[b] - p[a], p[c] - p[a])) for a, b, c in faces])
    low *= valley * (1 + rand.uniform(-0.05, 0.05, (len(low), 1)))
    # bottoms that lie close together become one, until there are few enough triangles
    group = list(range(len(faces)))

    def loops():
        out = []
        for i in range(count):
            mine = [(f[(f.index(i) + 1) % 3], f[(f.index(i) + 2) % 3], group[k]) for k, f in enumerate(faces) if i in f]
            ring, at = [], mine[0]
            for _ in mine:
                ring.append(at[2])
                at = next(m for m in mine if m[0] == at[1])
            out.append([g for k, g in enumerate(ring) if g != ring[k - 1]])
        return out
    while sum(3 * len(r) - 2 for r in loops()) > limit:
        pairs = {tuple(sorted((r[k - 1], r[k]))) for r in loops() if len(r) > 4 for k in range(len(r))}
        poor = {g for r in loops() if len(r) <= 4 for g in r}
        a, b = min((q for q in pairs if not (q[0] in poor and q[1] in poor)), key=lambda q: np.linalg.norm(low[q[0]] - low[q[1]]))
        low[a] = (low[a] + low[b]) / 2
        group = [a if g == b else g for g in group]

    verts, quads, number = [], [], {}
    for g in sorted(set(group)):
        number[g] = len(verts)
        verts.append(low[g])
    for i, ring in enumerate(loops()):
        top = d[i] * apex * long[i]
        first = len(verts)
        for g in ring:
            t = (long[i] - low[g] @ d[i]) / (apex * long[i] - low[g] @ d[i])
            verts.append(low[g] + (top - low[g]) * t)
        n = len(ring)
        quads.append(tuple(range(first, first + n)))
        quads += [(number[ring[k]], number[ring[(k + 1) % n]], first + (k + 1) % n, first + k) for k in range(n)]
    return raw(fitted(verts, (2, 2, 2)), quads, "Bomb")


# --- puff: round domes that cut into each other. Every corner lies on a ball, and the creases follow the
# --- curves where two balls meet, so they stay crisp ------------------------------------------------

def creases(balls):
    """balls: (x, y, z, radius) each. Returns the places where three of them meet at the outside, and the arcs between
    those places: (i, j, start, end, center, axis u, axis w, radius, first angle, angle)."""
    c, r = np.array(balls)[:, :3], np.array(balls)[:, 3]

    def outside(p, *mine):
        rest = [k for k in range(len(r)) if k not in mine]
        if (np.linalg.norm(p - c[rest], axis=1) < r[rest]).any():
            return False
        way = unit(p)                       # nothing lies in front of it, seen from far away
        along = c @ way
        room = r ** 2 - (c ** 2).sum(1) + along ** 2
        return (along + np.sqrt(np.maximum(room, 0)))[room > 0].max() < np.linalg.norm(p) + 1e-6
    corners, on = [], {}
    for i, j, k in combinations(range(len(r)), 3):
        a, b = c[j] - c[i], c[k] - c[i]
        n = np.cross(a, b)
        base = (np.cross(n, a) * (b @ b + r[i] ** 2 - r[k] ** 2) + np.cross(b, n) * (a @ a + r[i] ** 2 - r[j] ** 2)) / (2 * n @ n)
        room = r[i] ** 2 - base @ base
        if room <= 0:
            continue
        for sign in (1, -1):
            p = c[i] + base + sign * unit(n) * math.sqrt(room)
            if outside(p, i, j, k):
                for pair in ((i, j), (i, k), (j, k)):
                    on.setdefault(pair, []).append(len(corners))
                corners.append(p)
    arcs = []
    for (i, j), ks in on.items():
        way = c[j] - c[i]
        far = np.linalg.norm(way)
        t = (far ** 2 + r[i] ** 2 - r[j] ** 2) / (2 * far)
        middle, size = c[i] + way / far * t, math.sqrt(r[i] ** 2 - t ** 2)
        u = unit(np.cross(way, [0.3, 0.5, 0.8]))
        w = unit(np.cross(way, u))
        angle = {k: math.atan2((corners[k] - middle) @ w, (corners[k] - middle) @ u) for k in ks}
        ks = sorted(ks, key=angle.get)
        for a, b in zip(ks, ks[1:] + ks[:1]):
            turn = (angle[b] - angle[a]) % (2 * math.pi)
            half = angle[a] + turn / 2
            if outside(middle + size * (u * math.cos(half) + w * math.sin(half)), i, j):
                arcs.append((i, j, a, b, middle, u, w, size, angle[a], turn))
    return corners, arcs


def puff(balls, limit, edge):
    """limit: triangles. edge: about how long a facet is along a crease."""
    balls = np.array(balls, float)
    c, r = balls[:, :3], balls[:, 3]
    corners, arcs = creases(balls)
    verts, rims = list(corners), [[] for _ in balls]
    for i, j, a, b, middle, u, w, size, start, turn in arcs:
        n = max(1, round(size * turn / edge))
        path = [a]
        for k in range(1, n):
            t = start + turn * k / n
            path.append(len(verts))
            verts.append(middle + size * (u * math.cos(t) + w * math.sin(t)))
        path.append(b)
        for k in (i, j):
            rims[k] += list(zip(path, path[1:]))
    # evenly spread places on each dome
    turn = math.pi * (3 - math.sqrt(5))
    z = 1 - (2 * np.arange(6000) + 1) / 6000
    dots = np.stack([np.sqrt(1 - z * z) * np.cos(turn * np.arange(6000)), np.sqrt(1 - z * z) * np.sin(turn * np.arange(6000)), z], 1)
    skins = []
    for i in range(len(r)):
        p = c[i] + dots * r[i]
        inside = np.linalg.norm(p[:, None] - c, axis=2) < r + 1e-9
        inside[:, i] = False
        way = unit(p)
        along = way @ c.T
        reach = along + np.sqrt(np.maximum(r ** 2 - (c ** 2).sum(1) + along ** 2, 0))
        skins.append(dots[~inside.any(1) & (reach.max(1) < np.linalg.norm(p, axis=1) + 1e-6)])
    free = (limit + 4) // 2 - len(verts)                  # a closed surface has 2 x corners - 4 triangles
    share = np.array([len(s) * x * x for s, x in zip(skins, r)])
    share = share / share.sum() * free
    count = np.floor(share).astype(int)
    count[np.argsort(count - share)[:free - count.sum()]] += 1
    faces = []
    for i, skin in enumerate(skins):
        rim = sorted({k for e in rims[i] for k in e})
        border = unit(np.array([verts[k] for k in rim]) - c[i])
        inner = np.empty((0, 3))
        for _ in range(count[i]):                         # start as far from everything else as possible
            all_ = np.vstack([border, inner])
            inner = np.vstack([inner, skin[(skin @ all_.T).max(1).argmin()]])
        for _ in range(200):                              # then move each one to the middle of its own area
            near = (skin @ np.vstack([border, inner]).T).argmax(1) - len(border)
            inner = np.array([unit(skin[near == k].sum(0)) if (near == k).any() else inner[k] for k in range(len(inner))])
        names = rim + list(range(len(verts), len(verts) + len(inner)))
        verts += list(c[i] + inner * r[i])
        tri = [tuple(names[k] for k in f) for f in hull(np.vstack([border, inner]))]
        # keep the side of the ball that shows: everything within the rim
        wall = {frozenset(e) for e in rims[i]}
        beside = {}
        for f in tri:
            for k in range(3):
                beside.setdefault(frozenset((f[k - 1], f[k])), []).append(f)
        if not wall <= set(beside):
            raise ValueError(f"Dome {i}: its triangles cross a crease. Use another edge")
        todo = [next(f for f in tri if names[-1] in f)]
        seen = set(todo)
        while todo:
            f = todo.pop()
            for k in range(3):
                e = frozenset((f[k - 1], f[k]))
                if e not in wall:
                    for g in beside[e]:
                        if g not in seen:
                            seen.add(g)
                            todo.append(g)
        faces += sorted(seen)
    return raw(fitted(verts, (2, 2, 2)), faces, "Graphite")


# --- spark ------------------------------------------------------------------------------

def spark(sides=6, thick=1 / 3, front=-0.22, slim=0.62):
    """thick: where the thickest ring lies along Y. front: a second ring, turned by half a side, slim times as wide."""
    ring = lambda y, r, turn: [(r * math.cos(a), y, r * math.sin(a)) for a in ((k + turn) * 2 * math.pi / sides for k in range(sides))]
    v = [(0, -1, 0), *ring(front, 0.2 * slim, 0.5), *ring(thick, 0.2, 0), (0, 1, 0)]
    a, b, end = 1, 1 + sides, 1 + 2 * sides
    f = []
    for k in range(sides):
        n = (k + 1) % sides
        f += [(0, a + n, a + k), (a + k, a + n, b + n), (a + k, b + n, b + k), (end, b + k, b + n)]
    return raw(fitted(v, (0.4, 2, 0.4)), f, "Bomb")


# Middle and radius of the balls that the puff is made of, found by trying many arrangements
BALLS = [(-0.343, 0.133, 0.196, 0.583), (0.376, -0.17, -0.187, 0.536), (-0.247, -0.35, -0.235, 0.489), (0.256, 0.115, 0.454, 0.432),
         (-0.18, 0.275, -0.441, 0.404), (0.286, 0.486, -0.056, 0.376), (0.028, -0.459, 0.344, 0.357)]

MODEL = Model(
    name="bomb_blast",
    kind="effect",
    size=(8.2, 2, 2),                            # the four next to each other
    max_triangles=840,                           # 200 + 200 + 40 + 400
    colors=["Graphite", "Cream"],
    allow_reserved=("Bomb",),                    # the blast belongs to the bomb
    allow_floating=("burst", "puff", "spark", "ring"),
    request="Blender/requests/005-effects.md",
    origin="custom",
    closeups=[
        Closeup("burst", at=BURST, size=2.5, view=(-0.5, -1, 0.45)),
        Closeup("burst, from behind", at=BURST, size=2.5, view=(0.7, 1, 0.3)),
        Closeup("puff", at=PUFF, size=2.5, view=(-0.5, -1, 0.45)),
        Closeup("puff, from behind", at=PUFF, size=2.5, view=(0.7, 1, 0.3)),
        Closeup("spark", at=SPARK, size=2.1, view=(-0.35, -0.25, 1)),
        Closeup("spark, its long front point", at=SPARK, size=1.7, view=(0.45, -1, 0.5)),
        Closeup("ring", at=RING, size=2.3, view=(-0.5, -1, 0.6)),
        Closeup("ring, from above", at=RING, size=2.3, view=(0, 0, 1)),
        Closeup("ring, its profile", at=(3.1, -0.9, 0), size=0.8, view=(-1, -0.5, 0.35)),
    ],
    notes=[
        "Every origin is the center of the bounding box of its own mesh.",
        "The thickest place of the spark is at Y = +0.33. Its long point is at Y = -1.",
        "The ring is flat at the bottom, at Z = -0.1, and its sharp outer edge lies there too. So with its origin half its height above the ground it lies on it.",
    ],
    rounds=3,
)


def build(m):
    m.part("burst", origin=BURST).add(burst(16, seed=1, limit=200).move(*BURST))
    m.part("puff", origin=PUFF).add(puff(BALLS, limit=200, edge=0.39).move(*PUFF))
    m.part("spark", origin=SPARK).add(spark().move(*SPARK))
    sides = 36
    m.part("ring", origin=RING).add(
        lathe([(0.8, -0.1), (1.0, -0.1), (0.8, 0.1)], sides, "Cream Light", ring=True, spin=180 / sides).move(*RING))


run(MODEL, build)
