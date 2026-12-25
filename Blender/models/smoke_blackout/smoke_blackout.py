"""smoke_blackout: a long, thin wall of round smoke puffs, from Haze's Overclock."""
import math
import os
import random
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc import *

SIZE, CORE = (4, 120, 40), (2.8, 117, 37)
GROUND = -6.7                       # the floor of the game, seen from the middle of the wall

MODEL = Model(
    name="smoke_blackout",
    kind="effect",
    size=SIZE,
    max_triangles=6000,
    colors=["Mist"],
    origin="custom",
    request="Blender/requests/005-effects.md",
    cloud=Cloud(stands=-GROUND, wall=SIZE, side=(1.45, 2), core=CORE),
    closeups=[
        Closeup("side -X", at=(-2, -12, 5), size=26, view=(-1, -0.4, 0.3)),
        Closeup("side +X", at=(2, 20, 5), size=26, view=(1, 0.4, 0.3)),
        Closeup("top edge", at=(0, -30, 18), size=22, view=(-1, -0.4, 0.5)),
        Closeup("end -Y", at=(0, -60, 8), size=20, view=(-0.5, -1, 0.3)),
    ],
    known_problems=[],
    rounds=1,
)

SEED = 38
SIDE_LOW, RIM = 1.49, (0.95, 1.45)  # bottom of the grooves: from the middle plane, and inside the ends and the top
# round puffs on the sides, that hardly touch each other: smallest and largest radius, most of them, power, edge
KINDS = ((5.4, 6.4, 22, 4.8, 3.2), (4, 5, 24, 4.2, 2.8), (2.6, 3.4, 18, 3.2, 2.0))
TOUCH = 0.93                        # 1: they only just touch
BACK = (2.2, 1.4, 0.5, 3, 3.6)      # low puffs in the gaps that are left: smallest gap, extra radius, height, power, edge
WIDE, NARROW, STEP, RIM_POWER = (4.0, 5.8), (2.6, 3.2), 0.98, 1.8      # top edge
WIDE_EDGE, NARROW_EDGE = 2.2, 1.6
END_SIDE, END_MIDDLE, END_ASIDE, END_STEP, END_POWER, END_EDGE = (2.9, 3.5), (3.8, 4.4), 1.5, 0.86, 2.6, 1.3
ASIDE = 0.2                         # how far the puffs of the top lie left or right of the middle plane, at most
LOW_EDGE, BOTTOM_EDGE, END_LOW_EDGE = 6.0, 2.4, 2.4
BOTTOM = 9                          # puffs along the bottom
RINGS = (0.78, 0.46)
WELD = 0.8

class Bank(Slab):
    """A Slab whose grooves stay just as deep where they run over the top and the ends, so the puffs there look stacked."""

    def lift(self, q, h):
        foot, n = self._parts(q)
        across, out = np.abs(n[..., 0]), np.linalg.norm(n[..., 1:], axis=-1)
        square = lambda p: ((across ** p + out ** p) ** (-1 / p))[..., None]
        # under the ground the edge is squarer, so that a few large facets stay outside the core there
        curve = np.where(foot[..., 2] < GROUND - 4, 8, 2.6)
        inside = np.array([0, *((self.half[k] - RIM[k - 1] - self.side) / self.inner[k] for k in (1, 2))])
        low, high = foot * inside + n * self.side * square(8), foot + n * self.r * square(curve)
        return low + (high - low) * np.clip(h, 0, 1)[..., None]


def row(rand, length, wide, narrow, step):
    """Places along a line with wide and narrow humps in an irregular order: (place, radius, height)."""
    out, s, last = [], 0.0, 0
    while s < length:
        small = last != 1 and rand.random() < 0.55
        last = 1 if small else 0
        r = rand.uniform(*(narrow if small else wide))
        s += r * step
        out.append((s, r, rand.uniform(0.35, 0.8) if small else rand.uniform(0.8, 1)))
        s += r * step
    k = length / s
    return [(a * k, r, t) for a, r, t in out]


def fill(base, fixed, rand):
    """Round puffs of three sizes on both long sides, packed like balls, and low ones behind them in the gaps."""
    dice = np.random.default_rng(SEED)
    spot = dice.uniform((-2, -58, GROUND - 2.5), (2, 58, 18), (9000, 3))
    spot[:, 0] = np.where(spot[:, 0] > 0, 2, -2)
    out, room = [], np.full(len(spot), 99.0)        # room: the largest radius that still fits in every spot

    def place(p, r, top, power, edge, touch):
        nonlocal room
        q, n = base.project(np.array([p], float))
        s, k = base.project(spot)
        gap = np.sqrt(((s - q) ** 2).sum(-1) + 4 * (1 - (k * n).sum(-1)) ** 4)
        room = np.minimum(room, gap / touch - r)
        return Puff(tuple(float(x) for x in p), r, top, power, edge)

    for f in fixed:
        place(f.at, f.radius, 1, 2, 1, TOUCH if f.at[2] > GROUND - 3 else 1.1 if abs(f.at[1]) > 58 else 0.85)
    for least, most, count, power, edge in KINDS:
        for _ in range(count):
            r = rand.uniform(least, most)
            if room.max() < r:
                r = float(room.max())
            if r < least:
                break
            fits = np.flatnonzero(room >= r)
            if least > 5:       # the large ones anywhere, the others close to what is there already
                k = dice.choice(fits)
            else:
                k = fits[(room[fits] + dice.uniform(0, 0.4, len(fits))).argmin()]
            out.append(place(spot[k], r, rand.uniform(0.92, 1), power, edge, TOUCH))
    least, extra, top, power, edge = BACK
    while room.max() > least:
        k = int(room.argmax())
        out.append(place(spot[k], float(room[k]) + extra, top, power, edge, 1.0))
    return out


def unfold(base, shell):
    """In a very narrow groove a small triangle can lie folded over its neighbor. Swapping the diagonal between the two
    lays them side by side again. No corner moves, so the shape stays the same."""
    def up(a, b, c):
        a, b, c = shell.v[a], shell.v[b], shell.v[c]
        n = (b - a).cross(c - a)
        out = base.project(np.array((a + b + c) / 3)[None])[1][0]
        return n.normalized().dot(out) if n.length > 1e-6 else -1.0

    faces = [tuple(f) for f in shell.f]
    for _ in range(12):
        side = {(f[k], f[(k + 1) % 3]): i for i, f in enumerate(faces) for k in range(3)}
        done, busy = 0, set()
        for i in [i for i, f in enumerate(faces) if up(*f) < 0.3]:
            best = None
            for k in range(3):
                a, b, c = (faces[i][(k + j) % 3] for j in range(3))
                j = side[b, a]
                d = next(p for p in faces[j] if p not in (a, b))
                if (c, d) in side or (d, c) in side or {i, j} & busy:
                    continue
                new, old = min(up(a, d, c), up(d, b, c)), min(up(*faces[i]), up(*faces[j]))
                if new > old + 0.05 and (best is None or new > best[0]):
                    best = new, j, (a, d, c), (d, b, c)
            if best:
                _, j, faces[i], faces[j] = best
                busy |= {i, j} | {side[e] for f in (faces[i], faces[j]) for p, q in zip(f, f[1:] + f[:1])
                                  for e in ((p, q), (q, p)) if e in side}
                done += 1
        if not done:
            break
    shell.f = faces
    return shell


def build(m):
    base, rand = Bank(SIZE, SIDE_LOW, 0.9), random.Random(SEED)
    fixed = []
    # the outline: top edge, both ends, and a plain bottom under the ground
    for y in (-60, 60):
        fixed.append(Puff((0, y, 20), rand.uniform(4.4, 5), 1, RIM_POWER, WIDE_EDGE))
    for a, r, top in row(rand, 111, WIDE, NARROW, STEP):
        fixed.append(Puff((rand.uniform(-ASIDE, ASIDE), a - 55.5, 20), r, top, RIM_POWER, WIDE_EDGE if r > NARROW[1] else NARROW_EDGE))
    for y in (-60, 60):
        # a stack of puffs that lie left, right and in the middle by turns, from the corner to the ground
        x, z, r, stack = 0, 19, 4.5, []
        while z > GROUND - 1:
            old = x, r
            x = rand.choice([w for w in (-END_ASIDE, -END_ASIDE, -END_ASIDE, 0, END_ASIDE, END_ASIDE, END_ASIDE) if w != x]) if stack else 0
            r = rand.uniform(*(END_SIDE if x else END_MIDDLE))
            z -= math.sqrt((END_STEP * (r + old[1])) ** 2 - (1.2 * (x - old[0])) ** 2)
            stack.append((x, z, r))
        k = (19 + 12.5 - 0.85 * (r + 5)) / (19 - z)
        for x, z, r in stack:
            fixed.append(Puff((x, y, 19 - (19 - z) * k), r, rand.uniform(0.85, 1), END_POWER, END_EDGE))
        fixed.append(Puff((0, y, -12.5), 5, 0.9, 3, END_LOW_EDGE))
        fixed.append(Puff((0, y, -20), 5, 0.9, 3, END_LOW_EDGE))
    for k in range(BOTTOM):
        fixed.append(Puff((0, -48 + k * 96 / (BOTTOM - 1), -20), 77 / BOTTOM, 1, 3, BOTTOM_EDGE))
    # under the ground: large and plain
    for x in (-2, 2):
        for k in range(6):
            fixed.append(Puff((x, -48.5 + k * 19.4 + rand.uniform(-1, 1), -13.5 + rand.uniform(-0.5, 0.5)), 8.6, 0.8, 3, LOW_EDGE))
    m.part().add(unfold(base, puffs(base, fixed + fill(base, fixed, rand), 2.5, rings=RINGS, weld=WELD, clear=CORE)))

run(MODEL, build)
