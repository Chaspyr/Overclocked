"""An agent holding a weapon, for the preview sheets. The arms bend until the palms lie on the weapon."""
import math
from pathlib import Path

import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector
from mathutils.bvhtree import BVHTree

from . import rig as r15

LEGS = {"LeftUpperLeg": (-22, 0, 6), "LeftLowerLeg": (18, 0, 0), "LeftFoot": (4, 0, 0),
        "RightUpperLeg": (14, 0, -14), "RightLowerLeg": (10, 0, 0), "RightFoot": (-24, 0, 0)}


def read_rig(path):
    """The joints of a delivered FBX. The scene is left as it was."""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=str(path))
    bpy.context.view_layer.update()
    new = set(bpy.data.objects) - before
    arm = next(o for o in new if o.type == "ARMATURE")
    at = {b.name: tuple(arm.matrix_world @ b.head_local) for b in arm.data.bones}
    for o in new:
        bpy.data.objects.remove(o)
    return r15.Rig(root=at["LowerTorso"], waist=at["UpperTorso"], neck=at["Head"], shoulder=at["LeftUpperArm"], elbow=at["LeftLowerArm"],
                   wrist=at["LeftHand"], hip=at["LeftUpperLeg"], knee=at["LeftLowerLeg"], ankle=at["LeftFoot"])


def _turn(degrees):
    return Euler([math.radians(a) for a in degrees]).to_matrix()


def arm(rig, side, torso, target, hand, palm, elbow, follow=False):
    """Where the three parts of one arm go, so that the point palm of the hand at rest lands on target.
    hand: how the hand is turned, as a 3x3 matrix. elbow: the direction the elbow points in.
    follow: a shoulder nobody sees comes along when the arm is too short, as in the game's own first-person view."""
    s, e, w = (rig.joints[f"{side}{b}"] for b in ("UpperArm", "LowerArm", "Hand"))
    start, end = torso @ s, target - hand @ (palm - w)
    reach = 0.97 * ((e - s).length + (w - e).length)
    if follow and (end - start).length > reach:
        start = end - (end - start).normalized() * reach
    short = (end - start).length - (e - s).length - (w - e).length
    if short > -0.005 * ((e - s).length + (w - e).length):
        print(f"oc> WARNING {side} arm is {short:.2f} studs too short for this pose")
    upper, lower, middle, end = r15.two_bones(start, end, e - s, w - e, Vector(elbow), Vector((-1, 0, 0)))
    move = lambda to, turn, joint: Matrix.Translation(to) @ turn.to_4x4() @ Matrix.Translation(-joint)
    bend = math.degrees((middle - start).angle(end - middle))
    print(f"oc> {side} elbow bends {bend:.0f} degrees")
    return {f"{side}UpperArm": move(start, upper, s), f"{side}LowerArm": move(middle, lower, e), f"{side}Hand": move(end, hand, w)}


def pose(rig, palm, at, aim=(0, 0, 0), left=(0, -0.9, 0.1), twist=-30, turns=None,
         right_hand=(-90, 0, 0), right_at=(0, 0, 0), left_hand=(0, 60, 0), right_elbow=(-0.6, 0.3, -1), left_elbow=(0.6, 0.2, -1)):
    """Where every body part and the weapon go, with the agent at 0, 0, 0 facing the front.
    palm: the point in the LEFT hand at rest that lies on the weapon. at: where the grip goes. aim: how the weapon is turned.
    left: the point on the weapon for the left hand, right_at: the same for the right one. right_hand, left_hand: how the hands are turned, seen from the weapon."""
    turns = {"UpperTorso": (0, 0, twist), "Head": (0, 0, -twist), **LEGS, **(turns or {})}
    parts = rig.pose(turns)
    weapon = Matrix.Translation(at) @ _turn(aim).to_4x4()
    palm = Vector(palm)
    if left is not None:
        parts |= arm(rig, "Left", parts["UpperTorso"], weapon @ Vector(left), _turn(aim) @ _turn(left_hand), palm, left_elbow)
    parts |= arm(rig, "Right", parts["UpperTorso"], weapon @ Vector(right_at), _turn(aim) @ _turn(right_hand),
                 Vector((-palm.x, palm.y, palm.z)), right_elbow)
    return parts, weapon


PALM = (0.705, -0.03, 2.165)  # the hold point every agent shares, in the LEFT hand
# how each kind of weapon is held in the pictures. The grip and the shoulders in first person come from the game's own code
HOLDS = {
    "rifle": dict(at=(-0.40, -0.60, 3.12), aim=(6, 0, 16), twist=-34, view=(-0.55, -1.5, -0.85)),
    "pistol": dict(at=(-0.12, -0.98, 3.38), aim=(3, 0, 4), twist=-8, view=(-0.42, -1.6, -0.72), left_hand=(-78, 0, 28),
                   left_elbow=(0.9, 0.2, -1), right_elbow=(-0.9, 0.2, -1)),
    "knife": dict(at=(-0.62, -0.85, 2.95), aim=(-6, 0, 16), twist=14, view=(-1.05, -1.65, -0.92), view_aim=(-24, 0, 17), right_hand=(-11, 20, 7), right_at=(0.01, 0, -0.015),
                  turns={"LeftUpperArm": (-40, 0, 10), "LeftLowerArm": (-95, 0, -35)}),
}
# The baseline guns, as the game holds them: WeaponModels.luau, HeldWeapons.luau, ViewModel.luau and build_guns.luau, turned into
# Blender's directions. grip: where the origin of the game lies in the file
GUNS = {
    "ak47": dict(file="baseline_guns/ak47/ak47.fbx", grip=(0, 0.644, 0.7315), left=(0, -1.26, 0.15), right=((0, 0.04, -0.14), (-80, 0, 0))),
}
HOLDS["ak47"] = dict(at=(-0.10, -0.53, 3.23), twist=-60, view=(-0.72, -1.10, -0.61), left_hand=(0, 75, 35),
                     left_elbow=(1.2, -0.6, -1.6), right_elbow=(-1.8, 0.4, -1.4))
SHOULDERS = {"Left": (0.55, 0.1, -0.95), "Right": (-0.75, 0.15, -0.95)}  # seen from the camera, ViewModel.luau
LOW_LEFT = {"Left": (0.1, 0.3, -1.6), "Right": SHOULDERS["Right"]}  # the same since the left forearm comes up from below, for GUNS
EYE = 4.5
VIEWS = (("from the front", (0.35, -1, 0.2)), ("from the left", (1, -0.35, 0.15)), ("from behind", (-0.6, 1, 0.45)))


def first_person(rig, kind, left, right=None):
    """The arms and the weapon as the game places them in front of the camera, which is at (0, 0, EYE) and looks to the front."""
    h = HOLDS[kind]
    eye = Vector((0, 0, EYE))
    aim = _turn(h.get("view_aim", (0, 0, 0)))
    weapon = Matrix.Translation(eye + Vector(h["view"])) @ aim.to_4x4()
    parts, palm = {}, Vector(PALM)
    at, turn = right or (h.get("right_at", (0, 0, 0)), h.get("right_hand", (-90, 0, 0)))
    hands = {"Right": (Vector(at), turn, Vector((-palm.x, palm.y, palm.z)))}
    if left is not None:
        hands["Left"] = (Vector(left), h.get("left_hand", (0, 60, 0)), palm)
    for side, (at, turn, own) in hands.items():
        torso = Matrix.Translation(eye + Vector((LOW_LEFT if kind in GUNS else SHOULDERS)[side]) - rig.joints[f"{side}UpperArm"])
        parts |= arm(rig, side, torso, weapon @ at, aim @ _turn(turn), own, (0.2, 0, -1) if side == "Left" and kind in GUNS else (0.6 if side == "Left" else -0.7, 0.2, -1), follow=True)
    return parts, weapon


def pictures(studio, weapon, models, agent, kind, left, w, h, views=VIEWS, right=None, own=None):
    """An agent holding the weapon, whose objects stand around the origin, and what this player sees. left: where the left hand holds.
    own: the rig and the 15 objects of an agent that is in the scene already. Without it, the delivered files are opened."""
    old, hidden, new, body = set(bpy.data.objects), {o: o.hide_render for o in bpy.data.objects}, set(), {}
    if own:
        rig, body = own[0], {o: o.matrix_basis.copy() for o in own[1]}
    else:
        rig = read_rig(fbx(models, agent))
        bpy.ops.import_scene.gltf(filepath=str(Path(models) / agent / f"{agent}.glb"))
        bpy.context.view_layer.update()
        new = set(bpy.data.objects) - old
        for o in [o for o in new if o.type == "MESH"]:
            rest = o.matrix_world.copy()
            o.parent = None
            body[o] = rest
    tool = {}
    for o in weapon:
        copy = bpy.data.objects.new("oc_held", o.data)
        bpy.context.scene.collection.objects.link(copy)
        tool[copy] = o.matrix_basis.copy()
    for o in weapon:
        o.hide_render = True
    floor, out = studio.floor.location.copy(), []
    studio.floor.location = (0, 0, -0.012)
    settings = {k: v for k, v in HOLDS[kind].items() if not k.startswith("view")}
    if right:
        settings |= dict(right_at=right[0], right_hand=right[1])
    parts, held = pose(rig, PALM, left=left, **settings)
    place = lambda parts, held: [setattr(o, "matrix_basis", parts.get(body_part(o), Matrix.Identity(4)) @ rest) for o, rest in body.items()] \
        + [setattr(o, "matrix_basis", held @ rest) for o, rest in tool.items()]
    place(parts, held)
    points = [o.matrix_basis @ v.co for o in (*body, *tool) for v in o.data.vertices]
    low = min(p.z for p in points)
    place({b: Matrix.Translation((0, 0, -low)) @ m for b, m in parts.items()}, Matrix.Translation((0, 0, -low)) @ held)
    points = [o.matrix_basis @ v.co for o in (*body, *tool) for v in o.data.vertices]
    for label, view in views:
        out.append((f"{agent.upper()}, {label.upper()}", studio.fit(view, w, h, points, ortho=False, floor=True)))
    grip = Matrix.Translation((0, 0, -low)) @ held @ Vector(left if left and kind == "pistol" else (0, 0, 0))
    near = [grip + Vector(d) * (0.75 if left and (kind == "rifle" or kind in GUNS) else 0.5) for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
    for label, view in (("LEFT", (1, -0.5, 0.2)), ("RIGHT", (-1, -0.6, 0.2))):
        out.append((f"THE GRIP, FROM THE {label}", studio.fit(view, w, h, near, ortho=False, fov=25)))
    parts, held = first_person(rig, kind, left, right)
    place(parts, held)
    for o in body:
        o.hide_render = body_part(o) not in parts
    out.append(("ROUGHLY WHAT THIS PLAYER SEES", studio.eye((0, 0, EYE), (0, -4, EYE), w, h)))
    for o in (*new, *tool):
        bpy.data.objects.remove(o)
    for o, was in hidden.items():
        o.hide_render = was
    if own:
        for o, rest in body.items():
            o.matrix_basis = rest
    studio.floor.location = floor
    return out


def _hand(models, agent, right):
    """The right hand around the grip at (0, 0, 0), as points and faces."""
    old = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(Path(models) / agent / f"{agent}.glb"))
    bpy.context.view_layer.update()
    new = set(bpy.data.objects) - old
    hand = next(o for o in new if o.type == "MESH" and body_part(o) == "RightHand")
    to = Matrix.Translation(right[0]) @ _turn(right[1]).to_4x4() @ Matrix.Translation(-Vector((-PALM[0], PALM[1], PALM[2]))) @ hand.matrix_world
    points, faces = [to @ v.co for v in hand.data.vertices], [tuple(p.vertices) for p in hand.data.polygons]
    for o in new:
        bpy.data.objects.remove(o)
    return points, faces


SIDES = (("palm", 180), ("fingers, below", 240), ("fingertips", 270), ("web of the thumb", 120))


def check_hands(model, objects, folder, r):
    """How much air lies between a straight handle and the hands, and whether anything besides the handle cuts into them."""
    w = model.weapon
    if w.hold != "knife" or not w.free:
        return
    models = folder.parent if fbx(folder.parent, w.agents[0]).exists() else Path(__file__).resolve().parents[2] / "models"
    right = w.right or (HOLDS["knife"]["right_at"], HOLDS["knife"]["right_hand"])
    points, faces = [], []
    for o in objects:
        base = len(points)
        points += [o.matrix_basis @ v.co for v in o.data.vertices]
        faces += [tuple(i + base for i in p.vertices) for p in o.data.polygons]
    tool, rows = BVHTree.FromPolygons(points, faces), []
    out = lambda angle: Vector((math.cos(math.radians(angle)), 0, math.sin(math.radians(angle))))
    for agent in w.agents:
        skin, quads = _hand(models, agent, right)
        hand, row = BVHTree.FromPolygons(skin, quads), []
        for name, angle in SIDES:
            gaps = []
            for y in np.arange(w.free[0] + 0.02, w.free[1] - 0.01, 0.01):
                for a in (angle - 10, angle, angle + 10):
                    start, d = Vector((0, y, 0)), out(a)
                    skin_at, own = hand.ray_cast(start, d), tool.ray_cast(start + d * 0.6, -d)
                    if skin_at[0] is not None and skin_at[3] < 0.3 and own[0] is not None:
                        gaps.append(skin_at[3] - (0.6 - own[3]))
            row.append((name, float(np.median(gaps)) if gaps else None, min(gaps, default=None)))
        # points of the weapon in the hand, and of the hand in the weapon, away from the bare handle
        cuts = []
        inside = lambda tree, p: all(sum(1 for _ in _hits(tree, p, Vector(d))) % 2 for d in ((0.577, 0.578, 0.576), (-0.313, 0.861, 0.402)))
        for these, tree in ((points, hand), (skin, tool)):
            for p in these:
                if not w.free[0] <= p.y <= w.free[1] and inside(tree, p):
                    cuts.append((tree.find_nearest(p)[3], tuple(round(v, 2) for v in p)))
        deepest = max(cuts, default=(0, None))
        rows.append((agent, row, deepest))
        if deepest[0] > 0.01:
            r.error(f"The hand of {agent} and something outside the bare handle are {deepest[0]:.3f} studs inside each other near {deepest[1]}")
        for name, middle, least in row:
            if middle is not None and middle > 0.03:
                r.warn(f"The hand of {agent} is loose: {middle:.3f} studs of air at the {name}")
            if least is not None and least < -0.06:
                r.warn(f"The handle sinks {-least:.3f} studs into the hand of {agent} at the {name}")
    # the handle must really be bare there
    def wide(y):
        sides = [tool.ray_cast(Vector((0, y, 0)) + Vector(d) * 0.6, -Vector(d)) for d in ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1))]
        return np.array([0 if s[0] is None else 0.6 - s[3] for s in sides])
    for y in np.arange(w.free[0] + 0.005, w.free[1], 0.01):
        if (wide(y) - wide(0)).max() > 0.04:
            r.error(f"The handle is not bare at y {y:.2f}: something sticks out there, so the hand has less room than {tuple(w.free)}")
            break
    length = w.free[1] - w.free[0]
    r.facts["hands"] = rows, right, length


def _hits(tree, p, d):
    start = p.copy()
    for _ in range(100):
        hit = tree.ray_cast(start, d)
        if hit[0] is None:
            return
        yield hit
        start = hit[0] + d * 1e-4


def report(facts):
    if "hands" not in facts:
        return []
    rows, (at, turn), length = facts["hands"]
    lines = ["", "## Room for the hands", "", f"The bare handle is {length:.3f} long. The hand holds at {tuple(at)}, turned {tuple(turn)} degrees around x, y and z, in Blender coordinates from the grip. "
             f"In the game that is `CFrame.new({-at[0]:g}, {at[2]:g}, {at[1]:g}) * CFrame.Angles(0, math.rad({turn[2]:g}), 0) * CFrame.Angles(0, 0, math.rad({turn[1]:g})) * CFrame.Angles(math.rad({-turn[0]:g}), 0, 0)`.", "",
             "Air between handle and hand in studs, in the middle and at the tightest point. Below zero, the handle sinks into the skin.", "",
             "| Agent | " + " | ".join(n for n, _ in SIDES) + " | Other parts in the hand |", "|---|" + "---|" * (len(SIDES) + 1)]
    show = lambda m, l: "no contact there" if m is None else f"{m:.3f} ({l:.3f})"
    return lines + [f"| {a} | " + " | ".join(show(m, l) for _, m, l in row) + f" | {'none' if cut[0] <= 0.01 else f'{cut[0]:.3f} near {cut[1]}'} |" for a, row, cut in rows]


def body_part(obj):
    """The body part an opened mesh belongs to, by the name of its mesh. Blender adds .001 to a name that is taken."""
    return r15.MESHES[obj.data.name.split(".")[0]]


def fbx(folder, name):
    return Path(folder) / name / f"{name}.fbx"
