"""What the game needs to know about a weapon, measured on the finished model: grip, left hand, muzzle, flat strip and movements."""
import math
from dataclasses import dataclass

import numpy as np
from mathutils import Matrix, Vector

from .model import chain, motion

GRIP = (0.15, 0.21)      # studs across the grip, left to right. The Vector has 0.17
GRIP_BAR = (0.15, 0.27)  # a straight handle that lies in the closed hand, as on a knife
ARM = 1.0                # studs from the grip to the left hand at most
SAME = 0.03              # studs a measured size may differ from what the script says
FLAT = 0.004
DEEP = 0.01              # a moving part this far inside another one is reported


@dataclass
class Weapon:
    """Give the points in model space, so seen from the grip. Every number is measured on the model as well.
    hold: "rifle" (left hand on the front), "pistol" (left hand against the right one) or "knife" (right hand only).
    muzzle: the center of the opening. strip: (center of the flat top, width, length).
    left: for a rifle (point in the middle of the front part, width there, height there), for a pistol only (point,)."""
    hold: str
    muzzle: tuple = None
    strip: tuple = None
    left: tuple = None
    agents: tuple = ("surge",)      # who holds it on the sheet `held`
    right: tuple = None             # (where the hand holds, how it is turned), both seen from the grip. Without it: as hold.py says
    free: tuple = None              # (y front, y rear) of the bare handle. Then the room around both hands is measured
    beside: tuple = ()              # other weapons on the sheet `beside`: (path of the file from Blender/models, meshes to leave out)


def _hit(pieces, start, d):
    """The nearest hit on any piece, or None."""
    hits = [h for p in pieces if (h := p.tree.ray_cast(Vector(start), Vector(d)))[0] is not None]
    return min(hits, key=lambda h: h[3]) if hits else None


def _across(pieces, at, axis):
    """How far the weapon reaches through a point along one axis, from the outside in. None when the ray hits nothing."""
    d = Vector((0, 0, 0))
    d[axis] = 1
    a, b = _hit(pieces, Vector(at) + d * 5, -d), _hit(pieces, Vector(at) - d * 5, d)
    return (b[0][axis], a[0][axis]) if a and b else None


def check_weapon(model, pieces, r):
    """pieces: the closed shells of all visible meshes, at rest."""
    w, rows = model.weapon, []
    if w.hold not in ("rifle", "pistol", "knife"):
        r.error(f"Unknown hold {w.hold!r}: use rifle, pistol or knife")
        return
    say = lambda p: "(" + ", ".join(f"{x:.3f}".rstrip("0").rstrip(".") for x in p) + ")"
    if not any(p.contains(Vector((0, 0, 0))) for p in pieces):
        r.error("The origin lies outside the grip. It must be where the palm holds it")
    wide = _across(pieces, (0, 0, 0), 0)
    wide = wide[1] - wide[0] if wide else 0
    rows.append(("Grip, at the origin", "(0, 0, 0)", f"{wide:.2f} wide"))
    least, most = GRIP_BAR if w.hold == "knife" else GRIP
    if not least <= wide <= most:
        r.error(f"The grip is {wide:.2f} wide at the origin, hands need {least} to {most}. The Vector has 0.17")

    if w.hold != "knife":
        for name in ("muzzle", "left"):
            if getattr(w, name) is None:
                r.error(f"Weapon(...) needs {name}=")
    if w.muzzle:
        m, front = Vector(w.muzzle), min(p.low[1] for p in pieces)
        inside = _hit(pieces, m - Vector((0, 0.5, 0)), (0, 1, 0))
        if abs(m.y - front) > 0.02:
            r.error(f"The muzzle is at y {m.y:.3f}, but the weapon ends at {front:.3f}")
        if inside is None or inside[0].y < m.y + 0.02:
            r.error(f"There is no opening in the barrel at the muzzle {say(m)}")
        rows.append(("Center of the muzzle opening", say(m), ""))
    if w.strip:
        c, width, length = Vector(w.strip[0]), w.strip[1], w.strip[2]
        top = max(p.high[2] for p in pieces)
        if top > c.z + FLAT:
            r.error(f"Something on the weapon is {top - c.z:.3f} higher than the flat strip")
        for x in (-0.46, 0, 0.46):
            for y in np.linspace(-0.48, 0.48, 9):
                p = c + Vector((x * width, y * length, 0))
                h = _hit(pieces, p + Vector((0, 0, 1)), (0, 0, -1))
                if h is None or abs(h[0].z - c.z) > FLAT:
                    r.error(f"The strip is not flat and at height {c.z:.3f} near {say(p)}")
                    break
            else:
                continue
            break
        rows.append(("Flat strip on top, center", say(c), f"{width:g} wide, {length:g} long. Nothing on the weapon is higher"))
    if w.left:
        p = Vector(w.left[0])
        if w.hold == "rifle":
            got = []
            for axis, other, size in ((0, 2, w.left[2]), (2, 0, w.left[1])):  # at several places, because there may be a groove
                spans = []
                for k in (-0.4, -0.2, 0, 0.2, 0.4):
                    q = p.copy()
                    q[other] += k * size
                    spans += [s for s in [_across(pieces, q, axis)] if s]
                got.append(max(s[1] for s in spans) - min(s[0] for s in spans) if spans else 0)
            if abs(p.y) > ARM + 1e-6:
                r.error(f"The left hand holds {abs(p.y):.2f} in front of the grip, the arms reach {ARM:g}")
            for what, a, b in zip(("wide", "high"), got, w.left[1:]):
                if abs(a - b) > SAME:
                    r.error(f"Where the left hand holds, the weapon is {a:.3f} {what}, the script says {b:g}")
            rows.append(("Left hand, middle of the front part", say(p), f"{got[0]:.2f} wide and {got[1]:.2f} high there"))
        else:
            rows.append(("Left hand, against the right one", say(p), ""))
    r.facts["weapon"] = rows


def _points(piece):
    return [*piece.v, *(sum((piece.v[i] for i in f), Vector()) / len(f) for f in piece.f)]


def _deepest(points, to, others):
    """How deep points (point, name of its mesh) sink into other pieces after the matrix to. Returns (depth, where, name, name of the other)."""
    worst = (0.0, None, "", "")
    for v, name in points:
        q = to @ v
        a = np.array(q)
        for o in others:
            if (a > o.low).all() and (a < o.high).all():
                near = o.tree.find_nearest(q)
                if near[0] is not None and near[3] > worst[0] and o.contains(q):
                    worst = (near[3], q.copy(), name, o.obj.name)
    return worst


def check_paths(model, pieces, r):
    """Do moving parts go deeper into something on their way than at rest? Inside something solid that can be fine, so this is a warning."""
    full = {p.name: p.full for p in model.parts}
    rows = []
    for move in model.moves:
        if move.part not in full or any(c not in full for c in move.carry):
            continue  # reported elsewhere
        along = {full[n] for n in (move.part, *move.carry)}
        mine = [p for p in pieces if p.obj.name in along]
        rest = [p for p in pieces if p.obj.name not in along]
        a, b = ([(v, p.obj.name) for p in group for v in _points(p)] for group in (mine, rest))
        still = Matrix.Identity(4)
        before = max(_deepest(a, still, rest)[0], _deepest(b, still, mine)[0])
        for stage, step in enumerate(chain(move)):
            worst, when = (0.0, None, ""), 0
            for t in (0.25, 0.5, 0.75, 1):
                to = motion(model, move, stage, t)
                for found, back in ((_deepest(a, to, rest), None), (_deepest(b, to.inverted(), mine), to)):
                    if found[0] > worst[0]:
                        spot = back @ found[1] if back else found[1]
                        worst, when = (found[0], spot, found[2] if back else found[3]), t
            rows.append((move, stage, worst[0]))
            if worst[0] > before + DEEP:
                r.warn(f"{move.part}, movement {stage + 1} ({step.label or 'no label'}): at {when:.0%} of the way it is {worst[0]:.3f} "
                       f"studs inside something near ({', '.join(f'{x:.2f}' for x in worst[1])}), with {worst[2]}. "
                       f"Fine only if nobody can see it")
    r.facts["paths"] = rows


def describe(step):
    """One movement in words, in Blender coordinates."""
    text = []
    if step.turn:
        text.append(f"turns {step.turn:g}° around {step.axis if isinstance(step.axis, str) else tuple(step.axis)}")
    if any(step.slide):
        length = math.sqrt(sum(x * x for x in step.slide))
        text.append(f"slides {tuple(round(x, 4) for x in step.slide)}, which is {length:.3f} studs")
    return " and ".join(text) or "stays"


def report(model, facts):
    lines = []
    if "weapon" in facts:
        lines += ["", "## Points for the game", "", "In Blender coordinates, seen from the grip. Measured on the finished model.", "",
                  "| What | Where | Size |", "|---|---|---|"]
        lines += [f"| {a} | {b} | {c} |" for a, b, c in facts["weapon"]]
    if model.weapon and model.moves:
        origin = {p.name: p.origin for p in model.parts}
        lines += ["", "## Movements", "", "In Blender coordinates. A turn is counterclockwise when the axis points at you, around the origin of "
                  "the part. Movements with a number happen in that order, and the origin moves along.", "",
                  "| Part | Origin | Movement | Takes along |", "|---|---|---|---|"]
        for m in model.moves:
            steps = list(chain(m))
            for i, s in enumerate(steps):
                number = f"{i + 1}. " if len(steps) > 1 else ""
                note = f" ({s.label})" if s.label else ""
                lines.append(f"| `{model.name}_{m.part}` | {', '.join(f'{x:g}' for x in origin.get(m.part, ()))} | {number}{describe(s)}{note} | "
                             f"{', '.join(f'`{model.name}_{c}`' for c in m.carry)} |")
    return lines
