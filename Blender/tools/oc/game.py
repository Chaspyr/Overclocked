"""Small things as they appear in the game: an object that is thrown, and a round field put together from loose pieces."""
import math
import random
from dataclasses import dataclass

import bpy
from mathutils import Euler, Matrix, Vector

from .shapes import box

EXACT = 0.001       # studs, for sizes that players judge by
W, H = 960, 640


def _copy(s, obj, matrix):
    new = obj.copy()
    s.scene.collection.objects.link(new)
    new.matrix_basis = matrix
    new.hide_render = False
    return new


@dataclass
class Thrown:
    """Pictures of a small object in the air, turned in several ways, in front of walls."""
    walls: tuple = ("Sand", "Cream")
    away: float = 15                # studs from the eye
    turns: tuple = ((0, 0, 0), (90, 0, 30), (50, 0, 160), (125, 0, 250), (180, 0, 0), (75, 40, 300))  # degrees

    def verify(self, objects, r):
        pass

    def report(self, facts):
        return []

    def pictures(self, s):
        from .render import EYE
        floor, out = s.floor_z, []
        for o in s.visible:
            o.hide_render = True
        s.show_dummy((5.8, 0.8, 0))
        copies = []
        for i, turn in enumerate(self.turns):
            at = Matrix.Translation(((i - (len(self.turns) - 1) / 2) * 1.5, 0, floor + 4.5 + (0.5 if i % 2 else -0.5)))
            turn = Euler([math.radians(a) for a in turn]).to_matrix().to_4x4()
            copies += [_copy(s, o, at @ turn @ o.matrix_basis) for o in s.visible]
        for c in self.walls:
            wall = s._helper("oc_back", [box((80, 0.5, 30), base=(0, 0, 0), color=c)], (0, 4, floor))
            wall.hide_render = False
            eye = Vector((0, -self.away, floor + EYE))
            out.append((f"{c.upper()} WALL, FROM {self.away:g} STUDS, what a player sees", s.eye(eye, (0, 0, floor + EYE), W, H)))
            out.append((f"{c.upper()} WALL, the same, enlarged", s.eye(eye, (0, 0, floor + EYE), W, H, 25)))
            bpy.data.objects.remove(wall)
        for o in copies:
            bpy.data.objects.remove(o)
        for o in s.visible:
            o.hide_render = False
        s.show_dummy()
        return out, 2


@dataclass
class Field:
    """A flat, round field: a border of equal arcs around six-sided plates in a grid.
    edge, plates: the names given to m.part(). The middle of the arc points to -Y, and the plates have flat sides to -Y and +Y."""
    edge: str
    plates: tuple
    inner: float                    # radius of the inside of the border
    outer: float
    edge_height: float
    plate: float                    # between two flat sides
    plate_height: float
    step: float                     # between the centers of two plates
    most: dict                      # most triangles per part name
    pieces: int = 24
    beside: str = ""                # another field of the same kind, to compare with: "coolant_field"

    def grid(self):
        """The centers of the plates that fit inside the border whole, and of all plates with their center inside it."""
        corner = self.plate / math.sqrt(3)
        inside = self.inner * math.cos(math.pi / self.pieces)
        corners = [Vector((math.cos(k * math.pi / 3), math.sin(k * math.pi / 3))) * corner for k in range(6)]
        n = math.ceil(self.outer / self.step) + 2
        every = [Vector((q * self.step * math.sqrt(3) / 2, (r + q / 2) * self.step)) for q in range(-2 * n, 2 * n) for r in range(-3 * n, 3 * n)]
        every = [c for c in every if c.length <= self.inner]
        reach = lambda c: max((c + k).length for k in corners)
        return [c for c in every if reach(c) <= inside], every, max(map(reach, every))

    def _center(self, points):
        """Where the middle of the circle lies, seen from the origin of the arc: found from its two outermost ends."""
        half = math.pi / self.pieces
        low = min(p.z for p in points)
        ends = [min(points, key=lambda p: (round(p.x * way, 5), p.z)) for way in (1, -1)]
        return Vector((sum(p.x for p in ends) / 2, sum(p.y for p in ends) / 2 + self.outer * math.cos(half), low))

    def verify(self, objects, r):
        """objects: the meshes of the exported file, opened again."""
        rows = []
        mesh = {}
        for o in objects:
            at = o.matrix_basis.translation
            mesh[o.data.name] = [o.matrix_basis @ v.co - at for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons]
        find = lambda part: next(v for k, v in mesh.items() if k.endswith(f"_{part}"))
        half = math.pi / self.pieces

        def measure(part, want):
            points, faces = find(part)
            low, high = (Vector([f(p[k] for p in points) for k in range(3)]) for f in (min, max))
            size, count = high - low, sum(len(f) - 2 for f in faces)
            text = lambda v: " × ".join(f"{x:.4f}" for x in v)
            rows.append((f"`{part}`, size", text(size), text(want)))
            rows.append((f"`{part}`, triangles", f"{count}", f"at most {self.most[part]}"))
            if any(abs(a - b) > EXACT for a, b in zip(size, want)):
                r.error(f"Field: {part} is {text(size)} studs, it must be {text(want)}")
            if count > self.most[part]:
                r.error(f"Field: {part} has {count} triangles, the request allows {self.most[part]}")
            if (low + high).length / 2 > EXACT:
                r.error(f"Field: the origin of {part} is not in the center of its bounding box")
            down = 0
            for f in faces:
                a, b, c = (points[i] for i in f[:3])
                if (b - a).cross(c - a).normalized().z < -0.01:
                    down += any(points[i].z > low.z + EXACT for i in f)
            if down:
                r.error(f"Field: the bottom of {part} is not flat")
            return points

        for p in self.plates:
            measure(p, Vector((self.plate * 2 / math.sqrt(3), self.plate, self.plate_height)))
        points = measure(self.edge, Vector((2 * self.outer * math.sin(half), self.outer - self.inner * math.cos(half), self.edge_height)))
        center = self._center(points)
        arc = [p - center for p in points]
        far = [p.xy.length for p in arc if p.xy.length > self.outer - 0.01]
        near = min(p.xy.length for p in arc)
        rows += [("Outer corners of the border, smallest and largest radius", f"{min(far):.4f} and {max(far):.4f}", f"{self.outer:g}"),
                 ("Inner corners of the border, smallest radius", f"{near:.4f}", f"{self.inner:g}"),
                 ("From the middle of the circle to the origin of an edge piece", f"{center.xy.length:.4f}", "")]
        if max(abs(x - self.outer) for x in far) > EXACT or abs(near - self.inner) > EXACT:
            r.error(f"Field: the border runs from {near:.4f} to {min(far):.4f} and {max(far):.4f}, it must be {self.inner:g} to {self.outer:g}")
        # all pieces in a circle: the corners of two neighbors that meet
        cut = lambda p, way: way * p.x * math.cos(half) + p.y * math.sin(half)      # how far a point lies past the end of its piece
        ring = [[Matrix.Rotation(2 * half * k, 3, "Z") @ p for p in arc] for k in range(self.pieces)]
        ends = {way: [i for i, p in enumerate(arc) if cut(p, way) > -0.02] for way in (1, -1)}
        apart = 0
        for k in range(self.pieces):
            a, b = [ring[k][i] for i in ends[1]], [ring[(k + 1) % self.pieces][i] for i in ends[-1]]
            for one, other in ((a, b), (b, a)):
                apart = max([apart] + [min((p - q).length for q in other) for p in one])
        over = 2 * max(cut(p, way) for p in arc for way in (1, -1))
        rows += [(f"Largest gap between corners that meet, {self.pieces} pieces in a circle", f"{apart:.5f}", f"at most {EXACT}"),
                 ("Largest overlap of two neighbors", f"{max(over, 0):.5f}", f"at most {EXACT}")]
        if apart > EXACT or over > EXACT:
            r.error(f"Field: two neighbors in the circle are {apart:.4f} apart or overlap by {max(over, 0):.4f}")
        whole, every, reach = self.grid()
        rows += [("Plates that fit inside the border whole", f"{len(whole)}", ""),
                 ("Plates with their center inside the border", f"{len(every)}, which reach to {reach:.2f} studs from the middle", "")]
        r.facts["game"] = rows

    def report(self, facts):
        rows = facts.get("game", [])
        return ["", "## Pieces of the field", "", "Measured on the exported file, opened again. Sizes are X × Y × Z.", "",
                "| | Measured | Request |", "|---|---|---|", *(f"| {a} | {b} | {c} |" for a, b, c in rows)] if rows else []

    def _compare(self, s, lay_again):
        """This field and another one next to each other, in color and in gray."""
        import numpy as np
        from .render import EYE
        far, rand = self.outer + 1.5, random.Random(5)
        for o in lay_again:
            o.matrix_basis = Matrix.Translation((-far, 0, 0)) @ o.matrix_basis
        other = {o.data.name.split(".")[0]: o for o, _ in s._bring(f"{self.beside}/{self.beside}.glb")}
        for o in other.values():
            o.hide_render = True
        edge = next(o for n, o in other.items() if "edge" in n)
        plates = [o for n, o in sorted(other.items()) if "plate" in n]
        center = self._center([v.co for v in edge.data.vertices])
        for k in range(self.pieces):
            _copy(s, edge, Matrix.Translation((far, 0, 0)) @ Matrix.Rotation(2 * math.pi / self.pieces * k, 4, "Z") @ Matrix.Translation(-center)).name = "oc_field"
        for c in self.grid()[1]:
            o = rand.choice(plates)
            _copy(s, o, Matrix.Translation((c.x + far, c.y, -min(v.co.z for v in o.data.vertices))) @ Matrix.Rotation(rand.randrange(6) * math.pi / 3, 4, "Z")).name = "oc_field"
        s.dummy.location = (-far + 2.5, -2, self.plate_height)
        around = [Vector((x, y, 0)) for x in (-2 * far, 2 * far) for y in (-far, far)]
        views = [(f"NEXT TO {self.beside}, FROM ABOVE", s.fit((0, 0, 1), 2 * W, H, around, margin=1.0)), (f"NEXT TO {self.beside}, FROM 45 STUDS", s.eye((0, -45, EYE), (0, 0, 1), 2 * W, H, 40)),
                 (f"NEXT TO {self.beside}, FROM 100 STUDS and 20 high", s.eye((0, -100, 20), (0, 0, 0), 2 * W, H, 20))]
        for o in other.values():
            bpy.data.objects.remove(o)
        out = []
        for title, q in views:                  # each picture is two panels wide
            gray = np.repeat((q @ np.array([0.299, 0.587, 0.114])).round().astype(np.uint8)[..., None], 3, 2)
            for t, p in ((title, q), (f"{title}, GRAY ONLY", gray)):
                out += [(t, p[:, :W]), ("", p[:, W:])]
        return out

    def pictures(self, s):
        from .render import EYE
        find = lambda part: next(o for o in s.visible if o.name.endswith(f"_{part}"))
        sand = s._helper("oc_sand", [box((600, 600, 0.1), color="Sand")], (0, 0, -0.05))
        away, s.floor.location.z = s.floor.location.z, -50
        sand.hide_render = False
        for o in s.visible:
            o.hide_render = True
        edge, rand = find(self.edge), random.Random(3)
        center = self._center([v.co for v in edge.data.vertices])
        half = math.pi / self.pieces
        for k in range(self.pieces):
            _copy(s, edge, Matrix.Rotation(2 * half * k, 4, "Z") @ Matrix.Translation(-center)).name = "oc_field"

        def lay(c):
            o = find(rand.choice(self.plates))
            low = min(v.co.z for v in o.data.vertices)
            _copy(s, o, Matrix.Translation((c.x, c.y, -low)) @ Matrix.Rotation(rand.randrange(6) * math.pi / 3, 4, "Z")).name = "oc_field"

        whole, every, _ = self.grid()
        for c in whole:
            lay(c)
        s.dummy.hide_render, s.dummy.location = False, (2.5, -2, self.plate_height)
        out = [(f"FIELD, FROM {far} STUDS", s.eye((0, -far, EYE), (0, 0, 1.5 if far < 20 else 2), W, H)) for far in (15, 40)]
        r = self.outer + 0.6
        around = [Vector((r * math.cos(t), r * math.sin(t), 0)) for t in (i * math.pi / 12 for i in range(24))]
        above = lambda: s.fit((0, 0, 1), W, H, around, margin=1.0)
        out.append((f"FROM ABOVE, the {len(whole)} plates that fit inside whole", above()))
        for c in every:
            if c not in whole:
                lay(c)
        out.append((f"FROM ABOVE, all {len(every)} plates with their center inside", above()))
        if self.beside:
            out += self._compare(s, lay_again=[o for o in bpy.data.objects if o.name.startswith("oc_field")])
        s.dummy.hide_render = True
        s.floor.location.z = away
        for o in [o for o in bpy.data.objects if o.name.startswith("oc_field")] + [sand]:
            bpy.data.objects.remove(o)
        for o in s.visible:
            o.hide_render = False
        return out, 2
