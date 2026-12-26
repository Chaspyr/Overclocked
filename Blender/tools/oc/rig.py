"""Roblox's standard R15 skeleton for agents: joints, checks, poses for the preview, and the armature in the FBX.

https://create.roblox.com/docs/avatar/character-bodies/specifications.md
"""
import math

import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

from . import palette

# child: parent, in an order where the parent always comes first
PARENT = {"UpperTorso": "LowerTorso", "Head": "UpperTorso"}
for _s in ("Left", "Right"):
    PARENT |= {f"{_s}UpperArm": "UpperTorso", f"{_s}LowerArm": f"{_s}UpperArm", f"{_s}Hand": f"{_s}LowerArm",
               f"{_s}UpperLeg": "LowerTorso", f"{_s}LowerLeg": f"{_s}UpperLeg", f"{_s}Foot": f"{_s}LowerLeg"}
BODY = ("LowerTorso", *PARENT)                                  # the 15 parts
BONES = {"Root": None, "HumanoidRootNode": "Root", "LowerTorso": "HumanoidRootNode", **PARENT}
MESHES = {f"{b}_Geo": b for b in BODY}
LIMITS = {"Head": (4000, ("Head",)), "Torso": (1750, ("UpperTorso", "LowerTorso"))}
for _s in ("Left", "Right"):
    LIMITS |= {f"{_s} arm": (1248, tuple(f"{_s}{x}" for x in ("UpperArm", "LowerArm", "Hand"))),
               f"{_s} leg": (1248, tuple(f"{_s}{x}" for x in ("UpperLeg", "LowerLeg", "Foot")))}


class Rig:
    """Where the body turns. Points are (x, y, z) in model space. The agent faces -Y, so its LEFT side is +X.
    Give the limbs for the left side: the right side is the mirror image."""

    def __init__(self, root, waist, neck, shoulder, elbow, wrist, hip, knee, ankle):
        self.joints = {"LowerTorso": root, "UpperTorso": waist, "Head": neck}
        for end, p in (("UpperArm", shoulder), ("LowerArm", elbow), ("Hand", wrist),
                       ("UpperLeg", hip), ("LowerLeg", knee), ("Foot", ankle)):
            if p[0] <= 0:
                raise ValueError(f"The joint of Left{end} needs a positive x: left is +X")
            self.joints[f"Left{end}"], self.joints[f"Right{end}"] = p, (-p[0], p[1], p[2])
        self.joints = {k: Vector(v) for k, v in self.joints.items()}

    def pose(self, turns):
        """turns: {part: (x, y, z) in degrees}. Returns for every part where it goes.
        Negative x swings an arm or leg forward and bends an elbow. Positive x bends a knee."""
        out = {}
        for b in BODY:
            j = Matrix.Translation(self.joints[b])
            turn = Euler([math.radians(a) for a in turns.get(b, (0, 0, 0))]).to_matrix().to_4x4()
            out[b] = out.get(PARENT.get(b), Matrix.Identity(4)) @ j @ turn @ j.inverted()
        return out


BENT = {"LeftLowerArm": (-90, 0, 0), "RightLowerArm": (-90, 0, 0), "LeftUpperLeg": (-60, 0, 0), "LeftLowerLeg": (90, 0, 0)}
AIM = {"UpperTorso": (0, 0, 20), "Head": (0, 0, -20), "RightUpperArm": (-55, 0, 10), "RightLowerArm": (-50, 0, 25),
       "LeftUpperArm": (-70, 0, -20), "LeftLowerArm": (-30, 0, -30), "LeftUpperLeg": (-25, 0, 0), "LeftLowerLeg": (30, 0, 0),
       "RightUpperLeg": (15, 0, 0), "RightLowerLeg": (10, 0, 0)}
RUN = {"LowerTorso": (12, 0, 0), "Head": (-8, 0, 0), "LeftUpperLeg": (-75, 0, 0), "LeftLowerLeg": (80, 0, 0),
       "RightUpperLeg": (25, 0, 0), "RightLowerLeg": (60, 0, 0), "RightFoot": (25, 0, 0),
       "LeftUpperArm": (45, 0, 0), "LeftLowerArm": (-85, 0, 0), "RightUpperArm": (-50, 0, 0), "RightLowerArm": (-95, 0, 0)}


def _frame(along, hinge):
    """Three directions at right angles: along a bone, its hinge, and the third one."""
    a = along.normalized()
    h = (hinge - a * hinge.dot(a)).normalized()
    return Matrix((a, h, a.cross(h))).transposed()


def two_bones(start, end, first, second, out, rest):
    """Bend two bones so that they reach from start to end. first, second: how they lie at rest. out: the side the joint
    between them points to. rest: the axis it turns around at rest. Returns the turns of both, the joint and the end."""
    a, b, gap = first.length, second.length, end - start
    if gap.length > (a + b) * 0.995:
        end = start + gap.normalized() * (a + b) * 0.995
        gap = end - start
    along = gap.normalized()
    k = (a * a - b * b + gap.length_squared) / (2 * gap.length)
    out = (out - along * out.dot(along)).normalized()
    middle = start + along * k + out * math.sqrt(max(a * a - k * k, 0))
    hinge = (middle - start).cross(end - middle)
    spin = lambda new, old: _frame(new, hinge) @ _frame(old, rest).transposed()
    return spin(middle - start, first), spin(end - middle, second), middle, end


def crouch(rig):
    """The crouch of the game, from Code/Shared/Shared/Combat/BodyShape.luau. Roblox (x, y, z) is (-x, z, y) here."""
    down = Matrix.Translation((0, 0.2, -1.16))
    out = {b: down @ m for b, m in rig.pose({"UpperTorso": (14, 0, 0), "Head": (-14, 0, 0), "LeftUpperArm": (-50, 0, 0), "LeftLowerArm": (-50, 0, -20),
                                             "RightUpperArm": (-20, 0, 0), "RightLowerArm": (-85, 0, 20)}).items()}
    for side, step, heel, knee in (("Left", (0.08, -0.45, 0), 0, (0.7, -3, -1.2)), ("Right", (-0.1, 0.35, 0.2), 38, (-0.8, -3, -2.2))):
        h, k, a = (rig.joints[side + b] for b in ("UpperLeg", "LowerLeg", "Foot"))
        start = down @ h
        upper, lower, middle, end = two_bones(start, a + Vector(step), k - h, a - k, rig.joints["LowerTorso"] + Vector(knee) - start, Vector((1, 0, 0)))
        put = lambda to, turn, joint: Matrix.Translation(to) @ turn.to_4x4() @ Matrix.Translation(-joint)
        out |= {f"{side}UpperLeg": put(start, upper, h), f"{side}LowerLeg": put(middle, lower, k),
                f"{side}Foot": put(end, Matrix.Rotation(math.radians(heel), 3, "X"), a)}
    return out


POSES = {"BENT": BENT, "AIMING": AIM, "RUNNING": RUN, "CROUCHING": crouch}


class Posed:
    """with Posed(rig, BENT): the parts stand in that pose, and go back afterwards. A pose is turns, or a function of the rig."""

    def __init__(self, rig, turns):
        self.at = turns(rig) if callable(turns) else rig.pose(turns)

    def __enter__(self):
        for mesh, b in MESHES.items():
            bpy.data.objects[mesh].matrix_basis = self.at[b]
        return self

    def __exit__(self, *_):
        for mesh in MESHES:
            bpy.data.objects[mesh].matrix_basis = Matrix.Identity(4)


def check_rig(model, pieces, count, r):
    """pieces: the closed shells per mesh name, at rest. count: triangles per mesh name."""
    rig, groups = model.rig, {}
    for label, (most, parts) in LIMITS.items():
        groups[label] = (sum(count[f"{p}_Geo"] for p in parts), most)
        if groups[label][0] > most:
            r.error(f"{label}: {groups[label][0]:,} triangles, Roblox allows {most:,}")
    r.facts["groups"] = groups
    own = {b: pieces.get(f"{b}_Geo", []) for b in BODY}
    for b, up in PARENT.items():
        j = rig.joints[b]
        for part in (b, up):
            if not any(p.contains(j) for p in own[part]):
                r.error(f"The joint of {b} at ({', '.join(f'{x:.2f}' for x in j)}) lies outside {part}_Geo. "
                        f"Both parts must reach around the joint, or a gap opens when it turns")
    # The outside of an elbow or knee must stay filled. The gap opens at the back of an elbow and at the front of a knee
    for s in ("Left", "Right"):
        for b, side, sign in ((f"{s}LowerArm", 1, -1), (f"{s}LowerLeg", -1, 1)):
            up, j = PARENT[b], rig.joints[b]
            reach = lambda parts, d: max((h[3] for part in parts for p in own[part]
                                          if (h := _exit(p, j, d)) is not None), default=0)
            radius = 0.75 * reach((b, up), Vector((0, side, 0)))
            if radius == 0:
                continue
            open_, total = 0, 0
            for bend in (45, 90, 110):
                turn = Matrix.Rotation(math.radians(sign * bend), 3, "X")
                for k in range(-2, 11):  # from the side of the upper part to the side of the bent part
                    d = Matrix.Rotation(math.radians(sign * k * bend / 8), 3, "X") @ Vector((0, side, 0))
                    p = d * radius
                    total += 1
                    if not (any(q.contains(j + p) for q in own[up])
                            or any(q.contains(j + turn.inverted() @ p) for q in own[b])):
                        open_ += 1
            if open_ > total * 0.05:
                r.error(f"{b}: {open_ / total:.0%} of the outside of this joint is open when it bends. "
                        f"Give both parts a rounded end around the joint")


def _exit(piece, start, d):
    """The hit where a ray from inside a piece leaves it, or None when the start lies outside."""
    if not piece.contains(start):
        return None
    hit = piece.tree.ray_cast(start, d)
    return hit if hit[0] is not None else None


def armature(rig, objects):
    """Make the skeleton and bind every mesh fully to its own bone. Only for the FBX, right before the export."""
    data = bpy.data.armatures.new("Armature")
    arm = bpy.data.objects.new("Armature", data)
    bpy.context.scene.collection.objects.link(arm)
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    for name, up in BONES.items():
        bone = data.edit_bones.new(name)
        bone.head = heads(rig)[name]
        # Straight up with its front to -Y: that is a rotation of zero for Roblox, where +Y is up and +Z is the front
        bone.tail = bone.head + Vector((0, 0, 0.3))
        bone.align_roll(Vector((0, -1, 0)))
        bone.parent = data.edit_bones[up] if up else None
        bone.use_connect = False
        bone.use_deform = True
    bpy.ops.object.mode_set(mode="OBJECT")
    for o in objects:
        o.vertex_groups.new(name=MESHES[o.name]).add(range(len(o.data.vertices)), 1.0, "REPLACE")
        o.parent = arm
        o.modifiers.new("Armature", "ARMATURE").object = arm
    bpy.context.view_layer.update()
    return arm


def heads(rig):
    """The Root lies on the ground at 0, 0, 0. LowerTorso lies at 0, 0, 0 seen from its parent, as Roblox asks."""
    return {"Root": Vector(), "HumanoidRootNode": rig.joints["LowerTorso"], **rig.joints}


def check_scene(rig):
    """The skeleton in the opened FBX against the one the script asked for."""
    arms = [o for o in bpy.context.scene.objects if o.type == "ARMATURE"]
    if len(arms) != 1:
        return [f"The FBX has {len(arms)} skeletons, it must be 1"]
    errors, arm, want = [], arms[0], heads(rig)
    found = {b.name: b.parent.name if b.parent else None for b in arm.data.bones}
    if found != BONES:
        errors.append(f"The bones in the FBX are {found}")
    for b in arm.data.bones:
        at = arm.matrix_world @ b.head_local
        if b.name in want and (at - want[b.name]).length > 0.002:
            errors.append(f"Bone {b.name} moved from {tuple(want[b.name])} to {tuple(at)}")
    for o in (o for o in bpy.context.scene.objects if o.type == "MESH"):
        if o.find_armature() != arm:
            errors.append(f"{o.name} is not bound to the skeleton")
        names = {g.index: g.name for g in o.vertex_groups}
        wrong = sum([(names[g.group], round(g.weight, 4)) for g in v.groups if g.weight > 0] != [(MESHES.get(o.name), 1)]
                    for v in o.data.vertices)
        if wrong:
            errors.append(f"{o.name}: {wrong} points don't belong fully to their own bone")
    return errors


def check_file(path, picture=palette.FILE):
    """Read the FBX itself: Blender would hide a wrong rotation or scale when it opens the file."""
    from io_scene_fbx import parse_fbx
    root, version = parse_fbx.parse(str(path))
    errors = []
    get = lambda node, name: next((e for e in node.elems if e.id == name), None)
    objects = get(root, b"Objects")
    inside = [c.props[0] for e in objects.elems if e.id == b"Video" and (c := get(e, b"Content")) and c.props[0]]
    if set(inside) != {picture.read_bytes()}:
        errors.append(f"The FBX has {len(set(inside))} pictures inside, it must be only {picture.name}")
    bones = {}
    for e in objects.elems:
        if e.id != b"Model":
            continue
        name = e.props[1].split(b"\x00")[0].decode()
        props = {p.props[0].decode(): p.props[4:] for p in get(e, b"Properties70").elems}
        if e.props[2] == b"LimbNode":
            bones[name] = props
        elif e.props[2] == b"Mesh" and name not in MESHES:
            errors.append(f"The FBX has an unknown mesh {name}")
    if set(bones) != set(BONES):
        errors.append(f"The FBX has bones {sorted(bones)}")
    for name, p in bones.items():
        turn, size, at = (np.array(p.get(k, d), float) for k, d in (
            ("Lcl Rotation", (0, 0, 0)), ("Lcl Scaling", (1, 1, 1)), ("Lcl Translation", (0, 0, 0))))
        if name != "Root" and np.abs(turn).max() > 0.01:
            errors.append(f"Bone {name} has rotation {turn.round(2)} in the FBX, it must be 0")
        if np.abs(size - 1).max() > 1e-4:
            errors.append(f"Bone {name} has scale {size} in the FBX, it must be 1")
        if name in ("Root", "LowerTorso") and np.abs(at).max() > 1e-4:
            errors.append(f"Bone {name} lies at {at.round(4)} in the FBX, Roblox wants 0, 0, 0")
    return errors, bones
