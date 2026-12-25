"""A finished area of a map, put together from the exported files of finished pieces.

Places are in plan coordinates: x east, height, z south, as in Roblox. A piece without rotation has its front to the north.
A rotation is (x, y, z) in degrees, meant as CFrame.new(position) * CFrame.Angles(rad x, rad y, rad z). Everything is measured
on the exported GLB files and on the written list, together with the plain blocks around the area.
"""
import copy
import hashlib
import json
import math
import os
import random
import runpy
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from . import hold, render
from . import rig as r15
from .check import _overlap
from .group import _open
from .plan import BASE, BUILDING, EYE, FLOOR, SEA, _box_matrix, _box_tree, plate, spot, to_plan  # noqa: F401

ROOT = Path(__file__).resolve().parents[3]
MODELS = ROOT / "Blender" / "models"
TURN = {"north": 0, "west": 90, "south": 180, "east": 270}      # rotation around the height for a front that looks there
SUN = spot(math.cos(math.radians(55)) * 0.7071, math.sin(math.radians(55)), math.cos(math.radians(55)) * 0.7071)   # southeast, 55 degrees high
SKY = (191, 224, 242)
UPWARD = [Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)))
          for b in (0.05, 0.25, 0.5, 0.8, 1.1, 1.4) for a in (k * math.tau / 24 + b for k in range(24))]
FLAT = 0.004                    # studs between two planes that count as one


def _file(model):
    """The export of a model. OC_STANDIN: a folder with stand-ins, to try an area before its pieces are finished."""
    trial = Path(os.environ.get("OC_STANDIN", "-")) / model / f"{model}.glb"
    return trial if trial.exists() else MODELS / model / f"{model}.glb"


def plan_of(blocks="boardwalk_blocks", name="BOARDWALK"):
    """The Map in the script of the block version, without building it."""
    path = MODELS / blocks / f"{blocks}.py"
    text = path.read_text(encoding="utf-8").split("\nMODEL = Model(")[0]
    space = {"__file__": str(path), "__name__": "plan_of"}
    exec(compile(text, str(path), "exec"), space)
    return space[name]


def _grow(mask, corners):
    out = mask.copy()
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1):
            if (dx or dz) and (corners or not (dx and dz)):
                out |= np.roll(mask, (dx, dz), (0, 1))
    return out


def owned(plan, group):
    """The squares of a group, floor and buildings. group: a mesh name of the block version, or several that are finished together."""
    return np.isin(plan.owner, [plan.names.index(g) for g in ((group,) if isinstance(group, str) else group)])


def front_cells(plan, group, plain=()):
    """The building squares of a group that stand along its own floor or along the water: the place of the finished walls.
    plain: rects (x0, z0, x1, z1) where the plain building stays, because its wall gets a thin face instead."""
    own = owned(plan, group)
    front = own & (plan.kind == BUILDING) & (_grow(own & (plan.kind == FLOOR), True) | _grow(plan.kind == SEA, False))
    for r in plain:
        front[plan.cut(r)] = False
    return front


def rest(plan, group, plain=()):
    """What is left of the plain buildings of a group behind and below its finished walls, as one closed shape. Beside a floor
    below the street it ends 0.5 below that floor, because the finished edge stands there."""
    own, front = owned(plan, group) & (plan.kind == BUILDING), front_cells(plan, group, plain)
    level = np.zeros(plan.shape)
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        low = np.roll((plan.kind == FLOOR) & (plan.height < 0), (dx, dz), (0, 1))
        level = np.where(low, np.minimum(level, np.roll(plan.height, (dx, dz), (0, 1)) - 0.5), level)
    plan = copy.copy(plan)
    plan.height = np.where(front, level, plan.height)
    return plan._blocks(own, BASE, lambda i, j: plan.roofs[plan.names[plan.owner[i, j]]], plan._side_color, (plan.roof - plan.band,))


def rounding(empty, eye, way):
    """Is a look that finds a hole only a rounding error, exactly along an edge? Looks 0.00001 aside in eight directions square to it tell.
    A slit has some width, so it goes on in at least three of them: those to its far side. On an edge, only the two along that edge
    can still give a wrong answer."""
    a = way.cross(Vector((0, 0, 1)) if abs(way.z) < 0.9 else Vector((1, 0, 0))).normalized()
    b = way.cross(a)
    aside = [a * math.cos(k * math.pi / 4) + b * math.sin(k * math.pi / 4) for k in range(8)]
    return sum(empty(eye, (way + d * 1e-5).normalized()) for d in aside) < 3


@dataclass
class Seen:
    """A picture at eye height. at and to are plan positions (x, z). who: agents that stand there, {name: (x, z)}.
    All heights count from the floor at that place."""
    label: str
    at: tuple
    to: tuple
    who: dict = field(default_factory=dict)
    sheet: str = "eyes"
    gray: bool = False
    fov: float = 70
    high: float = EYE
    look: float = None              # height it looks at
    field: tuple = ()               # (model, (x, z)): a round field of loose pieces on the floor, such as coolant_field
    crouch: tuple = ()              # names in who that crouch
    outline: str = ""               # this piece in black, everything in front of it and around it in light gray


@dataclass
class Area:
    name: str
    group: str                      # the mesh of the block version that the area replaces, or several: ("nets", "steps")
    replaces: tuple                 # all replaced meshes, without the name of the block version
    models: tuple                   # folders with the pieces
    overhead: tuple = ()            # pieces above the playable part: taken away for the comparison with the plan
    free: tuple = ()                # pieces without collision: they may lie outside the boxes
    seen: list = field(default_factory=list)
    most: int = 150000
    meshes: int = 45
    blocks: str = "boardwalk_blocks"
    notes: list = field(default_factory=list)
    known_problems: list = field(default_factory=list)
    openings: tuple = ()            # ids of the openings to measure. Without it: those of the site
    passages: tuple = ()            # more openings, that are not in the list of the plan: dict(id=, name=, line=)
    sight_to: tuple = ()            # also checks lines of sight from this area to these: the group of a neighbor, or
                                    # (label, plan areas on this side, plan areas on the other side), with () for this whole area
    legs: dict = field(default_factory=dict)    # {piece: (how many, height)}: what stands on several legs below that height. Each must stand by itself
    plain: tuple = ()               # rects of buildings that stay plain, see front_cells
    still: tuple = ()               # finished models that stand here already and are not in the list: (folder, (x, h, z))
    neighbors: tuple = ()           # finished areas beside this one, shown and measured instead of their plain blocks
    unchanged: str = ""             # a JSON file beside the script with the SHA-256 of files that must stay the same
    views: tuple = (("FROM THE SOUTHWEST", (-0.75, 0.75, 0.75)), ("FROM THE NORTHEAST", (0.75, 0.75, -0.75)),
                    ("FROM THE WEST, over the water", (-1, 0.35, 0.1)), ("FROM THE SOUTHEAST, with the sun", (0.75, 0.75, 0.75)))
    far: float = 82                 # studs from the middle to the camera of those views
    known_faults: tuple = ()        # places in uploaded models where the inside of a face shows, and that may stay: dict(piece=, low=, high=,
                                    # behind=, what=). low and high: a box in the space of the model. behind: how close its own surface lies behind it

    def __post_init__(self):
        self.plan = plan_of(self.blocks)
        self.places = []
        self.groups = (self.group,) if isinstance(self.group, str) else tuple(self.group)
        self.title = " and ".join(self.groups)
        rects = np.array([a["rect"] for a in self.plan.areas if any(a["id"] in self.plan.groups[g] for g in self.groups)])
        self.rect = [int(v) for v in (*rects[:, :2].min(0), *rects[:, 2:].max(0))]     # around everything
        self.own = owned(self.plan, self.group) & (self.plan.kind == FLOOR)
        self.bare = copy.copy(self.plan)
        self.bare.cover = []
        self.taken = [c["rect"] for c in self.plan.data["cover"] if c["what"] in self.plan.leave_out]
        self.levels = len(set(self.plan.height[self.own].tolist())) > 1
        self.errors, self.warnings, self.facts = [], [], {}

    def put(self, piece, x, h, z, facing="north", rotation=None):
        self.places.append(dict(piece=piece, position=[round(v + 0.0, 4) for v in (x, h, z)], rotation=list(rotation or (0, TURN[facing], 0))))

    def ground(self, x, z):
        """The height of the bare floor at a place, also halfway a ramp. 0 where there is no floor."""
        i, j = math.floor(x) - self.plan.x0, math.floor(z) - self.plan.z0
        return self.bare.expected(x, z) if self.plan.kind[i, j] == FLOOR else 0

    def mine(self, x, z):
        """Is this the floor of this area, without the place of something that stands there already?"""
        return self._part_of(self.own, x, z)

    def _part_of(self, own, x, z):
        i, j = math.floor(x) - self.plan.x0, math.floor(z) - self.plan.z0
        return bool(own[i, j]) and not any(a <= x < c and b <= z < d for a, b, c, d in self.taken)

    # --- everything ---
    def run(self, script):
        folder = Path(script).resolve().parent
        for old in [*folder.glob("preview_*.png"), folder / "report.md", folder / f"{self.name}.json", folder / f"{self.name}_pieces.json"]:
            old.unlink(missing_ok=True)
        path = folder / f"{self.name}.json"
        path.write_text("[\n" + ",\n".join("  " + json.dumps(p) for p in self.places) + "\n]\n", encoding="utf-8", newline="\n")
        self.places = json.loads(path.read_text(encoding="utf-8"))       # measured as the main session will read it
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.load()
        self.verify()
        self.table(folder / f"{self.name}_pieces.json")
        sheets = self.pictures(folder)
        self.report(folder, sheets)
        print(f"\noc> {self.name}: {'FAILED' if self.errors else 'CHECKS PASSED'}, {len(self.places)} pieces, {self.facts['triangles']:,} triangles, {self.facts['meshes']} meshes")
        for t in self.errors:
            print("oc> ERROR  ", t)
        for t in self.warnings:
            print("oc> WARNING", t)
        for p in sheets:
            print("oc> LOOK AT", p)
        sys.stdout.flush()
        if self.errors:
            raise SystemExit(1)

    def load(self):
        self.mesh, self.model, opened = {}, {}, {}

        def pieces(m):
            if m not in opened:
                opened[m] = {}
                for o in _open(_file(m)):
                    if max(abs(v) for row in o.matrix_basis.to_3x3() - Matrix.Identity(3) for v in row) > 1e-5:
                        raise ValueError(f"{o.data.name} is turned or scaled in its file")
                    opened[m][o.data.name] = o.data
                    bpy.data.objects.remove(o)
            return opened[m]
        for m in self.models:
            for name, mesh in pieces(m).items():
                self.mesh[name], self.model[name] = mesh, m
        missing = {p["piece"] for p in self.places} - set(self.mesh)
        if missing:
            raise ValueError(f"No such pieces: {sorted(missing)}")
        self.new = []
        for i, p in enumerate(self.places):
            o = bpy.data.objects.new(f"{p['piece']}#{i}", self.mesh[p["piece"]])
            o.matrix_basis = _box_matrix(dict(center=p["position"], rotation=p["rotation"]))
            bpy.context.scene.collection.objects.link(o)
            self.new.append(o)
        cut = {f"{self.blocks}_{n}" for n in self.replaces}
        around = _open(MODELS / self.blocks / f"{self.blocks}.glb")
        self.old = [o for o in around if o.data.name in cut]
        self.around = [o for o in around if o.data.name not in cut]
        if len(self.old) != len(cut):
            raise ValueError(f"Not every replaced mesh exists: {cut}")
        for name in self.neighbors:
            other = runpy.run_path(str(MODELS / name / f"{name}.py"))["AREA"]
            gone = {f"{self.blocks}_{n}" for n in other.replaces}
            for o in [o for o in self.around if o.data.name in gone]:
                self.around.remove(o)
                bpy.data.objects.remove(o)
            theirs = {n: mesh for m in other.models for n, mesh in pieces(m).items()}
            for p in json.loads((MODELS / name / f"{name}.json").read_text(encoding="utf-8")):
                o = bpy.data.objects.new(p["piece"], theirs[p["piece"]])
                o.matrix_basis = _box_matrix(dict(center=p["position"], rotation=p["rotation"]))
                bpy.context.scene.collection.objects.link(o)
                self.around.append(o)
        self.standing = []
        for m, at in self.still:
            for o in _open(_file(m)):
                o.matrix_basis = Matrix.Translation(spot(*at)) @ o.matrix_basis
                self.standing.append(o)
        self.around += self.standing
        self.boxes = json.loads((MODELS / self.blocks / f"{self.blocks}_collision.json").read_text(encoding="utf-8"))

    # --- checks ---
    def verify(self):
        f = self.facts
        count = Counter(p["piece"] for p in self.places)
        tris = {n: sum(len(p.vertices) - 2 for p in self.mesh[n].polygons) for n in count}
        f["count"], f["tris"] = count, tris
        f["triangles"], f["meshes"] = sum(tris[n] * c for n, c in count.items()), len(count)
        f["unused"] = sorted(set(self.mesh) - set(count))
        if f["triangles"] > self.most:
            self.errors.append(f"{f['triangles']:,} triangles, at most {self.most:,}")
        if f["meshes"] > self.meshes:
            self.errors.append(f"{f['meshes']} different meshes, at most {self.meshes}")
        self.world = Scene([*self.new, *self.around])
        self.solid = _box_tree(self.boxes)
        self._heights()
        self._inside()
        self._walls()
        self._slits()
        self._openings()
        self._sight()
        self._holes()
        self._double()
        self._floating()
        if self.levels:
            self._rim()
        if self.unchanged:
            self._same_files()

    def _bottom(self):
        """What you see from above without the things that hang there."""
        return Scene([o for o in self.new if o.name.split("#")[0] not in self.overhead] + [o for o in self.around if o not in self.standing]).tree

    def _rim(self):
        """The height of the street along the edge of every lower floor, every 0.1 studs, over the whole width of 1. Not within
        0.25 of a wall, where its trim lies above it."""
        plan, t = self.plan, self._bottom()
        low = self.own & (plan.height < 0) & ~np.isin(plan.area, [i for i, a in enumerate(plan.areas) if "ramp" in a])
        rim, found = self.own & (plan.height == 0) & _grow(low, True), []
        for i, j in np.argwhere(rim):
            for u in np.arange(0.02, 1, 0.08):
                for v in np.arange(0.02, 1, 0.08):
                    x, z = i + plan.x0 + u, j + plan.z0 + v
                    if any(plan.kind[math.floor(x + p) - plan.x0, math.floor(z + q) - plan.z0] == BUILDING for p in (-0.26, 0.26) for q in (-0.26, 0.26)):
                        continue
                    hit = t.ray_cast(spot(x + 1e-4, 100, z + 2e-4), Vector((0, 0, -1)))
                    found.append((hit[0].z if hit[0] else -math.inf, round(float(x), 2), round(float(z), 2)))
        low, high = min(found), max(found)
        self.facts["rim"] = int(rim.sum()), len(found), low[0], high[0]
        if low[0] < -0.1 - 1e-3 or high[0] > 1e-3:
            self.errors.append(f"The rim lies between {low[0]:.3f} (at {low[1:]}) and {high[0]:.3f} (at {high[1:]}), it must stay between -0.1 and 0")

    def _support(self, x, z):
        """How high something solid reaches here, in the whole plan: a building, cover, or the floor."""
        i, j = math.floor(x) - self.plan.x0, math.floor(z) - self.plan.z0
        kind = self.plan.kind[i, j]
        return self.plan.roof if kind == BUILDING else self.plan.expected(x, z) if kind == FLOOR else -math.inf

    def _floating(self):
        """Every piece from 8 studs up stands on a building or on cover over its whole footprint, or hangs on a wall below the
        roof, or reaches from one solid thing to another. Compared with the whole plan, so also above the floor of a neighbor."""
        points, how, bad = {}, defaultdict(Counter), []
        for piece in {p["piece"] for p in self.places}:         # the footprint of a mesh, every 0.25 studs
            mesh, out = self.mesh[piece], []
            mesh.calc_loop_triangles()
            v = np.array([p.co for p in mesh.vertices])
            for t in mesh.loop_triangles:
                a, b, c = v[list(t.vertices)]
                n = max(1, math.ceil(max(np.linalg.norm(b - a), np.linalg.norm(c - a), np.linalg.norm(c - b)) / 0.25))
                out += [a + (b - a) * i / n + (c - a) * j / n for i in range(n + 1) for j in range(n + 1 - i)]
            points[piece] = np.unique(np.round(out, 3), axis=0)
        placed = [np.array([to_plan(o.matrix_basis @ Vector(p)) for p in points[o.name.split("#")[0]]]) for o in self.new]
        spans, fixed = [], []
        for o, p in zip(self.new, placed):
            piece, low, high = o.name.split("#")[0], p.min(0), p.max(0)
            if low[1] < 8 - 0.01:
                x, z = (low[0] + high[0]) / 2, (low[2] + high[2]) / 2
                if high[1] > 8 and self.plan.kind[math.floor(x) - self.plan.x0, math.floor(z) - self.plan.z0] == SEA:
                    fixed.append(o)                             # a pole that stands in the water. Something may sit on top of it
                continue
            slack = 0.252 if low[1] < self.plan.roof - 0.01 else -0.01      # a roof edge may stick out, what stands on a roof may not
            spots = np.unique(np.round(p[:, [0, 2]], 2), axis=0)
            around = lambda x, z, d: [self._support(x + u, z + w) for u in (-d, 0, d) for w in (-d, 0, d)]
            stands = all((max if slack > 0 else min)(around(x, z, abs(slack))) >= low[1] - (0.25 if slack > 0 else 0.05) for x, z in spots)
            if stands:
                how["stands"][piece] += 1
            elif high[1] <= self.plan.roof and any(max(around(x, z, 0.15)) > h for x, h, z in p):
                how["hangs"][piece] += 1
                fixed.append(o)
            else:
                spans.append((o, piece, p))
        while fixed:                                            # what goes on from a piece on a wall, such as a pipe over the roof edge
            tree = Scene(fixed).tree
            more = [s for s in spans if any((tree.find_nearest(spot(*q), 0.05)[0]) is not None for q in s[2])]
            if not more:
                break
            for s in more:
                spans.remove(s)
                fixed.append(s[0])
                how["goes on"][s[1]] += 1
        others = Scene([*[o for o in self.new if o not in [s[0] for s in spans]], *self.around]).tree
        for o, piece, p in spans:
            k = 0 if np.ptp(p[:, 0]) > np.ptp(p[:, 2]) else 2
            ends = [p[p[:, k] < p[:, k].min() + 0.3], p[p[:, k] > p[:, k].max() - 0.3]]
            solid = [any((others.find_nearest(spot(*q))[3] or 0) < 0.3 for q in e) for e in ends]
            if all(solid) and np.ptp(p[:, k]) > 8.5:            # longer than a ridge
                how["spans"][piece] += 1
            else:
                bad.append((piece, tuple(round(float(v), 2) for v in (p.min(0) + p.max(0)) / 2)))
        for piece, (many, height) in self.legs.items():         # what lies below that height, in loose parts: every leg by itself
            for p in (p for o, p in zip(self.new, placed) if o.name.split("#")[0] == piece):
                feet, low = p[p[:, 1] < height], p[:, 1].min()
                cell = [tuple(c) for c in np.floor(feet[:, [0, 2]] / 0.5).astype(int).tolist()]
                left, parts = set(cell), []
                while left:                                     # squares of 0.5 that touch each other, also in a corner
                    part = todo = {left.pop()}
                    while todo:
                        todo = {(i + a, j + b) for i, j in todo for a in (-1, 0, 1) for b in (-1, 0, 1)} & left
                        left, part = left - todo, part | todo
                    parts.append(feet[[c in part for c in cell]])
                firm = [q[:, 1].min() < low + 0.05 and all(min(self._support(x + u, z + w) for u in (-0.01, 0.01) for w in (-0.01, 0.01)) >= low - 0.05
                                                           for x, z in np.unique(np.round(q[:, [0, 2]], 2), axis=0)) for q in parts]
                self.facts.setdefault("legs", []).append((piece, height, [(q[:, 0].min(), q[:, 2].min(), q[:, 0].max(), q[:, 2].max()) for q in parts]))
                if len(parts) != many or not all(firm):
                    self.errors.append(f"{piece} floats: it has {len(parts)} legs below {height}, it should have {many}, and {firm.count(False)} of them don't stand on a building by themselves")
        self.facts["floating"] = how, len(bad)
        self.errors += [f"{piece} floats: nothing solid is below all of it, near {at}" for piece, at in bad]

    def _file_known(self):
        return json.loads((MODELS / self.name / self.unchanged).read_text(encoding="utf-8"))

    def _same_files(self):
        known = self._file_known()
        now = {f: hashlib.sha256((MODELS / f).read_bytes()).hexdigest() for f in known}
        self.facts["same"] = {f: (now[f], now[f] == known[f]) for f in known}
        self.errors += [f"{f} is not the uploaded file any more" for f in known if now[f] != known[f]]

    def _heights(self):
        t = self._bottom()
        x0, z0, x1, z1 = self.rect
        wrong, worst, n = [], {"floor": 0.0, "low cover": 0.0, "high cover": 0.0}, 0
        for x in range(x0, x1):
            for z in range(z0, z1):
                if not self.mine(x + 0.5, z + 0.5):
                    continue
                n += 1
                want = self.plan.expected(x + 0.5, z + 0.5)
                hit = t.ray_cast(spot(x + 0.5003, 100, z + 0.5002), Vector((0, 0, -1)))
                off = hit[0].z - want if hit[0] else math.inf
                above = want - self.ground(x + 0.5, z + 0.5)
                kind = "floor" if above == 0 else "low cover" if above <= 4 else "high cover"
                worst[kind] = max(worst[kind], abs(off))
                if abs(off) > (0.25 if kind == "high cover" else 0.1) + 1e-3:
                    wrong.append((x + 0.5, z + 0.5, round(off, 2)))
        self.facts["heights"] = n, len(wrong), worst
        if wrong:
            self.errors.append(f"{len(wrong)} of {n} squares have another height than the plan. First at x, z, difference: {wrong[:5]}")

    def _inside(self):
        """Walls and cover stay in the collision boxes, give or take 0.25."""
        low = np.array([[c - s / 2 for c, s in zip(b["center"], b["size"])] for b in self.boxes if not any(b["rotation"])])
        high = np.array([[c + s / 2 for c, s in zip(b["center"], b["size"])] for b in self.boxes if not any(b["rotation"])])
        worst, bad = 0.0, {}
        for o in self.new:
            piece = o.name.split("#")[0]
            if piece in self.free or piece in self.overhead:
                continue
            p = np.array([to_plan(o.matrix_basis @ v.co) for v in o.data.vertices])
            past = np.maximum(low[None] - p[:, None], p[:, None] - high[None]).max(2).clip(0).min(1)
            worst = max(worst, past.max())
            if past.max() > 0.252:
                at = p[past.argmax()]
                bad[piece] = f"{piece} sticks {past.max():.2f} out near {', '.join(f'{v:.1f}' for v in at)}"
        self.facts["outside"] = worst
        self.errors += bad.values()

    def _walls(self):
        """The finished walls fill their boxes: measured every 0.1 studs along the walls, from the street or the water."""
        plan, front = self.plan, front_cells(self.plan, self.group, self.plain)
        n, worst, bad = 0, 0.0, []
        for i, j in np.argwhere(front):
            for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if plan.kind[i + dx, j + dz] not in (FLOOR, SEA):
                    continue
                more = [plan.kind[i + abs(dz) * w, j + abs(dx) * w] == BUILDING for w in (-1, 1)]     # does the wall go on?
                for t in np.arange(0.05, 1, 0.1):
                    if (t < 0.15 and not more[0]) or (t > 0.85 and not more[1]):
                        continue                                        # an outer corner may be rounded
                    x = i + plan.x0 + (t if dz else 0.5 + 0.8 * dx)
                    z = j + plan.z0 + (t if dx else 0.5 + 0.8 * dz)
                    for h in np.arange(self.ground(x, z) + 0.1, plan.roof - 0.1, 0.35):
                        way, at = spot(-dx, 0, -dz), spot(x + 1e-4, h, z + 1e-4)
                        hit, up = self.world.tree.ray_cast(at, way), self.world.tree.ray_cast(at, Vector((0, 0, 1)))
                        if (hit[0] is not None and hit[1].dot(way) > 0) or (up[0] is not None and up[1].z > 1e-3):
                            continue                                    # starts inside a trim, or in cover that stands against the wall
                        deep = (hit[3] if hit[0] is not None else math.inf) - 0.3
                        if deep > 0.502:
                            beside = [(b, self.world.tree.ray_cast(at, b)) for b in (spot(dz, 0, dx), spot(-dz, 0, -dx))]
                            if any(b[0] is not None and b[1].dot(to) > 0 for to, b in beside):
                                continue                                # the same in an inner corner, inside the trim of the other wall
                        n += 1
                        worst = max(worst, deep)
                        if deep > 0.502:
                            bad.append((round(float(x), 2), round(float(h), 2), round(float(z), 2)))
        self.facts["walls"] = n, worst
        if bad:
            self.errors.append(f"{len(bad)} of {n} points of the walls lie more than 0.5 behind the box (deepest {worst:.2f}). First at x, height, z: {bad[:3]}")

    def _slits(self):
        """Nobody can look straight through a cover, not even through a slit between two pieces. The outer 0.5 may be rounded, and above 8 it may be narrower."""
        n, bad = 0, {}
        for name, (a, b, c, d), floor, high in self.plan.cover:
            if not self.mine((a + c) / 2, (b + d) / 2):
                continue
            for way, start, long, low, up in (((1, 0), a, c - a, b, d), ((0, 1), b, d - b, a, c)):
                for t in np.arange(low + 0.5, up - 0.5, 0.04):
                    for h in floor + np.arange(0.15, min(high - 0.15, 8), 0.2):
                        at = spot(start - 0.3, h, t + 1e-4) if way[0] else spot(t + 1e-4, h, start - 0.3)
                        n += 1
                        if self.world.tree.ray_cast(at, spot(way[0], 0, way[1]), long + 0.6)[0] is None:
                            bad.setdefault(name, []).append(tuple(round(float(v), 2) for v in to_plan(at)))
        self.facts["slits"] = n, sum(map(len, bad.values()))
        self.errors += [f"You can see through {k} in {len(v)} places. First from x, height, z: {v[0]}" for k, v in bad.items()]

    def _openings(self):
        rows = []
        for o in (*self.plan.data["openings"], *self.passages):
            if o not in self.passages and (o["id"] not in self.openings if self.openings else (
                    o.get("site", o.get("defense")) != next(k for k, s in self.plan.data["sites"].items() if s["area"] in self.groups))):
                continue
            x0, z0, x1, z1 = o["line"]
            along = spot(x1 - x0, 0, z1 - z0).normalized()
            long = math.hypot(x1 - x0, z1 - z0)
            mid = ((x0 + x1) / 2, (z0 + z1) / 2)
            across = (0.5, 0) if x0 == x1 else (0, 0.5)
            ends = ((x0, z0 - 0.5), (x1, z1 + 0.5)) if x0 == x1 else ((x0 - 0.5, z0), (x1 + 0.5, z1))
            both = sorted(((across[0] * w, across[1] * w) for w in (1, -1)), key=lambda p: self.mine(mid[0] + p[0], mid[1] + p[1]))
            closed = lambda p: all(self.plan.kind[math.floor(x + p[0]) - self.plan.x0, math.floor(z + p[1]) - self.plan.z0] == BUILDING for x, z in ends)
            out = next(filter(closed, both), None)              # the side where the walls beside it stand, rather outside this floor
            inside = lambda e, p: self.plan.kind[math.floor(e[0] + p[0]) - self.plan.x0, math.floor(e[1] + p[1]) - self.plan.z0] == BUILDING
            sides = [out, out] if out else [next((p for p in both if inside(e, p)), None) for e in ends]    # one wall may stand inside and the other outside
            if None in sides:                                   # an end without a building beside it, such as a railing: the side of the other end
                sides = [next((s for s in sides if s), both[0])] * 2
            got = {}
            for label, t in (("new", self.world.tree), ("boxes", self.solid)):
                for h in (0.2, 1, 2, 2.8, 4.5, 6, 8, 10, 12, 14, 15.8):
                    for depth in (0.1, 0.5, 0.9):
                        from_ = [spot(mid[0] + p[0] * 2 * depth, h, mid[1] + p[1] * 2 * depth) for p in sides]
                        got.setdefault((label, h), []).append([t.ray_cast(at, way)[3] or math.inf for at, way in zip(from_, (-along, along))])
            narrow = 0.0
            for h in {k[1] for k in got}:
                for a, b in zip(got["new", h], got["boxes", h]):
                    for mine, plain in zip(a, b):
                        narrow = max(narrow, min(plain, 1e6) - min(mine, 1e6))
            wide = [min(a + b for a, b in got["new", h]) for h in (0.2, 1, 2, 2.8)]
            rows.append((f"{o['id']} {o['name']}", long, min(wide), max(wide), narrow))
            if narrow > 0.02 or abs(min(wide) - long) > 0.05:
                self.errors.append(f"Opening {o['id']} is {min(wide):.2f} wide, the plan says {long:g}. Narrower than the boxes by {narrow:.2f}")
        self.facts["openings"] = rows

    def _spots(self, rand, n, away=0.6, fits=lambda x, z: True, group=None):
        """Random places on the floor where a player can stand. group: in that area instead of this one, or a tuple of plan areas."""
        own, (x0, z0, x1, z1) = self.own, self.rect
        if group:
            own = (owned(self.plan, group) if isinstance(group, str) else np.isin(self.plan.area, [i for i, a in enumerate(self.plan.areas) if a["id"] in group])) & (self.plan.kind == FLOOR)
            cells = np.argwhere(own)
            x0, z0, x1, z1 = (int(v) for v in (*(cells.min(0) + (self.plan.x0, self.plan.z0)), *(cells.max(0) + (self.plan.x0 + 1, self.plan.z0 + 1))))
        out = []
        while len(out) < n:
            x, z = rand.uniform(x0 + away, x1 - away), rand.uniform(z0 + away, z1 - away)
            if fits(x, z) and all(self._part_of(own, x + u, z + v) for u in (-away, away) for v in (-away, away)) and not any(a - away < x < c + away and b - away < z < d + away for _, (a, b, c, d), _, _ in self.plan.cover):
                out.append((x, z))
        return out

    def _sight(self, pairs=4000):
        """Whether two players see each other, through the pieces and through the boxes. With two floors, every other pair has
        one point on the street and one on the lowest floor."""
        rand = random.Random(7)
        if self.levels:
            lowest = self.plan.height[self.own].min()
            down, up = lambda x, z: self.ground(x, z) == lowest, lambda x, z: self.ground(x, z) == 0
            couples = []
            for k in range(pairs):
                couples.append(self._spots(rand, 2) if k % 2 else self._spots(rand, 1, fits=down) + self._spots(rand, 1, fits=up))
                rand.shuffle(couples[-1])
            self.facts["mixed"] = sum(any(down(*p) for p in c) and any(up(*p) for p in c) for c in couples)
            spots = [p for c in couples for p in c]
        else:
            spots = self._spots(rand, pairs * 2)
        others = [g if isinstance(g, tuple) else (g, (), g) for g in self.sight_to]
        far = {label: [p for _ in range(pairs) for p in (*self._spots(rand, 1, group=ours), *self._spots(rand, 1, group=theirs))] for label, ours, theirs in others}
        deep = self.levels or any(self.ground(*p) < 0 for s in far.values() for p in s)
        floors = ("floor", "ramp") if deep else ()               # their finished edges lie at most 0.1 deeper

        def change(d, flat):
            grow = lambda b: d if b["name"].startswith(("cover", "building")) else flat if b["name"].startswith(floors) else 0
            return _box_tree([dict(b, size=[s + 2 * grow(b) for s in b["size"]]) for b in self.boxes])
        wider, tighter = change(0.25, 0.1), change(-0.5, -0.1)
        standing = Scene(self.standing).tree if self.standing else None
        rows = []
        self.sight_differs = []
        for where, spots, eye in [(w, s, e) for w, s in ((self.title, spots), *far.items()) for e in (4.5, 3.2)]:
            differs, edge, seen = 0, 0, 0
            for (ax, az), (bx, bz) in zip(spots[::2], spots[1::2]):
                a, b = spot(ax, self.ground(ax, az) + eye, az), spot(bx, self.ground(bx, bz) + eye, bz)
                free = lambda t: all(q is None or q.ray_cast(a, (b - a).normalized(), (b - a).length)[0] is None for q in (t, standing))
                mine, plain = free(self.world.tree), free(self.solid)
                seen += plain
                if mine != plain:
                    differs += 1
                    close = free(wider) != free(tighter)
                    edge += close
                    if not close:
                        self.sight_differs.append((eye, (round(ax, 1), round(az, 1)), (round(bx, 1), round(bz, 1)), "seen" if mine else "hidden"))
            rows.append((eye, pairs, differs, edge, where, seen))
        self.facts["sight"] = rows
        if self.sight_differs:
            self.errors.append(f"{len(self.sight_differs)} lines of sight differ away from an edge. First: {self.sight_differs[:3]}")

    def _holes(self):
        """Looks at every seam and around the area. The inside of a face, or nothing at all below the horizon, is a hole."""
        rand = random.Random(11)
        eyes = [spot(x, self.ground(x, z) + rand.choice((1, 3.2, 4.5, 4.5, 8.5)), z) for x, z in self._spots(rand, 400)]
        up = Vector((0.01, 0.02, 1)).normalized()               # an eye inside a closed thing, such as an awning, sees its inside
        eyes = [e for e in eyes if (hit := self.world.tree.ray_cast(e, up))[0] is None or hit[1].dot(up) < 0]
        targets = []
        for o in self.new:
            pts = np.array([o.matrix_basis @ v.co for v in o.data.vertices])
            low, high = pts.min(0), pts.max(0)
            for _ in range(60):  # a point on one of the edges of its box
                k = rand.randrange(3)
                p = [rand.choice((low[i], high[i])) + rand.uniform(-0.03, 0.03) for i in range(3)]
                p[k] = rand.uniform(low[k], high[k])
                targets.append((Vector(p), o.name))
        bad, looked, known = Counter(), 0, [0]
        def empty(eye, way):
            hit = self.world.tree.ray_cast(eye, way)
            return way.z < -0.05 if hit[0] is None else hit[1].dot(way) > 1e-3

        def look(eye, way, name):
            nonlocal looked
            looked += 1
            hit = self.world.tree.ray_cast(eye, way)
            if empty(eye, way) and rounding(empty, eye, way):
                return                                          # exactly along an edge: a rounding error, not a slit
            if hit[0] is None:
                if way.z < -0.05:
                    end = to_plan(eye + way * (eye.z + 6) / -way.z)
                    if -190 < end[0] < 190 and -110 < end[2] < 110:
                        bad["nothing at all"] += 1
                        self.hole = f"from {tuple(round(v, 1) for v in to_plan(eye))} to {tuple(round(v, 1) for v in end)}"
            elif hit[1].dot(way) > 1e-3:
                if self._known_fault(hit, way):
                    known[0] += 1
                    return
                owner = self.world.owner[hit[2]].split("#")[0]
                bad[owner] += 1
                self.hole = f"in {owner} at {tuple(round(v, 2) for v in to_plan(hit[0]))}, seen from {tuple(round(v, 1) for v in to_plan(eye))}"
        for p, name in targets:
            for _ in range(5):
                eye = rand.choice(eyes)
                look(eye, (p - eye).normalized(), name)
        for eye in eyes:
            for _ in range(200):
                way = Vector((rand.gauss(0, 1), rand.gauss(0, 1), rand.gauss(-0.2, 0.6))).normalized()
                look(eye, way, "")
        self.facts["holes"], self.facts["known"] = (looked, sum(bad.values())), known[0]
        if bad:
            self.errors.append(f"Holes: {dict(bad)}. Last one {self.hole}")

    def _known_fault(self, hit, way):
        """Is this the inside of a face in a place that is written down, with the surface of the same piece right behind it? Then nothing
        is missing in the game, because the inside of a face isn't drawn there."""
        name = self.world.owner[hit[2]]
        for k in self.known_faults:
            if name.split("#")[0] != k["piece"] or "#" not in name:
                continue
            o = next(o for o in self.new if o.name == name)
            at = o.matrix_basis.inverted() @ hit[0]
            if not all(a <= v <= b for a, v, b in zip(k["low"], at, k["high"])):
                continue
            start, left = hit[0] + way * 1e-4, k["behind"]
            while left > 0:
                next_hit = self.world.tree.ray_cast(start, way, left)
                if next_hit[0] is None or self.world.owner[next_hit[2]] != name:
                    break
                if next_hit[1].dot(way) < 0:
                    return True
                left -= next_hit[3] + 1e-4
                start = next_hit[0] + way * 1e-4
        return False

    def _double(self):
        """Faces of two different objects that lie in one plane, look the same way and can be seen."""
        w = self.world
        tri, n = w.tri, w.normal
        offset = (n * tri[:, 0]).sum(1)
        low, high = tri.min(1), tri.max(1)
        x0, z0, x1, z1 = self.rect
        a, b = spot(x1 + 20, 0, z0 - 45), spot(x0 - 20, 0, z1 + 30)
        near = np.flatnonzero((low[:, 0] < b.x) & (high[:, 0] > a.x) & (low[:, 1] < b.y) & (high[:, 1] > a.y))
        groups = defaultdict(list)
        for i in near:
            for k in {int(math.floor(offset[i] / 0.05)), int(math.floor((offset[i] + FLAT) / 0.05))}:
                groups[(*(np.round(n[i], 2) + 0.0), k)].append(i)
        pairs, mine = {}, w.new
        for g in groups.values():
            g = np.array(g)
            for i in g:
                if not mine[i]:
                    continue
                c = g[(w.index[g] != w.index[i]) & (np.abs(offset[g] - offset[i]) < FLAT)]
                k = np.abs(n[i]).argmax()
                rest_ = [q for q in range(3) if q != k]
                c = c[((low[c][:, rest_] < high[i][rest_] - 1e-3) & (high[c][:, rest_] > low[i][rest_] + 1e-3)).all(1)]
                for j in c:
                    if (min(i, j), max(i, j)) not in pairs and _overlap(tri[i], tri[j], n[i]) and self._shown(tri[i], tri[j], Vector(n[i])):
                        pairs[min(i, j), max(i, j)] = True
        spots = {}
        for i, j in pairs:
            spots.setdefault(tuple(sorted((w.owner[i].split("#")[0], w.owner[j].split("#")[0]))), tuple(round(float(v), 1) for v in to_plan(tri[i].mean(0))))
        self.facts["double"] = len(pairs)
        for (p, q), at in list(spots.items())[:12]:
            self.errors.append(f"Overlapping faces: {p} and {q} lie in one plane near {at}")

    def _shown(self, t1, t2, n):
        """Can a part that both triangles cover be seen? Tested on points of the smaller one: from there you see the sky in some direction."""
        size = lambda t: np.linalg.norm(np.cross(t[1] - t[0], t[2] - t[0]))
        small, large = (t1, t2) if size(t1) < size(t2) else (t2, t1)
        for u in (0.02, 0.1, 0.25, 0.4, 0.6, 0.8, 0.96):
            for v in (0.02, 0.1, 0.25, 0.4, 0.6, 0.8, 0.96):
                if u + v >= 1:
                    continue
                p = small[0] + (small[1] - small[0]) * u + (small[2] - small[0]) * v
                e = [np.dot(np.cross(large[(k + 1) % 3] - large[k], p - large[k]), np.cross(large[1] - large[0], large[2] - large[0])) for k in range(3)]
                if min(e) <= 0:
                    continue
                if any(way.dot(n) > 0.02 and self.world.tree.ray_cast(Vector(p) + n * (FLAT * 2), way)[0] is None for way in UPWARD):
                    return True
        return False

    # --- files ---
    def table(self, path):
        """Where the middle of the box around every mesh lies, because a MeshPart is placed by that middle."""
        out = []
        for name in sorted(self.facts["count"]):
            p = np.array([to_plan(v.co) for v in self.mesh[name].vertices])
            show = lambda a: [round(float(v), 4) + 0.0 for v in a]
            out.append(dict(piece=name, file=f"{self.model[name]}/{self.model[name]}.glb", size=show(np.ptp(p, 0)), center=show((p.min(0) + p.max(0)) / 2)))
        path.write_text("[\n" + ",\n".join("  " + json.dumps(p) for p in out) + "\n]\n", encoding="utf-8", newline="\n")
        self.sizes = {p["piece"]: p for p in out}

    def report(self, folder, sheets):
        f = self.facts
        show = lambda a: ", ".join(f"{round(float(v), 2) + 0:g}" for v in a)
        n, bad, worst = f["heights"]
        lines = [f"# {self.name}", "", f"**Result:** {'checks failed, not finished' if self.errors else 'all automatic checks passed'}", "",
                 f"The {self.title} of {self.blocks}, put together from finished pieces. It has no export of its own. It replaces these meshes: " + ", ".join(f"`{self.blocks}_{r}`" for r in self.replaces) + ".", "",
                 "| | Result | At most |", "|---|---|---|",
                 f"| Triangles, with all copies counted | {f['triangles']:,} | {self.most:,} |", f"| Different meshes | {f['meshes']} | {self.meshes} |", f"| Pieces | {len(self.places)} | |", "",
                 "## How to place the pieces", "",
                 f"`{self.name}.json` has the place of the **origin** of every piece, in plan coordinates. `CFrame.new(x, height, z) * CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))`. "
                 "Without rotation the front looks north (−z), which is the front of a model in Roblox. Around the height, 90 looks west, 180 south and 270 east.", "",
                 f"`{self.name}_pieces.json` has the size of every mesh and `center`: where the middle of the box around it lies, seen from its origin. A MeshPart is placed by that middle:", "",
                 "```lua", "part.CFrame = CFrame.new(position) * CFrame.Angles(rotation in radians) * CFrame.new(center)", "```", ""]
        ex = next(p for p in self.places if any(p["rotation"]) and self.sizes[p["piece"]]["center"][1] > 1)
        s = self.sizes[ex["piece"]]
        o = next(o for o, p in zip(self.new, self.places) if p is ex)
        p = np.array([to_plan(o.matrix_basis @ v.co) for v in o.data.vertices])
        lines += [f"**Example:** `{ex['piece']}` at {show(ex['position'])} with rotation {show(ex['rotation'])} has its center at {show(s['center'])} from its origin. "
                  f"Its box in the map then runs from {show(p.min(0))} to {show(p.max(0))}.", "",
                  "## Checks", "", f"1. **Compared with the plan:** {bad} of {n:,} squares differ. Largest difference: floor {worst['floor']:.3f}, low cover {worst['low cover']:.3f}, high cover {worst['high cover']:.3f}. "
                  f"These pieces hang above the floor and were taken away for it, so no square had to be left out: {', '.join(f'`{v}`' for v in self.overhead)}."
                  + (f" Both floor levels and the ramps count. Only the {sum((c - a) * (d - b) for a, b, c, d in self.taken)} squares of {', '.join(self.plan.leave_out)} were left out." if self.taken and self.levels else ""),
                  "2. **Lines of sight** between random pairs of points in the area, through the pieces and through the collision boxes:", "",
                  "| Eye height | Pairs | See each other | Differ | Of these, right at an edge |", "|---|---|---|---|---|"]
        lines += [f"| {e} | {k:,}{'' if w == self.title else f', from the {self.title} to the finished {w}' if w in self.sight_to else f', {w}'} | {see:,} | {d} ({d / k:.1%}) | {edge} |" for e, k, d, edge, w, see in f["sight"]]
        lines += ["", "   \"Right at an edge\" means that boxes 0.25 larger and boxes 0.5 smaller already give different answers." + (
            f" For floors and ramps that is 0.1. The eyes are that high above the floor of each point. In {f['mixed']:,} pairs, one point lies on the lowest floor and the other on the street."
            + (f" Counted in both versions: {', '.join(f'`{m}`' for m, _ in self.still)}." if self.still else "") if self.levels else ""),
                  f"3. **Seams:** {f['holes'][1]} holes in {f['holes'][0]:,} looks at the seams and around the area, together with the plain blocks. {f['double']} visible overlapping faces."
                   + (f" {f['known']} looks met a known fault that may stay: " + " ".join(k["what"] for k in self.known_faults) if self.known_faults else ""),
                  f"4. **Boxes:** walls and cover stick out at most {f['outside']:.2f} studs. The deepest dent in the walls, measured at {f['walls'][0]:,} points over their whole height, is {f['walls'][1]:.2f}.",
                  f"5. **Slits:** below 8 studs, you can see straight through the cover in {f['slits'][1]} of {f['slits'][0]:,} places."]
        number = 6
        if "rim" in f:
            number += 1
            lines.append(f"6. **Rim:** between {f['rim'][2]:.3f} and {f['rim'][3] + 0:.3f}, measured at {f['rim'][1]:,} points on all {f['rim'][0]} squares of the street along the lower floor.")
        if "same" in f:
            number += 1
            lines += [f"{number - 1}. **Unchanged files:** SHA-256 of the uploaded models, written down before this area was built (`{self.unchanged}`), and now:", "",
                      "| File | SHA-256 now | The same |", "|---|---|---|"] + [f"| `{k}` | `{h}` | {'yes' if ok else 'NO'} |" for k, (h, ok) in f["same"].items()]
        how, floats = f["floating"]
        names = lambda k: ", ".join(f"`{p}` ({c})" for p, c in sorted(how[k].items())) or "none"
        lines += ["", f"{number}. **Nothing floats:** {floats} pieces do. Every piece from 8 studs up was compared with all areas of the plan, not only this one.",
                  f"   - On a building or cover over its whole footprint, where a roof edge may stick out 0.25: {names('stands')}",
                  f"   - On a wall: {names('hangs')}", f"   - From one solid end to another: {names('spans')}"]
        if how["goes on"]:
            lines.append(f"   - Fixed to a piece on a wall or to a pole in the water, and going on from there: {names('goes on')}")
        for piece, height, parts in f.get("legs", ()):
            lines.append(f"   - `{piece}`, below {height}, is {len(parts)} separate legs, and each stands on a building by itself: " + ", ".join(f"x {a:g} to {c:g}, z {b:g} to {d:g}" for a, b, c, d in parts))
        lines += ["",
                  "| Opening | Plan | Now | Narrower than the boxes, up to the top |", "|---|---|---|---|"]
        lines += [f"| {a} | {b:g} | {c:.2f} | {max(e, 0):.3f} |" for a, b, c, d, e in f["openings"]]
        lines += ["", "## Meshes", "", "| Mesh | Copies | Triangles each | Together |", "|---|---|---|---|"]
        lines += [f"| `{k}` | {c} | {f['tris'][k]:,} | {f['tris'][k] * c:,} |" for k, c in sorted(f["count"].items())]
        if f["unused"]:
            lines += ["", "Delivered but not used in this area: " + ", ".join(f"`{u}`" for u in f["unused"]) + "."]
        lines += ["", "## Every piece in plan coordinates", "", "x is east, y is height, z is south, as in Roblox. Center and size are those of the box around the placed piece.", "",
                  "| Piece | Center (x, y, z) | Size (x, y, z) |", "|---|---|---|"]
        for o, p in zip(self.new, self.places):
            q = np.array([to_plan(o.matrix_basis @ v.co) for v in o.data.vertices])
            lines.append(f"| `{p['piece']}` | {show((q.min(0) + q.max(0)) / 2)} | {show(np.ptp(q, 0))} |")
        lines += ["", "## Files", "", f"- `{self.name}.json`", f"- `{self.name}_pieces.json`"] + [f"- `{p.name}`" for p in sheets]
        for title, items in (("Failed checks", self.errors), ("Warnings", self.warnings), ("Notes", self.notes), ("Known problems", self.known_problems or ["None."])):
            if items:
                lines += ["", f"## {title}", ""] + [f"- {t}" if t != "None." else t for t in items]
        lines += ["", "## Not checked", "", "- How it looks in Roblox Studio, and how fast it runs there.", ""]
        (folder / "report.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")

    # --- pictures ---
    def pictures(self, folder):
        everything = [*self.new, *self.around, *self.old]
        s = render.Studio(SimpleNamespace(kind="group", name=self.name), everything)
        s.floor.hide_render = True
        s.sun.rotation_euler = SUN.to_track_quat("Z", "Y").to_euler()
        cam, files = s.cam, []
        people = {n: _open(MODELS / n / f"{n}.glb") for n in {w for e in self.seen for w in e.who}}
        rests = {o: o.matrix_basis.copy() for g in people.values() for o in g}
        for o in rests:
            o.hide_render = True
        crouch = {n: r15.crouch(hold.read_rig(hold.fbx(MODELS, n))) for n in {w for e in self.seen for w in e.crouch}}
        everything += rests

        def outline(piece, make):
            """make() with one piece in black and the rest in one light gray."""
            meshes = {o.data for o in everything}
            before = {d: d.materials[0] for d in meshes}
            gray = s._flat("oc_gray", (0.55, 0.57, 0.6))
            for d in meshes:
                d.materials[0] = s.black if d is self.mesh[piece] else gray
            picture = make()
            for d, mat in before.items():
                d.materials[0] = mat
            return picture

        def lay(model, at):
            """A field as it lies in the game: the border and the plates that fit inside it."""
            from .recolor import recolored
            game, rand, middle = recolored(model).MODEL.game, random.Random(3), Matrix.Translation(spot(at[0], self.ground(*at), at[1]))
            part = {o.data.name.removeprefix(f"{model}_"): o for o in _open(MODELS / model / f"{model}.glb")}
            out, half = [], math.pi / game.pieces

            def add(name, matrix):
                o = part[name].copy()
                bpy.context.scene.collection.objects.link(o)
                o.matrix_basis = middle @ matrix
                out.append(o)
            center = game._center([v.co for v in part[game.edge].data.vertices])
            for k in range(game.pieces):
                add(game.edge, Matrix.Rotation(2 * half * k, 4, "Z") @ Matrix.Translation(-center))
            for c in game.grid()[0]:
                name = rand.choice(game.plates)
                add(name, Matrix.Translation((c.x, c.y, -min(v.co.z for v in part[name].data.vertices))) @ Matrix.Rotation(rand.randrange(6) * math.pi / 3, 4, "Z"))
            for o in part.values():
                bpy.data.objects.remove(o)
            return out

        def version(new):
            for o in self.new:
                o.hide_render = not new
            for o in self.old:
                o.hide_render = new

        def look(at, target, w, h, fov):
            cam.location = at
            cam.rotation_euler = (Vector(at) - Vector(target)).to_track_quat("Z", "Y").to_euler()
            cam.data.type, cam.data.sensor_fit, cam.data.angle = "PERSP", "VERTICAL", math.radians(fov)
            return s._render(w, h, SKY)

        def save(name, panels, columns):
            path = folder / f"preview_{len(files) + 1}_{name}.png"
            render.save_sheet(path, f"{self.name}: {name}", panels, columns)
            files.append(path)

        x0, z0, x1, z1 = (v + e for v, e in zip(self.rect, (-10, -12, 12, 12)))
        panels = []
        for new in (False, True):
            version(new)
            cam.location, cam.rotation_euler = spot((x0 + x1) / 2, 200, (z0 + z1) / 2), (0, 0, math.pi)
            cam.data.type, cam.data.sensor_fit, cam.data.ortho_scale = "ORTHO", "HORIZONTAL", x1 - x0
            panels.append((("FINISHED" if new else "BLOCKS") + ", from above (north is up)", s._render(1110, int(1110 * (z1 - z0) / (x1 - x0)), SKY)))
        save("above", panels, 2)

        mid = spot((x0 + x1) / 2, 4, (z0 + z1) / 2)
        panels = []
        for label, way in self.views:
            panels.append((label, look(mid + spot(*(v * self.far for v in way)), mid, 1240, 820, 40)))
        save("angled", panels, 2)

        sheets = defaultdict(list)
        for e in self.seen:
            eye = spot(e.at[0], self.ground(*e.at) + e.high, e.at[1])
            to = spot(e.to[0], self.ground(*e.to) + (e.high if e.look is None else e.look), e.to[1])
            for who, (x, z) in e.who.items():
                feet = spot(x, self.ground(x, z), z)
                turn = math.atan2(eye.x - feet.x, -(eye.y - feet.y))
                for o in people[who]:
                    pose = crouch[who][hold.body_part(o)] if who in e.crouch else Matrix.Identity(4)
                    o.matrix_basis = Matrix.Translation(feet) @ Matrix.Rotation(turn, 4, "Z") @ pose @ rests[o]
                    o.hide_render = False
            loose = lay(*e.field) if e.field else []
            picture = outline(e.outline, lambda: look(eye, to, 1100, 620, e.fov)) if e.outline else look(eye, to, 1100, 620, e.fov)
            for o in loose:
                bpy.data.objects.remove(o)
            sheets[e.sheet].append((e.label.upper(), picture))
            if e.gray:
                light = (picture @ np.array([0.2126, 0.7152, 0.0722])).round().astype(np.uint8)
                sheets["gray"].append((e.label.upper() + ", in black and white", light[..., None].repeat(3, 2)))
            for o in rests:
                o.hide_render = True
        for name, panels in sheets.items():
            save(name, panels, 2 if len(panels) < 7 else 3)
        s.clean()
        return files


class Scene:
    """All triangles of some objects in one tree, and who they belong to."""

    def __init__(self, objects):
        verts, faces, self.owner, index, new = [], [], [], [], []
        base = 0
        for k, o in enumerate(objects):
            m = np.array(o.matrix_basis)
            v = np.empty(len(o.data.vertices) * 3)
            o.data.vertices.foreach_get("co", v)
            verts.append(v.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3])
            o.data.calc_loop_triangles()
            t = np.empty(len(o.data.loop_triangles) * 3, np.int32)
            o.data.loop_triangles.foreach_get("vertices", t)
            faces.append(t.reshape(-1, 3) + base)
            base += len(verts[-1])
            self.owner += [o.name if "#" in o.name else o.data.name] * len(faces[-1])
            index += [k] * len(faces[-1])
            new += ["#" in o.name] * len(faces[-1])
        v, f = np.vstack(verts), np.vstack(faces)
        self.tri, self.index, self.new = v[f], np.array(index), np.array(new)
        n = np.cross(self.tri[:, 1] - self.tri[:, 0], self.tri[:, 2] - self.tri[:, 0])
        self.normal = n / np.linalg.norm(n, axis=1, keepdims=True).clip(1e-12)
        self.tree = BVHTree.FromPolygons(v.tolist(), f.tolist())
