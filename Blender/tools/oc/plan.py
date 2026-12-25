"""Whole maps in plain blocks, made from a layout file in Docs/maps.

The layout uses Roblox directions: x to the east, z to the south, y up. In Blender that is x -> -X, z -> Y, y -> Z,
which is a turn and not a mirror image. Everything here takes plan coordinates and `spot()` does the change.
The layout must use whole studs. All checks are done on the exported file and on the written collision list.
"""
import json
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector, geometry
from mathutils.bvhtree import BVHTree

from .shapes import Shell, box

ROOT = Path(__file__).resolve().parents[3]
TILE = 8             # studs, one square of the floor
BEYOND = 16          # buildings reach this far past the playable part
BASE = -8            # the underside of floors and buildings
WATER, WATER_BASE = -6, -7
RAIL_HIGH, RAIL_THICK, RAIL_LOW = 3, 0.5, -1
RAMP_THICK = 2
EYE, TALL = 4.5, 5.15
EXACT = 0.05
NOTHING, SEA, BUILDING, FLOOR = range(4)
SIDES = ((1, 0), (-1, 0), (0, 1), (0, -1))
FACING = {"east": (1, 0), "west": (-1, 0), "south": (0, 1), "north": (0, -1)}


def spot(x, h, z):
    """Plan position -> Blender."""
    return Vector((-x, z, h))


def pbox(size, at=None, base=None, color="Cream", rot=(0, 0, 0), taper=1.0):
    """A box in plan terms. size = (x, height, z). at = center (x, h, z), or base = center of the bottom."""
    s = (size[0], size[2], size[1])
    return box(s, spot(*at) if at else (0, 0, 0), color, rot=rot, taper=taper, base=spot(*base) if base else None)


@dataclass
class Eye:
    """A picture at eye height. at and dummy are plan positions (x, z). The camera looks at the dummy."""
    label: str
    at: tuple
    dummy: tuple
    sheet: str = "eyes"             # pictures with the same name share a sheet
    least: float = 24               # studs to the player, less only where a place has no room for it


@dataclass
class Map:
    file: str                       # the layout, seen from the repo root
    groups: dict                    # mesh name -> ids of its areas
    walls: dict                     # mesh name -> color of the walls you see from it
    floors: dict                    # mesh name -> the two colors of its floor
    roofs: dict                     # mesh name -> color of the roofs
    rooms: tuple                    # areas that the openings lead into
    floor_of: dict = field(default_factory=dict)   # area id -> the two colors of only this area
    bands: dict = field(default_factory=dict)   # area id -> color of the band along the top of its walls
    band: float = 2
    roof: float = 16
    leave_out: tuple = ()           # cover that is not made
    over_floor: tuple = ()          # landmarks that may cross the playable part
    frame: str = "Cream Light"
    quay: str = "Stone"             # the wall below the street, beside water
    water: str = "Teal Dark"
    full: str = "Stone"
    low: str = "Mist Light"
    low_height: float = 4
    cover_colors: dict = field(default_factory=dict)   # cover name -> its own color instead of full or low
    also: dict = field(default_factory=dict)    # file ending -> mesh names that also get a file of their own
    eyes: list = field(default_factory=list)

    def __post_init__(self):
        self.letters = []
        d = self.data = json.loads((ROOT / self.file).read_text(encoding="utf-8"))
        numbers = [v for a in d["areas"] + d["cover"] for v in a["rect"]] + [v for r in d["water"] for v in r]
        if any(v != int(v) for v in numbers):
            raise ValueError("The layout has sizes that are not whole studs. The map tools can't build those")
        self.areas = d["areas"]
        ids = [a["id"] for a in self.areas]
        given = [i for g in self.groups.values() for i in g]
        if sorted(ids) != sorted(given):
            raise ValueError(f"These areas are not in exactly one group: {sorted(set(ids) ^ set(given)) or 'one is there twice'}")
        self.names = list(self.groups)
        self.group_of = [next(k for k, g in enumerate(self.groups.values()) if i in g) for i in ids]
        r = np.array([a["rect"] for a in self.areas])
        self.play = [int(v) for v in (r[:, 0].min(), r[:, 1].min(), r[:, 2].max(), r[:, 3].max())]
        x0, z0, x1, z1 = self.play
        land = (x0 - BEYOND, z0 - BEYOND, x1 + BEYOND, z1 + BEYOND)
        w = np.array([land, *d["water"]])
        self.x0, self.z0 = int(w[:, 0].min()) - 1, int(w[:, 1].min()) - 1
        self.shape = int(w[:, 2].max()) + 1 - self.x0, int(w[:, 3].max()) + 1 - self.z0
        self.kind = np.full(self.shape, NOTHING)
        self.kind[self.cut(land)] = BUILDING
        for rect in d["water"]:
            self.kind[self.cut(rect)] = SEA
        self.area = np.full(self.shape, -1)
        self.height = np.zeros(self.shape)      # the blocks, with a ramp as a hole down to its lower end
        self.height[self.kind == BUILDING] = self.roof
        self.height[self.kind == SEA] = WATER
        for i, a in enumerate(self.areas):
            c = self.cut(a["rect"])
            self.kind[c], self.area[c] = FLOOR, i
            self.height[c] = min(a["ramp"]["from"], a["ramp"]["to"]) if "ramp" in a else a["height"]
        for a in self.areas:
            if "ramp" in a and (self.area[self.cut(a["rect"])] != self.areas.index(a)).any():
                raise ValueError(f"Another area lies on top of the ramp {a['id']}")
        self._owners()
        self._frames()
        self.cover = []
        twice = Counter(c["what"] for c in d["cover"])
        for c in d["cover"]:
            if c["what"] in self.leave_out:
                continue
            here = self.cut(c["rect"])
            if (self.kind[here] != FLOOR).any() or len(set(self.height[here].flat)) != 1 or any("ramp" in self.areas[i] for i in set(self.area[here].flat)):
                raise ValueError(f"{c['what']} does not stand on one flat floor")
            name = "cover_" + re.sub(r"[^a-z0-9]+", "_", c["what"].lower()).strip("_")
            if twice[c["what"]] > 1:
                name += self._side(c, [o for o in d["cover"] if o["what"] == c["what"] and o is not c])
            self.cover.append((name, c["rect"], float(self.height[here].flat[0]), c["height"]))
        if len({c[0] for c in self.cover}) != len(self.cover):
            raise ValueError("Two cover items get the same name")
        if set(self.cover_colors) - {c[0] for c in self.cover}:
            raise ValueError(f"There is no cover called {sorted(set(self.cover_colors) - {c[0] for c in self.cover})}")

    # --- the plan as a grid of one stud ---
    def cut(self, rect):
        x0, z0, x1, z1 = (int(v) for v in rect)
        return np.s_[x0 - self.x0:x1 - self.x0, z0 - self.z0:z1 - self.z0]

    @staticmethod
    def _side(c, others):
        mid = lambda o, k: (o["rect"][k] + o["rect"][k + 2]) / 2
        for k, (less, more) in enumerate((("_west", "_east"), ("_north", "_south"))):
            if all(mid(c, k) < mid(o, k) for o in others):
                return less
            if all(mid(c, k) > mid(o, k) for o in others):
                return more
        raise ValueError(f"No clear name for the {c['what']} at {c['rect']}")

    def _owners(self):
        """Every building belongs to the area beside it, and is divided about halfway."""
        self.owner = np.full(self.shape, -1)
        on = self.kind == FLOOR
        self.owner[on] = np.array(self.group_of)[self.area[on]]
        land = np.argwhere((self.kind == BUILDING) | on)
        lines = []
        for k, first in enumerate((self.x0, self.z0)):
            edges = {int(land[:, k].min()), int(land[:, k].max()) + 1}
            rects = [a["rect"] for a in self.areas] + self.data["water"]
            edges |= {e for r in rects for e in (int(r[k]) - first, int(r[k + 2]) - first) if min(edges) < e < max(edges)}
            edges = sorted(edges)
            lines.append(sorted(set(edges) | {(a + b) // 2 for a, b in zip(edges, edges[1:])}))
        rects = np.array([a["rect"] for a in self.areas], float)
        for i0, i1 in zip(lines[0], lines[0][1:]):
            for j0, j1 in zip(lines[1], lines[1][1:]):
                if self.kind[i0, j0] == BUILDING:
                    x, z = (i0 + i1) / 2 + self.x0, (j0 + j1) / 2 + self.z0
                    away = np.hypot(np.maximum(0, np.maximum(rects[:, 0] - x, x - rects[:, 2])),
                                    np.maximum(0, np.maximum(rects[:, 1] - z, z - rects[:, 3])))
                    self.owner[i0:i1, j0:j1] = self.group_of[int(away.argmin())]
        # two blocks of one mesh may not touch in only a corner, because that edge would have four faces
        for _ in range(20):
            clean = True
            for i in lines[0][1:-1]:
                for j in lines[1][1:-1]:
                    a, b, c, d = self.owner[i - 1, j - 1], self.owner[i, j - 1], self.owner[i - 1, j], self.owner[i, j]
                    if (a == d and a not in (b, c)) or (b == c and b not in (a, d)):
                        for (p, q), new in (((i, j), b), ((i - 1, j - 1), b), ((i, j - 1), a), ((i - 1, j), a)):
                            if self.kind[p, q] == BUILDING and new >= 0 and new != self.owner[p, q]:
                                m = next(n for n in range(len(lines[0]) - 1) if lines[0][n] <= p < lines[0][n + 1])
                                n = next(n for n in range(len(lines[1]) - 1) if lines[1][n] <= q < lines[1][n + 1])
                                self.owner[lines[0][m]:lines[0][m + 1], lines[1][n]:lines[1][n + 1]] = new
                                clean = False
                                break
            if clean:
                break

    def _frames(self):
        """The pieces of wall, one stud wide, that get a light frame: (cell, side)."""
        self.framed, self.ends = set(), []
        for o in self.data["openings"]:
            x0, z0, x1, z1 = o["line"]
            for x, z in ((x0, z0), (x1, z1)):
                self.ends.append((x, z))
                for dx, dz in SIDES:
                    found = []
                    for t in (-1, 0):
                        cell = (x - (dx > 0), z + t) if dx else (x + t, z - (dz > 0))
                        i, j = int(cell[0]) - self.x0, int(cell[1]) - self.z0
                        if self.kind[i, j] == BUILDING and self.kind[i + dx, j + dz] == FLOOR:
                            found.append(((i, j, dx, dz), self.areas[self.area[i + dx, j + dz]]["id"] in self.rooms))
                    if len(found) == 2:  # a wall that runs straight on: only the part outside the room
                        found = [f for f in found if not f[1]][:1] or found[:1]
                    self.framed |= {f[0] for f in found}

    # --- the blocks ---
    def _side_color(self, i, j, dx, dz, low):
        a, b = i + dx, j + dz
        own = self.walls[self.names[self.owner[i, j]]]
        if self.kind[a, b] == FLOOR and low >= self.height[a, b]:
            if self.kind[i, j] == BUILDING:
                if (i, j, dx, dz) in self.framed:
                    return self.frame
                if low >= self.roof - self.band and self.areas[self.area[a, b]]["id"] in self.bands:
                    return self.bands[self.areas[self.area[a, b]]["id"]]
            return self.walls[self.names[self.group_of[self.area[a, b]]]]
        return self.quay if self.kind[a, b] == SEA and low < 0 else own

    def _blocks(self, mask, base, top_color, side_color, levels=()):
        """The closed skin around all cells of a mask, from base up to their height."""
        polys, ids = [], {}
        key = np.zeros(self.shape, int)
        for i, j in np.argwhere(mask):
            key[i, j] = ids.setdefault((float(self.height[i, j]), top_color(i, j)), len(ids) + 1)
        kinds = {v: k for k, v in ids.items()}
        for i0, j0, i1, j1, k in rectangles(key):
            h, color = kinds[k]
            x0, z0, x1, z1 = i0 + self.x0, j0 + self.z0, i1 + self.x0, j1 + self.z0
            polys.append(_poly([(x0, h, z0), (x1, h, z0), (x1, h, z1), (x0, h, z1)], (0, 1, 0), color))
        for i0, j0, i1, j1, _ in rectangles(mask.astype(int)):
            x0, z0, x1, z1 = i0 + self.x0, j0 + self.z0, i1 + self.x0, j1 + self.z0
            polys.append(_poly([(x0, base, z0), (x1, base, z0), (x1, base, z1), (x0, base, z1)], (0, -1, 0), top_color(i0, j0)))
        steps = sorted({base, *levels, *self.height[mask].tolist()} | {float(h) for h in set(self.height[self.kind == FLOOR].flat)} | {0.0, float(WATER)})
        steps = [s for s in steps if base <= s <= self.height[mask].max()]
        for dx, dz in SIDES:
            planes = defaultdict(dict)
            for i, j in np.argwhere(mask):
                a, b = i + dx, j + dz
                low, high = self.height[a, b] if mask[a, b] else base, self.height[i, j]
                if high > low:
                    planes[(i + (dx > 0)) if dx else (j + (dz > 0))][j if dx else i] = [
                        side_color(i, j, dx, dz, s) if low <= s < high else None for s in steps[:-1]]
            for plane, strip in planes.items():
                first, last, ids = min(strip), max(strip), {}
                key = np.zeros((last - first + 1, len(steps) - 1), int)
                for t, colors in strip.items():
                    for n, c in enumerate(colors):
                        if c:
                            key[t - first, n] = ids.setdefault(c, len(ids) + 1)
                kinds = {v: k for k, v in ids.items()}
                for t0, n0, t1, n1, k in rectangles(key):
                    u0, u1, h0, h1 = t0 + first, t1 + first, steps[n0], steps[n1]
                    if dx:
                        x = plane + self.x0
                        pts = [(x, h, z + self.z0) for h, z in ((h0, u0), (h0, u1), (h1, u1), (h1, u0))]
                    else:
                        z = plane + self.z0
                        pts = [(x + self.x0, h, z) for h, x in ((h0, u0), (h0, u1), (h1, u1), (h1, u0))]
                    polys.append(_poly(pts, (dx, 0, dz), kinds[k]))
        return close(polys)

    def _tile(self, x, z):
        area = self.area[math.floor(x) - self.x0, math.floor(z) - self.z0]
        pair = self.floor_of.get(self.areas[area]["id"]) or self.floors[self.names[self.group_of[area]]]
        return pair[(math.floor(x / TILE) + math.floor(z / TILE)) % 2]

    def _ramp(self, a, group):
        """A wedge that fills the hole at a ramp."""
        r, (x0, z0, x1, z1) = a["ramp"], a["rect"]
        along = r["axis"] == "x"
        a0, a1, b0, b1 = (x0, x1, z0, z1) if along else (z0, z1, x0, x1)
        at = lambda s, h, t: (s, h, t) if along else (t, h, s)
        rise = lambda s: r["from"] + (s - a0) / (a1 - a0) * (r["to"] - r["from"])
        low = min(r["from"], r["to"])
        top, end = (a0, a1) if r["from"] > r["to"] else (a1, a0)
        cuts = lambda p, q: [p, *(t for t in range(math.floor(p / TILE) * TILE, math.ceil(q / TILE) * TILE, TILE) if p < t < q), q]
        polys = []
        for s0, s1 in zip(cuts(a0, a1), cuts(a0, a1)[1:]):
            for t0, t1 in zip(cuts(b0, b1), cuts(b0, b1)[1:]):
                x, _, z = at((s0 + s1) / 2, 0, (t0 + t1) / 2)
                polys.append(_poly([at(s0, rise(s0), t0), at(s1, rise(s1), t0), at(s1, rise(s1), t1), at(s0, rise(s0), t1)],
                                   (0, 1, 0), self._tile(x, z)))
        plain = self.walls[group]
        polys.append(_poly([at(a0, low, b0), at(a1, low, b0), at(a1, low, b1), at(a0, low, b1)], (0, -1, 0), plain))
        high = rise(top)
        polys.append(_poly([at(top, low, b0), at(top, high, b0), at(top, high, b1), at(top, low, b1)], at(top - end, 0, 0), plain))
        for t, out in ((b0, -1), (b1, 1)):
            polys.append(_poly([at(top, low, t), at(end, low, t), at(top, high, t)], at(0, 0, out), plain))
        return close(polys)

    def rails(self):
        """The railings as plan boxes: (group, framed, x0, z0, x1, z1)."""
        n = round(1 / RAIL_THICK)
        big = lambda a: a.repeat(n, 0).repeat(n, 1)
        floor, sea, owner = big(self.kind == FLOOR), big(self.kind == SEA), big(self.owner)
        found = np.full(floor.shape, -1)
        for dx, dz in SIDES:
            beside = np.roll(floor, (dx, dz), (0, 1)) & sea
            found = np.where(beside & (found < 0), np.roll(owner, (dx, dz), (0, 1)), found)
        straight = found.copy()
        for dx in (1, -1):  # an outer corner, with water on both sides of it
            for dz in (1, -1):
                sides = np.roll(straight, dx, 0), np.roll(straight, dz, 1)
                corner = sea & (straight < 0) & np.roll(floor, (dx, dz), (0, 1)) & (sides[0] >= 0) & (sides[1] >= 0)
                found = np.where(corner, sides[0], found)
        key = np.zeros(found.shape, int)
        for i, j in np.argwhere(found >= 0):
            x, z = (i + 0.5) / n + self.x0, (j + 0.5) / n + self.z0
            light = any(max(abs(x - a), abs(z - b)) < 1 for a, b in self.ends)
            key[i, j] = found[i, j] * 2 + light + 1
        return [(self.names[(k - 1) // 2], bool((k - 1) % 2), i0 / n + self.x0, j0 / n + self.z0, i1 / n + self.x0, j1 / n + self.z0)
                for i0, j0, i1, j1, k in rectangles(key)]

    def build(self, m):
        """Adds the floors, buildings, water, railings and cover to the model. Returns the parts by name."""
        parts = {}
        rails = self.rails()
        for k, g in enumerate(self.names):
            p = parts[g] = m.part(g)

            def top(i, j, g=g):
                return self._tile(i + self.x0, j + self.z0) if self.kind[i, j] == FLOOR else self.roofs[g]
            p.add(self._blocks(self.owner == k, BASE, top, self._side_color, (self.roof - self.band,)))
            for a in self.areas:
                if "ramp" in a and a["id"] in self.groups[g]:
                    p.add(self._ramp(a, g))
            for name, light, x0, z0, x1, z1 in rails:
                if name == g:
                    p.add(pbox((x1 - x0, RAIL_HIGH - RAIL_LOW, z1 - z0), base=((x0 + x1) / 2, RAIL_LOW, (z0 + z1) / 2),
                               color=self.frame if light else self.walls[g]))
        flat = lambda *_: self.water
        if (self.kind == SEA).any():
            parts["water"] = m.part("water")
            parts["water"].add(self._blocks(self.kind == SEA, WATER_BASE, flat, flat))
        for name, (x0, z0, x1, z1), floor, high in self.cover:
            at = ((x0 + x1) / 2, floor, (z0 + z1) / 2)
            parts[name] = m.part(name, origin=spot(*at))
            parts[name].add(pbox((x1 - x0, high, z1 - z0), base=at, color=self.cover_colors.get(name) or (self.low if high <= self.low_height else self.full)))
        return parts

    def letter(self, part, text, at, facing, high=6, thick=0.2, color="Ink"):
        """A flat letter A or B on a wall. at = the point of the wall behind the middle of its underside, (x, h, z).
        facing: the side the letter looks at, such as "south" for a letter on the northern wall of a room."""
        s = letter(text, high, thick + 0.03, color)          # faces the front, which is north in the plan
        w = max(p.x for p in s.v)
        s.rotate(z={"north": 0, "south": 180, "east": -90, "west": 90}[facing])
        dx, dz = FACING[facing]
        p = spot(*at) + Vector((-dx, dz, 0)) * ((thick - 0.03) / 2)
        part.add(s.move(*p))
        along = (abs(dz), abs(dx))
        self.letters.append(dict(text=text, at=tuple(at), facing=facing, thick=thick, high=high,
                                 rect=(at[0] - along[0] * w - 1, at[2] - along[1] * w - 1, at[0] + along[0] * w + 1, at[2] + along[1] * w + 1),
                                 points=[(at[0] + along[0] * w * u + dx * (thick + 0.05), at[1] + high * v, at[2] + along[1] * w * u + dz * (thick + 0.05))
                                         for u in (-0.8, -0.4, 0, 0.4, 0.8) for v in (0.1, 0.3, 0.5, 0.7, 0.9)]))

    # --- collision ---
    def collision(self):
        """Plain boxes in plan coordinates."""
        out = []

        def add(name, x0, z0, x1, z1, low, high):
            out.append(dict(name=name, center=[(x0 + x1) / 2, (low + high) / 2, (z0 + z1) / 2], size=[x1 - x0, high - low, z1 - z0], rotation=[0, 0, 0]))
        ramps = [i for i, a in enumerate(self.areas) if "ramp" in a]
        land, sloped = (self.kind == BUILDING) | (self.kind == FLOOR), np.isin(self.area, ramps)
        level = np.where(self.kind == BUILDING, 0, self.height)  # the floor of the street goes on under the buildings
        for h in sorted(set(level[land & ~sloped].tolist()), reverse=True):
            name = "floor_street" if h == 0 else f"floor_{'low' if h < 0 else 'high'}"
            for n, (i0, j0, i1, j1, _) in enumerate(rectangles((land & ~sloped & (level == h)).astype(int)), 1):
                add(f"{name}_{n}", i0 + self.x0, j0 + self.z0, i1 + self.x0, j1 + self.z0, BASE, h)
        for i in ramps:
            a = self.areas[i]
            r, (x0, z0, x1, z1) = a["ramp"], a["rect"]
            along = r["axis"] == "x"
            run, rise = (x1 - x0) if along else (z1 - z0), r["to"] - r["from"]
            long, tilt = math.hypot(run, rise), math.atan2(rise, run)
            # half the thickness below the middle of the slope, square to it
            down = (math.sin(tilt) * RAMP_THICK / 2, -math.cos(tilt) * RAMP_THICK / 2)
            middle = [(x0 + x1) / 2, (r["from"] + r["to"]) / 2 + down[1], (z0 + z1) / 2]
            middle[0 if along else 2] += down[0]
            out.append(dict(name=f"ramp_{a['id'].removesuffix('_ramp')}", center=[round(v, 5) for v in middle],
                            size=[round(long, 5), RAMP_THICK, z1 - z0] if along else [x1 - x0, RAMP_THICK, round(long, 5)],
                            rotation=[0, 0, round(math.degrees(tilt), 5)] if along else [round(-math.degrees(tilt), 5), 0, 0]))
        for n, (i0, j0, i1, j1) in enumerate(_largest(self.kind == BUILDING), 1):
            add(f"building_{n}", i0 + self.x0, j0 + self.z0, i1 + self.x0, j1 + self.z0, 0, self.roof)
        count = Counter()
        for g, x0, z0, x1, z1 in _joined(self.rails()):
            count[g] += 1
            add(f"railing_{g}_{count[g]}", x0, z0, x1, z1, RAIL_LOW, RAIL_HIGH)
        for name, (x0, z0, x1, z1), floor, high in self.cover:
            add(name, x0, z0, x1, z1, floor, floor + high)
        return out

    # --- checks on the finished files ---
    def expected(self, x, z):
        """The height of the plan at a point: floor plus cover, without what is left out."""
        i, j = math.floor(x) - self.x0, math.floor(z) - self.z0
        if self.kind[i, j] != FLOOR:
            return self.roof
        a = self.areas[self.area[i, j]]
        h = self.height[i, j]
        if "ramp" in a:
            r, (x0, z0, x1, z1) = a["ramp"], a["rect"]
            t = (x - x0) / (x1 - x0) if r["axis"] == "x" else (z - z0) / (z1 - z0)
            h = r["from"] + t * (r["to"] - r["from"])
        return h + next((high for _, (x0, z0, x1, z1), _, high in self.cover if x0 <= x < x1 and z0 <= z < z1), 0)

    def verify(self, objects, boxes, r):
        """objects: the meshes of the exported file, opened again. boxes: the collision list as read from its file."""
        facts = r.facts["map"] = {}
        own = lambda part: [o for o in objects if part(o.data.name)]
        landmark = lambda n: "_landmark_" in n
        model, crates = tree(own(lambda n: not landmark(n))), _box_tree(boxes)
        inside = np.argwhere(self.kind == FLOOR)
        letters = [l["rect"] for l in self.letters]
        rows = []
        for what, t in (("visible model", model), ("collision list", crates)):
            wrong, edges, seen, worst = [], [], 0, 0.0
            for i, j in inside:
                x, z = i + self.x0, j + self.z0
                skip = any(a - 1 < x < c and b - 1 < z < d for a, b, c, d in letters)
                for u in (0.5, EXACT, 1 - EXACT):
                    for v in (0.5, EXACT, 1 - EXACT):
                        middle = u == v == 0.5
                        if not middle and skip:
                            continue
                        seen += not middle
                        hit = t.ray_cast(spot(x + u, 100, z + v), Vector((0, 0, -1)))
                        off = abs(hit[0].z - self.expected(x + u, z + v)) if hit[0] else math.inf
                        worst = max(worst, off)
                        if off > EXACT:
                            (wrong if middle else edges).append((x + u, z + v))
            rows.append((what, len(inside), len(wrong), seen, len(edges), worst))
            for name, found in (("the middle of squares", wrong), ("points 0.05 from the edge of squares", edges)):
                if found:
                    r.error(f"{what}: {len(found)} heights at {name} differ from the plan. First at plan {found[:3]}")
            out = 0
            for i, j in np.argwhere(self.kind == BUILDING):
                hit = t.ray_cast(spot(i + self.x0 + 0.5, 100, j + self.z0 + 0.5), Vector((0, 0, -1)))
                out += not hit[0] or abs(hit[0].z - self.roof) > EXACT
            if out:
                r.error(f"{what}: {out} squares of building are not {self.roof} high")
        facts["heights"] = rows

        facts["openings"] = []
        for o in self.data["openings"]:
            x0, z0, x1, z1 = o["line"]
            a, b = Vector((x0, z0)), Vector((x1, z1))
            d, length = (b - a).normalized(), (b - a).length
            for what, t in (("visible model", model), ("collision list", crates)):
                least, most = -math.inf, math.inf
                for s in (-0.3, 0.3):
                    p = (a + b) / 2 + Vector((-d.y, d.x)) * s
                    start = spot(p.x, self.expected(p.x, p.y) + 2, p.y)
                    way = spot(d.x, 0, d.y)
                    most = min(most, t.ray_cast(start, way)[3] or math.inf)
                    least = max(least, -(t.ray_cast(start, -way)[3] or math.inf))
                wide = most - least
                facts["openings"].append((o["id"], what, length, wide))
                if abs(wide - length) > EXACT or abs(most + least) > 2 * EXACT:
                    r.error(f"Opening {o['id']}: {wide:.2f} wide in the {what}, the plan says {length:g}")

        everything = tree(objects)
        facts["landmarks"] = []
        for o in own(landmark):
            name = o.data.name.split("_landmark_")[1]
            pts = [o.matrix_basis @ v.co for v in o.data.vertices]
            top, t, over, lowest = max(p.z for p in pts), tree([o]), 0, math.inf
            for i, j in inside:
                x, z = i + self.x0 + 0.5, j + self.z0 + 0.5
                floor = self.expected(x, z)
                covered = any(x0 <= x < x1 and z0 <= z < z1 for _, (x0, z0, x1, z1), _, _ in self.cover)
                hit = t.ray_cast(spot(x, floor - 0.05, z), Vector((0, 0, 1)))
                if hit[0] and not covered:
                    over += 1
                    lowest = min(lowest, hit[0].z - floor)
            facts["landmarks"].append((name, top, over, lowest))
            if not 25 <= round(top, 3) <= 35:
                r.error(f"Landmark {name}: its top is at {top:.1f}, it must be between 25 and 35")
            if over and name not in self.over_floor:
                r.error(f"Landmark {name} hangs above {over} squares of the playable part")
            if lowest < 14 - 1e-3:
                r.error(f"Landmark {name} hangs {lowest:.1f} above a floor, it must be at least 14")

        facts["letters"] = []
        for l in self.letters:
            wall = l["at"]
            dx, dz = FACING[l["facing"]]
            above = l["at"][1] - self.expected(wall[0] + dx * 0.5, wall[2] + dz * 0.5)
            if above < 7:
                r.error(f"Letter {l['text']} starts {above:.1f} above the floor, it must be at least 7")
            if l["thick"] > 0.25:
                r.error(f"Letter {l['text']} is {l['thick']} thick, at most 0.25")
            seen = []
            for o in self.data["openings"]:
                if o.get("site") == l["text"]:
                    seen.append((f"{o['id']} {o['name']}", self.sight(everything, o["line"], l["points"], l["facing"])))
            facts["letters"].append((l["text"], above, seen))
            for name, part in seen:
                if part == 0:
                    r.warn(f"Letter {l['text']} can't be seen from {name}")
        for e in self.eyes:
            spots = [(x, self.expected(x, z), z) for x, z in (e.at, e.dummy)]
            for x, h, z in spots:
                i, j = math.floor(x) - self.x0, math.floor(z) - self.z0
                if self.kind[i, j] != FLOOR or any(a <= x < c and b <= z < d for _, (a, b, c, d), _, _ in self.cover):
                    r.error(f"Picture {e.label}: nobody can stand at plan {x:g}, {z:g}")
            a, b = spot(*spots[0]) + Vector((0, 0, EYE)), spot(*spots[1]) + Vector((0, 0, EYE))
            if everything.ray_cast(a, (b - a).normalized(), (b - a).length)[0]:
                r.warn(f"Picture {e.label}: the player is hidden")
            if not e.least <= (b - a).length <= 36:
                r.warn(f"Picture {e.label}: the player is {(b - a).length:.0f} studs away instead of about 30")
        facts["meshes"] = []
        for o in sorted(objects, key=lambda o: o.data.name):
            pts = np.array([to_plan(o.matrix_basis @ v.co) for v in o.data.vertices])
            facts["meshes"].append((o.data.name, (pts.min(0) + pts.max(0)) / 2, np.ptp(pts, 0)))
        facts["boxes"] = len(boxes)

    def sight(self, t, line, points, facing):
        """Which part of some points on a wall a player sees, at best, somewhere in an opening. Not along the wall."""
        out = spot(FACING[facing][0], 0, FACING[facing][1])
        x0, z0, x1, z1 = line
        best = 0
        for k in (0.1, 0.3, 0.5, 0.7, 0.9):
            x, z = x0 + (x1 - x0) * k, z0 + (z1 - z0) * k
            eye = spot(x, self.expected(x, z) + EYE, z)
            free = 0
            for p in points:
                way = spot(*p) - eye
                hit = t.ray_cast(eye, way.normalized(), way.length - 0.02)
                free += hit[0] is None and -way.normalized().dot(out) > 0.25
            best = max(best, free / len(points))
        return best

    def report(self, facts):
        f = facts.get("map")
        if not f:
            return []
        x0, z0, x1, z1 = self.play
        lines = ["", "## Compared with the plan", "",
                 f"The playable part is {x1 - x0} × {z1 - z0} studs. Measured on the exported file, opened again, and on the collision list as it was written. "
                 "Landmarks were taken away for this measurement, so no square had to be left out." + (f" Not built, so the bare floor is measured there: {', '.join(self.leave_out)}." if self.leave_out else ""), "",
                 "| | Squares | More than 0.05 off in the middle | Points 0.05 from the edges of squares | More than 0.05 off | Largest difference |", "|---|---|---|---|---|---|"]
        lines += [f"| {w} | {n:,} | {bad} | {m:,} | {bad2} | {worst:.4f} |" for w, n, bad, m, bad2, worst in f["heights"]]
        lines += ["", "| Opening | Plan | Visible model | Collision list |", "|---|---|---|---|"]
        for o in self.data["openings"]:
            got = [(length, w) for i, _, length, w in f["openings"] if i == o["id"]]
            lines.append(f"| {o['id']} {o['name']} | {got[0][0]:g} | {got[0][1]:.2f} | {got[1][1]:.2f} |")
        lines += ["", "| Landmark | Top | Squares of the playable part below it | Lowest point above a floor |", "|---|---|---|---|"]
        lines += [f"| {n} | {top:.1f} | {over} | {f'{low:.1f}' if over else ''} |" for n, top, over, low in f["landmarks"]]
        lines += ["", "| Letter | Underside above the floor | Seen from, at the best place in the opening |", "|---|---|---|"]
        lines += [f"| {t} | {h:.1f} | {', '.join(f'{n}: {p:.0%}' for n, p in seen)} |" for t, h, seen in f["letters"]]
        lines += ["", "## Meshes in plan coordinates", "", "x is east, y is height, z is south, as in Roblox.", "",
                  "| Mesh | Center (x, y, z) | Size (x, y, z) |", "|---|---|---|"]
        show = lambda a: ", ".join(f"{round(float(v), 2) + 0:g}" for v in a)
        lines += [f"| `{n}` | {show(c)} | {show(s)} |" for n, c, s in f["meshes"]]
        lines += ["", "## Collision list", "",
                  f"{f['boxes']} boxes in plan coordinates. The rotation is in degrees and only used by the ramps, each around one axis: "
                  "`CFrame.new(center) * CFrame.Angles(math.rad(x), math.rad(y), math.rad(z))`. A positive turn around z lifts the eastern end, "
                  "a positive turn around x lowers the southern end. "
                  "The top of a ramp's box runs exactly from one floor edge to the other. Water has no collision."]
        return lines

    # --- pictures ---
    def sheets(self, studio, folder, boxes):
        from .render import save_sheet
        s, files = studio, []
        s.floor.hide_render = True
        cam = s.cam

        def sun(way):
            s.sun.rotation_euler = Vector(way).to_track_quat("Z", "Y").to_euler()

        def look(at, target, w, h, fov):
            cam.location = at
            cam.rotation_euler = (Vector(at) - Vector(target)).to_track_quat("Z", "Y").to_euler()
            cam.data.type, cam.data.sensor_fit, cam.data.angle = "PERSP", "VERTICAL", math.radians(fov)
            return s._render(w, h, (191, 224, 242))

        def above(x0, z0, x1, z1, w, h):
            sun((0.12, 0.12, 1))
            cam.location = spot((x0 + x1) / 2, 200, (z0 + z1) / 2)
            cam.rotation_euler = (0, 0, math.pi)  # north is up, so east is on the right
            cam.data.type, cam.data.sensor_fit, cam.data.ortho_scale = "ORTHO", "HORIZONTAL", x1 - x0
            return s._render(w, h, (191, 224, 242))

        def save(name, panels, columns):
            path = folder / f"preview_{len(files) + 1}_{name}.png"
            save_sheet(path, f"{s.model.name}: {name}", panels, columns)
            files.append(path)

        x0, z0, x1, z1 = (v + e for v, e in zip(self.play, (-10, -10, 10, 10)))
        wide, high = (x1 - x0) * 5, (z1 - z0) * 5
        panels = [("MODEL FROM ABOVE  (north is up)", above(x0, z0, x1, z1, wide, high))]
        picture = (ROOT / self.file).with_suffix(".png")
        if picture.exists():
            image = bpy.data.images.load(str(picture))
            w, h = image.size
            px = np.empty(w * h * 4, np.float32)
            image.pixels.foreach_get(px)
            bpy.data.images.remove(image)
            px = (px.reshape(h, w, 4)[::-1, :, :3] * 255).round().astype(np.uint8)
            if w == wide and h >= 90 + high:  # check_layout.py draws 5 pixels per stud below a title of 90
                panels.insert(0, ("THE PLAN", px[90:90 + high]))
        save("above", panels, 2)

        sun((0.5, 0.6, 1))
        mid = spot((x0 + x1) / 2, 0, (z0 + z1) / 2)
        far = max(x1 - x0, z1 - z0)
        save("angled", [(label, look(mid + spot(*(v * far for v in way)), mid, 1240, 800, 40)) for label, way in (
            ("FROM THE SOUTH", (0, 0.95, 0.95)), ("FROM THE NORTH", (0, 0.95, -0.95)),
            ("FROM THE SOUTHWEST, LOWER", (-0.8, 0.5, 0.8)), ("FROM THE NORTHEAST, LOWER", (0.8, 0.5, -0.8)))], 2)

        views = defaultdict(list)
        for e in self.eyes:
            a, b = (spot(x, self.expected(x, z), z) for x, z in (e.at, e.dummy))
            s.dummy.hide_render, s.dummy.location = False, b
            s.dummy.rotation_euler = (0, 0, math.atan2(a.x - b.x, -(a.y - b.y)))  # its front is -Y
            eye = a + Vector((0, 0, EYE))
            way = b - a
            views[e.sheet].append((f"{e.label.upper()}  (player {way.length:.0f} studs away)", look(eye, eye + Vector((way.x, way.y, way.z * 0.5)), 960, 540, 70)))
        s.dummy.hide_render = True
        for name, panels in views.items():
            save(name, panels, 3)

        marks = [o for o in s.visible if "_landmark_" in o.name]
        panels = []
        for o in marks:
            pts = [o.matrix_basis @ v.co for v in o.data.vertices]
            c = (Vector(min(p[k] for p in pts) for k in range(3)) + Vector(max(p[k] for p in pts) for k in range(3))) / 2
            r = max((p - c).length for p in pts)
            for label, way in (("SOUTHWEST", (-0.6, 0.35, 1)), ("NORTHEAST", (0.6, 0.35, -1))):
                panels.append((f"{o.name.split('_landmark_')[1].upper()}, from the {label.lower()}", look(c + spot(*way).normalized() * r * 3.6, c, 620, 480, 35)))
        if panels:
            save("landmarks", panels, 6)

        if boxes:
            for o in s.visible:
                o.hide_render = True
            made = []
            for b in boxes:
                shade = {"floor": "Mist Dark", "ramp": "Sage", "building": "Cream", "railing": "Teal", "cover": "Stone Dark"}[b["name"].split("_")[0]]
                shell = box((b["size"][0], b["size"][2], b["size"][1]), color=shade)
                shell.transform(_box_matrix(b))
                o = s._helper("oc_box", [shell], (0, 0, 0))
                o.hide_render = False
                made.append(o)
            panels = [("COLLISION LIST FROM ABOVE", above(x0, z0, x1, z1, wide, high))]
            sun((0.5, 0.6, 1))
            panels.append(("COLLISION LIST FROM THE SOUTH", look(mid + spot(0, 0.95 * far, 0.95 * far), mid, wide, high, 45)))
            save("collision", panels, 2)
            for o in made:
                bpy.data.objects.remove(o)
            for o in s.visible:
                o.hide_render = False
        return files


def to_plan(p):
    return -p[0], p[2], p[1]


def tree(objects):
    verts, faces = [], []
    for o in objects:
        n = len(verts)
        verts += [o.matrix_basis @ v.co for v in o.data.vertices]
        faces += [tuple(i + n for i in p.vertices) for p in o.data.polygons]
    return BVHTree.FromPolygons(verts, faces)


def _box_matrix(b):
    """Where a box of the collision list stands in Blender, turned as Roblox turns it."""
    x, y, z = (math.radians(v) for v in b["rotation"])
    # x -> -X, y -> Z, z -> Y
    turn = Matrix.Rotation(-x, 4, "X") @ Matrix.Rotation(y, 4, "Z") @ Matrix.Rotation(z, 4, "Y")
    return Matrix.Translation(spot(*b["center"])) @ turn


def _box_tree(boxes):
    verts, faces = [], []
    for b in boxes:
        s = box((b["size"][0], b["size"][2], b["size"][1])).transform(_box_matrix(b))
        n = len(verts)
        verts += s.v
        faces += [tuple(i + n for i in f) for f in s.f]
    return BVHTree.FromPolygons(verts, faces)


def rectangles(key):
    """Divides a grid into rectangles of one number each, without overlap: (i0, j0, i1, j1, number). 0 is empty."""
    def go(k):
        k, out = k.copy(), []
        for i in range(k.shape[0]):
            j = 0
            while j < k.shape[1]:
                v = k[i, j]
                if not v:
                    j += 1
                    continue
                j1 = j + 1
                while j1 < k.shape[1] and k[i, j1] == v:
                    j1 += 1
                i1 = i + 1
                while i1 < k.shape[0] and (k[i1, j:j1] == v).all():
                    i1 += 1
                k[i:i1, j:j1] = 0
                out.append((i, j, i1, j1, int(v)))
                j = j1
        return out
    used = np.argwhere(key)
    if not len(used):
        return []
    (a, b), (c, d) = used.min(0), used.max(0) + 1
    part = key[a:c, b:d]
    one = go(part)
    two = [(i0, j0, i1, j1, v) for j0, i0, j1, i1, v in go(part.T)]
    return [(int(i0 + a), int(j0 + b), int(i1 + a), int(j1 + b), v) for i0, j0, i1, j1, v in (one if len(one) <= len(two) else two)]


def _largest(mask):
    """Covers a mask with few large rectangles that may overlap."""
    lines = []
    for k in (0, 1):
        change = np.any(np.diff(np.pad(mask, 1).astype(int), axis=k) != 0, axis=1 - k)
        lines.append(np.flatnonzero(change))
    cells = np.array([[mask[i, j] for j in lines[1][:-1]] for i in lines[0][:-1]])
    studs = np.outer(np.diff(lines[0]), np.diff(lines[1]))
    options = set()
    for i0 in range(len(cells)):
        free = np.ones(cells.shape[1], bool)
        for i1 in range(i0, len(cells)):
            free = free & cells[i1]
            j = 0
            while j < len(free):
                if free[j]:
                    j1 = j
                    while j1 < len(free) and free[j1]:
                        j1 += 1
                    options.add((i0, j, i1 + 1, j1))
                    j = j1
                j += 1
    options, todo, chosen = sorted(options), cells.copy(), []
    while todo.any():
        best = max(options, key=lambda o: ((studs * todo)[o[0]:o[2], o[1]:o[3]].sum(), (o[2] - o[0]) * (o[3] - o[1])))
        chosen.append(best)
        todo[best[0]:best[2], best[1]:best[3]] = False
    for c in list(chosen):  # one that the others cover together
        count = np.zeros(cells.shape, int)
        for o in chosen:
            count[o[0]:o[2], o[1]:o[3]] += 1
        if (count[c[0]:c[2], c[1]:c[3]] > 1).all():
            chosen.remove(c)
    return [(int(lines[0][a]), int(lines[1][b]), int(lines[0][c]), int(lines[1][d])) for a, b, c, d in chosen]


def _joined(rails):
    """Railings without the division in colors."""
    out = [(g, *r) for g, _, *r in rails]
    again = True
    while again:
        again = False
        for a in out:
            for b in out:
                if a is not b and a[0] == b[0] and ((a[1] == b[1] and a[3] == b[3] and a[4] == b[2]) or (a[2] == b[2] and a[4] == b[4] and a[3] == b[1])):
                    out = [o for o in out if o not in (a, b)] + [(a[0], a[1], a[2], b[3], b[4])]
                    again = True
                    break
            if again:
                break
    return sorted(out)


# --- closed surfaces from loose rectangles -----------------------------------------

def _normal(pts):
    n = Vector()
    for a, b in zip(pts, pts[1:] + pts[:1]):
        n += a.cross(b)
    return n / 2


def _poly(points, out, color):
    """A flat face in plan coordinates that looks towards out."""
    pts = [spot(*p) for p in points]
    return (pts if _normal(pts).dot(spot(*out)) > 0 else pts[::-1]), color


def close(polys):
    """One closed shell from faces that touch each other. Corners of one face that lie on the side of another become
    corners of both, so there are no cracks."""
    name = lambda p: tuple(round(v, 4) + 0.0 for v in p)
    index, verts = {}, []
    for pts, _ in polys:
        for p in pts:
            if name(p) not in index:
                index[name(p)] = len(verts)
                verts.append(p.copy())
    lines = defaultdict(list)
    for k in index:
        for a in range(3):
            lines[(a, k[a - 2], k[a - 1])].append(k)
    faces, colors = [], []
    for pts, color in polys:
        ring = []
        for p, q in zip(pts, pts[1:] + pts[:1]):
            a, b = name(p), name(q)
            ring.append(index[a])
            moved = [k for k in range(3) if a[k] != b[k]]
            if len(moved) == 1:
                k = moved[0]
                low, high = sorted((a[k], b[k]))
                found = [v for v in lines[(k, a[k - 2], a[k - 1])] if low < v[k] < high]
            else:
                d = q - p
                found = [v for v in index if 1e-6 < (Vector(v) - p).dot(d) / d.length_squared < 1 - 1e-6
                         and (Vector(v) - p).cross(d).length / d.length < 1e-4]
            ring += [index[v] for v in sorted(found, key=lambda v: (Vector(v) - p).length)]
        out = _normal(pts).normalized()
        for f in ([tuple(ring)] if len(ring) == len(pts) else _triangles(ring, verts, out)):
            faces.append(f)
            colors.append(color)
    return Shell(verts, faces, colors)


def _triangles(ring, verts, out):
    """Cuts a face with points along its sides into triangles that all have an area."""
    ring, done = list(ring), []
    size = lambda a, b, c: (verts[b] - verts[a]).cross(verts[c] - verts[a]).dot(out) / 2
    while len(ring) > 3:
        best = None
        for i in range(len(ring)):
            a, b, c = ring[i - 1], ring[i], ring[(i + 1) % len(ring)]
            area = size(a, b, c)
            if area < 1e-5:
                continue
            rest = ring[:i] + ring[i + 1:]
            if _normal([verts[k] for k in rest]).length < 1e-5:
                continue
            longest = max((verts[p] - verts[q]).length_squared for p, q in ((a, b), (b, c), (c, a)))
            if best is None or area / longest > best[0] + 1e-9:
                best = area / longest, i, (a, b, c)
        if best is None:
            raise ValueError("close(): a face can't be cut into triangles")
        done.append(best[2])
        ring.pop(best[1])
    return done + [tuple(ring)]


def plate(outline, holes, thick, color):
    """A flat shape with holes. Points are (x, z) as seen from the front, and it faces the front."""
    rings = [list(outline), *map(list, holes)]
    flat = [p for r in rings for p in r]
    cut = geometry.tessellate_polygon([[Vector((x, z, 0)) for x, z in r] for r in rings])
    n = len(flat)
    v = [(x, -thick / 2, z) for x, z in flat] + [(x, thick / 2, z) for x, z in flat]
    f = []
    turned = lambda t: (flat[t[1]][0] - flat[t[0]][0]) * (flat[t[2]][1] - flat[t[0]][1]) - (flat[t[1]][1] - flat[t[0]][1]) * (flat[t[2]][0] - flat[t[0]][0])
    for t in cut:
        t = tuple(t) if turned(t) > 0 else tuple(reversed(t))   # from the front, x runs to the right and z up
        f += [t, tuple(i + n for i in reversed(t))]
    first = 0
    for k, r in enumerate(rings):
        area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(r, r[1:] + r[:1]))
        order = range(len(r)) if (area > 0) == (k == 0) else range(len(r) - 1, -1, -1)
        order = [first + i for i in order]
        f += [(b, a, a + n, b + n) for a, b in zip(order, order[1:] + order[:1])]
        first += len(r)
    return Shell(v, f, color)._outward()


def letter(text, high, thick, color):
    """A or B with cut corners, standing on height 0."""
    k = high / 6
    shapes = {
        "A": ([(-2.4, 0), (-1.0, 0), (-0.75, 1.2), (0.75, 1.2), (1.0, 0), (2.4, 0), (0.9, 6), (-0.9, 6)],
              [[(-0.5, 2.4), (0.5, 2.4), (0.12, 4.5), (-0.12, 4.5)]]),
        "B": ([(-2, 0), (1.4, 0), (2.1, 0.7), (2.1, 2.6), (1.6, 3.1), (2.0, 3.5), (2.0, 5.3), (1.3, 6), (-2, 6)],
              [[(-0.7, 1.2), (0.6, 1.2), (0.8, 1.4), (0.8, 2.3), (0.6, 2.5), (-0.7, 2.5)],
               [(-0.7, 3.7), (0.5, 3.7), (0.7, 3.9), (0.7, 4.6), (0.5, 4.8), (-0.7, 4.8)]]),
    }
    outline, holes = shapes[text]
    scale = lambda r: [(x * k, z * k) for x, z in r]
    return plate(scale(outline), [scale(h) for h in holes], thick, color)
