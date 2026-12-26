"""A small object in the right hand of an agent, such as an ability: how the hand holds it, measured on the exported file,
and pictures of it as the game places it. The origin of the object is the center of its full size.

Places are in Blender's directions: +X is the left of the player, -Y is forward, +Z is up. The report also has them for the game."""
import math
from dataclasses import dataclass, field
from pathlib import Path

import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

from . import hold, rig as r15
from .shapes import box

W, H = 960, 540
DEEP = 0.03                     # how far a finger may sink in
THROUGH = 0.04                  # a loose piece of a finger, as a share of its surface, that counts as cut off
AIR = 0.015                     # air between the palm and the object that nobody sees
PIXELS = math.degrees(2 * math.atan(math.tan(math.radians(35)) * H / 1080))    # a view this wide has the pixels of a 1080p screen
FINGERS = ("index finger", "middle finger", "ring finger", "little finger")
ROOT = 3.02                     # the center of the HumanoidRootPart above the ground
CARRY = ((-0.65, -0.95, -0.35), (0, 0, 0))      # `Carry` of an ability in WeaponModels.luau, seen from between the shoulders
ELBOW = Vector((-1.8, 0.4, ROOT - 1.4))         # the point the right elbow bends to, from HeldWeapons.luau
RAYS = tuple(Vector(d).normalized() for d in ((0.577, 0.578, 0.576), (-0.313, 0.861, 0.402)))
OWN = Vector((-hold.PALM[0], hold.PALM[1], hold.PALM[2]))       # the hold point in the right hand at rest


def place(at, turn=(0, 0, 0)):
    return Matrix.Translation(at) @ Euler([math.radians(a) for a in turn]).to_matrix().to_4x4()


def cframe(at, turn=(0, 0, 0)):
    """The same place in the game. Blender x, y, z is -x, z, y in Roblox."""
    n = lambda v: f"{round(v, 3) + 0:g}"
    text = f"CFrame.new({n(-at[0])}, {n(at[2])}, {n(at[1])})"
    for value, form in ((turn[2], "0, {}, 0"), (turn[1], "0, 0, {}"), (-turn[0], "{}, 0, 0")):
        if round(value, 1):
            text += f" * CFrame.Angles({form.format(f'math.rad({round(value, 1):g})')})"
    return text


def shells(points, faces):
    """The closed shells of a mesh whose corners may be split along the edges. Each is (points, faces, tree)."""
    index, own, new = {}, [], []
    for p in points:
        k = tuple(round(x, 4) for x in p)
        if k not in index:
            index[k] = len(new)
            new.append(Vector(p))
        own.append(index[k])
    faces = [f for f in (tuple(own[i] for i in f) for f in faces) if len(set(f)) == len(f)]
    up = list(range(len(new)))

    def root(i):
        while up[i] != i:
            i = up[i]
        return i
    for f in faces:
        for i in f[1:]:
            up[root(i)] = root(f[0])
    groups = {}
    for f in faces:
        groups.setdefault(root(f[0]), []).append(f)
    out = []
    for g in groups.values():
        used = sorted({i for f in g for i in f})
        n = {i: k for k, i in enumerate(used)}
        v, f = [new[i] for i in used], [tuple(n[i] for i in f) for f in g]
        out.append((v, f, BVHTree.FromPolygons(v, f)))
    return out


def flat(objects, matrix="matrix_basis"):
    points, faces = [], []
    for o in objects:
        base = len(points)
        points += [getattr(o, matrix) @ v.co for v in o.data.vertices]
        faces += [tuple(i + base for i in p.vertices) for p in o.data.polygons]
    return points, faces


def inside(tree, p):
    return all(sum(1 for _ in hold._hits(tree, p, d)) % 2 for d in RAYS)


def skin(v, faces, step=0.012):
    """Points spread over a surface."""
    out = list(v)
    for f in faces:
        for i in range(1, len(f) - 1):
            a, b, c = v[f[0]], v[f[i]], v[f[i + 1]]
            n = max(1, math.ceil(max((b - a).length, (c - a).length, (c - b).length) / step))
            out += [(a * (n - j - k) + b * j + c * k) / n for j in range(n + 1) for k in range(n + 1 - j)]
    return out


def away(group, p):
    """How far a point lies from a group of shells. Below zero: how deep it is inside."""
    deep = [s[2].find_nearest(p)[3] for s in group if inside(s[2], p)]
    return -max(deep) if deep else min(s[2].find_nearest(p)[3] for s in group)


def cut_off(points, near=0.02):
    """The points outside the object fall apart in groups when it goes right through. The share of all but the largest group."""
    if not points:
        return 0
    tree, todo, sizes = KDTree(len(points)), set(range(len(points))), []
    for i, p in enumerate(points):
        tree.insert(p, i)
    tree.balance()
    while todo:
        group = [todo.pop()]
        for i in group:
            new = {k for _, k, _ in tree.find_range(points[i], near)} & todo
            todo -= new
            group += new
        sizes.append(len(group))
    return 1 - max(sizes) / len(points)


def hand_parts(models, agent):
    """The right hand with its hold point at 0, 0, 0 and not turned: {part: shell}. The palm looks to +X, the thumb is in front."""
    parts = shells(*hold._hand(models, agent, ((0, 0, 0), (0, 0, 0))))
    palm = max(parts, key=lambda s: len(s[0]))
    thumb = min(parts, key=lambda s: len(s[0]))
    middle = lambda s: sum(p.y for p in s[0]) / len(s[0])
    fingers = sorted((s for s in parts if s is not palm and s is not thumb), key=middle)
    return dict(zip(("palm", *FINGERS, "thumb"), (palm, *fingers, thumb)))


def moved(shell, m):
    v = [m @ p for p in shell[0]]
    return v, shell[1], BVHTree.FromPolygons(v, shell[1])


def flat_of_palm(palm):
    """Points on the flat of the palm, where something in the hand rests: from the roots of the fingers to the base of the thumb."""
    out = []
    for y in np.arange(-0.10, 0.101, 0.02):
        for z in np.arange(-0.02, 0.161, 0.02):
            hit = palm[2].ray_cast(Vector((0.4, y, z)), Vector((-1, 0, 0)))
            if hit[0] is not None:
                out.append(hit[0])
    return out


@dataclass
class InHand:
    """agent: who holds it. at, turn: the hold point of the hand, seen from the center of the object, with degrees around x, y and z.
    view: the object in front of our own camera (0, 0, 0), which looks to -Y with +X on its left. Both as ((x, y, z), (rx, ry, rz)).
    wall, ground, lying: a scale, to show it stuck to a wall with its back (+Y), standing on the ground, or lying on its back, as large as the game makes it.
    floors: a scale too. It stands on the three floors of the map, seen from the front, the side and the back at 5, 10, 30 and 40 studs.
    spin: (part, hub) for a part that turns around the upright line through its origin. Further than hub from that line it may touch nothing.
    above: how far it may float above the open palm. Then nothing has to touch it, and nothing may."""
    agent: str
    at: tuple
    turn: tuple
    view: tuple = ((-0.95, -1.75, -0.75), (0, 0, 0))
    also: tuple = ()                # other agents whose hand is measured too
    carry: tuple = CARRY
    wall: float = 0
    ground: float = 0
    lying: float = 0
    floors: float = 0
    above: float = 0
    spin: tuple = ()
    sleeve: dict = field(default_factory=dict)
    seen: dict = field(default_factory=dict)

    @property
    def models(self):
        return Path(__file__).resolve().parents[2] / "models"

    # --- the arm, as the game bends it ---
    def poses(self, rig, view=None):
        """{label: (the object, the start of the arm, the side of the elbow, whether the shoulder comes along)}"""
        eye = Vector((0, 0, hold.EYE))
        shoulder = rig.joints["RightUpperArm"]
        between = Vector((0, 0, ROOT + 0.6))
        return {"in the hands of others": (Matrix.Translation(between) @ place(*self.carry), shoulder, ELBOW - shoulder, False),
                "in first person": (Matrix.Translation(eye) @ place(*(view or self.view)), eye + Vector(hold.SHOULDERS["Right"]), Vector((-0.7, 0.2, -1)), True)}

    def arm(self, rig, label, at=None, turn=None, view=None):
        """The three parts of the arm and the object. Also how far the wrist bends."""
        held, start, side, follow = self.poses(rig, view)[label]
        grip = held @ place(self.at if at is None else at, self.turn if turn is None else turn)
        s, e, w = (rig.joints[f"Right{b}"] for b in ("UpperArm", "LowerArm", "Hand"))
        hand = grip.to_3x3()
        end = grip.translation - hand @ (OWN - w)
        reach = 0.97 * ((e - s).length + (w - e).length)
        if follow and (end - start).length > reach:
            start = end - (end - start).normalized() * reach
        short = (end - start).length - (e - s).length - (w - e).length
        upper, lower, middle, end = r15.two_bones(start, end, e - s, w - e, side, Vector((-1, 0, 0)))
        put = lambda to, turned, joint: Matrix.Translation(to) @ turned.to_4x4() @ Matrix.Translation(-joint)
        bend = math.degrees((end - middle).angle(hand @ (w - e)))
        return {"RightUpperArm": put(start, upper, s), "RightLowerArm": put(middle, lower, e), "RightHand": put(end, hand, w)}, held, bend, short

    # --- measured on the exported file ---
    def verify(self, objects, r):
        own = shells(*flat(objects, "matrix_world"))
        points = [p for s in own for p in skin(s[0], s[1])]
        middle = [(min(p[k] for p in points) + max(p[k] for p in points)) / 2 for k in range(3)]
        if max(map(abs, middle)) > 0.01:
            r.error(f"The center of the full size lies at {tuple(round(x, 3) for x in middle)}, it must be the origin")
        to, tables = place(self.at, self.turn), {}
        for agent in (self.agent, *self.also):
            parts, rows = {k: moved(s, to) for k, s in hand_parts(self.models, agent).items()}, []
            for name, s in parts.items():
                d = [(away(own, p), p) for p in skin(s[0], s[1])]
                least, at = min(d, key=lambda x: x[0])
                edge = max((s[2].find_nearest(p)[3] for p in points if inside(s[2], p)), default=0)     # an edge of the object in the hand
                deep = max(-least, edge, 0)
                rows.append((name, deep, max(least, 0), at, sum(x < 0 for x, _ in d) / len(d)))
                if deep > DEEP + 0.01:
                    r.error(f"The {name} of {agent} and the object sink {deep:.3f} studs into each other near {tuple(round(x, 2) for x in at)}, the request allows about {DEEP}")
                if name != "palm" and cut_off([p for x, p in d if x >= 0]) * (1 - rows[-1][4]) > THROUGH:     # the depth counts from the nearest side, so a thin plate through a finger stays small
                    r.error(f"The object goes right through the {name} of {agent}")
            d = to.to_3x3() @ Vector((1, 0, 0))
            gaps = []
            for p in flat_of_palm(hand_parts(self.models, agent)["palm"]):
                p = to @ p
                hits = [t[3] - 0.2 for s in own if (t := s[2].ray_cast(p - d * 0.2, d))[0] is not None]
                gaps.append(min(hits) if hits else 9)
            gaps = np.array(gaps)
            tables[agent] = rows, (float(gaps.min()), float(np.median(gaps)), float((gaps < AIR).mean()))
            if self.above:
                least = min(gap for _, _, gap, _, _ in rows)
                if max(deep for _, deep, _, _, _ in rows) > 0:
                    r.error(f"The hand of {agent} touches the object, but it must float above it")
                elif not 0.03 <= least or rows[0][2] > self.above:
                    r.error(f"The object floats {least:.3f} above the nearest finger and {rows[0][2]:.3f} above the palm of {agent}, it must be 0.03 to {self.above}")
            elif rows[0][2] > AIR:
                r.error(f"There is {rows[0][2]:.3f} studs of air between the palm of {agent} and the object")
            for name, deep, gap, at, share in rows:
                print(f"oc> HAND {agent}, {name}: {deep:.3f} deep, {gap:.3f} air, {share:.0%} of it inside, near {tuple(round(x, 2) for x in at)}")
            print(f"oc> HAND {agent}: {(gaps < AIR).mean():.0%} of the flat of the palm lies against the object")
        for label, (deep, bend, short) in self.sleeve.items():
            if deep > 0.005:
                r.error(f"The forearm sinks {deep:.3f} studs into the object {label}")
            if bend > 55:
                r.warn(f"The wrist bends {bend:.0f} degrees {label}, which may look broken")
            if short > 0:
                r.error(f"The arm is {short:.2f} studs too short {label}")
        r.facts["game"] = tables
        if self.spin:
            from .ground import turn_free
            r.facts["spin"] = free = turn_free(objects, *self.spin)
            tight = min(free, key=lambda x: x[1])
            print(f"oc> SPIN {self.spin[0]}: nearest to anything else is {tight[1]:.3f}, turned {tight[0]} degrees")
            if tight[1] < 0.01:
                r.error(f"Turned {tight[0]} degrees, the {self.spin[0]} {'cuts into something' if tight[1] < 0 else 'nearly touches something'} ({tight[1]:.3f}). It needs 0.01 of room all the way around")

    def report(self, facts):
        if "game" not in facts:
            return []
        lines = ["", "## The hand", "", f"- **RightHold,** seen from the center of the model: `{cframe(self.at, self.turn)}`",
                 f"- **View,** in front of the camera: `{cframe(*self.view)}`",
                 f"- **Carry** in the pictures of others: `{cframe(*self.carry)}`",
                 f"- The same hold in Blender: at {tuple(self.at)}, turned {tuple(self.turn)} degrees around x, y and z", "",
                 "Measured in studs on the exported file and the real mesh of the hand.", "",
                 "| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |", "|---|---|---|---|---|"]
        for agent, (rows, _) in facts["game"].items():
            lines += [f"| {agent.capitalize()} | {n} | {d:.3f} | {f'{g:.3f}' if g else 'touches'} | {s:.0%} |" for n, d, g, _, s in rows]
        lines += ["", *((f"- {a.capitalize()}: it floats {facts['game'][a][0][0][2]:.2f} studs above the palm." if self.above else f"- {a.capitalize()}: {share:.0%} of the flat of the palm lies against the object.") for a, (_, (_, _, share)) in facts["game"].items()), "",
                  "| Arm in the pictures | Forearm inside the object | Bend of the wrist |", "|---|---|---|",
                  *(f"| {k} | {d:.3f} | {b:.0f}° |" for k, (d, b, _) in self.sleeve.items())]
        if "spin" in facts:
            free = facts["spin"]
            lines += ["", f"**The {self.spin[0]}** was turned all the way around in steps of {free[1][0]} degrees. Outside its shaft (radius {self.spin[1]:g}) it stays at least {min(d for _, d in free):.3f} away from everything else: "
                      + ", ".join(f"{a}° {d:.3f}" for a, d in free) + "."]
        if self.seen:
            s = self.seen
            lines += ["", f"In first person on a 16:9 screen, {s['on']:.0%} of the object is on the screen. Its nearest point to the crosshair is {s['near']:.0%} of the height of the screen away, "
                      f"and that of the arm {s['arm']:.0%}. The object covers {s['x'][0]:.0%} to {s['x'][1]:.0%} of the width from the left and {s['y'][0]:.0%} to {s['y'][1]:.0%} of the height from the top."]
        return lines

    # --- pictures ---
    def load(self, s, agent):
        old = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(self.models / agent / f"{agent}.glb"))
        bpy.context.view_layer.update()
        body = {o: o.matrix_world.copy() for o in set(bpy.data.objects) - old if o.type == "MESH"}
        for o in body:
            o.parent = None
        return body

    def pictures(self, s):
        old, out = set(bpy.data.objects), []
        for o in s.visible:
            o.hide_render = True
        floor, s.floor.location = s.floor.location.copy(), (0, 0, -0.012)
        rig = hold.read_rig(hold.fbx(self.models, self.agent))
        body, own, name = self.load(s, self.agent), shells(*flat(s.visible)), self.agent.upper()

        def copies(matrix):
            new = []
            for o in s.visible:
                c = bpy.data.objects.new("oc_can", o.data)
                s.scene.collection.objects.link(c)
                c.matrix_basis = matrix @ o.matrix_basis
                new.append(c)
            return new
        tool = copies(Matrix.Identity(4))
        rest = {o: o.matrix_basis.copy() for o in tool}

        def put(parts, held):
            for o, m in body.items():
                o.matrix_basis = parts.get(hold.body_part(o), Matrix.Identity(4)) @ m
            for o, m in rest.items():
                o.matrix_basis = held @ m
        spots = lambda *groups: [o.matrix_basis @ v.co for g in groups for o in g for v in o.data.vertices]

        def forearm(label, held, bend, short):
            back = held.inverted()
            lower = next(o for o in body if hold.body_part(o) == "RightLowerArm")
            deep = max(-min(away(own, back @ p) for v, f, _ in shells([lower.matrix_basis @ v.co for v in lower.data.vertices], [tuple(p.vertices) for p in lower.data.polygons]) for p in skin(v, f, 0.03)), 0)
            self.sleeve = {**self.sleeve, label: (deep, bend, short)}
            print(f"oc> HAND {label}: forearm {deep:.3f} deep in the object, wrist bends {bend:.0f} degrees{f', arm {short:.2f} TOO SHORT' if short > 0 else ''}")

        # 1. as others see it
        label = "in the hands of others"
        parts, held, bend, short = self.arm(rig, label)
        stand = rig.pose({**hold.LEGS, "LeftUpperArm": (8, 0, 6), "LeftLowerArm": (-22, 0, 0)}) | parts
        put(stand, held)
        forearm(label, held, bend, short)
        drop = Matrix.Translation((0, 0, -min(p.z for p in spots(body))))
        stand, held = {k: drop @ m for k, m in stand.items()}, drop @ held
        put(stand, held)
        every = spots(body, tool)
        for title, view in (("FROM THE FRONT", (-0.12, -1, 0.12)), ("FROM THEIR OWN LEFT", (1, -0.25, 0.12)), ("FROM BEHIND", (-0.6, 1, 0.3))):
            out.append((f"{name}, {title}", s.fit(view, W, H, every, ortho=False, floor=True)))
        out.append((f"{name} FROM 5 STUDS, the pixels of a 1080p screen", s.eye((-0.9, -5, hold.EYE), (-0.2, 0, 3.4), W, H, PIXELS)))
        for c in ("Sand", "Cream"):
            wall = s._helper("oc_back", [box((80, 0.5, 30), base=(0, 0, 0), color=c)], (0, 3, 0))
            wall.hide_render = False
            out.append((f"{name} FROM 20 STUDS, {c}, the pixels of a 1080p screen", s.eye((-3, -20, hold.EYE), (0, 0, 2.7), W, H, PIXELS)))
            if c == "Sand":
                out.append(("THE SAME, enlarged", s.eye((-3, -20, hold.EYE), (0, 0, 2.7), W, H, 16)))
            bpy.data.objects.remove(wall)

        # 2. the hand from all sides
        for o in body:
            o.hide_render = hold.body_part(o) not in ("RightHand", "RightLowerArm")
        reach = max(p.length for g in own for p in g[0]) + 0.12
        near = [held @ (Vector(d) * reach) for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        for title, view in (("FROM THE FRONT", (-0.15, -1, 0.1)), ("FROM THE LEFT OF THE PLAYER", (1, -0.6, 0.15)), ("FROM THE RIGHT", (-1, -0.45, 0.2)),
                            ("FROM BEHIND", (0.45, 1, 0.35)), ("FROM ABOVE", (0.05, -0.25, 1)), ("FROM BELOW", (0.45, -0.8, -0.75))):
            out.append((f"THE HAND, {title}", s.fit(held.to_3x3() @ Vector(view), W, H, near, ortho=False, fov=25)))

        # 3. what this player sees
        label = "in first person"
        parts, held, bend, short = self.arm(rig, label)
        put(parts, held)
        for o in body:
            o.hide_render = hold.body_part(o) not in parts
        forearm(label, held, bend, short)
        eye = Vector((0, 0, hold.EYE))
        picture = s.eye(eye, (0, -4, hold.EYE), W, H)
        picture[H // 2 - 1:H // 2 + 1, W // 2 - 9:W // 2 + 9] = picture[H // 2 - 9:H // 2 + 9, W // 2 - 1:W // 2 + 1] = 255
        out.append(("WHAT THIS PLAYER SEES, cross in the middle", picture))
        out.append(("THE SAME, enlarged", s.eye(eye, held.translation, W, H, 34)))
        t = math.tan(math.radians(35))
        flat_ = lambda pts: np.array([((-p.x) / -p.y / t / 2, (p.z - hold.EYE) / -p.y / t / 2) for p in pts if p.y < -0.1])     # in heights of the screen
        seen, arm = flat_([held @ p for g in own for p in skin(g[0], g[1], 0.03)]), flat_(spots([o for o in body if hold.body_part(o) in parts]))
        on = (np.abs(seen[:, 0]) < 8 / 9) & (np.abs(seen[:, 1]) < 0.5)
        across, down = seen[:, 0] * 9 / 16 + 0.5, 0.5 - seen[:, 1]
        self.seen = dict(on=float(on.mean()), near=float(np.hypot(*seen.T).min()), arm=float(np.hypot(*arm.T).min()),
                         x=(float(across.min()), float(across.max())), y=(float(down.min()), float(down.max())))
        print(f"oc> VIEW {on.mean():.0%} on a 16:9 screen, nearest to the crosshair {self.seen['near']:.0%} of the height of the screen, the arm {self.seen['arm']:.0%}")
        for o in (*body, *tool):
            o.hide_render = True

        # 4. as large as the game makes it, stuck to a wall or on the ground
        size = [(min(p[k] for g in own for p in g[0]), max(p[k] for g in own for p in g[0])) for k in range(3)]
        for scale, stuck in ((self.wall, True), (self.ground, False)):
            if not scale:
                continue
            at = Vector((0, -size[1][1] * scale, 5)) if stuck else Vector((0, -6, -size[2][0] * scale))
            shown = copies(Matrix.Translation(at) @ Matrix.Diagonal((scale, scale, scale, 1)) @ (Matrix.Identity(4) if stuck else place((0, 0, 0), (0, 0, 25))))
            for c in ("Cream", "Sand"):
                wall = s._helper("oc_back", [box((80, 0.5, 30), base=(0, 0.25, 0), color=c)], (0, 0, 0))
                wall.hide_render = False
                for far in (10, 30):
                    title = f"{scale:g} TIMES AS LARGE, {f'ON A {c.upper()} WALL' if stuck else f'ON THE GROUND, {c} wall'}, FROM {far} STUDS"
                    from_ = Vector((far * 0.25, at.y - far * 0.97, hold.EYE))
                    out.append((f"{title}, the pixels of a 1080p screen", s.eye(from_, at, W, H, PIXELS)))
                    if far == 30:
                        out.append(("THE SAME, enlarged", s.eye(from_, at, W, H, 6)))
                bpy.data.objects.remove(wall)
        if self.lying:                          # on its back, with the front up and the top away from the camera
            for o in list(bpy.data.objects):
                if o.name.startswith("oc_can"):
                    o.hide_render = True
            k = self.lying
            shown = copies(place((0, 0, size[1][1] * k + 0.002), (-90, 0, 25)) @ Matrix.Diagonal((k, k, k, 1)))
            for c, title in (("Sand Dark", "SAND"), ("Cream Dark", "CREAM"), ("Clay Dark", "TERRACOTTA")):
                ground = s._helper("oc_back", [box((300, 300, 0.1), color=c)], (0, 0, -0.05))
                ground.hide_render = False
                for far in (10, 30):
                    from_ = Vector((far * 0.2, -math.sqrt(far * far * 0.96 - hold.EYE ** 2), hold.EYE))
                    away_, s.floor.location.z = s.floor.location.z, -50
                    out.append((f"{k:g} TIMES AS LARGE, LYING ON {title}, FROM {far} STUDS, the pixels of a 1080p screen", s.eye(from_, (0, 0, 0), W, H, PIXELS)))
                    out.append(("THE SAME, enlarged", s.eye(from_, (0, 0, 0), W, H, 13 if far == 10 else 5)))
                    s.floor.location.z = away_
                bpy.data.objects.remove(ground)
        if self.floors:                         # three of them next to each other, each turned another way
            from .ground import FLOORS, _Ground
            from .render import _enlarge
            for o in list(bpy.data.objects):
                if o.name.startswith("oc_can"):
                    o.hide_render = True
            k = self.floors
            gap = 1.7 * k * max(max(abs(x) for x in size[0]), max(abs(x) for x in size[1])) + 0.7
            for i, turn in enumerate((0, 90, 180)):         # its left side comes to the front with a turn of -90 degrees, its right side with 90
                copies(place(((i - 1) * gap, 0, -size[2][0] * k + 0.002), (0, 0, turn)) @ Matrix.Diagonal((k, k, k, 1)))
            for color, title in FLOORS:
                with _Ground(s, color):
                    for far in ((5, 10, 30, 40) if color.startswith("Sand") else (10, 30, 40)):
                        per = 1080 / (2 * far * math.tan(math.radians(35)))
                        n = max(1, int(W / ((2 * gap + 2.2 * k) * per)))
                        from_ = Vector((0, -math.sqrt(max(far * far - hold.EYE ** 2, 4)), hold.EYE))
                        q = s.eye(from_, (0, 0, 0.5), W // n, H // n, 2 * math.degrees(math.atan(math.tan(math.radians(35)) * (H // n) / 1080)))
                        out.append((f"{k:g} TIMES AS LARGE ON {title}, FROM {far} STUDS: front, side, back. Pixels of a 1080p screen{f', {n} times enlarged' if n > 1 else ''}", _enlarge(q, W, H)))
        for o in set(bpy.data.objects) - old:
            bpy.data.objects.remove(o)
        for o in s.visible:
            o.hide_render = False
        s.floor.location = floor
        return out, 4


# --- looking for a natural hold --------------------------------------------------

class Field:
    """How far any point lies from the object, below zero inside it, looked up in a grid."""

    def __init__(self, group, step=0.02, room=0.24):
        low = np.array([min(p[k] for s in group for p in s[0]) for k in range(3)]) - room
        high = np.array([max(p[k] for s in group for p in s[0]) for k in range(3)]) + room
        self.low, self.step = low, step
        axes = [np.arange(a, b + step, step) for a, b in zip(low, high)]
        self.d = np.empty([len(a) for a in axes])
        boxes = [([min(p[k] for p in s[0]) for k in range(3)], [max(p[k] for p in s[0]) for k in range(3)]) for s in group]
        for i, x in enumerate(axes[0]):
            for j, y in enumerate(axes[1]):
                for k, z in enumerate(axes[2]):
                    p, deep, near = Vector((x, y, z)), 0, 9
                    for s, (a, b) in zip(group, boxes):
                        n = s[2].find_nearest(p)[3]
                        near = min(near, n)
                        if n > deep and all(a[q] < p[q] < b[q] for q in range(3)) and inside(s[2], p):
                            deep = n
                    self.d[i, j, k] = -deep if deep else near

    def __call__(self, points):
        q = (points - self.low) / self.step
        top = np.array(self.d.shape) - 1.001
        c = np.clip(q, 0, top)
        i = c.astype(int)
        f, (a, b, e) = c - i, i.T
        g = 1 - f
        d, out = self.d, 0
        for x in (0, 1):
            for y in (0, 1):
                for z in (0, 1):
                    out = out + (f if x else g)[:, 0] * (f if y else g)[:, 1] * (f if z else g)[:, 2] * d[a + x, b + y, e + z]
        return out + np.linalg.norm(q - c, axis=1) * self.step


def search(hand, group, tries=40, seed=1, near=False, prefer=None, look=None):
    """Holds in which the palm lies against the object, the fingers touch it, and the arm bends naturally in both poses.
    near: stay close to the hold that is there. prefer: a function of (place of the palm, direction the palm looks in, direction
    of the thumb), seen from the object, that adds to the cost.
    look: a function of (where the front of the object points, where its top points) in first person, with the camera looking to -Y,
    that adds to the cost. With it, the turn of the view is looked for as well. Returns [(cost, at, turn, view, notes)], the best one first."""
    rng, field_ = np.random.default_rng(seed), Field(group)
    rig = hold.read_rig(hold.fbx(hand.models, hand.agent))
    parts = hand_parts(hand.models, hand.agent)
    clouds = {k: np.array([tuple(p) for p in skin(s[0], s[1], 0.025)]) for k, s in parts.items()}
    rest = np.array([tuple(p) for p in flat_of_palm(parts["palm"])])
    old = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(hand.models / hand.agent / f"{hand.agent}.glb"))
    bpy.context.view_layer.update()
    new = set(bpy.data.objects) - old
    lower = next(o for o in new if o.type == "MESH" and hold.body_part(o) == "RightLowerArm")
    sleeve = np.array([tuple(p) for v, f, _ in shells(*flat([lower], "matrix_world")) for p in skin(v, f, 0.04)])
    for o in new:
        bpy.data.objects.remove(o)
    names = list(clouds)
    every, cuts = np.concatenate([clouds[k] for k in names]), np.cumsum([len(clouds[k]) for k in names])[:-1]

    tidy = lambda turn: tuple(round((float(v) + 180) % 360 - 180, 1) for v in turn)

    def cost(x):
        at, turn, view = x[:3], x[3:6], (hand.view[0], x[6:]) if look else None
        m = np.array(place(at, turn))
        total, notes = 0.0, {}
        palm = field_(rest @ m[:3, :3].T + m[:3, 3])
        notes["flat of the palm"] = float((palm < AIR).mean())
        total += 6 * np.clip(palm, 0, 0.12).mean() / 0.03 * 0.5 + 4 * (1 - notes["flat of the palm"])
        for name, d in zip(names, np.split(field_(every @ m[:3, :3].T + m[:3, 3]), cuts)):
            least = float(d.min())
            notes[name] = least
            total += 400 * max(-least - 0.02, 0) + (25 if name != "thumb" else 15) * max(least - 0.005, 0) + 8 * max((d < 0).mean() - 0.12, 0)
        for label in ("in the hands of others", "in first person"):
            arm, held, bend, short = hand.arm(rig, label, at, turn, view)
            a = np.array(held.inverted() @ arm["RightLowerArm"])
            deep = float(field_(sleeve @ a[:3, :3].T + a[:3, 3]).min())
            total += 400 * max(0.004 - deep, 0) + 0.10 * max(bend - 30, 0) + 20 * max(short + 0.02, 0)
            notes[label] = f"wrist {bend:.0f}, forearm {deep:.3f}"
        if look:
            v = place((0, 0, 0), x[6:]).to_3x3()
            total += look(v @ Vector((0, -1, 0)), v @ Vector((0, 0, 1)))
        if prefer:
            r = Matrix(m[:3, :3].tolist())
            total += prefer(Vector(at), r @ Vector((1, 0, 0)), r @ Vector((0, -1, 0)))
        return total, notes

    size = np.array([max(abs(p[k]) for s in group for p in s[0]) for k in range(3)])
    start = hand.view[1] if look else ()
    spread = np.array([.03] * 3 + [14] * (3 + len(start)))
    found = []
    for t in range(tries):
        if near:
            x = np.array([*hand.at, *hand.turn, *start], float) + rng.normal(size=6 + len(start)) * spread * 0.6 * (t > 0)
        else:       # the cheapest of many random starts around the object
            starts = []
            for _ in range(60):
                turn = rng.uniform((-180, -90, -180), (180, 90, 180))
                facing = np.array(place((0, 0, 0), turn))[:3, 0]
                k = 1 / max(np.abs(facing) / (size + 0.09))
                starts.append(np.array([*(-facing * k * rng.uniform(.7, 1.05) + rng.uniform(-.12, .12, 3) * (size > .3)), *turn, *(rng.normal(size=len(start)) * 50 + start)]))
            x = min(starts, key=lambda q: cost(q)[0])
        best, step = cost(x)[0], 1.0
        for i in range(700 if not look else 1100):
            q = x + rng.normal(size=len(x)) * spread * step * (rng.random(len(x)) < 0.6)
            c = cost(q)[0]
            if c < best:
                x, best, step = q, c, min(step * 1.25, 1.5)
            else:
                step = max(step * 0.985, 0.02)
        found.append((best, tuple(round(float(v), 3) for v in x[:3]), tidy(x[3:6]), (hand.view[0], tidy(x[6:]) if look else hand.view[1]), cost(x)[1]))
    out = []
    for f in sorted(found, key=lambda f: f[0]):       # only holds that really differ
        turned = place((0, 0, 0), f[2]).to_quaternion()
        if all((Vector(f[1]) - Vector(g[1])).length > 0.06 or math.degrees(turned.rotation_difference(place((0, 0, 0), g[2]).to_quaternion()).angle) > 20 for g in out):
            out.append(f)
    return out
