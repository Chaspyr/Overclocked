"""Preview sheets. Colors are shown with the Standard view transform, so the palette looks as it is."""
import math
import os
import tempfile
from pathlib import Path

import blf
import bpy
import imbuf
import numpy as np
from mathutils import Matrix, Vector

from . import agent, hold, palette
from . import rig as r15
from .check import HITBOXES, bounds, world_points
from .model import Moved, chain, palette_material
from .shapes import box, direction

BACKGROUND = (118, 130, 150)
PLAYER = 5.15
EYE = 4.5
GAME_FOV = 70          # vertical, Roblox's default
HOLD = 3.3             # height of the grip of a held weapon
FAR = 60               # studs, for the "from far away" picture
FAR_AGENT = 100
PAD, HEAD, TITLE = 8, 30, 44


class Studio:
    """Camera, light and helper objects around the model. The model itself is not changed."""

    def __init__(self, model, objects):
        self.model = model
        self.weapon = model.kind == "weapon"
        self.far = FAR_AGENT if model.kind == "agent" else FAR
        self.visible = [o for o in objects if not o.name.endswith("_Collision")]
        self.collision = [o for o in objects if o.name.endswith("_Collision")]
        self.scene = s = bpy.context.scene
        s.render.engine = "BLENDER_EEVEE"
        s.eevee.taa_render_samples = 8
        s.view_settings.view_transform = "Standard"
        s.view_settings.look = "None"
        s.render.film_transparent = True
        s.render.image_settings.file_format = "PNG"
        s.render.image_settings.color_mode = "RGBA"
        s.render.image_settings.compression = 0
        self.tmp = os.path.join(tempfile.gettempdir(), f"oc_{os.getpid()}.png")

        world = bpy.data.worlds.new("oc_world")
        s.world = world
        world.use_nodes = True
        back = next((n for n in world.node_tree.nodes if n.type == "BACKGROUND"), None)
        back.inputs[0].default_value = (0.80, 0.88, 1.0, 1)
        back.inputs[1].default_value = 0.55
        light = bpy.data.lights.new("oc_sun", "SUN")
        light.energy, light.color, light.angle = 1.9, (1, 0.96, 0.88), 0.02
        self.sun = self._link("oc_sun", light)
        self.cam = self._link("oc_camera", bpy.data.cameras.new("oc_camera"))
        self.cam.data.clip_end = 2000
        s.camera = self.cam

        self.black = self._flat("oc_black", (0, 0, 0))
        self.low, self.high = (Vector(p) for p in bounds(self.visible))
        self.floor_z = -HOLD if self.weapon else min(0.0, self.low.z)
        self.floor = self._helper("oc_floor", [box((400, 400, 0.02), color="Stone Light")], (0, 0, self.floor_z - 0.012))
        body = [box((2 * w, 2 * d, b - a), base=(0, 0, a), color=c, bevel=0.08)
                for (w, d, a, b), c in zip(HITBOXES, ("Ink", "Graphite", "Ink"))]
        body.append(box((0.9, 0.1, 0.25), at=(0, -0.62, 4.6), color="Haze"))
        self.dummy = self._helper("oc_dummy", body, (0, 0, self.floor_z))
        # a pole with one color per stud
        tall = max(6, math.ceil(self.high.z - self.floor_z))
        pole = [box((0.16, 0.16, 1), base=(0, 0, i), color="Graphite" if i % 2 else "Cream Light") for i in range(tall)]
        self.pole = self._helper("oc_pole", pole, (0, 0, self.floor_z))
        self.walls = {}
        if model.kind == "agent":  # an agent must stand out from each of these
            for c in ("Cream", "Sand", "Stone"):
                self.walls[c] = self._helper(f"oc_wall_{c}", [box((60, 0.5, 14), base=(0, 0, 0), color=c)], (0, self.high.y + 1.75, self.floor_z))
        self.glow = []
        for o in self.visible:
            if o.name.endswith("_Glow"):
                self.glow.append((o, o.data.materials[0]))
        self._light_up(True)

    def _link(self, name, data):
        obj = bpy.data.objects.new(name, data)
        self.scene.collection.objects.link(obj)
        return obj

    def _flat(self, name, rgb):
        mat = bpy.data.materials.new(name)
        mat.use_nodes = True
        tree = mat.node_tree
        tree.nodes.clear()
        out, emit = tree.nodes.new("ShaderNodeOutputMaterial"), tree.nodes.new("ShaderNodeEmission")
        emit.inputs[0].default_value = (*rgb, 1)
        tree.links.new(emit.outputs[0], out.inputs[0])
        return mat

    def _helper(self, name, shells, at):
        from .model import Model, Part, make_object
        part = Part("", name, (0, 0, 0), False, False)
        part.shells = shells
        holder = type("M", (), {"name": "oc_helper"})
        obj = make_object(holder, part)
        obj.location = at
        obj.hide_render = True
        return obj

    def _light_up(self, on):
        """Glowing parts shine in previews only. The export keeps the plain palette material."""
        for obj, plain in self.glow:
            if on:
                mat = bpy.data.materials.get("oc_glow")
                if not mat:
                    mat = plain.copy()
                    mat.name = "oc_glow"
                    nodes = mat.node_tree.nodes
                    bsdf = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
                    tex = next(n for n in nodes if n.type == "TEX_IMAGE")
                    mat.node_tree.links.new(tex.outputs[0], bsdf.inputs["Emission Color"])
                    bsdf.inputs["Emission Strength"].default_value = 0.4
                obj.data.materials[0] = mat
            else:
                obj.data.materials[0] = plain

    def clean(self):
        """Leave only the model behind, ready for the export."""
        self._light_up(False)
        for obj in (self.floor, self.dummy, self.pole, self.cam, self.sun, *self.walls.values()):
            bpy.data.objects.remove(obj)
        if os.path.exists(self.tmp):
            os.remove(self.tmp)

    # --- one picture ---
    def _render(self, w, h, background):
        s = self.scene
        s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100
        s.render.filepath = self.tmp
        bpy.ops.render.render(write_still=True)
        image = bpy.data.images.load(self.tmp, check_existing=False)
        px = np.empty(w * h * 4, np.float32)
        image.pixels.foreach_get(px)
        bpy.data.images.remove(image)
        px = px.reshape(h, w, 4)[::-1]
        alpha = px[..., 3:]
        return (px[..., :3] * 255 * alpha + np.array(background) * (1 - alpha)).round().clip(0, 255).astype(np.uint8)

    def _aim(self, view):
        view = Vector(view).normalized()
        self.cam.rotation_euler = (view.to_track_quat("Z", "Y") if abs(view.z) < 0.999
                                   else Matrix.Identity(3).to_quaternion()).to_euler()
        # the light comes from the upper right of the camera, so the front is the bright side
        flat = Vector((view.x, view.y, 0))
        flat = flat.normalized() if flat.length > 0.05 else Vector((0, -1, 0))
        flat.rotate(Matrix.Rotation(math.radians(35), 3, "Z"))
        self.sun.rotation_euler = (flat * 1.1 + Vector((0, 0, 1))).to_track_quat("Z", "Y").to_euler()
        return view

    def fit(self, view, w, h, points=None, ortho=True, background=BACKGROUND, floor=False, margin=1.1, fov=30, per_stud=None):
        """The whole model, or the given points, from one side. per_stud: choose the picture size from this many pixels."""
        view = self._aim(view)
        self.floor.hide_render = not floor
        points = points or [p for o in self.visible for p in world_points(o)]
        rot = self.cam.rotation_euler.to_matrix()
        right, up = rot.col[0], rot.col[1]
        a = np.array([(p.dot(right), p.dot(up), p.dot(view)) for p in points])
        low, high = a.min(0), a.max(0)
        mid = (low + high) / 2
        if per_stud:
            w, h = (max(8, math.ceil(x * margin * per_stud)) for x in (high - low)[:2])
        cam = self.cam.data
        if ortho:
            cam.type = "ORTHO"
            cam.sensor_fit = "AUTO"  # a perspective picture may have left it on the height
            wide = max(high[0] - low[0], (high[1] - low[1]) * w / h) * margin
            cam.ortho_scale = wide if w >= h else wide * h / w
            away = high[2] + 50
        else:
            cam.type = "PERSP"
            cam.sensor_fit = "VERTICAL"
            cam.angle = math.radians(fov)
            t = math.tan(math.radians(fov) / 2) / margin
            away = max((np.abs(a[:, 0] - mid[0]) / (t * w / h) + a[:, 2]).max(),
                       (np.abs(a[:, 1] - mid[1]) / t + a[:, 2]).max())
        self.cam.location = right * mid[0] + up * mid[1] + view * away
        return self._render(w, h, background)

    def eye(self, at, target, w, h, fov=GAME_FOV):
        """What a player sees from a point."""
        at, target = Vector(at), Vector(target)
        self._aim(at - target)
        self.floor.hide_render = False
        self.cam.location = at
        self.cam.data.type = "PERSP"
        self.cam.data.sensor_fit = "VERTICAL"
        self.cam.data.angle = math.radians(fov)
        return self._render(w, h, (191, 224, 242))

    def only(self, state):
        """Show one step of a model with states."""
        shown = self.model.together(self.visible)[state]
        for o in self.visible:
            o.hide_render = o not in shown

    def show_dummy(self, at=None, pole=None):
        self.dummy.hide_render = at is None
        self.pole.hide_render = pole is None
        for obj, p in ((self.dummy, at), (self.pole, pole)):
            if p is not None:
                obj.location = (p[0], p[1], self.floor_z)

    # --- the sheets ---
    def views(self):
        w, h = 620, 500
        d = [b - a for a, b in zip(self.low, self.high)]
        ground = not self.weapon
        return [
            (f"FRONT  {d[0]:.2f} wide, {d[2]:.2f} high", self.fit((0, -1, 0), w, h)),
            (f"SIDE, from +X (its own left)  {d[1]:.2f} deep", self.fit((1, 0, 0), w, h)),
            ("BACK", self.fit((0, 1, 0), w, h)),
            ("SIDE, from -X (its own right)", self.fit((-1, 0, 0), w, h)),
            ("TOP  (front is down)", self.fit((0, 0, 1), w, h)),
            ("ANGLED, front and -X", self.fit((-0.75, -1, 0.55), w, h, ortho=False, floor=ground)),
            ("ANGLED, front and +X", self.fit((0.75, -1, 0.55), w, h, ortho=False, floor=ground)),
            ("ANGLED, back and +X", self.fit((0.75, 1, 0.55), w, h, ortho=False, floor=ground)),
            ("ANGLED, back and -X", self.fit((-0.75, 1, 0.55), w, h, ortho=False, floor=ground)),
        ], 3

    def outline(self):
        layer = bpy.context.view_layer
        layer.material_override = self.black
        views = (("FRONT", (0, -1, 0)), ("SIDE, from +X", (1, 0, 0)), ("TOP", (0, 0, 1)), ("ANGLED", (-0.75, -1, 0.55)))
        out = [(n, self.fit(v, 620, 500, background=(255, 255, 255))) for n, v in views]
        layer.material_override = None
        return out, 2

    def scale(self):
        w, h = 800, 620
        fz, size = self.floor_z, self.high - self.low
        middle = (self.low + self.high) / 2
        if self.weapon:  # from the left of the player who holds it and faces the same way
            side, pole, view = (0, self.high.y + 1.4, 0), (0, self.low.y - 0.6, 0), Vector((1, 0, 0))
        else:
            side, pole, view = (self.high.x + 1.8, middle.y, 0), (self.low.x - 0.8, middle.y, 0), Vector((0, -1, 0))
        self.show_dummy(side, pole)
        points = [p for o in (*self.visible, self.dummy, self.pole) for p in world_points(o)]
        out = [("BESIDE A 5.15-STUD PLAYER  (one color per stud on the pole)", self.fit(view, w, h, points))]
        # as many pixels per stud as from that many studs away on a screen of 1080 pixels high
        per_stud = 1080 / (2 * self.far * math.tan(math.radians(GAME_FOV / 2)))
        far = self.fit(view + Vector((0 if self.weapon else -0.3, -0.3, 0.08)), 0, 0, points, background=(191, 224, 242), per_stud=per_stud)
        if self.weapon:
            self.show_dummy()
            out.append(("IN HAND, FIRST PERSON", self.eye((0.75, 1.9, 0.95), (0.5, -4, 0.2), w, h)))
        else:
            self.show_dummy((middle.x + max(size.x * 0.15, 1.4), self.low.y - 2.5, 0))
            away = max(10.0, 0.9 * max(size))
            at = (middle.x - away * 0.45, self.low.y - away, fz + EYE)
            out.append(("PLAYER IN FRONT, SEEN BY ANOTHER PLAYER",
                        self.eye(at, (middle.x, self.low.y, fz + max(3, size.z * 0.42)), w, h)))
        out.append((f"FROM {self.far} STUDS, as many pixels as on a 1080p screen", _enlarge(far, w, h)))
        self.show_dummy()
        return out, 2

    def details(self):
        out = []
        for c in self.model.closeups:
            r = c.size / 2
            at = Vector(c.at)
            only = self.model.kit.find(self.visible, c.piece) if self.model.kit and c.piece is not None else None
            for o in self.visible:
                o.hide_render = only is not None and o is not only
            if self.model.states:       # piece is then the step to look at
                self.only(c.piece or self.model.states[0])
            at += only.location if only else Vector()
            view = Vector(direction(c.view) if isinstance(c.view, str) else c.view).normalized()
            across = view.orthogonal().normalized()
            points = [at + (across * math.cos(t) + view.cross(across) * math.sin(t)) * r
                      for t in (i * math.pi / 6 for i in range(12))]
            names = [n for n in ((c.moved,) if isinstance(c.moved, str) else c.moved) if n]
            active = [Moved(self.model, m) for m in self.model.moves if m.part in names]
            for a in active:
                a.__enter__()
            label = c.label.upper() + (f"  ({' and '.join(names)} moved)" if names else "")
            out.append((label, self.fit(view, 760, 600, points, ortho=False, margin=1.0, fov=25)))
            for a in reversed(active):
                a.__exit__()
        for o in self.visible:
            o.hide_render = False
        return out, 2 if len(out) < 9 else 3

    def moving(self):
        out = []
        for m in self.model.moves:
            steps = list(chain(m))
            both = [p for o in self.visible for p in world_points(o)]
            for stage in range(len(steps)):
                with Moved(self.model, m, stage) as at:
                    both += [p for o in at.objects for p in world_points(o)]
            turns = next((s for s in steps if s.turn), None)
            along = direction(turns.axis) if turns else Vector((1, 0, 0))
            side = turns is None  # a sliding part is shown from the side, on a weapon from the left, where its player looks
            if not (side and self.weapon) and along.dot(Vector((-0.3, -1, 0.5))) < 0:
                along = -along
            corner = (0.75, 1, 0.55) if self.weapon else (-0.75, -1, 0.55)
            for stage in range(-1, len(steps)):
                label = (steps[max(stage, 0)].label or m.part).upper()
                title = "REST" if stage < 0 else "MOVED" if len(steps) == 1 else f"AFTER MOVEMENT {stage + 1}"
                with Moved(self.model, m, max(stage, 0), 0 if stage < 0 else 1):
                    out.append((f"{label}: {title}", self.fit(corner, 620, 500, both, ortho=False)))
                    out.append((f"{label}: {title}, seen {'from the side' if side else 'along its axis'}", self.fit(along, 620, 500, both)))
        return out, 2

    def face(self):
        """The head, large. This is where an agent becomes a person."""
        head = world_points(bpy.data.objects["Head_Geo"])
        views = (("FACE, FRONT", (0, -1, 0)), ("FACE, ANGLED -X", (-0.7, -1, 0.1)), ("FACE, ANGLED +X", (0.7, -1, 0.1)),
                 ("SIDE, from +X", (1, 0, 0)), ("FROM A LITTLE BELOW", (-0.35, -1, -0.35)), ("FROM BEHIND", (0.6, 1, 0.35)))
        out = [(n, self.fit(v, 760, 760, head, ortho=False, margin=1.05, fov=20)) for n, v in views]
        for studs in (6, 16):  # as many pixels as another player gets
            per_stud = 1080 / (2 * studs * math.tan(math.radians(GAME_FOV / 2)))
            small = self.fit((-0.25, -1, 0), 0, 0, head, background=(191, 224, 242), per_stud=per_stud)
            out.append((f"FROM {studs} STUDS, as many pixels as on a 1080p screen", _enlarge(small, 760, 760)))
        return out, 4

    def against_walls(self):
        """The agent in front of the wall colors: every large part must be clearly darker or more colorful than each of them."""
        near, far = [], []
        per_stud = 1080 / (2 * 60 * math.tan(math.radians(GAME_FOV / 2)))
        for c, wall in self.walls.items():
            wall.hide_render = False
            near.append((f"IN FRONT OF A {c.upper()} WALL", self.eye((-4, -12, EYE), (0, 0, 2.7), 620, 700, 30)))
            small = self.fit((-0.3, -1, 0.05), 0, 0, per_stud=per_stud, margin=1.5)
            far.append((f"{c.upper()}, FROM 60 STUDS, as many pixels as on a 1080p screen", _enlarge(small, 620, 700)))
            wall.hide_render = True
        return near + far, 3

    def bent(self):
        """The skeleton at work. Joints must stay closed and nothing may come loose."""
        out, rig = [], self.model.rig
        for name, turns in r15.POSES.items():
            with r15.Posed(rig, turns) as pose:
                at = lambda b: pose.at[b] @ rig.joints[b]
                for title, view in (("front and -X", (-0.75, -1, 0.3)), ("back and +X", (0.75, 1, 0.3))):
                    out.append((f"{name}, {title}", self.fit(view, 620, 620, ortho=False)))
                if name == "BENT":
                    for title, b, view in (("LEFT ELBOW from outside and behind", "LeftLowerArm", (1, 0.8, 0.1)),
                                           ("LEFT KNEE from outside and in front", "LeftLowerLeg", (1, -0.9, 0.2)),
                                           ("RIGHT ELBOW from below and behind", "RightLowerArm", (-0.5, 1, -0.7)),
                                           ("LEFT HIP from in front", "LeftUpperLeg", (0.5, -1, 0.4))):
                        c = at(b)
                        ball = [c + Vector(d) * 0.55 for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
                        out.append((title, self.fit(view, 620, 620, ball, ortho=False, fov=25)))
        return out, 4

    def turning(self):
        """The head as far as it turns in the game, next to the clothes around the neck."""
        out, rig = [], self.model.rig
        objects = [bpy.data.objects[n] for n in ("Head_Geo", "UpperTorso_Geo")]
        for name, turn in agent.head_turns(self.model.head_turn).items():
            with r15.Posed(rig, {"Head": turn}):
                points = [p for p in world_points(objects[0])] + [p for p in world_points(objects[1]) if p.z > 3.4]
                for title, view in (("side", (1, -0.25, 0.1)), ("behind", (-0.7, 1, 0.5))):
                    out.append((f"HEAD {name}, from the {title}" if title == "side" else f"HEAD {name}, from behind",
                                self.fit(view, 620, 620, points, ortho=False, fov=25)))
        return out, 4

    def _bring(self, path, without=()):
        """The meshes of another export with their own colors, as (object, place). path: seen from Blender/models."""
        before, path, group = set(bpy.data.objects), Path(__file__).resolve().parents[2] / "models" / path, []
        (bpy.ops.import_scene.fbx if path.suffix == ".fbx" else bpy.ops.import_scene.gltf)(filepath=str(path))
        bpy.context.view_layer.update()
        for o in set(bpy.data.objects) - before:
            if o.type != "MESH" or o.name.split(".")[0].endswith(tuple(without) or ("\0",)):
                o.hide_render = True
                continue
            rest = o.matrix_world.copy()
            o.parent = None
            o.matrix_basis = rest
            picture = next(n.image for n in o.data.materials[0].node_tree.nodes if n.type == "TEX_IMAGE")
            mat = palette_material(f"oc_beside_{path.stem}")
            next(n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE").image = picture
            o.data.materials.clear()
            o.data.materials.append(mat)
            group.append((o, rest))
        return group

    def with_gun(self):
        """This agent with a gun of the game in both hands, placed as the game does it, and what the player sees."""
        old, name = set(bpy.data.objects), self.model.holds
        gun = hold.GUNS[name]
        tool = self._bring(gun["file"])
        for o, rest in tool:
            o.matrix_basis = Matrix.Translation(-Vector(gun["grip"])) @ rest
        out = hold.pictures(self, [o for o, _ in tool], None, self.model.name, name, gun["left"], 760, 640,
                            views=(*hold.VIEWS, ("from the right", (-1, -0.5, 0.2))), right=gun["right"], own=(self.model.rig, self.visible))
        for o in set(bpy.data.objects) - old:
            bpy.data.objects.remove(o)
        return out, 4

    def held(self):
        """An agent with the weapon in their hands, and what the player sees."""
        models = Path(self.folder).parent
        if not hold.fbx(models, "surge").exists():
            models = Path(__file__).resolve().parents[2] / "models"
        w = self.model.weapon
        return [p for a in w.agents for p in hold.pictures(self, self.visible, models, a, w.hold, w.left and w.left[0], 760, 640, right=w.right)], 3

    def beside(self):
        """This weapon next to others, at the same scale and in the same light."""
        old, groups = set(bpy.data.objects), [[(o, o.matrix_basis.copy()) for o in self.visible]]
        for path, without in self.model.weapon.beside:
            groups.append(self._bring(path, without))

        def box(group):
            a = np.array([rest @ v.co for o, rest in group for v in o.data.vertices])
            return a.min(0), a.max(0)

        def arrange(rows, gap=0.22):
            """rows: numbers of groups, from top to bottom. The others are hidden."""
            shown, z = [], 0.0
            for group in groups:
                for o, _ in group:
                    o.hide_render = True
            for row in reversed(rows):
                sizes = [box(groups[i]) for i in row]
                y, high = -(sum(b[1] - a[1] for a, b in sizes) + gap * (len(row) - 1)) / 2, 0
                for i, (a, b) in zip(row, sizes):
                    for o, rest in groups[i]:
                        o.matrix_basis = Matrix.Translation((-(a[0] + b[0]) / 2, y - a[1], z - a[2])) @ rest
                        o.hide_render = False
                        shown += [o.matrix_basis @ v.co for v in o.data.vertices]
                    y, high = y + b[1] - a[1] + gap, max(high, b[2] - a[2])
                z += high + gap
            return shown

        w, h, out = 1500, 1000, []
        numbers = list(range(1, len(groups)))
        for label, view in (("FROM THE SIDE", (1, 0, 0)), ("ANGLED, from behind and above", (1, 0.8, 0.6)), ("ANGLED, from the front", (1, -0.8, 0.45))):
            out.append((f"{label}, all at the same scale", self.fit(view, w, h, arrange([numbers[:1], numbers[1:], [0]]))))
        layer = bpy.context.view_layer
        layer.material_override = self.black
        out.append(("BLACK OUTLINES, all at the same scale", self.fit((1, 0, 0), w, h, arrange([numbers[:1], numbers[1:], [0]]), background=(255, 255, 255))))
        layer.material_override = None
        for i in numbers[1:]:
            name = Path(self.model.weapon.beside[i - 1][0]).stem.upper().replace("_", " ")
            out.append((f"CLOSER, NEXT TO THE {name}", self.fit((1, 0.55, 0.45), w, h, arrange([[i], [0]]))))
        for o, rest in groups[0]:
            o.matrix_basis = rest
            o.hide_render = False
        for o in set(bpy.data.objects) - old:
            bpy.data.objects.remove(o)
        return out, 2

    def collisions(self):
        """The simple collision shapes next to the model they stand for."""
        points = [p for o in self.visible + self.collision for p in world_points(o)]
        def show(visible, collision):
            for o in self.visible:
                o.hide_render = not visible
            for o in self.collision:
                o.hide_render = not collision
        out = []
        for name, view in (("FRONT", (0, -1, 0)), ("ANGLED", (-0.75, -1, 0.55))):
            for title, state in (("MODEL", (True, False)), ("COLLISION", (False, True))):
                show(*state)
                out.append((f"{title}, {name}", self.fit(view, 560, 460, points)))
        show(True, False)
        return out, 2

    def sheets(self, folder):
        self.folder = folder
        for o in self.collision:
            o.hide_render = True
        kit, states = self.model.kit, self.model.states

        def step(state, make):
            self.only(state)
            panels = make()
            for o in self.visible:
                o.hide_render = False
            return panels
        def scale():
            """On the floor of the game, when a part of the model is under it."""
            old, place = self.floor_z, self.floor.location.copy()
            if hasattr(self.model.game, "below"):
                self.floor_z, self.floor.location.z = 0.0, -0.012
            out = self.scale()
            self.floor_z, self.floor.location = old, place
            return out
        if states:
            todo = [(f"{name}_{state}", lambda state=state, make=make: step(state, make))
                    for state in states for name, make in (("views", self.views), ("outline", self.outline))]
            todo.append(("scale", lambda: step(states[0], scale)))
        else:
            todo = [("views", self.views), ("outline", self.outline), ("scale", scale)] if not kit or kit.together or len(kit.items) == 1 else []
        if kit and len(kit.items) > 1:
            todo.append(("pieces", lambda: kit.pieces(self)))
        if kit and kit.show:
            todo.append(("examples", lambda: kit.examples(self)))
        if self.model.closeups:
            todo.append(("details", self.details))
        if self.model.rig and set(r15.MESHES) <= {o.name for o in self.visible}:
            todo += [("face", self.face), ("bent", self.bent)]
            if self.model.head_turn:
                todo.append(("head", self.turning))
            if self.model.holds:
                todo.append(("held", self.with_gun))
        if self.walls:
            todo.append(("walls", self.against_walls))
        if self.model.moves:
            todo.append(("moving", self.moving))
        if self.model.weapon:
            todo.append(("held", self.held))
        if self.model.weapon and self.model.weapon.beside:
            todo.append(("beside", self.beside))
        if self.model.cloud:
            todo.append(("game", lambda: self.model.cloud.pictures(self)))
        if self.model.game and hasattr(self.model.game, "sheets"):
            todo += self.model.game.sheets(self)
        elif self.model.game:
            todo.append(("game", lambda: self.model.game.pictures(self)))
        if self.collision:
            todo.append(("collision", self.collisions))
        files = []
        for i, (name, make) in enumerate(todo, 1):
            panels, columns = make()
            path = folder / f"preview_{i}_{name}.png"
            save_sheet(path, f"{self.model.name}: {name}", panels, columns)
            files.append(path)
        return files


def _enlarge(picture, w, h):
    """Blow up without smoothing, so you see exactly the pixels a player gets."""
    ph, pw = picture.shape[:2]
    k = max(1, min(w // pw, h // ph))
    big = picture.repeat(k, 0).repeat(k, 1)[:h, :w]
    out = np.empty((h, w, 3), np.uint8)
    out[:] = (191, 224, 242)
    y, x = (h - big.shape[0]) // 2, (w - big.shape[1]) // 2
    out[y:y + big.shape[0], x:x + big.shape[1]] = big
    return out


def save_sheet(path, title, panels, columns):
    columns = min(columns, len(panels))
    ph, pw = panels[0][1].shape[:2]
    rows = math.ceil(len(panels) / columns)
    width = columns * (pw + PAD) + PAD
    height = TITLE + rows * (ph + HEAD + PAD)
    sheet = np.empty((height, width, 3), np.uint8)
    sheet[:] = (38, 43, 64)
    labels = [(PAD + 4, 30, 24, title)]
    for i, (label, picture) in enumerate(panels):
        x = PAD + (i % columns) * (pw + PAD)
        y = TITLE + (i // columns) * (ph + HEAD + PAD)
        sheet[y + HEAD:y + HEAD + ph, x:x + pw] = picture
        labels.append((x + 4, y + 21, 17, label))
    palette.write_png(path, width, height, [row.tobytes() for row in sheet], level=1)
    ib = imbuf.load(str(path))
    with blf.bind_imbuf(0, ib):
        for x, y, size, text in labels:
            blf.size(0, size)
            blf.color(0, 1, 1, 1, 1)
            blf.position(0, x, height - y, 0)
            blf.draw_buffer(0, text)
    imbuf.write(ib, filepath=str(path))
