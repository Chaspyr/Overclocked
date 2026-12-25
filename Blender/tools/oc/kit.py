"""Sets of loose pieces, such as walls and street tiles, and everything that must fit a collision box.

Every piece is a mesh of its own with its own origin, limit and box. The script builds each one around (0, 0, 0), with its
front to -Y, and the kit lays them out next to each other in the export. Everything is measured on the exported file.
"""
import math
from dataclasses import dataclass, field

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

SIDES = {"right": (0, -1), "left": (0, 1), "front": (1, -1), "back": (1, 1), "bottom": (2, -1), "top": (2, 1)}   # axis and way. "left" is its own left, +X
STEP = 0.25                     # studs between two measured points
EDGE = 0.15                     # the outermost points lie this far inside the edge of the box, so a bevel may be there
CLOSE = 0.002


@dataclass
class Item:
    """One piece. name: the name given to m.part(), "" for a model of one mesh.
    box: (x0, y0, z0, x1, y1, z1) seen from its origin: the collision box, or the room it gets."""
    name: str
    box: tuple
    most: int                       # triangles
    out: object = 0.25              # studs it may stick out of the box, for every side, or a dict per side. The bottom: 0 unless given
    dents: tuple = ()               # sides of the box that must be filled: nowhere deeper than `dent`, up to the height `below`
    dent: float = 0.5
    below: float = 8
    top: float = None               # the top may be this much higher or lower than the box, everywhere
    exact: tuple = ()               # sides where the piece must end exactly on the box, because another piece joins there
    at: tuple = (0, 0, 0)           # only with together=True: where its origin lies in the model

    def room(self, side):
        if isinstance(self.out, dict):
            return self.out.get(side, 0 if side == "bottom" else 0.25)
        return 0 if side == "bottom" else self.out


@dataclass
class Show:
    """An example of pieces put together, only for the pictures. pieces: [(name, (x, y, z), turn around Z in degrees)]."""
    label: str
    pieces: list
    view: tuple = (-0.75, -1, 0.45)
    player: tuple = None            # (x, y, z) of a player next to it
    eye: tuple = None               # look from here instead, as a player does: (from, to)


@dataclass
class Kit:
    items: list
    show: list = field(default_factory=list)
    together: bool = False          # the pieces already stand in the right place, such as a chimney on its oven
    gap: float = 4

    def item(self, name):
        return next(i for i in self.items if i.name == name)

    def arrange(self, model):
        """Puts every piece in its own place, once it is built around (0, 0, 0)."""
        names = [p.name for p in model.parts]
        if sorted(names) != sorted(i.name for i in self.items):
            raise ValueError(f"The kit wants the pieces {[i.name for i in self.items]}, the script makes {names}")
        x = 0.0
        for item in self.items:
            part = next(p for p in model.parts if p.name == item.name)
            if self.together:
                part.origin = Vector(item.at)
                continue
            if part.origin.length:
                raise ValueError(f"{part.full}: build it around (0, 0, 0), the kit gives it its place")
            x -= item.box[0]                # from left to right, as seen from the front
            part.origin = Vector((x, 0, 0))
            part.move(x, 0, 0)
            x += item.box[3] + self.gap

    def find(self, objects, name):
        ends = lambda o: o.data.name.split(".")[0]
        return min((o for o in objects if (ends(o).endswith(f"_{name}") if name else True)), key=lambda o: len(ends(o)))

    def verify(self, objects, r):
        """objects: the meshes of the exported file, opened again."""
        rows = []
        for item in self.items:
            o = self.find(objects, item.name)
            tris = sum(len(p.vertices) - 2 for p in o.data.polygons)
            facts = measure(item, o.data, r, o.data.name)
            if tris > item.most:
                r.error(f"{o.data.name}: {tris:,} triangles, at most {item.most:,}")
            rows.append((o.data.name, tris, item, facts))
        r.facts["kit"] = rows

    def report(self, facts):
        rows = facts.get("kit")
        if not rows:
            return []
        text = lambda v: ", ".join(f"{round(float(x), 2) + 0:g}" for x in v)
        lines = ["", "## Pieces", "", "Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.", "",
                 "| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |", "|---|---|---|---|---|---|---|---|"]
        for name, tris, item, f in rows:
            dent = f"{f['dent']:.2f}" if item.dents else ""
            top = f"{f['top'][0]:+.2f} to {f['top'][1]:+.2f}" if item.top is not None else ""
            lines.append(f"| `{name}` | {tris:,} | {item.most:,} | {text(f['low'])} | {text(f['high'])} | {f['out']:.2f} | {dent} | {top} |")
        return lines

    # --- pictures ---
    def pieces(self, s):
        """Every piece by itself, next to a player."""
        out = []
        for item in self.items:
            o = self.find(s.visible, item.name)
            for other in s.visible:
                other.hide_render = other is not o
            pts = [o.matrix_basis @ v.co for v in o.data.vertices]
            low, high = (Vector([f(p[k] for p in pts) for k in range(3)]) for f in (min, max))
            s.show_dummy((high.x + 1.8, (low.y + high.y) / 2, 0))
            s.dummy.location.z = 0
            player = [s.dummy.matrix_basis @ v.co for v in s.dummy.data.vertices]
            name = (item.name or s.model.name).upper()
            size = " x ".join(f"{v:.2f}" for v in high - low)
            out.append((f"{name}, FRONT  {size}", s.fit((0, -1, 0), 620, 460, pts)))
            for label, view in (("FRONT AND -X", (-0.75, -1, 0.5)), ("BACK AND +X", (0.75, 1, 0.6))):
                out.append((f"{name}, {label}", s.fit(view, 620, 460, pts + player, ortho=False)))
            s.show_dummy()
        for o in s.visible:
            o.hide_render = False
        return out, 3 if len(self.items) < 5 else 6

    def examples(self, s):
        out, home = [], s.visible
        for o in home:
            o.hide_render = True
        for one in self.show:
            made = []
            for name, at, turn in one.pieces:
                new = self.find(home, name).copy()
                s.scene.collection.objects.link(new)
                new.matrix_basis = Matrix.Translation(at) @ Matrix.Rotation(math.radians(turn), 4, "Z")
                new.hide_render = False
                made.append(new)
            pts = [o.matrix_basis @ v.co for o in made for v in o.data.vertices]
            if one.player:
                s.show_dummy(one.player)
                s.dummy.location.z = one.player[2]
            floor, s.floor.location.z = s.floor.location.z, min(p.z for p in pts) - 0.02
            if one.eye:
                out.append((one.label.upper(), s.eye(*one.eye, 1100, 720)))
            else:
                out.append((one.label.upper(), s.fit(one.view, 1100, 720, pts, ortho=False, floor=True)))
            s.floor.location.z = floor
            s.show_dummy()
            for o in made:
                bpy.data.objects.remove(o)
        for o in home:
            o.hide_render = False
        return out, 2


def measure(item, mesh, r, name):
    """How a mesh, seen from its own origin, fits the box of its item."""
    v = [p.co.copy() for p in mesh.vertices]
    tree = BVHTree.FromPolygons(v, [tuple(p.vertices) for p in mesh.polygons])
    a = np.array([tuple(p) for p in v])
    low, high = a.min(0), a.max(0)
    box = np.array(item.box, float).reshape(2, 3)
    facts = dict(low=low, high=high, out=0.0, dent=0.0, top=(0.0, 0.0))
    for side, (k, way) in SIDES.items():
        past = (high[k] - box[1][k]) if way > 0 else (box[0][k] - low[k])
        facts["out"] = max(facts["out"], past)
        if past > item.room(side) + CLOSE:
            r.error(f"{name}: sticks {past:.3f} out of its box at the {side}, at most {item.room(side):g}")
        if side in item.exact and abs(past) > CLOSE:
            r.error(f"{name}: must end exactly on its box at the {side}, it is {past:+.3f} off")

    def grid(k):
        a, b = box[0][k], box[1][k]
        if k == 2:
            b = min(b, item.below)
        n = max(2, math.ceil((b - a - 2 * EDGE) / STEP) + 1)
        return np.linspace(a + EDGE, b - EDGE, n) + 1e-4 * math.sqrt(2)

    for side in item.dents:
        k, way = SIDES[side]
        i, j = (n for n in range(3) if n != k)
        ray = Vector([-way if n == k else 0 for n in range(3)])
        plane, bad, worst = box[1 if way > 0 else 0][k], [], 0.0
        for p in grid(i):
            for q in grid(j):
                start = Vector((0, 0, 0))
                start[i], start[j], start[k] = p, q, plane + way
                hit = tree.ray_cast(start, ray)
                deep = hit[3] - 1 if hit[0] else math.inf
                worst = max(worst, deep)
                if deep > item.dent + CLOSE:
                    bad.append((round(float(p), 2), round(float(q), 2)))
        facts["dent"] = max(facts["dent"], worst)
        if bad:
            axes = "xyz"[i], "xyz"[j]
            r.error(f"{name}: at the {side}, {len(bad)} points lie deeper than {item.dent:g} (deepest {worst:.2f}). First at {axes[0]}, {axes[1]} = {bad[:4]}")
    if item.top is not None:
        seen, bad = [], []
        for x in np.arange(box[0][0] + 0.25, box[1][0], 0.25):
            for y in np.arange(box[0][1] + 0.25, box[1][1], 0.25):
                hit = tree.ray_cast(Vector((x + 1e-4, y + 2e-4, box[1][2] + 50)), Vector((0, 0, -1)))
                off = hit[0].z - box[1][2] if hit[0] else -math.inf
                seen.append(off)
                if abs(off) > item.top + CLOSE:
                    bad.append((round(float(x), 2), round(float(y), 2)))
        facts["top"] = min(seen), max(seen)
        if bad:
            r.error(f"{name}: {len(bad)} points of the top are more than {item.top:g} away from {box[1][2]:g}. First at x, y = {bad[:4]}")
    return facts
