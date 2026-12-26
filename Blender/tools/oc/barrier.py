"""A wall that a player puts down: loose panels that fold out, in steps from whole to nearly broken.

The game stops players and bullets with one invisible box, and shows one step at a time. So the wall must fill that box, nothing
may stick out of it, and nobody may look through it. All of that is measured on the exported file, for every step.
The model needs states=("whole", "damaged", "broken"), and parts called "whole_1" to "whole_4" from -X to +X, and so on.
"""
import math
import random
import runpy
from dataclasses import dataclass
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from . import hold, palette
from .check import face_colors
from .shapes import box as solid

STEP = 0.05                     # studs between two measured points of the front and the back
EXACT = 0.002
NARROW = 0.3                    # a groove deeper than the skin may be this wide
DEEP_SHARE = 0.12               # and all of them together this large a part of a side
BITE = 0.05                     # the outline at an angle may lie this much further in than in the first step
LINES = 40000                   # lines of sight per step
W, H = 1760, 800                # a picture on the sheets, with the pixels of a screen of 1080 pixels high
FOV = 2 * math.degrees(math.atan(math.tan(math.radians(35)) * H / 1080))


@dataclass
class Barrier:
    """size: the box, width X, depth Y, height Z. below: how much of the height is under the floor.
    folds: the lines the panels turn around, from -X to +X, as (x, y). A fold with y > 0 brings the backs of its two panels together."""
    folds: tuple
    size: tuple = (6, 0.8, 10)
    below: float = 2
    panels: int = 4
    steps: tuple = ("whole", "damaged", "broken")   # their order in the report
    most: int = 600                 # triangles per mesh
    skin: float = 0.15              # the surface lies at most this far inside the box
    calm: tuple = (3, 6)            # heights without accent and small parts, where the heads of players are
    accent: str = "Patch"
    share: float = 0.10             # of each side that may have the accent
    owner: str = "patch"            # who holds it folded
    folded: str = "barrier_panels"
    others: tuple = ("patch", "haze")   # who stands in front of it on the pictures
    most_turn: float = 80           # degrees each panel is turned when it is folded

    # --- measured on the exported file ---
    def verify(self, objects, r):
        states = {}
        for o in objects:
            state, _, n = o.data.name.rpartition("_")
            states.setdefault(state.rpartition("_")[2], {})[int(n) if n.isdigit() else n] = o
        states = dict(sorted(states.items(), key=lambda s: self.steps.index(s[0]) if s[0] in self.steps else 0))      # a GLB opens in alphabetical order
        rows, seen, edges = [], {}, {}
        half, deep = self.size[0] / 2, self.size[1] / 2
        low, high = Vector((-half, -deep, -self.below)), Vector((half, deep, self.size[2] - self.below))
        for state, parts in states.items():
            if sorted(map(str, parts)) != [str(i + 1) for i in range(self.panels)]:
                r.error(f"Step {state}: the panels are called {sorted(map(str, parts))}, they must be 1 to {self.panels}")
                continue
            v, f, colors = [], [], []
            for n in sorted(parts):
                o = parts[n]
                base, pts = len(v), [o.matrix_basis @ p.co for p in o.data.vertices]
                count = sum(len(p.vertices) - 2 for p in o.data.polygons)
                if count > self.most:
                    r.error(f"{o.data.name}: {count} triangles, at most {self.most}")
                past = max(max(low[k] - min(p[k] for p in pts), max(p[k] for p in pts) - high[k]) for k in range(3))
                if past > EXACT:
                    r.error(f"{o.data.name}: sticks {past:.3f} out of the box of {' x '.join(f'{x:g}' for x in self.size)}")
                wide = self.size[0] / self.panels
                over = max(-half + (n - 1) * wide - min(p.x for p in pts), max(p.x for p in pts) - (-half + n * wide))
                rows.append((o.data.name, count, past, over))
                v += pts
                names = face_colors(o.data)
                f += [tuple(i + base for i in p.vertices) for p in o.data.polygons]
                colors += names
            tree = BVHTree.FromPolygons(v, f)
            seen[state] = self._measure(state, tree, colors, low, high, r)
            edges[state] = self._edges(tree, low, high)
        for state, e in edges.items():          # a crack that runs off the side is a bite out of the outline, although nothing passes from straight in front
            back = e - next(iter(edges.values()))
            if back.max() > BITE:
                k, i = np.unravel_index(back.argmax(), back.shape)
                r.error(f"Step {state}: seen at an angle, the outline lies {back.max():.2f} further in than in the first step, at the {'+X' if k % 2 else '-X'} side near z = {low.z + (i + 0.5) * STEP:.2f}")
            seen[state][0]["bite"] = float(max(back.max(), 0))
        r.facts["game"] = dict(meshes=rows, steps={k: s for k, (s, _) in seen.items()})
        # what you still see without color: how much of the wall changes from one step to the next
        steps = list(seen)
        changes = []
        for a, b in zip(steps, steps[1:]):
            one, two = seen[a][1], seen[b][1]
            changes.append((a, b, [float(((np.abs(p[0] - q[0]) > 0.04) | (np.abs(p[1] - q[1]) > 40)).mean()) for p, q in zip(one, two)]))
        r.facts["game"]["changes"] = changes

    def _measure(self, state, tree, colors, low, high, r):
        out, maps = {}, []
        hit = lambda start, d, far: tree.ray_cast(Vector(start), Vector(d).normalized(), far)
        y0, thick = high.y + 1, high.y - low.y

        # 1. the outline: straight lines from the front, also right along the edge and beside every seam
        xs = sorted({*np.arange(low.x + 0.005, high.x, STEP), high.x - 0.005,
                     *(low.x + self.size[0] / self.panels * k + e for k in range(1, self.panels) for e in (-0.02, -0.001, 0.001, 0.02))})
        zs = [*np.arange(low.z + 0.005, high.z, STEP), high.z - 0.005]
        open_ = [(round(float(x), 2), round(float(z), 2)) for x in xs for z in zs if hit((x, -y0, z), (0, 1, 0), 2 * y0)[0] is None]
        if open_:
            r.error(f"Step {state}: {len(open_)} straight lines pass, so it doesn't fill the rectangle. First at x, z = {open_[:4]}")
        out["open"] = len(open_)

        # 2. both sides: how deep the surface lies inside the box, and its colors
        gx, gz = np.arange(low.x + STEP / 2, high.x, STEP) + 1e-4, np.arange(STEP / 2, high.z, STEP) + 1e-4
        under = np.arange(low.z + STEP / 2, -STEP / 2, 2 * STEP) + 1e-4        # a ramp shows a part of what is under the floor
        for side, way in (("front", 1), ("back", -1)):
            depth, bright, paint = np.full((len(gz), len(gx)), 9.0), np.zeros((len(gz), len(gx))), {}
            for i, z in enumerate(gz):
                for j, x in enumerate(gx):
                    p, _, face, far = hit((x, -y0 * way, z), (0, way, 0), 2 * y0)
                    if p is not None:
                        c = colors[face]
                        depth[i, j], bright[i, j] = far - 1, self._bright(c)
                        paint.setdefault(palette.base(c), []).append((float(x), float(z)))
            total = depth.size
            deep = depth > self.skin + EXACT
            wide, rest = 0, deep.copy()
            while rest.any():                       # peel the deep places off from the outside: narrow ones are gone soon
                wide += 1
                full = np.pad(rest, 1)
                rest = np.logical_and.reduce([full[1 + a:full.shape[0] - 1 + a, 1 + b:full.shape[1] - 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1)])
            width = max(2 * wide - 1, 0) * STEP
            if width > NARROW + EXACT:
                r.error(f"Step {state}, {side}: a place about {width:.2f} wide lies deeper than {self.skin} inside the box. Only grooves up to {NARROW} wide may")
            if deep.mean() > DEEP_SHARE:
                r.error(f"Step {state}, {side}: {deep.mean():.0%} of the surface lies deeper than {self.skin}, at most {DEEP_SHARE:.0%}")
            share = len(paint.get(self.accent, ())) / total
            if share > self.share:
                r.error(f"Step {state}, {side}: {share:.1%} has the accent, at most {self.share:.0%}")
            busy = [(c, p) for c in (self.accent, "Cream", "Leather") for p in paint.get(c, ()) if self.calm[0] < p[1] < self.calm[1]]
            if busy:
                (r.error if state == "whole" else r.warn)(f"Step {state}, {side}: {busy[0][0]} at x, z = {busy[0][1]}, between {self.calm[0]} and {self.calm[1]} studs it must be calm")
            out[side] = dict(deepest=float(depth.max()), usual=float(np.median(depth)), groove=width, deep=float(deep.mean()), accent=share)
            for z in under:
                for x in gx[::2]:
                    p, _, face, far = hit((x, -y0 * way, z), (0, way, 0), 2 * y0)
                    if p is not None and (far - 1 > self.skin + EXACT or palette.base(colors[face]) in (self.accent, "Cream", "Leather")):
                        r.error(f"Step {state}, {side}: not plain under the floor, at x, z = {x:.2f}, {z:.2f}: {colors[face]}, {far - 1:.2f} inside the box")
                        break
                else:
                    continue
                break
            maps.append((depth, bright))
        # the back may be a mirror image or the front turned around
        (a, p), (b, q) = maps
        differ = lambda m, n: float(((np.abs(a - m) > 0.03) | (np.abs(p - n) > 40)).mean())
        out["differ"] = min(differ(b, q), differ(b[:, ::-1], q[:, ::-1]))
        if out["differ"] > 0.05:
            r.warn(f"Step {state}: {out['differ']:.0%} of the back is different from the front. Both sides must be equally good")

        # 3. lines of sight that enter through the front of the box and leave through the back, most of them close to seams and edges
        rand, passed = random.Random(22), []
        seams = [low.x + self.size[0] / self.panels * k for k in range(self.panels + 1)]
        for i in range(LINES):
            x = rand.uniform(low.x, high.x) if i % 2 else min(max(rand.choice(seams) + rand.gauss(0, 0.08), low.x + 1e-3), high.x - 1e-3)
            z = rand.uniform(low.z, high.z) if i % 5 else rand.choice((high.z - rand.random() * 0.1, low.z + rand.random() * 0.1))
            across, up = (math.tan(math.radians(rand.uniform(-85, 85))) * thick / 2 for _ in range(2))
            a, b = Vector((x - across, low.y, z - up)), Vector((x + across, high.y, z + up))
            if all(low.x < p.x < high.x and low.z < p.z < high.z for p in (a, b)):
                d = b - a
                if tree.ray_cast(a - d.normalized() * 0.01, d.normalized(), d.length + 0.02)[0] is None:
                    passed.append((round(x, 2), round(z, 2)))
        if passed:
            r.error(f"Step {state}: {len(passed)} lines of sight go through the wall. First through x, z = {passed[:4]}")
        out["passed"] = len(passed)
        return out, maps

    @staticmethod
    def _edges(tree, low, high):
        """Seen from the front and the back at three angles: where the wall begins at both its sides, per height."""
        rows = []
        for angle in (25, 45, 65):
            for way in (1, -1):
                for side in (-1, 1):
                    d = Vector((-side * math.sin(math.radians(angle)), way * math.cos(math.radians(angle)), 0))     # looks past the near edge of this side
                    for e in (d, Vector((-d.x, d.y, 0))):                                                           # and past the far one
                        across = Vector((e.y, -e.x, 0))
                        across *= 1 if across.x * side > 0 else -1
                        far = max(Vector((side * high.x, y, 0)).dot(across) for y in (low.y, high.y))
                        row = []
                        for z in np.arange(low.z + STEP / 2, high.z, STEP):
                            for k in range(60):
                                at = across * (far - 0.01 * k - 0.005) + Vector((0, 0, float(z) + 1e-4))
                                if tree.ray_cast(at - e * 20, e, 40)[0] is not None:
                                    break
                            row.append(0.01 * k)
                        rows.append(row)
        return np.array([r for i in range(0, len(rows), 4) for pair in ((i, i + 2), (i + 1, i + 3)) for r in (rows[pair[0]], rows[pair[1]])])

    @staticmethod
    def _bright(color):
        c = palette.HEX[color]
        return 0.299 * int(c[:2], 16) + 0.587 * int(c[2:4], 16) + 0.114 * int(c[4:], 16)

    def report(self, facts):
        f = facts.get("game")
        if not f:
            return []
        lines = ["", "## The wall", "", f"Measured on the exported file, opened again. The box is {' × '.join(f'{x:g}' for x in self.size)} studs, from z = {-self.below:g} to {self.size[2] - self.below:g}.", "",
                 "**The lines the panels turn around,** straight up at this x and y in Blender. In Roblox that is −x and z = y:", "",
                 "| Between panels | x | y | Folds |", "|---|---|---|---|"]
        lines += [f"| {i} and {i + 1} | {x:g} | {y:g} | to the {'back' if y > 0 else 'front'}: the {'backs' if y > 0 else 'fronts'} come together |" for i, (x, y) in enumerate(self.folds, 1)]
        lines += ["", f"The pictures fold it like this: panels 1 to {self.panels} are turned by " + ", ".join(f"{'−' if self._way(i) < 0 else '+'}a" for i in range(self.panels))
                  + " around the upright axis, counterclockwise seen from above. Flat is a = 0.", "",
                  "| Mesh | Triangles | Reaches past its own width |", "|---|---|---|"]
        lines += [f"| `{n}` | {c} | {max(over, 0):.2f} |" for n, c, _, over in f["meshes"]]
        lines += ["", "| Step | Side | Lines through | Usual depth inside the box | Deepest groove | Widest groove | Grooves together | Accent |", "|---|---|---|---|---|---|---|---|"]
        for state, s in f["steps"].items():
            for side in ("front", "back"):
                t = s[side]
                lines.append(f"| {state} | {side} | {s['open'] + s['passed']} | {t['usual']:.2f} | {t['deepest']:.2f} | {t['groove']:.2f} | {t['deep']:.1%} | {t['accent']:.1%} |")
        lines += ["", f"For each step {LINES:,} lines of sight were tried, up to 85 degrees sideways and up or down, half of them close to a seam or an edge. "
                  f"Seen at an angle, the outline lies at most {max(s['bite'] for s in f['steps'].values()):.2f} further in than in the first step."]
        lines += ["", *(f"- From {a} to {b}, the shape or brightness changes on {x:.0%} of the front and {y:.0%} of the back." for a, b, (x, y) in f["changes"])]
        return lines

    # --- folding ---
    def _way(self, i):
        """Which way panel i turns when it folds. The first fold at the back turns the panel on its left clockwise."""
        first = -1 if self.folds[0][1] > 0 else 1
        return first if i % 2 == 0 else -first

    def pose(self, t):
        """Where every panel stands when it is folded out for t, from 0 to 1. The middle of the wall stays in place."""
        a = math.radians(self.most_turn) * (1 - t)
        out = [Matrix.Rotation(self._way(0) * a, 4, "Z")]
        for i, (x, y) in enumerate(self.folds, 1):
            line = Vector((x, y, 0))
            at = out[-1] @ line
            out.append(Matrix.Translation(at) @ Matrix.Rotation(self._way(i) * a, 4, "Z") @ Matrix.Translation(-line))
        wide = self.size[0] / self.panels
        mid = sum((m @ Vector((-self.size[0] / 2 + (i + 0.5) * wide, 0, 0)) for i, m in enumerate(out)), Vector()) / self.panels
        return [Matrix.Translation(-mid) @ m for m in out]

    # --- pictures ---
    def sheets(self, s):
        return [("steps", lambda: self._steps(s)), ("game", lambda: self._game(s)), ("folding", lambda: self._folding(s))]

    def _copies(self, s, state, matrix=None, pose=None):
        new = []
        for i in range(self.panels):
            o = next(o for o in s.visible if o.name.endswith(f"_{state}_{i + 1}"))
            c = bpy.data.objects.new("oc_wall", o.data)
            s.scene.collection.objects.link(c)
            c.matrix_basis = (matrix or Matrix.Identity(4)) @ (pose[i] if pose else Matrix.Identity(4)) @ o.matrix_basis
            new.append(c)
        return new

    @staticmethod
    def _drop(objects):
        for o in objects:
            bpy.data.objects.remove(o)

    def _seen(self, s, at, target, far, wide):
        """What a player sees with the pixels of a 1080p screen, enlarged when it is far away. wide: studs that must fit."""
        from .render import _enlarge
        per = 1080 / (2 * far * math.tan(math.radians(35)))
        k = max(1, int(W / (wide * per)))
        w, h = W // k, H // k
        picture = s.eye(at, target, w, h, 2 * math.degrees(math.atan(math.tan(math.radians(35)) * h / 1080)))
        return _enlarge(picture, W, H), k

    def _steps(self, s):
        states, eye = s.model.states, 4.5
        for o in s.visible:
            o.hide_render = True
        s.floor.location.z = -0.012
        gap = self.size[0] + 1.6
        walls = [c for i, state in enumerate(states) for c in self._copies(s, state, Matrix.Translation(((i - (len(states) - 1) / 2) * gap, 0, 0)))]
        out, gray = [], []
        wide = gap * len(states) - 0.6
        for far in (10, 50, 100):
            for side, way in (("FRONT", -1), ("BEHIND", 1)):
                picture, k = self._seen(s, (0, far * way, eye), (0, 0, eye - 0.3), far, wide)
                order = states if way < 0 else states[::-1]
                title = f"FROM {far} STUDS, {side}, the pixels of a 1080p screen{f', {k} times enlarged' if k > 1 else ''}: {', '.join(order)}"
                out.append((title, picture))
                one = np.repeat((picture @ np.array([0.299, 0.587, 0.114])).round().astype(np.uint8)[..., None], 3, 2)
                gray.append((f"GRAY ONLY, {title}", one))
        self._drop(walls)
        for o in s.visible:
            o.hide_render = False
        return out + gray[2:], 2

    def _person(self, s, agent, at, turn=0, holding=False):
        """An agent on the floor, looking to -Y. holding: with the folded object in the right hand, as the game does it."""
        old, models = set(bpy.data.objects), Path(__file__).resolve().parents[2] / "models"
        rig = hold.read_rig(hold.fbx(models, agent))
        bpy.ops.import_scene.gltf(filepath=str(models / agent / f"{agent}.glb"))
        bpy.context.view_layer.update()
        body = {o: o.matrix_world.copy() for o in set(bpy.data.objects) - old if o.type == "MESH"}
        pose = rig.pose({**hold.LEGS, "LeftUpperArm": (8, 0, 6), "LeftLowerArm": (-22, 0, 0), "RightUpperArm": (8, 0, -6), "RightLowerArm": (-22, 0, 0)})
        tool, held = {}, Matrix.Identity(4)
        if holding:
            hand = runpy.run_path(str(models / self.folded / f"{self.folded}.py"), run_name="oc_folded")["MODEL"].game
            parts, held, _, _ = hand.arm(rig, "in the hands of others")
            pose |= parts
            before = set(bpy.data.objects)
            bpy.ops.import_scene.gltf(filepath=str(models / self.folded / f"{self.folded}.glb"))
            bpy.context.view_layer.update()
            tool = {o: o.matrix_world.copy() for o in set(bpy.data.objects) - before if o.type == "MESH"}
        for o in (*body, *tool):
            o.parent = None
        for o, m in body.items():
            o.matrix_basis = pose.get(hold.body_part(o), Matrix.Identity(4)) @ m
        for o, m in tool.items():
            o.matrix_basis = held @ m
        low = min((o.matrix_basis @ v.co).z for o in body for v in o.data.vertices)
        move = Matrix.Translation(Vector(at) - Vector((0, 0, low))) @ Matrix.Rotation(math.radians(turn), 4, "Z")
        for o in (*body, *tool):
            o.matrix_basis = move @ o.matrix_basis
        return [o for o in set(bpy.data.objects) - old]

    def _back(self, s, color, shells=None, at=(0, 4, 0)):
        wall = s._helper("oc_back", shells or [solid((90, 0.5, 26), base=(0, 0, 0), color=color)], at)
        wall.hide_render = False
        return wall

    def _game(self, s):
        for o in s.visible:
            o.hide_render = True
        s.floor.location.z = -0.012
        out, states = [], s.model.states
        # 1. people in front of it. Their heads must stand out
        people = [o for i, a in enumerate(self.others) for o in self._person(s, a, ((-1.4, 1.4)[i % 2], -2.2, 0))]
        for state in states:
            wall = self._copies(s, state)
            for far in (15, 50):
                picture, k = self._seen(s, (-0.25 * far, -far - 2, 4.5), (0, 0, 4), far, 15 if far > 20 else 19)
                out.append((f"{state.upper()}, BEHIND {' AND '.join(a.upper() for a in self.others)}, FROM {far} STUDS{f', {k} times enlarged' if k > 1 else ''}", picture))
            self._drop(wall)
        self._drop(people)
        # 2. in front of the walls of the map, and in a doorway
        for color in ("Cream", "Sand", "Stone Light"):
            back = self._back(s, color)
            for state in states[:1] if color != "Cream" else (states[0], states[-1]):
                wall = self._copies(s, state)
                picture, k = self._seen(s, (-7, -24, 4.5), (0, 0, 4), 25, 21)
                out.append((f"{state.upper()}, IN FRONT OF A {color.upper()} WALL, FROM 25 STUDS{f', {k} times enlarged' if k > 1 else ''}", picture))
                self._drop(wall)
            self._drop([back])
        w, h = self.size[0], self.size[2] - self.below
        door = [solid((30, 2, 14), base=(way * (w / 2 + 15), 0, 0), color="Sand") for way in (-1, 1)] + [solid((w + 0.1, 2, 14 - h), base=(0, 0, h), color="Sand")]
        back = self._back(s, "Sand", door, (0, 0, 0))
        for state in (states[0], states[-1]):
            wall = self._copies(s, state)
            out.append((f"{state.upper()}, IN A DOORWAY OF {w:g} x {h:g}, FROM 18 STUDS", self._seen(s, (-6, -17, 4.5), (0, 0, 4), 18, 24)[0]))
            self._drop(wall)
        self._drop([back])
        # 3. the same object as in the hand
        person = self._person(s, self.owner, (-5.2, -1.2, 0), holding=True)
        wall = self._copies(s, states[0])
        out.append((f"NEXT TO {self.folded} IN THE HAND OF {self.owner.upper()}", s.eye((-4.6, -11, 4.6), (-1.6, 0, 3.9), W, H, FOV)))
        out.append(("CLOSER", s.eye((-5.6, -7.5, 4.6), (-3.6, 0, 4.2), W, H, 42)))
        self._drop(person + wall)
        for o in s.visible:
            o.hide_render = False
        return out, 2

    def _folding(self, s):
        for o in s.visible:
            o.hide_render = True
        s.floor.location.z = -self.below - 0.012       # the whole wall is visible here, also what is under the floor in the game
        out = []
        for title, view in (("angled", (-0.55, -1, 0.5)), ("from above", (0, -0.02, 1))):
            for t in (0, 0.25, 0.5, 0.75, 1):
                wall = self._copies(s, s.model.states[0], pose=self.pose(t))
                pts = [Vector((x, y, z)) for x in (-3.1, 3.1) for y in (-1, 1) for z in (-self.below, self.size[2] - self.below)]
                out.append((f"{t:.0%} UNFOLDED, {title}", s.fit(view, 700, 620, pts, ortho=title != "angled", floor=title == "angled")))
                self._drop(wall)
        for i, (x, y) in enumerate(self.folds, 1):
            for t in (0.25, 0.85):
                wall = self._copies(s, s.model.states[0], pose=self.pose(t))
                p = self.pose(t)[i] @ Vector((x, y, 6.6))
                near = [p + Vector(d) for d in ((0.9, 0, 0), (-0.9, 0, 0), (0, 0.9, 0), (0, -0.9, 0), (0, 0, 0.9), (0, 0, -0.9))]
                out.append((f"FOLD {i} AT {t:.0%} UNFOLDED, from the {'back' if y > 0 else 'front'}", s.fit((0.25, 1 if y > 0 else -1, 0.5), 700, 620, near, ortho=False)))
                self._drop(wall)
        for o in s.visible:
            o.hide_render = False
        return out, 5
