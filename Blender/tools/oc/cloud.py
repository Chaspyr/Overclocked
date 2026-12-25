"""Smoke clouds: one closed surface of faceted puffs, with limits for how far it sticks out and how deep the grooves are.

The game calculates with a plain sphere or box, so those limits decide whether the smoke is fair. `Cloud` holds them,
measures them on the exported file and makes the pictures on the floor of the game. `Ball`, `Slab` and `Puff` build
the surface: puffs() lets round domes of different sizes cut into each other.
"""
import math
from dataclasses import dataclass

import numpy as np
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

from .shapes import Shell, box

RAYS = 20000
GRID = 0.5
SMALL = 1e-3         # studs, what a file may differ by rounding


# --- building ------------------------------------------------------------------------

@dataclass
class Puff:
    """One round dome. at: any point near its middle, it is moved onto the surface. radius: where the dome would reach the
    bottom of the grooves, if no neighbor cut it off. top: its height as a part of the room there is, 1 at most.
    power: 2 is a lens, higher is a flatter top with steeper sides. edge: finer or coarser than the rest of the cloud."""
    at: tuple
    radius: float
    top: float = 1.0
    power: float = 2.0
    edge: float = None


class Ball:
    """A round cloud. low: distance from the center to the bottom of the deepest grooves. high: to the top of the puffs."""

    def __init__(self, low, high):
        self.low, self.high = low, high
        self.area = 4 * math.pi * low ** 2

    def project(self, q):
        """The nearest place on the surface, and the direction that points out there."""
        n = q / np.linalg.norm(q, axis=-1, keepdims=True)
        return n * self.low, n

    def lift(self, q, h):
        """Places on the surface, raised. h: 0 is the bottom of the grooves, 1 the top of the puffs."""
        return self.project(q)[1] * (self.low + (self.high - self.low) * np.clip(h, 0, 1))[..., None]


class Slab:
    """A flat cloud with round edges. size: (X, Y, Z) of the whole, X is the thickness. side: distance from the middle
    plane to the bottom of the grooves on the long sides. rim: how deep grooves cut into the top, bottom and ends.
    Close to the rim the grooves on the sides are less deep, because a groove that crosses the rim cuts its corner off."""
    near = 3

    def __init__(self, size, side, rim):
        self.half, self.side = np.array(size, float) / 2, side
        self.r, self.low_r = self.half[0], 0.88 * self.half[0]
        self.inner = np.array([0, self.half[1] - self.r, self.half[2] - self.r])
        self.shrink = np.array([0, *((self.half[k] - rim - self.low_r) / self.inner[k] for k in (1, 2))])
        self.area = 2 * size[1] * size[2] + 2 * size[0] * (size[1] + size[2])

    def _parts(self, q):
        foot = np.clip(q, -self.inner, self.inner)
        n = q - foot
        long = np.linalg.norm(n, axis=-1, keepdims=True)
        return foot, np.where(long > 1e-9, n / np.maximum(long, 1e-9), np.array([1.0, 0, 0]))

    def project(self, q):
        foot, n = self._parts(q)
        return foot + n * self.r, n

    def lift(self, q, h):
        foot, n = self._parts(q)
        edge = 1 - np.clip((self.inner - np.abs(foot))[..., 1:].min(-1) / self.near, 0, 1)
        thick = self.side + (self.low_r - self.side) * edge * edge * (3 - 2 * edge)
        across, out = np.abs(n[..., 0]), np.linalg.norm(n[..., 1:], axis=-1)
        # a little squarer than round, so that flat facets between two corners stay outside the core
        square = lambda p: ((across ** p + out ** p) ** (-1 / p))[..., None]
        low, high = foot * self.shrink + n * thick[..., None] * square(3.4), foot + n * self.r * square(2.8)
        return low + (high - low) * np.clip(h, 0, 1)[..., None]


def _gap(q, n, seed, normal):
    """Distance along the surface, roughly. Places that look the other way, such as the back of a thin wall, are far."""
    return np.sqrt(((q - seed) ** 2).sum(-1) + 4 * (1 - (n * normal).sum(-1)) ** 4)


def spread(base, sizes, seed, fixed=(), rounds=300):
    """Places for puffs, evenly mixed. sizes: a radius per puff, largest first. fixed: Puffs that are already there and
    stay where they are. Returns a list of (x, y, z). The same seed gives the same places."""
    rand = np.random.default_rng(seed)
    box_size = np.array([base.high * 2] * 3 if isinstance(base, Ball) else base.half * 2)
    old = np.array([f.at for f in fixed], float).reshape(-1, 3)
    at, n = base.project(old) if len(old) else (old, old)
    r = np.array([f.radius for f in fixed], float)
    for size in sizes:
        if isinstance(base, Ball):
            q = rand.normal(size=(500, 3))
        else:
            q = rand.uniform(-0.5, 0.5, (500, 3)) * box_size
            q[:, 0] = np.where(q[:, 0] > 0, 1, -1) * base.half[0]
        q, m = base.project(q)
        best = 0 if not len(at) else (_gap(q[:, None], m[:, None], at, n) / (size + r)).min(1).argmax()
        at, n, r = np.vstack([at, q[best]]), np.vstack([n, m[best]]), np.append(r, size)
    free = np.arange(len(at)) >= len(old)
    for _ in range(rounds):
        way = at[:, None] - at
        close = np.maximum(0, 1 - _gap(at[:, None], n[:, None], at, n) / (r[:, None] + r))
        np.fill_diagonal(close, 0)
        long = np.maximum(np.linalg.norm(way, axis=-1, keepdims=True), 1e-9)
        push = (way / long * close[..., None]).sum(1) * r[:, None] * 0.12
        at, n = base.project(at + push * free[:, None])
    return [tuple(float(x) for x in p) for p in at[len(old):]]


def puffs(base, items, edge, rings=(0.74, 0.4), weld=0.5, clear=None, color="Mist"):
    """One closed surface of domes that cut into each other along curved grooves. Returns a Shell.

    base: Ball or Slab. items: a list of Puff that together cover all of it, for example at the places from spread(). edge: length of the pieces of a groove, in studs.
    rings: where each dome gets its regular rings of corners, as a part of the way from its middle to the groove. They keep
    a dome round, whatever the shape of the groove around it.
    weld: corners of grooves that are closer together than this become one, or a little more when the grooves don't close.
    clear: (X, Y, Z) of a box in the center that no face may enter. Grooves become less deep where a flat facet would."""
    seed = np.array([p.at for p in items], float)
    seed, normal = base.project(seed)
    say = lambda i: "({:.1f}, {:.1f}, {:.1f})".format(*seed[i])
    radius, top, power = (np.array([getattr(p, k) for p in items], float) for k in ("radius", "top", "power"))

    def dome(i, q):
        return top[i] * (1 - (_gap(*base.project(q), seed[i], normal[i]) / radius[i]) ** power[i])

    def domes(q):
        q, n = base.project(q)
        return top * (1 - (_gap(q[..., None, :], n[..., None, :], seed, normal) / radius) ** power)
    count, around = len(items), 120
    fine = [p.edge or edge for p in items]
    order, corners, spans = [], [], []  # per puff: (neighbor, number of the corner where that groove begins, traced direction)
    for i in range(count):
        near = np.flatnonzero(np.linalg.norm(seed - seed[i], axis=1) < 2.2 * (radius[i] + radius))
        near = near[near != i]
        if domes(seed[i:i + 1])[0].argmax() != i:
            raise ValueError(f"Puff {i} at {say(i)} lies under a neighbor. Move it, or make it larger")
        a = np.cross(normal[i], [0.3, 0.5, 0.8] if abs(normal[i][0]) > 0.9 else [1.0, 0, 0])
        a /= np.linalg.norm(a)
        b = np.cross(normal[i], a)
        t = np.arange(around) * 2 * math.pi / around
        way = np.outer(np.cos(t), a) + np.outer(np.sin(t), b)
        at = np.repeat(seed[i:i + 1], around, 0)
        who, where, step = np.full(around, -1), np.zeros((around, 3)), radius[i] / 40
        far = np.zeros(around)              # how far the groove is in every direction
        for n_step in range(120):
            old = at
            at, n = base.project(at + way * step)
            way = way - (way * n).sum(1, keepdims=True) * n
            way /= np.linalg.norm(way, axis=1, keepdims=True)
            others = domes(at)[:, near]
            best = others.argmax(1)
            new = (who < 0) & (others.max(1) > dome(i, at))
            who[new], where[new], far[new] = near[best[new]], ((old + at) / 2)[new], (n_step + 0.5) * step
            if (who >= 0).all():
                break
        else:
            raise ValueError(f"Puff {i} at {say(i)} has an open side without a neighbor")
        ring = []
        for k in range(around):
            if who[k] != who[k - 1]:
                ring.append((int(who[k]), len(corners), k))
                corners.append((where[k] + where[k - 1]) / 2)
        if len(ring) < 2:
            raise ValueError(f"Puff {i} at {say(i)} lies completely inside puff {who[0]}")
        order.append(ring)
        spans.append((a, b, far, where))

    def sewn(weld):
        # the same corner seen from three puffs becomes one
        tree = KDTree(len(corners))
        for k, p in enumerate(corners):
            tree.insert(p, k)
        tree.balance()
        group = list(range(len(corners)))

        def root(k):
            while group[k] != k:
                k = group[k]
            return k
        for k, p in enumerate(corners):
            for _, other, _ in tree.find_range(p, weld):
                r, s = sorted((root(k), root(other)))
                group[s] = r
        members = {}
        for k in range(len(corners)):
            members.setdefault(root(k), []).append(k)
        point = {r: base.project(np.mean([corners[k] for k in ks], 0)[None])[0][0] for r, ks in members.items()}

        skin, borders, used = Skin(), {}, {}

        def groove(i, j, p, q, path):
            """The points between two corners, on the curve where both domes are equally high."""
            key = min(p, q), max(p, q), min(i, j), max(i, j)
            if key not in borders:
                path = np.vstack([point[p], path, point[q]])[::1 if p < q else -1]
                long = np.append(0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1)))
                n = max(1, round(float(long[-1]) / min(fine[i], fine[j])))
                x = np.stack([np.interp(np.arange(1, n) / n * long[-1], long, path[:, k]) for k in range(3)], 1).reshape(-1, 3)
                x = base.project(x)[0]
                across = seed[key[3]] - seed[key[2]]
                across /= np.linalg.norm(across)
                low, high = np.full(n - 1, -1.5), np.full(n - 1, 1.5)
                for _ in range(30):
                    m = (low + high) / 2
                    y = base.project(x + across * m[:, None])[0]
                    mine = dome(key[2], y) > dome(key[3], y)
                    low, high = np.where(mine, m, low), np.where(mine, high, m)
                x = base.project(x + across * ((low + high) / 2)[:, None])[0]
                borders[key] = list(x)
            used[key] = used.get(key, 0) + 1
            return borders[key] if p < q else borders[key][::-1]

        for i, ring in enumerate(order):
            names = [(j, root(k), spans[i][3][np.arange(at, at + (ring[(n + 1) % len(ring)][2] - at) % around) % around])
                     for n, (j, k, at) in enumerate(ring)]
            names = [r for n, r in enumerate(names) if r[1] != names[(n + 1) % len(names)][1]]
            loop = []
            for n, (j, k, path) in enumerate(names):
                loop += [point[k], *groove(i, j, k, names[(n + 1) % len(names)][1], path)]
            if len(loop) < 3:
                return None, [f"puff {i} at {say(i)} is too small to see"]
            loop = np.array(loop)

            a, b, far, traced = spans[i]
            # the direction in which each point of the groove lies, along the surface: that of the nearest place that was traced
            way = np.roll(traced, -1, 0) - traced
            part = ((loop[:, None] - traced) * way).sum(-1) / np.maximum((way ** 2).sum(-1), 1e-12)
            part = np.clip(part, 0, 1)
            k = np.linalg.norm(loop[:, None] - (traced + way * part[..., None]), axis=-1).argmin(1)
            turn = (k + part[np.arange(len(loop)), k]) * 2 * math.pi / around
            high = domes(loop).max(1)
            old = [skin.point(*x) for x in zip(base.lift(loop, high), loop, high)]
            size = float(np.median(far))
            for f in rings:
                sides = min(14, max(5, round(2 * math.pi * f * size / fine[i])))
                t = (np.arange(sides) + 0.37 * i) * 2 * math.pi / sides
                t = (t + math.pi) % (2 * math.pi) - math.pi
                t.sort()
                reach = np.interp(t % (2 * math.pi), np.arange(around + 1) * 2 * math.pi / around, [*far, far[0]])
                reach = np.minimum(f * size, reach * (f + 0.08))
                q, way = np.repeat(seed[i:i + 1], sides, 0), np.outer(np.cos(t), a) + np.outer(np.sin(t), b)
                for _ in range(24):
                    q, n = base.project(q + way * (reach / 24)[:, None])
                    way = way - (way * n).sum(1, keepdims=True) * n
                    way /= np.linalg.norm(way, axis=1, keepdims=True)
                high = dome(i, q)
                new = [skin.point(*x) for x in zip(base.lift(q, high), q, high)]
                skin.band(old, turn, new, t)
                old, turn = new, t
            middle = skin.point(base.lift(seed[i:i + 1], top[i:i + 1])[0], seed[i], top[i])
            for k in range(len(old)):
                skin.face(old[k], old[(k + 1) % len(old)], middle)
        return skin, [f"between {k[2]} and {k[3]} near ({', '.join(f'{x:.1f}' for x in point[k[0]])})" for k, n in used.items() if n != 2]

    for more in (1, 1.3, 1.7, 0.7, 2.2, 0.4):
        skin, wrong = sewn(weld * more)
        if not wrong:
            break
    else:
        raise ValueError(f"The grooves don't close: {'; '.join(wrong[:4])}. Move one of these puffs a little, or change weld")
    if clear:
        skin.keep_out(base, clear)
    return skin.shell(color)


class Skin:
    """Collects triangles that share their corners, for one closed surface."""

    def __init__(self):
        self.v, self.f, self.at, self.from_ = [], [], {}, []

    def point(self, p, q=None, h=0.0):
        """The number of a corner. q and h: the place on the surface and the height that it was made from."""
        key = tuple(round(x, 4) + 0.0 for x in p)
        if key not in self.at:
            self.at[key] = len(self.v)
            self.v.append(Vector(p))
            self.from_.append((q, float(h)))
        return self.at[key]

    def band(self, outer, turn, inner, angle):
        """Triangles between two closed rings, with the direction of every point seen from the middle."""
        full, gap = 2 * math.pi, lambda x, y: (x - y + math.pi) % (2 * math.pi) - math.pi
        i = 0
        j = min(range(len(inner)), key=lambda k: abs(gap(angle[k], turn[0])))
        a, b = len(outer), len(inner)
        so_far = [0.0, float(gap(angle[j], turn[0]))]
        left = [a, b]
        while left[0] or left[1]:
            step = (gap(turn[(i + 1) % a], turn[i % a]), (angle[(j + 1) % b] - angle[j % b]) % full)
            # the next triangle hangs on the ring that is behind
            if left[0] and (not left[1] or so_far[0] + step[0] / 2 <= so_far[1] + step[1] / 2):
                self.face(outer[i % a], outer[(i + 1) % a], inner[j % b])
                so_far[0] += step[0]
                i, left[0] = i + 1, left[0] - 1
            else:
                self.face(outer[i % a], inner[(j + 1) % b], inner[j % b])
                so_far[1] += step[1]
                j, left[1] = j + 1, left[1] - 1

    def face(self, a, b, c):
        if len({a, b, c}) == 3:
            self.f.append((a, b, c))

    def keep_out(self, base, size):
        """Raise the corners of every face that enters a box around the center, until none does."""
        core = box(tuple(s + 0.04 for s in size))
        core = BVHTree.FromPolygons(core.v, core.f)
        for _ in range(60):
            bad = {f for f, _ in BVHTree.FromPolygons(self.v, self.f).overlap(core)}
            if not bad:
                return
            for k in {k for f in bad for k in self.f[f]}:
                q, h = self.from_[k]
                h = min(1.0, max(0.0, h) + 0.04)
                self.from_[k] = q, h
                self.v[k] = Vector(base.lift(np.array(q)[None], np.array([h]))[0])
        raise ValueError(f"{len(bad)} faces stay inside the box that must be clear. Give the puffs there a smaller edge")

    def shell(self, color):
        return Shell(self.v, self.f, color)._outward()


# --- measuring and pictures --------------------------------------------------------------

@dataclass
class Cloud:
    """The limits of a smoke, in studs. Its origin is the middle of the sphere or box.
    A ball: ball=(smallest, largest distance from the center).
    A wall: wall=(X, Y, Z) of the box, side=(smallest, largest distance of the long sides from the middle plane X = 0),
    core=(X, Y, Z) of a box that must stay inside, curve=how close to an edge of the box the sides may curve away."""
    stands: float                   # how high the origin is above the floor in the game
    ball: tuple = None
    wall: tuple = None
    side: tuple = None
    core: tuple = None
    curve: float = 3

    def verify(self, objects, r):
        """objects: the meshes of the exported file, opened again."""
        verts = [o.matrix_basis @ v.co for o in objects for v in o.data.vertices]
        faces, n = [], 0
        for o in objects:
            faces += [tuple(i + n for i in p.vertices) for p in o.data.polygons]
            n += len(o.data.vertices)
        tree = BVHTree.FromPolygons(verts, faces)
        (self._ball if self.ball else self._wall)(verts, faces, tree, r)

    def _ball(self, verts, faces, tree, r):
        low, high = self.ball
        turn = math.pi * (3 - math.sqrt(5))
        seen, wrong = [], 0
        for i in range(RAYS):
            z = 1 - (2 * i + 1) / RAYS
            w = math.sqrt(1 - z * z)
            hits = _hits(tree, Vector(), Vector((w * math.cos(turn * i), w * math.sin(turn * i), z)))
            wrong += len(hits) != 1
            seen += hits
        near, far = tree.find_nearest(Vector())[3], max(p.length for p in verts)
        # rays can miss a very small fold, the directions of the faces can't
        back = sum((verts[f[1]] - verts[f[0]]).cross(verts[f[2]] - verts[f[0]]).dot(verts[f[0]]) <= 0 for f in faces)
        r.facts["cloud"] = [
            ("Rays from the center", f"{RAYS:,}", ""),
            ("Rays that don't cross the surface exactly once", f"{wrong}", "0"),
            ("Faces that point toward the center", f"{back}", "0"),
            ("Smallest and largest distance of the rays", f"{min(seen):.3f} and {max(seen):.3f}", f"{low:g} to {high:g}"),
            ("Smallest and largest distance of the whole surface", f"{near:.3f} and {far:.3f}", f"{low:g} to {high:g}")]
        if wrong:
            r.error(f"Cloud: {wrong} rays from the center don't cross the surface exactly once")
        if back:
            r.error(f"Cloud: the surface folds over itself, {back} faces point toward the center")
        if near < low - SMALL:
            r.error(f"Cloud: a groove is too deep, the surface comes to {near:.3f} from the center, the least is {low}")
        if far > high + SMALL:
            r.error(f"Cloud: a puff sticks out, to {far:.3f} from the center, the most is {high}")

    def _wall(self, verts, faces, tree, r):
        half, core = Vector(self.wall) / 2, Vector(self.core) / 2
        low, high = self.side
        inner = half.y - self.curve, half.z - self.curve
        steps = lambda a: np.linspace(-a, a, math.ceil(2 * a / GRID) + 1)
        flat, edge, wrong, count = [], [], 0, 0
        for y in steps(core.y - SMALL):
            for z in steps(core.z - SMALL):
                for way in (1, -1):
                    hits = _hits(tree, Vector((0, y, z)), Vector((way, 0, 0)))
                    count += 1
                    wrong += len(hits) != 1
                    (flat if abs(y) <= inner[0] and abs(z) <= inner[1] else edge).extend(hits[:1])
        ends = []
        for k, a in ((1, 2), (2, 1)):
            for t in steps(core[a] - SMALL):
                for way in (1, -1):
                    at, d = Vector(), Vector()
                    at[a], d[k] = t, way
                    hits = _hits(tree, at, d)
                    count += 1
                    wrong += len(hits) != 1
                    ends += [half[k] - h for h in hits[:1]]
        # the exact extremes, between the rays too
        least = math.inf
        for f in faces:
            poly = [verts[i] for i in f]
            for axis, most in ((1, inner[0]), (2, inner[1])):
                for sign in (1, -1):
                    poly = _clip(poly, [most - sign * p[axis] for p in poly]) if poly else poly
            if poly:
                least = min(least, min(abs(p.x) for p in poly))
        out = max(max(abs(p[k]) - half[k] for p in verts) for k in range(3))
        solid = box(tuple(core * 2 - Vector((SMALL,) * 3)))
        cut = len(tree.overlap(BVHTree.FromPolygons(solid.v, solid.f)))
        text = lambda s: " × ".join(f"{x:g}" for x in s)
        r.facts["cloud"] = [
            ("Rays from the middle plane, on a grid of 0.5 or less", f"{count:,}", ""),
            ("Rays that don't cross the surface exactly once", f"{wrong}", "0"),
            ("Long sides, smallest and largest distance of the rays", f"{min(flat, default=0):.3f} and {max(flat, default=0):.3f}", f"{low:g} to {high:g}"),
            ("Long sides, smallest distance of the whole surface", f"{least:.3f}", f"at least {low:g}"),
            (f"Within {self.curve:g} studs of the edges, smallest distance of the rays", f"{min(edge, default=0):.3f}", f"at least {core.x:g}"),
            ("Top, bottom and ends, how far inside the box at most", f"{max(ends, default=0):.3f}", f"at most {half.z - core.z:g}"),
            (f"Faces that enter the {text(self.core)} box", f"{cut}", "0"),
            (f"How far the farthest point is outside the {text(self.wall)} box", f"{max(out, 0):.3f}", "0")]
        if wrong:
            r.error(f"Cloud: {wrong} rays from the middle plane don't cross the surface exactly once")
        if least < low - SMALL:
            r.error(f"Cloud: a groove is too deep, a long side comes to {least:.3f} from the middle plane, the least is {low}")
        if max(flat, default=0) > high + SMALL or out > SMALL:
            r.error(f"Cloud: a puff sticks {out:.3f} out of the box")
        if cut:
            r.error(f"Cloud: {cut} faces enter the {text(self.core)} box in the center")

    def report(self, facts):
        rows = facts.get("cloud", [])
        return ["", "## Limits of the smoke", "", "Measured on the exported file, opened again.", "", "| | Measured | Limit |", "|---|---|---|",
                *(f"| {a} | {b} | {c} |" for a, b, c in rows)] if rows else []

    def pictures(self, s):
        """The smoke on a Sand floor, at the height it has in the game, with a dark player in front of it."""
        from .render import EYE
        floor = -self.stands
        sand = s._helper("oc_sand", [box((600, 600, 0.1), color="Sand")], (0, 0, floor - 0.05))
        sand.hide_render = False
        away = s.floor.location.z
        s.floor.location.z = floor - 50
        s.dummy.hide_render = False
        out = []

        def show(label, way, reach, far, aside=0.0, turn=0.0, up=1.5):
            """way: from the middle to the camera. reach: from the middle to the surface there. aside: along the surface."""
            d = Vector((*way, 0)).normalized()
            across = Vector((-d.y, d.x, 0))
            foot = d * reach + across * aside + Vector((0, 0, floor))
            s.dummy.location = foot + d * 2 + across * min(5, far * 0.25)
            s.dummy.rotation_euler = (0, 0, math.atan2(d.x, -d.y))
            eye = foot + d * far + Vector((0, 0, EYE))
            look = d.copy()
            look.rotate(Matrix.Rotation(math.radians(turn), 3, "Z"))
            out.append((label, s.eye(eye, eye - look * 20 + Vector((0, 0, up * 20 / max(far, 15))), 960, 640)))

        if self.ball:
            b = self.ball[1]
            for name, way in (("FRONT", (0, -1)), ("+X", (1, 0)), ("BACK", (0, 1)), ("-X", (-1, 0))):
                show(f"{name}, FROM 15 STUDS", way, b, 15, up=1.5)
            show("FRONT, FROM 50 STUDS", (0, -1), b, 50, up=1)
            show("BACK AND +X, FROM 50 STUDS", (0.7, 0.7), b, 50, up=1)
            columns = 2
        else:
            x, y = self.wall[0] / 2, self.wall[1] / 2
            show("SIDE -X, FROM 15 STUDS", (-1, 0), x, 15, up=4)
            show("SIDE +X, FROM 15 STUDS", (1, 0), x, 15, up=4)
            show("SIDE -X, FROM 50 STUDS", (-1, 0), x, 50, up=10)
            show("SIDE +X, FROM 50 STUDS", (1, 0), x, 50, up=10)
            show("END -Y, FROM 8 STUDS", (0, -1), y, 8, up=3)
            show("END +Y, FROM 8 STUDS", (0, 1), y, 8, up=3)
            show("ALONG SIDE -X, FROM 15 STUDS", (-1, 0), x, 15, aside=30, turn=-50, up=4)
            show("ALONG SIDE +X, FROM 15 STUDS", (1, 0), x, 15, aside=30, turn=-50, up=4)
            columns = 2
        s.dummy.hide_render = True
        s.dummy.rotation_euler = (0, 0, 0)
        s.floor.location.z = away
        bpy.data.objects.remove(sand)
        return out, columns


def _clip(poly, d):
    """The part of a polygon where the number that belongs to each corner is not negative."""
    out = []
    for k in range(len(poly)):
        p, q, dp, dq = poly[k - 1], poly[k], d[k - 1], d[k]
        if (dp >= 0) != (dq >= 0):
            out.append(p + (q - p) * (dp / (dp - dq)))
        if dq >= 0:
            out.append(q)
    return out


def _hits(tree, start, way):
    out, at, gone = [], start.copy(), 0.0
    while len(out) < 20:
        hit = tree.ray_cast(at, way)
        if hit[0] is None:
            break
        gone += hit[3]
        out.append(gone)
        gone += 1e-4
        at = hit[0] + way * 1e-4
    return out
