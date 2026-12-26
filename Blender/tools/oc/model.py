"""What a model is: its settings, its parts, and how parts become Blender objects."""
import math
import os
import re
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

from . import palette, rig as r15
from .shapes import _Movable, direction

# Triangle targets from Docs/art-direction.md: (lowest, highest) for the whole model.
KINDS = {
    "agent": (8000, 10000),
    "weapon": (2500, 5000),
    "landmark": (5000, 15000),
    "building piece": (300, 2500),
    "medium prop": (500, 2000),
    "small prop": (100, 500),
    "map": (1000, 10000),
    "effect": (20, 6000),
}


@dataclass
class Move:
    """A moving part, shown in its second position on the preview sheet.
    part: the name given to m.part(). turn: degrees around axis through the part's origin. slide: studs (x, y, z).
    Turning is counterclockwise when the axis points at you: a lid with its hinge at the back opens with a
    negative turn around X, a door with its hinge on the left swings outward with a negative turn around Z.
    then: a second Move of the same part that follows, such as a bolt that turns first and slides after that.
    carry: names of parts that come along, such as the cylinder on the crane of a revolver."""
    part: str
    turn: float = 0
    axis: object = "Z"
    slide: tuple = (0, 0, 0)
    label: str = ""
    then: object = None
    carry: tuple = ()


@dataclass
class Closeup:
    """A detail picture. at: the point to look at. size: how many studs fit in the picture.
    view: the direction the camera stands in, seen from the point."""
    label: str
    at: tuple
    size: float
    view: tuple = (-0.6, -1, 0.5)
    moved: object = ""              # the name of a moving part, or several, to look while it is in its last position
    piece: object = None            # the name of a piece of a kit. Then `at` counts from its origin, and the other pieces are hidden


@dataclass
class Model:
    name: str
    kind: str                       # one of KINDS
    size: tuple                     # studs: width X, depth Y, height Z. None with a kit, because every piece has its own box
    max_triangles: int
    colors: list                    # names from the request. The lighter and darker tones are included
    request: str = ""               # path of the request file, seen from the repo root
    origin: str = "bottom center"   # or "custom", with (0, 0, 0) where the request wants it
    moves: list = field(default_factory=list)
    closeups: list = field(default_factory=list)
    allow_reserved: tuple = ()      # only if the request names the reserved color
    allow_floating: tuple = ()      # parts that may hang free, by the name given to m.part()
    export: str = "glb"             # "fbx" for agents: with a rig they get both files
    rig: object = None              # Rig(...), only for agents. Then every part is made with m.body()
    like: str = ""                  # an agent whose skeleton this one must have exactly, such as "surge"
    limits: list = field(default_factory=list)  # Limit(...), the largest sizes per body part in the request
    head_turn: float = 0            # degrees the head must be able to turn up, down and sideways without cutting into the torso
    weapon: object = None           # Weapon(...), for everything a player holds
    map: object = None              # Map(...), for a whole map in blocks. See plan.py
    cloud: object = None            # Cloud(...), the limits of a smoke. See cloud.py
    game: object = None             # Field(...) or Thrown(...), for small things as they appear in the game. See game.py
    kit: object = None              # Kit(...), for loose pieces and everything that must fit a collision box. See kit.py
    states: tuple = ()              # steps that stand in the same place and are never visible together, such as ("whole", "damaged").
                                    # Parts are called "whole_1". max_triangles then counts per step, and every part must hold together by itself
    slack: float = 0                # 0.1 when the request says that sizes may differ by 10%
    grip: tuple = None              # for agents: the middle of the bar the LEFT hand holds. The right hand is the mirror image
    known_problems: list = field(default_factory=list)
    notes: list = field(default_factory=list)  # facts the main session needs, such as the place of a sight or a hand
    rounds: int = 1                 # how many build-look-fix rounds were done
    palette: str = "shared"         # "agent" for the agents from Ping on and the things they hold: Blender/tools/agent_palette.png
    holds: str = ""                 # for an agent: a gun of hold.GUNS, such as "ak47". Makes the sheet `held` with it in both hands
    own_colors: dict = field(default_factory=dict)  # only when the request says so: {"Steel": "282A2E"}, its own picture instead of the palette

    def __post_init__(self):
        if not re.fullmatch(r"[a-z][a-z0-9]*(_[a-z0-9]+)*", self.name):
            raise ValueError(f"Model name {self.name!r} must be lowercase with underscores")
        if self.kind not in KINDS:
            raise ValueError(f"Unknown kind {self.kind!r}. Known: {', '.join(KINDS)}")
        if self.export not in ("glb", "fbx"):
            raise ValueError("export must be 'glb' or 'fbx'")
        if self.rig and (self.kind != "agent" or self.export != "fbx" or self.moves):
            raise ValueError("A rig needs kind='agent', export='fbx' and no moves: its joints move already")
        if self.palette not in ("shared", "agent") or (self.palette == "agent" and self.own_colors):
            raise ValueError("palette must be 'shared' or 'agent', and a model with own_colors has neither")
        self.parts = []
        if self.own_colors:
            palette.own(self.own_colors)

    def together(self, objects):
        """The objects that are visible at the same time: {step: [objects]}. Without steps: all of them, under ""."""
        if not self.states:
            return {"": list(objects)}
        out = {s: [o for o in objects if o.name.startswith(f"{self.name}_{s}_")] for s in self.states}
        if sum(map(len, out.values())) != len(objects) or not all(out.values()):
            raise ValueError(f"Every part must belong to one of the steps {self.states}, with a name such as {self.states[0]}_1")
        return out

    @property
    def picture(self):
        """The color picture of this model."""
        return own_picture(self.name) if self.own_colors else palette.AGENT_FILE if self.palette == "agent" else palette.FILE

    def body(self, name):
        """Start one of the 15 body parts of an agent, such as "LeftUpperArm"."""
        if not self.rig or name not in r15.BODY:
            raise ValueError(f"{name!r} is not a body part, or the model has no rig. Known: {', '.join(r15.BODY)}")
        return self._new(Part(name, f"{name}_Geo", (0, 0, 0), False, False))

    def part(self, name="", origin=(0, 0, 0), glow=False):
        """Start a separate mesh. No name: the main body. origin: the point it turns around, in model space."""
        if self.rig:
            raise ValueError("An agent with a rig has only the 15 parts of m.body()")
        full = "_".join(x for x in (self.name, name, "Glow" if glow else "") if x)
        return self._new(Part(name, full, origin, glow, False))

    def collision(self):
        """The separate collision model: simple boxes only. Make it only if the request asks for it."""
        return self._new(Part("Collision", f"{self.name}_Collision", (0, 0, 0), False, True))

    def _new(self, part):
        if any(p.full == part.full for p in self.parts):
            raise ValueError(f"Two parts are called {part.full}")
        self.parts.append(part)
        return part


class Part(_Movable):
    """One mesh. Shapes are added in model space, wherever the origin is."""

    def __init__(self, name, full, origin, glow, collision):
        self.name, self.full, self.origin = name, full, Vector(origin)
        self.glow, self.is_collision = glow, collision
        self.shells = []
        self.labels = {}

    def add(self, *items, label=""):
        """Add shapes. Returns the first one. label: a name for these shapes, so a Limit can leave them out or measure only them."""
        for item in items:
            self.shells += item.shells
            if label:
                self.labels.setdefault(label, []).extend(item.shells)
        return items[0]


def chain(move):
    """A movement and the ones that follow it."""
    while move:
        yield move
        move = move.then


def motion(model, move, stage=None, t=1.0):
    """What happens to a moving part and everything it carries, on top of where they are at rest: all movements before
    the stage in full, and t of that one. Without a stage: everything in full."""
    at, origin = Matrix.Identity(4), next(p.origin for p in model.parts if p.name == move.part)
    for i, m in enumerate(chain(move)):
        k = 1 if stage is None or i < stage else t if i == stage else 0
        pivot = at @ origin
        at = (Matrix.Translation(pivot + Vector(m.slide) * k) @ Matrix.Rotation(math.radians(m.turn * k), 4, direction(m.axis))
              @ Matrix.Translation(-pivot) @ at)
    return at


class Moved:
    """with Moved(model, move): the part and what it carries stand in their moved position, and go back afterwards."""

    def __init__(self, model, move, stage=None, t=1.0):
        names = (move.part, *move.carry)
        self.at = motion(model, move, stage, t)
        self.objects = [bpy.data.objects[p.full] for p in model.parts if p.name in names]

    def __enter__(self):
        self.rest = [o.matrix_basis.copy() for o in self.objects]
        for o in self.objects:
            o.matrix_basis = self.at @ o.matrix_basis
        return self

    def __exit__(self, *_):
        for o, rest in zip(self.objects, self.rest):
            o.matrix_basis = rest


def own_picture(name):
    """Where the own color picture of a model lies while Blender works on it. run() puts a copy in its folder."""
    return Path(tempfile.gettempdir()) / f"oc_{os.getpid()}" / f"{name}_colors.png"


def palette_material(name, picture=palette.FILE):
    mat = bpy.data.materials.get(name)
    if mat:
        return mat
    image = bpy.data.images.get(picture.name) or bpy.data.images.load(str(picture))
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Metallic"].default_value = 0
    bsdf.inputs["Roughness"].default_value = 1
    tex = nodes.new("ShaderNodeTexImage")
    tex.image = image
    mat.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    return mat


def make_object(model, part):
    """Turn a part into a Blender object, with every face flat and its UVs in the middle of its color cell."""
    verts, faces, colors = [], [], []
    for shell in part.shells:
        s = shell.finished()
        base = len(verts)
        verts += [p - part.origin for p in s.v]
        faces += [tuple(i + base for i in f) for f in s.f]
        colors += s.c
    mesh = bpy.data.meshes.new(part.full)
    mesh.from_pydata([tuple(p) for p in verts], [], faces)
    own, second = any(c in palette.OWN for c in colors), getattr(model, "palette", "shared") == "agent"
    if own and not all(c in palette.OWN for c in colors):
        raise ValueError(f"{part.full} mixes its own colors with those of the palette")
    if own and not part.is_collision:
        colors = [palette.shade(c, p.normal.z) for p, c in zip(mesh.polygons, colors)]
        own_picture(model.name).parent.mkdir(exist_ok=True)
        palette.write_own(own_picture(model.name))
    if not part.is_collision:
        uv = mesh.uv_layers.new(name="UVMap").data
        for poly, color in zip(mesh.polygons, colors):
            u0, v0 = palette.uv_center(color, second)
            n = poly.normal
            a = n.orthogonal().normalized() if n.length > 0 else Vector((1, 0, 0))
            b = n.cross(a)
            pts = [mesh.vertices[mesh.loops[l].vertex_index].co - poly.center for l in poly.loop_indices]
            flat = [(p.dot(a), p.dot(b)) for p in pts]
            # a small copy of the face around the middle of its cell
            k = palette.reach(color, second) / max(max(abs(x), abs(y)) for x, y in flat) if any(map(any, flat)) else 0
            for l, (x, y) in zip(poly.loop_indices, flat):
                uv[l].uv = (u0 + x * k, v0 + y * k)
        mesh.materials.append(palette_material(f"{model.name}_{'Glow' if part.glow else 'Palette'}", own_picture(model.name) if own else palette.AGENT_FILE if second else palette.FILE))
    mesh.polygons.foreach_set("use_smooth", [False] * len(mesh.polygons))
    mesh.update()
    obj = bpy.data.objects.new(part.full, mesh)
    obj.location = part.origin
    bpy.context.scene.collection.objects.link(obj)
    return obj


def signature(model):
    """The same numbers for the same model, to see that a script gives the same result twice."""
    joints = [(k, tuple(v)) for k, v in model.rig.joints.items()] if model.rig else []
    return joints + [(p.full, tuple(p.origin), [([tuple(round(x, 5) for x in v) for v in s.v], s.f, s.c) for s in p.shells])
            for p in model.parts]


def read_request(path, name):
    """The size, triangles and colors of one model in a request file. Missing fields are None."""
    text = Path(path).read_text(encoding="utf-8-sig")
    heads = list(re.finditer(r"(?m)^(##+)\s+(?:\d+\.\s*)?(.*)$", text))
    for i, head in enumerate(heads):
        if re.sub(r"[^a-z0-9]+", "_", head.group(2).strip().lower()).strip("_") == name:
            end = next((h.start() for h in heads[i + 1:] if len(h.group(1)) <= len(head.group(1))), len(text))
            body = text[head.end():end]
            break
    else:
        raise ValueError(f"{path} has no section '## {name}'")

    def line(label):
        m = re.search(rf"(?im)^\s*[-*]?\s*\*\*{label}[^*\n]*\*\*:?\s*(.+)$", body)
        return m.group(1) if m else None

    numbers = lambda s: [float(n.replace(",", "")) for n in re.findall(r"\d[\d,]*(?:\.\d+)?", s or "")]
    # only a real "width × depth × height" counts. "30 high, base 8 × 8" is for a person to compare
    n = r"(\d+(?:\.\d+)?)"
    size = re.search(rf"{n}\s*[a-z]*\s*[×x]\s*{n}\s*[a-z]*\s*[×x]\s*{n}", line("Size") or "", re.I)
    triangles, colors = numbers(line("Triangles")), line("Color")
    return {
        "size": tuple(float(x) for x in size.groups()) if size else None,
        "max_triangles": int(max(triangles)) if triangles else None,
        "colors": colors,
    }
