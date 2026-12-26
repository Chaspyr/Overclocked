"""Automatic checks. They look at the finished Blender objects, not at how the script made them.

Every problem is an error, unless it can be a deliberate choice. Then it is a warning, and the subagent decides.
"""
import math
import re
from collections import Counter, defaultdict

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from . import agent, palette, rig as r15, weapon
from .model import KINDS, Moved, chain, read_request

ROBLOX_MAX_TRIANGLES = 20000
THIN_ERROR, THIN_WARNING = 0.02, 0.05
FLICKER = 0.008  # two colors closer together than this fight for the same pixels
TOUCH = 0.01
RAYS = [Vector(d).normalized() for d in ((0.5773, 0.5774, 0.5774), (-0.3127, 0.8613, 0.4019), (0.2371, -0.4517, 0.8601))]
# Docs/art-direction.md, Agents: half width, half depth, from height, to height
HITBOXES = [(0.6, 0.6, 3.95, 5.15), (1.0, 0.55, 2.05, 3.95), (1.0, 0.55, 0.0, 2.05)]
HITBOX_SLACK = 0.15


class Result:
    def __init__(self):
        self.errors, self.warnings, self.facts = [], [], {}

    def error(self, text):
        self.errors.append(text)

    def warn(self, text):
        self.warnings.append(text)


class Piece:
    """One closed shell inside a mesh, in world space."""

    def __init__(self, obj, faces, points):
        used = sorted({i for f in faces for i in f})
        index = {old: new for new, old in enumerate(used)}
        self.obj = obj
        self.v = [points[i] for i in used]
        self.f = [tuple(index[i] for i in f) for f in faces]
        a = np.array([tuple(p) for p in self.v])
        self.low, self.high = a.min(0), a.max(0)
        self.center = Vector((self.low + self.high) / 2)
        self.tree = BVHTree.FromPolygons(self.v, self.f)
        self.volume, self.area = 0.0, 0.0
        for f in self.f:
            p = self.v[f[0]]
            for i in range(1, len(f) - 1):
                q, r = self.v[f[i]], self.v[f[i + 1]]
                self.volume += p.dot(q.cross(r)) / 6
                self.area += (q - p).cross(r - p).length / 2

    def where(self):
        return f"{self.obj.name} near ({', '.join(f'{x:.2f}' for x in self.center)})"

    def contains(self, point):
        # one ray can pass exactly through an edge, so two must agree, or a third one decides
        first, second = self._inside(point, RAYS[0]), self._inside(point, RAYS[1])
        return first if first == second else self._inside(point, RAYS[2])

    def _inside(self, point, d):
        hits, start = 0, point.copy()
        while hits < 200:
            hit = self.tree.ray_cast(start, d)
            if hit[0] is None:
                break
            hits += 1
            start = hit[0] + d * 1e-4
        return hits % 2 == 1

    def touches(self, other):
        if (self.low - TOUCH > other.high).any() or (other.low - TOUCH > self.high).any():
            return False
        if self.tree.overlap(other.tree):
            return True
        if self.contains(other.v[0]) or other.contains(self.v[0]):
            return True
        return (any(other.tree.find_nearest(p, TOUCH)[0] is not None for p in self.v)
                or any(self.tree.find_nearest(p, TOUCH)[0] is not None for p in other.v))


def triangles(obj):
    obj.data.calc_loop_triangles()
    return len(obj.data.loop_triangles)


def world_points(obj):
    # not matrix_world: Blender only refreshes that after an update
    return [obj.matrix_basis @ v.co for v in obj.data.vertices]


def bounds(objects):
    a = np.array([tuple(p) for o in objects for p in world_points(o)])
    return a.min(0), a.max(0)


def face_colors(mesh):
    """The palette name of every face, or None when its corners are not together inside one named cell."""
    if len(mesh.uv_layers) == 0:
        return [None] * len(mesh.polygons)
    uv = mesh.uv_layers[0].data
    pictures = [n.image.name for m in mesh.materials if m for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image]
    names, own, second = [], any("_colors" in p for p in pictures), any("agent_palette" in p for p in pictures)
    for p in mesh.polygons:
        cells = {palette.name_at(*uv[l].uv, own, second) for l in p.loop_indices}
        names.append(cells.pop() if len(cells) == 1 else None)
    return names


def _split(obj, r):
    """Mesh health. Returns the shells, or [] when the mesh is too broken to go on."""
    mesh, name = obj.data, obj.name
    if not mesh.polygons:
        r.error(f"{name}: the mesh is empty")
        return []
    if any(not math.isfinite(x) for v in mesh.vertices for x in v.co):
        r.error(f"{name}: some points have no valid position")
        return []
    if mesh.validate():
        r.error(f"{name}: Blender had to repair invalid faces or edges")
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.verts.ensure_lookup_table()
    points = world_points(obj)

    def spots(items, center):
        seen = [obj.matrix_basis @ center(i) for i in items[:3]]
        return "; ".join("(" + ", ".join(f"{x:.2f}" for x in p) + ")" for p in seen)

    middle = lambda e: (e.verts[0].co + e.verts[1].co) / 2
    problems = [
        ([v for v in bm.verts if not v.link_faces], lambda v: v.co, "loose points"),
        ([e for e in bm.edges if not e.link_faces], middle, "loose edges"),
        ([e for e in bm.edges if len(e.link_faces) == 1], middle, "open edges, so there is a hole"),
        ([e for e in bm.edges if len(e.link_faces) > 2], middle, "edges shared by more than two faces"),
        ([e for e in bm.edges if len(e.link_faces) == 2 and not e.is_contiguous], middle,
         "edges where one face points out and its neighbor points in"),
        ([f for f in bm.faces if len(f.verts) > 4], lambda f: f.calc_center_median(), "faces with more than four corners"),
        ([f for f in bm.faces if f.calc_area() < 1e-7], lambda f: f.calc_center_median(), "faces without area"),
        ([f for f in bm.faces if f.smooth], lambda f: f.calc_center_median(), "smooth faces, all faces must be flat"),
    ]
    for items, center, text in problems:
        if items:
            r.error(f"{name}: {len(items)} {text}. First at {spots(items, center)}")
    # split into shells
    pieces, todo = [], set(bm.faces)
    while todo:
        stack, found = [todo.pop()], []
        while stack:
            f = stack.pop()
            found.append(f)
            for e in f.edges:
                for g in e.link_faces:
                    if g in todo:
                        todo.discard(g)
                        stack.append(g)
        pieces.append(Piece(obj, [tuple(v.index for v in f.verts) for f in found], points))
    bm.free()
    return pieces


def _thickness(piece, r):
    if piece.volume < 0:
        r.error(f"{piece.where()}: this shape is inside out")
        return
    if piece.area == 0 or piece.volume / piece.area < THIN_ERROR / 4:
        r.error(f"{piece.where()}: this shape has no real thickness")
        return
    thinnest = math.inf
    for f in piece.f:
        a, b, c = (piece.v[i] for i in f[:3])
        n = (b - a).cross(c - a)
        if n.length < 1e-9:
            continue
        n.normalize()
        p = sum((piece.v[i] for i in f), Vector()) / len(f)
        hit = piece.tree.ray_cast(p - n * 1e-4, -n)
        if hit[0] is not None and hit[1].dot(n) < -0.5:
            thinnest = min(thinnest, hit[3])
    if thinnest < THIN_ERROR:
        r.error(f"{piece.where()}: only {thinnest:.3f} studs thick, the least is {THIN_ERROR}")
    elif thinnest < THIN_WARNING:
        r.warn(f"{piece.where()}: only {thinnest:.3f} studs thick, which may look spindly")


def _flicker(objects, r, when=""):
    """Two different colors in the same plane, on top of each other."""
    tri, normal, offset, color, owner = [], [], [], [], []
    for k, o in enumerate(objects):
        pts, names = world_points(o), face_colors(o.data)
        o.data.calc_loop_triangles()
        for t in o.data.loop_triangles:
            a, b, c = (pts[i] for i in t.vertices)
            n = (b - a).cross(c - a)
            if n.length < 1e-7:
                continue
            n.normalize()
            tri.append((tuple(a), tuple(b), tuple(c)))
            normal.append(tuple(n))
            offset.append(n.dot(a))
            color.append(names[t.polygon_index])
            owner.append(o.name)
    if not tri:
        return
    tri, normal, offset = np.array(tri), np.array(normal), np.array(offset)
    ids = {c: i for i, c in enumerate(set(color))}
    # a glowing part next to a plain part of the same color flickers too
    key = np.array([ids[c] * 2 + w.endswith("_Glow") for c, w in zip(color, owner)])
    low, high = tri.min(1), tri.max(1)
    order = np.argsort(offset)
    sorted_offset = offset[order]
    found = []
    for i in range(len(tri)):
        a = np.searchsorted(sorted_offset, offset[i])
        b = np.searchsorted(sorted_offset, offset[i] + FLICKER, side="right")
        near = order[a:b]
        near = near[(near != i) & (key[near] != key[i])]
        near = near[(normal[near] @ normal[i]) > 0.9998]
        near = near[((low[near] < high[i] - 1e-4) | (high[near] - low[near] < 1e-3)).all(1)
                    & ((high[near] > low[i] + 1e-4) | (high[near] - low[near] < 1e-3)).all(1)]
        for j in near:
            if _overlap(tri[i], tri[j], normal[i]):
                found.append((i, j))
                break
    spots = {}
    for i, j in found:
        p = tuple(round(float(x), 1) for x in tri[i].mean(0))
        spots.setdefault((owner[i], color[i], owner[j], color[j]), p)
    for (o1, c1, o2, c2), p in list(spots.items())[:8]:
        r.error(f"Flicker{when}: {c1} on {o1} and {c2} on {o2} lie in the same plane near {p}. "
                f"Move one at least 0.02 studs, or sink it in")


def _overlap(t1, t2, n):
    """Do two triangles in one plane share area? Tested on every edge direction."""
    for t in (t1, t2):
        for k in range(3):
            axis = np.cross(n, t[(k + 1) % 3] - t[k])
            length = np.linalg.norm(axis)
            if length < 1e-9:
                continue
            axis /= length
            a, b = t1 @ axis, t2 @ axis
            if min(a.max(), b.max()) - max(a.min(), b.min()) < 2e-3:
                return False
    return True


def _connected(model, pieces, r):
    free = {p.full for p in model.parts if p.name in model.allow_floating}
    pieces = [p for p in pieces if p.obj.name not in free]
    group = list(range(len(pieces)))

    def root(i):
        while group[i] != i:
            i = group[i]
        return i

    for i, a in enumerate(pieces):
        for j in range(i):
            if root(i) != root(j) and a.touches(pieces[j]):
                group[root(i)] = root(j)
    groups = defaultdict(list)
    for i, p in enumerate(pieces):
        groups[root(i)].append(p)
    for g in sorted(groups.values(), key=lambda g: -sum(p.area for p in g))[1:][:8]:
        r.error(f"{g[0].where()}: {len(g)} shape(s) float free and touch nothing else")

    seen = {}
    for p in pieces:
        k = (tuple(np.round(p.low, 3)), tuple(np.round(p.high, 3)), len(p.f), round(p.volume, 4))
        if k in seen:
            r.error(f"{p.where()}: the same shape is there twice")
        seen[k] = p


def _look(model, obj, r):
    """Names, transforms, material and colors of one object. Returns the area per color."""
    name, mesh = obj.name, obj.data
    if model.rig:
        if name not in r15.MESHES:
            r.error(f"{name}: this is not one of Roblox's 15 body parts")
    elif not re.fullmatch(rf"{model.name}(_[A-Za-z0-9]+)*", name):
        r.error(f"{name}: the name must start with {model.name} and use only letters, numbers and underscores")
    if mesh.name != name:
        r.error(f"{name}: its mesh is called {mesh.name}, so the name is not unique")
    if tuple(obj.scale) != (1, 1, 1) or any(abs(a) > 1e-6 for a in obj.matrix_basis.to_euler()):
        r.error(f"{name}: rotation and scale are not applied")
    if obj.modifiers or obj.parent or obj.constraints:
        r.error(f"{name}: has a modifier, parent or constraint left on it")
    if len(mesh.uv_layers) != 1:
        r.error(f"{name}: has {len(mesh.uv_layers)} UV maps, it must be 1")
    glow = name.endswith("_Glow")
    wanted = f"{model.name}_{'Glow' if glow else 'Palette'}"
    slots = [m.name if m else "none" for m in mesh.materials]
    if slots != [wanted]:
        r.error(f"{name}: has material {slots}, it must be only {wanted}")
    elif [n.image.filepath and bpy.path.basename(n.image.filepath) for n in mesh.materials[0].node_tree.nodes
          if n.type == "TEX_IMAGE" and n.image] != [picture := model.picture.name]:
        r.error(f"{name}: its material does not use {picture}")
    area = Counter()
    for p, c in zip(mesh.polygons, face_colors(mesh)):
        area[c] += p.area
    if None in area:
        r.error(f"{name}: some faces are not inside one color cell")
    return area


def _in_sight(objects, pieces):
    """The area per color that is not hidden inside another shape, such as the ball of a joint inside a sleeve."""
    seen, low, high = Counter(), np.array([p.low for p in pieces]), np.array([p.high for p in pieces])
    for o in objects:
        pts, names = world_points(o), face_colors(o.data)
        o.data.calc_loop_triangles()
        for t in o.data.loop_triangles:
            a, b, c = (pts[i] for i in t.vertices)
            n = (b - a).cross(c - a)
            if n.length < 1e-9:
                continue
            middle, part = (a + b + c) / 3, n.length / 8
            for p in (middle, (a + middle) / 2, (b + middle) / 2, (c + middle) / 2):
                p = p + n.normalized() * 0.003
                q = np.array(p)
                if not any(pieces[i].contains(p) for i in np.flatnonzero(((q > low) & (q < high)).all(1))):
                    seen[names[t.polygon_index]] += part
    return seen


def _shares(area, r):
    """Docs/art-direction.md, Players and weapons: how much of an agent is accent and skin."""
    total = sum(area.values()) or 1
    share = lambda test: sum(a for c, a in area.items() if c and test(palette.base(c))) / total
    r.facts["shares"] = shares = {
        "Accent": (share(lambda c: c in palette.ACCENTS), 0.10, 0.15),
        "Skin": (share(lambda c: c.startswith("Skin")), 0.10, 0.20)}
    for label, (got, least, most) in shares.items():
        if not least <= round(got, 2) <= most:
            r.warn(f"{label}: {got:.0%} of the visible surface, the target is {least:.0%} to {most:.0%}")


def _colors(model, area, r):
    allowed = set(model.colors) | set(model.allow_reserved)
    unknown = allowed - set(palette.AGENT_CELLS if model.palette == "agent" else palette.CELLS)
    if unknown:
        r.error(f"Colors not in the palette: {', '.join(sorted(unknown))}")
    for c in sorted(c for c in area if c):
        if c in palette.RESERVED and c not in model.allow_reserved:
            r.error(f"{c} is reserved for gameplay and may not be used here")
        elif c not in allowed and palette.base(c) not in allowed:
            r.error(f"{c} is used, but the model's colors are {', '.join(sorted(allowed))}")
    total = sum(area.values()) or 1
    unused = [c for c in model.colors if not any(a and palette.base(a) == palette.base(c) for a in area)]
    if unused:
        r.warn(f"Asked for but not used: {', '.join(unused)}")
    if model.kind == "weapon":
        wrong = [c for c in palette.ACCENTS if area[c]]
        if wrong:
            r.error(f"{', '.join(wrong)} belongs to an agent, not on a weapon")
        light = sorted(c for c in area if c and palette.base(c) in palette.ENVIRONMENT)
        if light:
            r.warn(f"{', '.join(light)}: a base weapon has only Graphite, Ink and Gunmetal")
    if model.kind not in ("agent", "weapon", "effect"):
        strong = sum(a for c, a in area.items() if c and palette.base(c) in {**palette.PLAYERS, **palette.PEOPLE, **palette.MORE}) / total
        if strong > 0.08:
            r.warn(f"{strong:.0%} of the surface has a player color. Scenery may use those only on small parts")


def _agent(objects, r):
    out = 0
    for o in objects:
        for p in world_points(o):
            if not any(abs(p.x) <= w + HITBOX_SLACK and abs(p.y) <= d + HITBOX_SLACK
                       and a - HITBOX_SLACK <= p.z <= b + HITBOX_SLACK for w, d, a, b in HITBOXES):
                out += 1
    if out:
        r.error(f"{out} points of the agent are outside the hitboxes plus {HITBOX_SLACK} studs")


def _against_request(model, root, r):
    if not model.request:
        r.warn("No request file given, so size, triangles and colors are only checked against the script")
        return
    wanted = read_request(root / model.request, model.name)
    if model.kit:
        r.warn("Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand")
    for key, mine in () if model.kit else (("size", tuple(float(x) for x in getattr(model.game, "asked", model.size))), ("max_triangles", model.max_triangles)):
        if wanted[key] is None:
            r.warn(f"Could not read {key} from the request. Compare it by hand")
        elif wanted[key] != mine:
            r.error(f"The request says {key} {wanted[key]}, the script says {mine}")
    if wanted["colors"] is None:
        r.warn("Could not read the colors from the request. Compare them by hand")
    elif "palette only" not in wanted["colors"].lower():  # otherwise every color that is not reserved is fine
        text = wanted["colors"].lower()
        for c in list(model.colors) + list(model.allow_reserved):
            if palette.base(c) in palette.ACCENTS and "accent" in text:
                continue                                        # "the accent" of the agent, without its name
            if palette.base(c).lower() not in text:             # "in a tone that is only a little different" is for a person to judge
                (r.warn if model.kit or " tone " in text else r.error)(f"{c} is not among the colors in the request: {wanted['colors']}")


def check(model, objects, root):
    r = Result()
    visible = [o for o in objects if not o.name.endswith("_Collision")]
    collision = [o for o in objects if o.name.endswith("_Collision")]
    if not visible:
        r.error("The model has no visible mesh")
        return r

    pieces, broken = [], False
    for o in visible:
        before = len(r.errors)
        found = _split(o, r)
        broken = broken or len(r.errors) > before
        pieces += found
    if any(not o.data.polygons or not math.isfinite(sum(sum(v.co) for v in o.data.vertices)) for o in visible):
        return r  # nothing below can be measured
    for p in pieces:
        _thickness(p, r)
    if broken:
        r.warn("Floating and double shapes were not checked, because a mesh is broken")
    elif model.rig or model.kit or model.states:  # every part moves on its own, so its shapes must hold together without the others
        for o in visible:
            _connected(model, [p for p in pieces if p.obj == o], r)
    else:
        _connected(model, pieces, r)
    for state, group in model.together(visible).items():
        _flicker(group, r, f" in step {state}" if state else "")
    known = len(r.errors)
    for move in model.moves if not any(e.startswith("Flicker") for e in r.errors) else ():
        names = {p.name for p in model.parts if bpy.data.objects.get(p.full)}
        for stage, _ in enumerate(chain(move)):
            if {move.part, *move.carry} <= names and len(r.errors) == known:
                with Moved(model, move, stage):
                    _flicker(visible, r, f" when {move.part} has moved")

    area = Counter()
    for o in visible:
        area += _look(model, o, r)
    _colors(model, area, r)
    if model.kind == "agent" and not broken:
        area = _in_sight(visible, pieces)
        _shares(area, r)
    if len({o.name for o in objects}) != len(objects):
        r.error("Two objects have the same name")

    count = {o.name: triangles(o) for o in objects}
    total = max(sum(count[o.name] for o in group) for group in model.together(visible).values())
    for n, c in count.items():
        if c > ROBLOX_MAX_TRIANGLES:
            r.error(f"{n}: {c:,} triangles, Roblox allows {ROBLOX_MAX_TRIANGLES:,}")
    if not model.kit and total > model.max_triangles:
        r.error(f"{total:,} triangles, the request allows {model.max_triangles:,}")
    low, high = KINDS[model.kind]
    if not model.kit and not low <= total <= high:
        r.warn(f"{total:,} triangles, the target for a {model.kind} is {low:,} to {high:,}")

    a, b = bounds(visible)
    size = b - a
    for axis, got, want in zip(("width", "depth", "height"), size, model.size or ()):
        if abs(got - want) > max(0.02 * want, 0.05, model.slack * want + 1e-6):
            r.error(f"The {axis} is {got:.2f} studs, it must be {want:g}")
    if model.kit:
        pass  # measured per piece
    elif model.origin == "bottom center":
        if abs(a[2]) > 0.01:
            r.error(f"The lowest point is at height {a[2]:.3f}, it must be 0")
        for axis, i in (("X", 0), ("Y", 1)):
            if abs(a[i] + b[i]) / 2 > max(0.01 * size[i], 0.03):
                r.error(f"The origin is {(a[i] + b[i]) / 2:.3f} studs from the center along {axis}")
    elif (a > 0).any() or (b < 0).any():
        r.warn("The origin lies outside the model")
    if model.kind == "agent":
        _agent(visible, r)
    if model.rig:
        missing = sorted(set(r15.MESHES) - {o.name for o in visible})
        if missing:
            r.error(f"Missing body parts: {', '.join(missing)}")
        elif not broken:
            own = {o.name: [p for p in pieces if p.obj == o] for o in visible}
            r15.check_rig(model, own, count, r)
            agent.check_limits(model, r)
            if model.head_turn:
                agent.check_head(model, own, r)
            if model.grip:
                agent.check_grip(model, own, r)
    for move in model.moves:
        for name in (move.part, *move.carry):
            if not any(p.name == name for p in model.parts):
                r.error(f"The moving part {name!r} does not exist")
        if any(m.part != move.part for m in chain(move)):
            r.error(f"The movements that follow each other after {move.part!r} must all be of that part")
    for c in model.closeups:
        if model.kit and c.piece is None and not model.kit.together:
            r.error(f"The closeup {c.label!r} needs piece=, the name of the piece it looks at")
        for name in (c.moved,) if isinstance(c.moved, str) else c.moved:
            if name and not any(move.part == name for move in model.moves):
                r.error(f"The closeup {c.label!r} wants {name!r} moved, but no Move has that part")
    if model.weapon and not broken:
        weapon.check_weapon(model, pieces, r)
        weapon.check_paths(model, pieces, r)
    if len(model.closeups) < 2 and model.kind != "map":
        r.error("Give at least two closeups, so the details can be judged")

    for o in collision:
        for p in _split(o, r):
            if p.volume <= 0:
                r.error(f"{p.where()}: this collision shape is inside out or flat")
            for f in p.f:
                q = p.v[f[0]]
                n = (p.v[f[1]] - q).cross(p.v[f[2]] - q)
                if n.length > 1e-9 and max((v - q).dot(n.normalized()) for v in p.v) > 0.01:
                    r.error(f"{p.where()}: collision shapes must be simple and bulge outward everywhere")
                    break

    _against_request(model, root, r)
    r.facts.update(size=tuple(float(x) for x in size), low=tuple(map(float, a)), high=tuple(map(float, b)),
                   total=total, triangles=count, shapes=len(pieces), area=area)
    return r
