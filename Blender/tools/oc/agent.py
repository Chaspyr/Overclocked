"""Checks for an agent that must fit what was made for another one: the same skeleton and hold points, and largest sizes per part."""
import math
from dataclasses import dataclass

import numpy as np
from mathutils import Matrix, Vector

from . import rig as r15

ALLOW = 0.005       # studs a limit may be passed by
CUT = 0.02          # studs a shape may sink into the turning head
ROOM, CLOSED = 0.05, 0.25  # a hand needs this around its hold point. Surge, who holds every weapon well, has 0.058 and 28%
REACH = 0.22        # a finger or palm this close to the middle of the bar counts as closed around it


@dataclass
class Limit:
    """The largest size of some body parts together, in studs. without: labels given to part.add(..., label=) that don't count.
    only: measure nothing but the shapes with these labels. back: the furthest y. high: the greatest height."""
    label: str
    parts: tuple
    width: float = math.inf
    depth: float = math.inf
    back: float = math.inf
    high: float = math.inf
    without: tuple = ()
    only: tuple = ()


def check_limits(model, r):
    known = {k for p in model.parts for k in p.labels}
    rows = []
    for limit in model.limits:
        missing = (set(limit.without) | set(limit.only)) - known
        if missing:
            r.error(f"Limit {limit.label!r}: no shape has the label {', '.join(sorted(missing))}. Use part.add(..., label=)")
        points = []
        for p in model.parts:
            if p.name not in limit.parts:
                continue
            tagged = lambda names: {id(s) for n in names for s in p.labels.get(n, ())}
            out, only = tagged(limit.without), tagged(limit.only)
            for s in p.shells:
                if id(s) not in out and (not limit.only or id(s) in only):
                    points += [tuple(v) for v in s.finished().v]
        if not points:
            r.error(f"Limit {limit.label!r} measures nothing")
            continue
        a = np.array(points)
        low, high = a.min(0), a.max(0)
        for what, got, most in (("wide", high[0] - low[0], limit.width), ("deep", high[1] - low[1], limit.depth),
                                ("to the back (y)", high[1], limit.back), ("high", high[2], limit.high)):
            if most < math.inf:
                rows.append((limit.label, what, float(got), most))
                if got > most + ALLOW:
                    r.error(f"{limit.label}: {got:.3f} {what}, the request allows {most:g}")
    r.facts["limits"] = rows


def _samples(piece):
    return [*piece.v, *(sum((piece.v[i] for i in f), Vector()) / len(f) for f in piece.f)]


def head_turns(degrees):
    return {"UP": (-degrees, 0, 0), "DOWN": (degrees, 0, 0), "TO ITS LEFT": (0, 0, degrees), "TO ITS RIGHT": (0, 0, -degrees)}


def check_head(model, pieces, r):
    """The head may turn without anything on the upper torso cutting into it. What stands inside the neck doesn't count."""
    joint = model.rig.joints["Head"]
    above = joint.z + 0.1
    head, torso = pieces.get("Head_Geo", []), pieces.get("UpperTorso_Geo", [])
    rows = []
    for name, turn in {"STRAIGHT": (0, 0, 0), **head_turns(model.head_turn)}.items():
        m = model.rig.pose({"Head": turn})["Head"]
        back, worst, where = m.inverted(), 0.0, None
        for mine, others, to in ((head, torso, m), (torso, head, back)):
            for p in mine:
                for v in _samples(p):
                    q = to @ v
                    own = v if mine is head else q  # seen from the head at rest
                    if own.z < above or (own.z < joint.z + 0.25 and math.hypot(own.x, own.y - joint.y) < 0.23):
                        continue
                    for o in others:
                        if o.contains(q):
                            near = o.tree.find_nearest(q)
                            if near[0] is not None and near[3] > worst:
                                worst, where = near[3], (q if mine is head else v).copy()
        rows.append((name, worst))
        if worst > CUT:
            r.error(f"With the head {name} by {model.head_turn if any(turn) else 0}°, it and the upper torso cut {worst:.3f} studs into "
                    f"each other near ({', '.join(f'{x:.2f}' for x in where)})")
    r.facts["head"] = rows


def closed(hand, grip):
    """How a hand holds a bar from front to back through grip: (room around its middle, share of the directions that is closed)."""
    room, hits, total = math.inf, 0, 0
    for y in (-0.08, 0, 0.08):
        c = Vector(grip) + Vector((0, y, 0))
        for p in hand:
            if p.contains(c):
                return 0.0, 0.0
            room = min(room, p.tree.find_nearest(c)[3])
        for k in range(24):
            d = Vector((math.cos(k * math.pi / 12), 0, math.sin(k * math.pi / 12)))
            total += 1
            hits += any(p.tree.ray_cast(c, d, REACH)[0] is not None for p in hand)
    return room, hits / total


def check_grip(model, pieces, r):
    x, y, z = model.grip
    rows = []
    for side, at in (("Left", (x, y, z)), ("Right", (-x, y, z))):
        room, share = closed(pieces.get(f"{side}Hand_Geo", []), at)
        rows.append((side, room, share))
        if room < ROOM:
            r.error(f"{side} hand: only {room:.3f} studs of room around the hold point {at}, the least is {ROOM:g}")
        if share < CLOSED:
            r.error(f"{side} hand: closes around only {share:.0%} of a bar at the hold point {at}, the least is {CLOSED:.0%}")
    r.facts["grip"] = rows


def check_skeleton(mine, other):
    """Two FBX files must have exactly the same bones: names, positions, rotations and scales."""
    (_, a), (_, b) = r15.check_file(mine), r15.check_file(other)
    errors = []
    if set(a) != set(b):
        errors.append(f"The bones differ from {other.name}: {sorted(set(a) ^ set(b))}")
    for bone in sorted(set(a) & set(b)):
        for key in sorted(set(a[bone]) | set(b[bone])):
            p, q = a[bone].get(key), b[bone].get(key)
            same = p == q
            if not same and p is not None and q is not None and len(p) == len(q):
                try:
                    same = np.abs(np.array(p, float) - np.array(q, float)).max() < 1e-4
                except (TypeError, ValueError):
                    pass
            if not same:
                errors.append(f"Bone {bone}: {key} is {p}, in {other.name} it is {q}")
    return errors


def report(model, facts):
    lines = []
    if "limits" in facts:
        lines += ["", "## Largest sizes", "", "| Part | | Result | At most |", "|---|---|---|---|"]
        lines += [f"| {label} | {what} | {got:.3f} | {most:g} |" for label, what, got, most in facts["limits"]]
    if "head" in facts:
        lines += ["", "## Turning the head", "", f"Turned by {model.head_turn}°. How deep the head and the upper torso sink into each other, without the neck.",
                  "", "| Head | Studs |", "|---|---|"]
        lines += [f"| {name.lower()} | {worst:.3f} |" for name, worst in facts["head"]]
    if "grip" in facts:
        lines += ["", "## Hold points", "", "| Hand | Middle of the bar (Blender) | Room around it | Closed |", "|---|---|---|---|"]
        x, y, z = model.grip
        lines += [f"| {side} | {x if side == 'Left' else -x:g}, {y:g}, {z:g} | {room:.3f} | {share:.0%} |" for side, room, share in facts["grip"]]
    if model.like:
        lines += ["", "## Same skeleton", "", f"Every bone in the FBX was compared with `{model.like}.fbx`: name, position, rotation and scale "
                  + ("are the same." if facts.get("same skeleton") else "were NOT confirmed to be the same.")]
    return lines
