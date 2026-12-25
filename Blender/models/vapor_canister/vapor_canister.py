"""vapor_canister: the smoke canister from Haze's belt, taken in the right hand."""
import math
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector
from mathutils.bvhtree import BVHTree
from oc import *
from oc import hold

MODELS = Path(__file__).resolve().parents[1]

# How the right hand holds the canister, seen from its center: the place of the hold point (PALM in hold.py) and the turn in degrees
AT, TURN = (-0.281, -0.063, 0.055), (-81, 12, -22.5)
CFRAME = (f"CFrame.new({-AT[0]:g}, {AT[2]:g}, {AT[1]:g}) * CFrame.Angles(0, math.rad({TURN[2]:g}), 0) "      # Blender x, y, z is -x, z, y in Roblox
          f"* CFrame.Angles(0, 0, math.rad({TURN[1]:g})) * CFrame.Angles(math.rad({-TURN[0]:g}), 0, 0)")
STROBE_AT, STROBE_TURN = (-0.275, -0.185, 0.0), (-90, 0, 0)     # only a rough hold for the comparison
FINGERS = ("index finger", "middle finger", "ring finger", "little finger")
W, H = 760, 640


def matrix(at, turn=(0, 0, 0)):
    return Matrix.Translation(at) @ Euler([math.radians(a) for a in turn]).to_matrix().to_4x4()


def islands(points, faces):
    """The closed shells of an exported mesh, whose corners are split along every edge. Each is (points, triangles, tree)."""
    index, own, new = {}, [], []
    for p in points:
        k = tuple(round(x, 4) for x in p)
        if k not in index:
            index[k] = len(new)
            new.append(Vector(p))
        own.append(index[k])
    faces = [tuple(own[i] for i in f) for f in faces]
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


def inside(tree, p):
    return all(sum(1 for _ in hold._hits(tree, p, Vector(d))) % 2 for d in ((0.577, 0.578, 0.576), (-0.313, 0.861, 0.402)))


def skin(v, faces, step=0.012):
    """Points spread over a surface."""
    out = list(v)
    for f in faces:
        for i in range(1, len(f) - 1):
            a, b, c = v[f[0]], v[f[i]], v[f[i + 1]]
            n = max(1, math.ceil(max((b - a).length, (c - a).length, (c - b).length) / step))
            out += [(a * (n - j - k) + b * j + c * k) / n for j in range(n + 1) for k in range(n + 1 - j)]
    return out


def away(shells, p):
    """How far a point lies from a group of shells. Below zero: how deep it is inside."""
    deep = [s[2].find_nearest(p)[3] for s in shells if inside(s[2], p)]
    return -max(deep) if deep else min(s[2].find_nearest(p)[3] for s in shells)


class InHand:
    """The canister in the right hand of Haze: measured on the exported file, and shown as others and as this player see it."""
    sleeve = {}

    def verify(self, objects, r):
        points, faces = [], []
        for o in objects:
            base = len(points)
            points += [o.matrix_world @ v.co for v in o.data.vertices]
            faces += [tuple(i + base for i in p.vertices) for p in o.data.polygons]
        can = islands(points, faces)
        parts = islands(*hold._hand(MODELS, "haze", (AT, TURN)))
        palm = max(parts, key=lambda s: len(s[0]))
        thumb = min(parts, key=lambda s: len(s[0]))
        middle = lambda s: sum((p.z for p in s[0])) / len(s[0])
        fingers = sorted((s for s in parts if s is not palm and s is not thumb), key=middle, reverse=True)
        rows, own = [], [p for s in can for p in skin(s[0], s[1])]
        for name, s in (("palm", palm), *zip(FINGERS, fingers), ("thumb", thumb)):
            d = [(away(can, p), p) for p in skin(s[0], s[1])]
            least, at = min(d, key=lambda x: x[0])
            # and the other way around: edges of the canister inside the hand
            edge = max((s[2].find_nearest(p)[3] for p in own if inside(s[2], p)), default=0)
            rows.append((name, max(-least, edge, 0), max(least, 0), at, sum(x < 0 for x, _ in d) / len(d)))
            if max(-least, edge) > 0.05:
                r.error(f"The {name} sinks {max(-least, edge):.3f} studs into the canister, at most 0.05")
        # the air between the palm and the canister, straight out of the palm between the thumb and the fingers
        to = matrix(AT, TURN)
        gaps = []
        for y in np.arange(-0.10, 0.101, 0.02):          # along the bottle, across the palm. The hand at rest: x to the palm, z to the wrist
            for z in np.arange(-0.02, 0.161, 0.02):
                start, d = to @ Vector((0.1, y, z)), (to.to_3x3() @ Vector((-1, 0, 0)))
                hit = palm[2].ray_cast(start, d)
                if hit[0] is None:
                    continue
                back = [t[0] for s in can if (t := s[2].ray_cast(hit[0] - d * 0.6, d))[0] is not None]
                gaps.append(min((hit[0] - p).dot(d) for p in back) if back else 9)
        r.facts["game"] = rows, (min(gaps), float(np.median(gaps)), max(gaps))
        for name, deep, gap, at, share in rows:
            print(f"oc> HAND {name}: {deep:.3f} deep, {gap:.3f} air, {share:.0%} of its surface inside, at {tuple(round(x, 2) for x in at)}")
        print(f"oc> HAND air in front of the palm: least {min(gaps):.3f}, middle {np.median(gaps):.3f}, most {max(gaps):.3f}")

    def report(self, facts):
        if "game" not in facts:
            return []
        rows, (least, middle, most) = facts["game"]
        return ["", "## The hand", "",
                f"The hold point of Haze's right hand lies at {AT}, turned {TURN} degrees around x, y and z, in Blender coordinates from the center of the canister. "
                f"In the game that is `{CFRAME}`.", "",
                "Measured in studs on the exported file and the real mesh of the hand.", "",
                "| Part of the hand | Deepest point inside the canister | Air, if it does not touch | Share of its surface inside |", "|---|---|---|---|",
                *(f"| {n} | {d:.3f} | {f'{g:.3f}' if g else 'touches'} | {s:.0%} |" for n, d, g, _, s in rows), "",
                f"Straight out of the flat of the palm there is {middle:.3f} of air in the middle, and {most:.3f} at most, because a flat palm lies against a round bottle.", "",
                "| Forearm in the pictures | Deepest point inside the canister |", "|---|---|", *(f"| {k} | {v:.3f} |" for k, v in self.sleeve.items())]

    # --- pictures ---
    def load(self, agent):
        old = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(MODELS / agent / f"{agent}.glb"))
        bpy.context.view_layer.update()
        body = {}
        for o in set(bpy.data.objects) - old:
            if o.type != "MESH":
                o.hide_render = True
                continue
            body[o] = o.matrix_world.copy()
        for o in body:
            o.parent = None
        return body

    def pictures(self, s):
        old, out = set(bpy.data.objects), []
        for o in s.visible:
            o.hide_render = True
        floor = s.floor.location.copy()
        s.floor.location = (0, 0, -0.012)
        rigs = {a: hold.read_rig(hold.fbx(MODELS, a)) for a in ("haze", "surge")}
        haze = self.load("haze")
        can = {}
        for o in s.visible:
            c = bpy.data.objects.new("oc_can", o.data)
            s.scene.collection.objects.link(c)
            can[c] = o.matrix_basis.copy()

        def put(body, tool, parts, held, move=Matrix.Identity(4)):
            for o, rest in body.items():
                o.matrix_basis = move @ parts.get(hold.body_part(o), Matrix.Identity(4)) @ rest
            for o, rest in tool.items():
                o.matrix_basis = move @ held @ rest
        spots = lambda *groups: [o.matrix_basis @ v.co for g in groups for o in g for v in o.data.vertices]

        def forearm(label, body, held):
            shells = islands(*self.flat(s.visible))
            arm = next(o for o in body if hold.body_part(o) == "RightLowerArm")
            back = held.inverted()
            own = islands([back @ arm.matrix_basis @ v.co for v in arm.data.vertices], [tuple(p.vertices) for p in arm.data.polygons])
            deep = max(-min(away(shells, p) for v, f, _ in own for p in skin(v, f, 0.03)), 0)
            self.sleeve = {**self.sleeve, label: deep}
            print(f"oc> HAND forearm, {label}: {deep:.3f} deep")

        def stand(name, body, tool, at, turn, move=Matrix.Identity(4)):
            """An agent with a canister upright in front of the hip, on the floor."""
            parts, held = hold.pose(rigs[name], hold.PALM, at=(-0.50, -0.98, 3.05), aim=(4, 0, 8), left=None, twist=8, right_at=at, right_hand=turn,
                                    right_elbow=(-1, 0.35, -0.7), turns={"LeftUpperArm": (8, 0, 6), "LeftLowerArm": (-22, 0, 0)})
            put(body, tool, parts, held)
            drop = Matrix.Translation((0, 0, -min(p.z for p in spots(body))))
            put(body, tool, parts, held, move @ drop)
            return move @ drop @ held

        # 1. as others see her
        held = stand("haze", haze, can, AT, TURN)
        forearm("in the hands of others", haze, held)
        every = spots(haze, can)
        for label, view in (("FROM THE FRONT", (-0.12, -1, 0.12)), ("FROM HER OWN LEFT", (1, -0.25, 0.12)), ("FROM BEHIND", (-0.35, 1, 0.3))):
            out.append((f"HAZE, {label}", s.fit(view, W, H, every, ortho=False, floor=True)))

        for o in haze:                           # her body would stand in the way of the camera
            o.hide_render = hold.body_part(o) not in ("RightHand", "RightLowerArm")
        # 2. the hand, seen from the canister: thumb side is up, fingertips are to the front and its left
        near = [held @ Vector(d) * 1.0 for d in ((.56, 0, 0), (-.56, 0, 0), (0, .5, 0), (0, -.5, 0), (0, 0, .54), (0, 0, -.52))]
        for label, view in (("FROM THE FRONT, fingers", (-0.15, -1, 0.1)), ("FROM THE FINGERTIPS", (1, -0.75, 0.15)), ("FROM THE THUMB SIDE", (0.05, -0.35, 1)),
                            ("FROM OUTSIDE, back of the hand", (-1, -0.35, 0.2)), ("FROM BEHIND, the palm", (0.75, 1, 0.35)), ("FROM BELOW", (0.45, -0.8, -0.75))):
            out.append((f"THE HAND, {label}", s.fit(held.to_3x3() @ Vector(view), W, H, near, ortho=False, fov=25)))

        # 3. what this player sees, with the arm as the game places it
        eye = Vector((0, 0, hold.EYE))
        rig, mirror = rigs["haze"], Vector((-hold.PALM[0], hold.PALM[1], hold.PALM[2]))
        grip = matrix(eye + Vector((-0.74, -1.80, -0.80)), (0, 0, 8))
        torso = Matrix.Translation(eye + Vector(hold.SHOULDERS["Right"]) - rig.joints["RightUpperArm"])
        parts = hold.arm(rig, "Right", torso, grip @ Vector(AT), grip.to_3x3() @ matrix((0, 0, 0), TURN).to_3x3(), mirror, (-0.7, 0.2, -1), follow=True)
        put(haze, can, parts, grip)
        for o in haze:
            o.hide_render = hold.body_part(o) not in parts
        forearm("in first person", haze, grip)
        for fov, label in ((70, "ROUGHLY WHAT THIS PLAYER SEES, cross in the middle"), (36, "THE SAME, enlarged, low on the right")):
            target = (0, -4, hold.EYE) if fov == 70 else eye + Vector((-0.80, -1.80, -0.75))
            seen = s.eye(eye, target, W, H, fov)
            if fov == 70:
                seen[H // 2 - 1:H // 2 + 1, W // 2 - 9:W // 2 + 9] = seen[H // 2 - 9:H // 2 + 9, W // 2 - 1:W // 2 + 1] = 255
            out.append((label, seen))
        for o in haze:
            o.hide_render = False

        # 4. beside Surge with the Strobe
        surge, strobe = self.load("surge"), self.load("strobe_canister")
        stand("haze", haze, can, AT, TURN, Matrix.Translation((1.35, 0, 0)))
        stand("surge", surge, strobe, STROBE_AT, STROBE_TURN, Matrix.Translation((-1.35, 0, 0)))
        out.append(("BOTH CANISTERS IN HAND, from close by", s.fit((-0.1, -1, 0.1), W, H, spots(can, strobe), ortho=False, floor=True, margin=1.3)))
        for c in ("Sand", "Cream"):
            wall = s._helper("oc_back", [box((80, 0.5, 30), base=(0, 0, 0), color=c)], (0, 3, 0))
            wall.hide_render = False
            from_ = Vector((0, -21, hold.EYE))
            out.append((f"{c.upper()} WALL, FROM 20 STUDS, what an enemy sees", s.eye(from_, (0, 0, 3.2), W, H)))
            out.append((f"{c.upper()} WALL, the same, enlarged", s.eye(from_, (0, 0, 2.7), W, H, 18)))
            bpy.data.objects.remove(wall)
        for o in set(bpy.data.objects) - old:
            bpy.data.objects.remove(o)
        for o in s.visible:
            o.hide_render = False
        s.floor.location = floor
        return out, 4

    @staticmethod
    def flat(objects):
        points, faces = [], []
        for o in objects:
            base = len(points)
            points += [o.matrix_basis @ v.co for v in o.data.vertices]
            faces += [tuple(i + base for i in p.vertices) for p in o.data.polygons]
        return points, faces


MODEL = Model(
    name="vapor_canister",
    kind="effect",
    size=(0.62, 0.62, 0.95),
    max_triangles=900,
    colors=["Gunmetal", "Haze", "Ink"],
    origin="custom",                             # the center of the full size
    request="Blender/requests/015-vapor-canister.md",
    game=InHand(),
    closeups=[
        Closeup("as the player sees it, from behind and above", at=(0, 0, 0.02), size=1.25, view=(0.35, 1, 0.75)),
        Closeup("front", at=(0, 0, 0), size=1.15, view=(-0.25, -1, 0.15)),
        Closeup("valve from the front", at=(0, -0.03, 0.33), size=0.5, view=(-0.6, -1, 0.45)),
        Closeup("valve from behind", at=(0, 0, 0.33), size=0.5, view=(0.5, 1, 0.6)),
        Closeup("shoulder and band from behind", at=(0.1, 0.12, 0.12), size=0.6, view=(0.8, 1, 0.5)),
        Closeup("from above", at=(0, 0, 0.3), size=0.8, view=(0.05, 0.25, 1)),
        Closeup("rim at the bottom", at=(0, 0, -0.36), size=0.75, view=(-0.4, -1, 0.05)),
        Closeup("from below", at=(0, 0, -0.42), size=0.75, view=(0.3, -0.5, -1)),
    ],
    notes=[
        f"**Hold:** the hold point of the right hand (`RightGripAttachment`) lies at {AT} from the center of the canister, turned {TURN} degrees around x, y and z (Blender). "
        f"In the game, seen from the canister: `{CFRAME}`.",
        "**In first person** the pictures have the center of the canister at `CFrame.new(0.74, -0.8, -1.8) * CFrame.Angles(0, math.rad(8), 0)` from the camera, with the shoulder and elbow of `ViewModel.luau`.",
        "**Others see it** upright in front of the right hip, with the elbow out to the side. The further the elbow is out, the freer the sleeve is from the canister. The table under The hand has both poses.",
    ],
    known_problems=[],
    rounds=3,
)

SIDES = 16
FLAT = math.cos(math.pi / SIDES)                 # from the middle of a flat side to a corner


def build(m):
    top = 0.475
    band, body = 0.310, 0.290                    # from the axis to a flat side
    can = m.part()

    # 1. the bottle: rim, rounded bottom, raised band, soft shoulder, collar
    outline = [                                  # (distance to a flat side, height), color of the ring above it
        (0.205, -top, "Gunmetal Light"),
        (0.236, -0.452, "Gunmetal"),
        (0.236, -0.408, "Gunmetal Light"),
        (0.212, -0.394, "Gunmetal"),
        (0.252, -0.352, "Gunmetal"),
        (0.279, -0.295, "Gunmetal"),
        (body, -0.225, "Gunmetal"),
        (body, -0.155, "Haze"),
        (band, -0.138, "Haze"),
        (band, 0.120, "Haze"),
        (body, 0.136, "Gunmetal"),
        (0.284, 0.160, "Gunmetal Light"),
        (0.250, 0.205, "Gunmetal Light"),
        (0.188, 0.237, "Gunmetal"),
        (0.125, 0.250, "Gunmetal"),
        (0.125, 0.280, "Gunmetal Light"),
        (0.105, 0.292, None)]
    bottle = lathe([(r / FLAT, z) for r, z, _ in outline], SIDES, colors=[c for *_, c in outline[:-1]])
    bottle.paint("Gunmetal", lambda c, n: abs(n.z) > 0.99)
    can.add(bottle)

    # 2. the valve: a block on a short stem, with a gap below and above it
    can.add(cylinder(0.062, 0.06, at=(0, 0, 0.300), color="Ink", sides=6))
    can.add(box((0.170, 0.170, 0.078), at=(0, 0, 0.346), color="Ink", bevel=0.018))
    can.add(lathe([(r, z) for r, z in ((0.042, 0.075), (0.042, 0.125), (0.062, 0.137), (0.062, 0.205), (0.040, 0.205), (0.040, 0.160))], 8, axis="front", at=(0, 0, 0.346),
                  colors=["Gunmetal Light", "Ink", "Ink", "Ink", "Ink"]))
    can.add(cylinder(0.046, 0.05, at=(0, 0.096, 0.346), color="Gunmetal Light", sides=6, axis="back"))

    # 3. the knob, with four notches for the fingers
    can.add(cylinder(0.036, 0.05, at=(0, 0, 0.393), color="Gunmetal Light", sides=6))
    knob = lathe([(0.076, 0.402), (0.102, 0.416), (0.102, 0.446), (0.078, 0.463)], 12, "Ink")
    knob.v = [Vector((p.x * k, p.y * k, p.z)) for i, p in enumerate(knob.v) for k in (0.80 if i % 3 == 1 else 1,)]
    can.add(knob)
    can.add(cylinder(0.034, 0.03, at=(0, 0, top - 0.015), color="Gunmetal Light", sides=6))

    # 4. a round relief plug in the band, behind on its own left, where the player sees it
    for r, out, color, sides in ((0.056, 0.026, "Gunmetal Light", 8), (0.030, 0.044, "Ink", 6)):
        can.add(cylinder(r, 0.06, at=(0, -band - out + 0.03, -0.009), color=color, sides=sides, axis="front").rotate(z=135))

if __name__ == "__main__":
    run(MODEL, build)
