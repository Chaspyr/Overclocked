"""Finds faces that would flicker and pieces that float."""
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def inside(tree, p):
    """True if p is in the solid: a ray leaves it an odd number of times."""
    hits, o, d = 0, Vector(p), Vector((0.231, 0.541, 0.809)).normalized()
    while hits < 50:
        spot, _, _, _ = tree.ray_cast(o, d)
        if spot is None:
            break
        hits, o = hits + 1, spot + d * 1e-4
    return hits % 2 == 1


def clip(poly, tri):
    """Part of poly inside a counter-clockwise triangle (2D)."""
    for i in range(3):
        a, b = tri[i], tri[(i + 1) % 3]
        side = [(b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) for p in poly]
        out = []
        for k, p in enumerate(poly):
            q, s, t = poly[(k + 1) % len(poly)], side[k], side[(k + 1) % len(poly)]
            if s >= 0:
                out.append(p)
            if s * t < 0:
                out.append(tuple(p[m] + (q[m] - p[m]) * s / (s - t) for m in (0, 1)))
        poly = out
        if len(poly) < 3:
            return []
    return poly


def area(poly):
    return sum(poly[i - 1][0] * p[1] - p[0] * poly[i - 1][1] for i, p in enumerate(poly)) / 2


def inspect(PIECES):
    """Print FLICKER for visible faces on the same plane, and LOOSE for pieces that touch nothing."""
    trees, planes = [], {}
    for n, (verts, faces, colors, part) in enumerate(PIECES):
        bm = bmesh.new()
        vs = [bm.verts.new(v) for v in verts]
        for f, c in zip(faces, colors):
            bm.faces.new([vs[i] for i in f]).material_index = 0
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.faces.ensure_lookup_table()
        tint = dict(enumerate(colors))
        bm.faces.index_update()
        for t in bm.calc_loop_triangles():
            face = t[0].face
            no = (t[1].vert.co - t[0].vert.co).cross(t[2].vert.co - t[0].vert.co)
            if no.length < 1e-6:
                continue
            no.normalize()
            key = tuple(round(v, 2) + 0.0 for v in no) + (round(no.dot(t[0].vert.co), 2),)
            planes.setdefault(key, []).append((n, tint[face.index], [l.vert.co.copy() for l in t], no))
        trees.append(BVHTree.FromBMesh(bm))
        bm.free()
    for tris in planes.values():
        no = tris[0][3]
        u = no.orthogonal().normalized()
        v = no.cross(u)
        flat = [(n, c, [(p.dot(u), p.dot(v)) for p in t]) for n, c, t, _ in tris]
        for i, (n, c, t) in enumerate(flat):
            for m, d, s in flat[:i]:
                if n == m or c == d:
                    continue
                shared = clip(t, s)
                if shared and area(shared) > 0.02:
                    a, b = (sum(p[k] for p in shared) / len(shared) for k in (0, 1))
                    spot = u * a + v * b + no * (no.dot(tris[0][2][0]) + 0.03)
                    if not any(inside(tree, spot) for tree in trees):
                        print("FLICKER %s/%s at f %.1f h %.1f x %.1f" % (PIECES[n][3], PIECES[m][3], spot.y, spot.z, spot.x))
    todo, seen = [0], {0}
    while todo:
        a = todo.pop()
        for b in range(len(trees)):
            if b not in seen and (trees[a].overlap(trees[b]) or inside(trees[a], PIECES[b][0][0]) or inside(trees[b], PIECES[a][0][0])):
                seen.add(b)
                todo.append(b)
    for n in set(range(len(trees))) - seen:
        print("LOOSE %s near f %.1f h %.1f x %.1f" % (PIECES[n][3], PIECES[n][0][0][1], PIECES[n][0][0][2], PIECES[n][0][0][0]))
    print("PIECES", len(PIECES))
