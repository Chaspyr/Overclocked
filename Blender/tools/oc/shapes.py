"""Building blocks for models. Every function returns a closed Shell, or a Group of them.

Units are studs, angles are degrees, up is +Z, the front faces -Y.
Colors are palette names such as "Cream", "Cream Light" or "Cream Dark".
"""
import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector

from . import palette

DIRECTIONS = {
    "front": Vector((0, -1, 0)), "back": Vector((0, 1, 0)),
    "left": Vector((-1, 0, 0)), "right": Vector((1, 0, 0)),
    "top": Vector((0, 0, 1)), "bottom": Vector((0, 0, -1)),
    "X": Vector((1, 0, 0)), "Y": Vector((0, 1, 0)), "Z": Vector((0, 0, 1)),
}


def direction(value):
    """'front', 'X' or any (x, y, z) -> unit vector."""
    return (DIRECTIONS[value] if isinstance(value, str) else Vector(value)).normalized()


def _color(name):
    if name not in palette.CELLS:
        raise ValueError(f"Unknown color {name!r}. Known: {', '.join(palette.NAMES)}")
    return name


def _euler(rot):
    return (Matrix.Rotation(math.radians(rot[2]), 4, "Z")
            @ Matrix.Rotation(math.radians(rot[1]), 4, "Y")
            @ Matrix.Rotation(math.radians(rot[0]), 4, "X"))


class _Movable:
    """Changes everything in .shells and returns itself, so calls can be chained."""
    shells = ()

    def transform(self, matrix):
        flip = matrix.to_3x3().determinant() < 0
        for s in self.shells:
            s.v = [matrix @ p for p in s.v]
            if flip:
                s.f = [tuple(reversed(f)) for f in s.f]
        return self

    def move(self, x=0, y=0, z=0):
        return self.transform(Matrix.Translation((x, y, z)))

    def rotate(self, x=0, y=0, z=0, around=(0, 0, 0)):
        a = Vector(around)
        return self.transform(Matrix.Translation(a) @ _euler((x, y, z)) @ Matrix.Translation(-a))

    def spin(self, angle, axis="Z", around=(0, 0, 0)):
        """Turn around any axis through a point."""
        a = Vector(around)
        turn = Matrix.Rotation(math.radians(angle), 4, direction(axis))
        return self.transform(Matrix.Translation(a) @ turn @ Matrix.Translation(-a))

    def scale(self, x=1, y=1, z=1, around=(0, 0, 0)):
        a = Vector(around)
        return self.transform(Matrix.Translation(a) @ Matrix.Diagonal((x, y, z, 1)) @ Matrix.Translation(-a))

    def mirror(self, axis="X", at=0):
        """Flip across a plane."""
        s = {"X": (-1, 1, 1), "Y": (1, -1, 1), "Z": (1, 1, -1)}[axis]
        return self.scale(*s, around=direction(axis) * at)

    def face(self, side):
        """Turn something built facing the front so it faces another side. Turns around (0, 0, 0)."""
        turn = {"front": (0, 0, 0), "back": (0, 0, 180), "right": (0, 0, 90),
                "left": (0, 0, -90), "top": (-90, 0, 0), "bottom": (90, 0, 0)}[side]
        return self.rotate(*turn)

    def copy(self):
        copies = [Shell(list(s.v), list(s.f), list(s.c)) for s in self.shells]
        return copies[0] if isinstance(self, Shell) else Group(*copies)

    def mirrored(self, axis="X", at=0):
        """This plus its mirror image."""
        return Group(self, self.copy().mirror(axis, at))

    def radial(self, count, axis="Z", around=(0, 0, 0), angle=360):
        """count copies in a circle, including this one."""
        return Group(self, *(self.copy().spin(angle * i / count, axis, around) for i in range(1, count)))

    def array(self, count, step):
        """count copies in a row, including this one."""
        return Group(self, *(self.copy().move(*(Vector(step) * i)) for i in range(1, count)))

    def paint(self, color, where=None):
        """Color all faces, or those where where(center, normal) is true, or the outermost ones on a named side."""
        _color(color)
        for s in self.shells:
            pick = s._picker(where)
            s.c = [color if pick(i) else c for i, c in enumerate(s.c)]
        return self

    def bounds(self):
        pts = [p for s in self.shells for p in s.v]
        return (Vector(min(p[i] for p in pts) for i in range(3)),
                Vector(max(p[i] for p in pts) for i in range(3)))


class Group(_Movable):
    def __init__(self, *items):
        self.shells = [s for item in items for s in item.shells]


class Shell(_Movable):
    """One closed surface: corner points, faces and a palette name per face."""

    def __init__(self, verts, faces, colors):
        self.v = [Vector(p) for p in verts]
        self.f = [tuple(f) for f in faces]
        self.c = [colors] * len(self.f) if isinstance(colors, str) else list(colors)
        for c in set(self.c):
            _color(c)

    @property
    def shells(self):
        return [self]

    def _normal(self, i):
        n = Vector()
        pts = [self.v[k] for k in self.f[i]]
        for a, b in zip(pts, pts[1:] + pts[:1]):
            n += a.cross(b)
        return n.normalized()

    def _center(self, i):
        pts = [self.v[k] for k in self.f[i]]
        return sum(pts, Vector()) / len(pts)

    def _picker(self, where):
        if where is None:
            return lambda i: True
        if isinstance(where, str):
            # the outermost faces on that side, so not the inside of a hollow box
            d = direction(where)
            facing = {i: self._center(i).dot(d) for i in range(len(self.f)) if self._normal(i).dot(d) > 0.985}
            edge = max(facing.values(), default=0) - 1e-3
            chosen = {i for i, reach in facing.items() if reach >= edge}
            return lambda i: i in chosen
        return lambda i: where(self._center(i), self._normal(i))

    def volume(self):
        total = 0.0
        for f in self.f:
            a = self.v[f[0]]
            for i in range(1, len(f) - 1):
                total += a.dot(self.v[f[i]].cross(self.v[f[i + 1]]))
        return total / 6

    def _outward(self):
        if self.volume() < 0:
            self.f = [tuple(reversed(f)) for f in self.f]
        return self

    # --- edits through Blender ---
    def _to_bm(self):
        bm = bmesh.new()
        layer = bm.faces.layers.int.new("cell")
        verts = [bm.verts.new(p) for p in self.v]
        for f, c in zip(self.f, self.c):
            face = bm.faces.new([verts[i] for i in f])
            face[layer] = palette.NAMES.index(c)
        bm.normal_update()
        return bm, layer

    def _from_bm(self, bm):
        layer = bm.faces.layers.int["cell"]
        bm.verts.index_update()
        self.v = [v.co.copy() for v in bm.verts]
        self.f = [tuple(v.index for v in f.verts) for f in bm.faces]
        self.c = [palette.NAMES[f[layer]] for f in bm.faces]
        bm.free()
        return self

    def bevel(self, width, edge=None, angle=40, where=None):
        """Cut the outer edges sharper than angle once. edge: color of the new faces.
        where(midpoint) can limit it to some edges."""
        bm, layer = self._to_bm()
        edges = [e for e in bm.edges
                 if e.calc_face_angle_signed(0) > math.radians(angle)
                 and (where is None or where((e.verts[0].co + e.verts[1].co) / 2))]
        if edges:
            result = bmesh.ops.bevel(bm, geom=edges, offset=width, offset_type="OFFSET", segments=1,
                                     profile=0.5, affect="EDGES", clamp_overlap=True, material=-1)
            if edge:
                for f in result["faces"]:
                    f[layer] = palette.NAMES.index(_color(edge))
            bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
            bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-4)
        return self._from_bm(bm)

    def panel(self, where, inset, depth, color=None, side=None):
        """Sink a panel into each picked face (depth > 0) or raise it (depth < 0).
        where: a side such as "front", which means its outermost faces, or where(center, normal)."""
        pick = self._picker(where)
        chosen = [i for i in range(len(self.f)) if pick(i)]
        if not chosen:
            raise ValueError(f"panel(): no face matches {where!r}")
        bm, layer = self._to_bm()
        bm.faces.ensure_lookup_table()
        faces = [bm.faces[i] for i in chosen]
        if inset > 0:
            bmesh.ops.inset_individual(bm, faces=faces, thickness=inset, use_even_offset=True)
        for face in faces:
            normal = face.normal.copy()
            before = set(bm.faces)
            new = bmesh.ops.extrude_discrete_faces(bm, faces=[face])["faces"][0]
            bmesh.ops.translate(bm, verts=new.verts, vec=normal * -depth)
            if side:
                for f in set(bm.faces) - before - {new}:
                    f[layer] = palette.NAMES.index(_color(side))
            if color:
                new[layer] = palette.NAMES.index(_color(color))
        return self._from_bm(bm)

    def _boolean(self, other, operation):
        objects = []
        for item in (self, other):
            bm = bmesh.new()
            bm.faces.layers.int.new("cell")
            for s in item.shells:
                part, _ = s._to_bm()
                mesh = bpy.data.meshes.new("tmp")
                part.to_mesh(mesh)
                part.free()
                bm.from_mesh(mesh)
                bpy.data.meshes.remove(mesh)
            mesh = bpy.data.meshes.new("tmp")
            bm.to_mesh(mesh)
            bm.free()
            obj = bpy.data.objects.new("tmp", mesh)
            bpy.context.scene.collection.objects.link(obj)
            objects.append(obj)
        mod = objects[0].modifiers.new("cut", "BOOLEAN")
        mod.operation, mod.solver, mod.object = operation, "EXACT", objects[1]
        bpy.context.view_layer.update()
        result = objects[0].evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        bm = bmesh.new()
        bm.from_mesh(result)
        objects[0].evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh_clear()
        for obj in objects:
            mesh = obj.data
            bpy.data.objects.remove(obj)
            bpy.data.meshes.remove(mesh)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
        bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-4)
        if not bm.faces:
            raise ValueError("The cut left nothing")
        return self._from_bm(bm)

    def cut(self, tool):
        """Remove the shape of tool. The new faces get the colors of tool.
        Let the tool stick out past the surface, never end exactly on it."""
        return self._boolean(tool, "DIFFERENCE")

    def join(self, other):
        """Melt another shape into this one, without hidden faces inside."""
        return self._boolean(other, "UNION")

    def finished(self):
        """The same shell with only flat triangles and quads."""
        bm, _ = self._to_bm()
        split = []
        for f in bm.faces:
            if len(f.verts) > 4:
                split.append(f)
            elif len(f.verts) == 4:
                c = f.calc_center_median()
                if max(abs((v.co - c).dot(f.normal)) for v in f.verts) > 1e-4:
                    split.append(f)
        if split:
            bmesh.ops.triangulate(bm, faces=split, quad_method="BEAUTY", ngon_method="BEAUTY")
        return Shell([], [], [])._from_bm(bm)


# --- basic shapes ----------------------------------------------------------------

def raw(verts, faces, color):
    """Your own closed surface. color: one name, or one per face."""
    return Shell(verts, faces, color)._outward()


def box(size, at=(0, 0, 0), color="Cream", bevel=0.0, edge=None, rot=(0, 0, 0), taper=1.0, base=None):
    """size = (width X, depth Y, height Z). at = center, or base = center of the bottom.
    taper: size of the top compared with the bottom, one number or (x, y)."""
    x, y, z = (s / 2 for s in size)
    tx, ty = taper if isinstance(taper, (tuple, list)) else (taper, taper)
    v = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z),
         (-x * tx, -y * ty, z), (x * tx, -y * ty, z), (x * tx, y * ty, z), (-x * tx, y * ty, z)]
    f = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    s = Shell(v, f, color)._outward()
    if bevel:
        s.bevel(bevel, edge)
    if base is not None:
        at = Vector(base) + Vector((0, 0, z))
    return s.transform(Matrix.Translation(Vector(at)) @ _euler(rot))


def prism(points, depth, axis="Y", at=(0, 0, 0), color="Cream", bevel=0.0, edge=None, rot=(0, 0, 0)):
    """Push a 2D outline straight through. The outline may be concave, but not cross itself.
    axis "Y": points are (x, z), the front view. "Z": (x, y), from above. "X": (y, z), the side view.
    The depth is centered on at."""
    to3d = {"Y": lambda a, b, d: (a, d, b), "Z": lambda a, b, d: (a, b, d), "X": lambda a, b, d: (d, a, b)}[axis]
    n = len(points)
    v = [to3d(a, b, -depth / 2) for a, b in points] + [to3d(a, b, depth / 2) for a, b in points]
    f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))]
    f += [((i + 1) % n, i, i + n, (i + 1) % n + n) for i in range(n)]
    s = Shell(v, f, color)._outward()
    if bevel:
        s.bevel(bevel, edge)
    return s.transform(Matrix.Translation(Vector(at)) @ _euler(rot))


def lathe(profile, sides=10, color="Mist", axis="Z", at=(0, 0, 0), ring=False, spin=0, colors=None):
    """Turn an outline of (radius, height) points around an axis. List the points from bottom to top.
    ring=True closes the outline itself, for a tire or a tube. colors: one name per band between points.
    The radius is measured to the corners. A flat side faces -Y."""
    bands = len(profile) if ring else len(profile) - 1
    colors = colors or [color] * bands
    if len(colors) != bands:
        raise ValueError(f"lathe(): {bands} bands need {bands} colors, got {len(colors)}")
    v, rings = [], []
    for r, h in profile:
        if r < 1e-6:
            if ring:
                raise ValueError("lathe(): a ring can't touch its axis")
            rings.append([len(v)])
            v.append((0, 0, h))
        else:
            rings.append(list(range(len(v), len(v) + sides)))
            for i in range(sides):
                a = math.radians(-90 + spin) + 2 * math.pi * (i + 0.5) / sides
                v.append((r * math.cos(a), r * math.sin(a), h))
    f, c = [], []
    for b in range(bands):
        low, high = rings[b], rings[(b + 1) % len(rings)]
        for i in range(sides):
            j = (i + 1) % sides
            if len(low) == 1 and len(high) == 1:
                raise ValueError("lathe(): two points in a row lie on the axis")
            if len(low) == 1:
                f.append((low[0], high[j], high[i]))
            elif len(high) == 1:
                f.append((low[i], low[j], high[0]))
            else:
                f.append((low[i], low[j], high[j], high[i]))
            c.append(colors[b])
    if not ring:
        if len(rings[0]) > 1:
            f.append(tuple(reversed(rings[0])))
            c.append(colors[0])
        if len(rings[-1]) > 1:
            f.append(tuple(rings[-1]))
            c.append(colors[-1])
    s = Shell(v, f, c)._outward()
    turn = Vector((0, 0, 1)).rotation_difference(direction(axis)).to_matrix().to_4x4()
    if axis in ("Y", "back"):  # keep a flat side facing down
        turn = Matrix.Rotation(math.radians(-90), 4, "X")
    elif axis == "front":
        turn = Matrix.Rotation(math.radians(90), 4, "X")
    return s.transform(Matrix.Translation(Vector(at)) @ turn)


def cylinder(r, h, at=(0, 0, 0), color="Mist", sides=10, r2=None, axis="Z", bevel=0.0, edge=None, spin=0, base=None):
    """at = center, or base = center of the lower end. r2: radius of the upper end, 0 for a cone."""
    r2 = r if r2 is None else r2
    p = [(r, -h / 2), (r2, h / 2)]
    c = [color]
    caps = (color, color)
    if bevel:
        edge = edge or color
        p = [(r - bevel, -h / 2), (r, -h / 2 + bevel), (r2, h / 2 - bevel), (r2 - bevel, h / 2)]
        c = [edge, color, edge]
        if r2 <= bevel:
            p, c = p[:2] + [(r2, h / 2)], c[:2]
    s = lathe(p, sides, axis=axis, colors=c, spin=spin)
    if bevel:
        d = direction(axis)
        s.paint(caps[0], lambda _, n: abs(n.dot(d)) > 0.999)
    if base is not None:
        at = Vector(base) + direction(axis) * (h / 2)
    return s.move(*at)


def tube(r, inner, h, at=(0, 0, 0), color="Mist", sides=10, axis="Z", bevel=0.0, edge=None, inside=None, spin=0):
    """A pipe you can look through. inside: color of the inner wall."""
    b, e, i = bevel, edge or color, inside or color
    if b:
        p = [(inner, -h / 2), (r - b, -h / 2), (r, -h / 2 + b), (r, h / 2 - b), (r - b, h / 2), (inner, h / 2)]
        c = [color, e, color, e, color, i]
    else:
        p = [(inner, -h / 2), (r, -h / 2), (r, h / 2), (inner, h / 2)]
        c = [color, color, color, i]
    return lathe(p, sides, axis=axis, at=at, ring=True, colors=c, spin=spin)


def pipe(points, r, color="Stone", sides=8):
    """A solid round bar along a list of points, with clean corners. Keep segments longer than r."""
    pts = [Vector(p) for p in points]
    dirs = [(b - a).normalized() for a, b in zip(pts, pts[1:])]
    up = Vector((0, 0, 1)) if abs(dirs[0].z) < 0.9 else Vector((0, 1, 0))
    u = dirs[0].cross(up).normalized()
    w = u.cross(dirs[0])
    ring = [pts[0] + (u * math.cos(a) + w * math.sin(a)) * r
            for a in (2 * math.pi * (i + 0.5) / sides for i in range(sides))]
    v = list(ring)
    for k, d in enumerate(dirs):
        cut = (d + dirs[k + 1]).normalized() if k + 1 < len(dirs) else d
        if cut.dot(d) < 0.3:
            raise ValueError("pipe(): a corner is too sharp, add a point in between")
        ring = [p + d * ((pts[k + 1] - p).dot(cut) / d.dot(cut)) for p in ring]
        v += ring
    f = [tuple(reversed(range(sides))), tuple(range(len(v) - sides, len(v)))]
    for k in range(len(dirs)):
        a = k * sides
        f += [(a + i, a + (i + 1) % sides, a + sides + (i + 1) % sides, a + sides + i) for i in range(sides)]
    return Shell(v, f, color)._outward()


def cable(start, end, sag, r=0.08, color="Stone Dark", segments=8, sides=6):
    """A hanging cable. sag: how far the middle drops."""
    a, b = Vector(start), Vector(end)
    return pipe([a.lerp(b, t) - Vector((0, 0, sag * 4 * t * (1 - t)))
                 for t in (i / segments for i in range(segments + 1))], r, color, sides)


def blob(size, at=(0, 0, 0), color="Sage", detail=2, uneven=0.0, seed=1):
    """A faceted ball for leaves, clouds and puffs. size = (x, y, z). detail 1: 20 faces, 2: 80 faces."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=detail, radius=0.5)
    bm.verts.index_update()
    rng = random.Random(seed)
    v = [p.co * (1 + rng.uniform(-uneven, uneven)) for p in bm.verts]
    f = [tuple(p.index for p in face.verts) for face in bm.faces]
    bm.free()
    return Shell(v, f, color)._outward().scale(*size).move(*at)


# --- small parts -----------------------------------------------------------------

def bolt(at, facing="front", r=0.12, h=0.08, color="Stone", top=None, sides=6, spin=0):
    """A bolt head on a surface. at: the point on the surface. It sinks in 0.04 so it never floats."""
    c = min(h * 0.4, r * 0.3)
    s = lathe([(r, -0.04), (r, h - c), (r - c, h)], sides, axis=facing, at=at, spin=spin, colors=[color, top or color])
    return s


def louvers(width, height, depth=0.2, count=4, color="Stone", slat="Stone Dark", rim=0.12, bevel=0.03, tilt=35):
    """A vent with slats. Built around (0, 0, 0) facing the front, its back at y = 0. Use .face() and .move()."""
    frame = box((width, depth, height), (0, -depth / 2, 0), color, bevel)
    frame.panel("front", rim, depth * 0.7, color=slat)
    inner = height - 2 * rim
    pitch = inner / count
    blade = box((width - 2 * rim + 0.06, 0.06, pitch * 0.95), (0, 0, 0), color, rot=(-tilt, 0, 0))
    first = blade.move(0, -depth * 0.5, -inner / 2 + pitch / 2)
    return Group(frame, first.array(count, (0, 0, pitch)))
