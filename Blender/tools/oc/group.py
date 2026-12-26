"""One sheet with several finished models together at true size. It opens their GLB files, so it shows what was delivered."""
import inspect
import math
import sys
from pathlib import Path
from types import SimpleNamespace

import bpy
from mathutils import Matrix, Vector

from . import hold, render, rig as r15


def group(title, places, eyes, near, width=1100, height=700, missing_ok=False, holding=None):
    """places: {model: (x, y, z, turn around Z in degrees)}. eyes: [(label, from, to, field of view)], what a player sees.
    near: the models for the pictures from close by. holding: an agent with a weapon in both hands, as
    dict(agent=, weapon=, views=[(label, view)], and the settings of hold.pose())."""
    folder = Path(inspect.stack()[1].filename).resolve().parent
    bpy.ops.wm.read_factory_settings(use_empty=True)
    objects = {}
    for name, (x, y, z, turn) in places.items():
        path = folder.parent / name / f"{name}.glb"
        if missing_ok and not path.exists():
            print(f"oc> WARNING {name} is missing")
            continue
        old = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(path))
        bpy.context.view_layer.update()
        objects[name] = [o for o in set(bpy.data.objects) - old if o.type == "MESH"]
        for o in objects[name]:
            at = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(turn), 4, "Z") @ o.matrix_world
            o.parent = None
            o.matrix_basis = at
    everything = [o for group_ in objects.values() for o in group_]
    studio = render.Studio(SimpleNamespace(kind="group"), everything)
    points = lambda names: [p for n in names if n in objects for o in objects[n] for p in render.world_points(o)]
    panels = [("ALL TOGETHER, true size", studio.fit((-0.35, -1, 0.3), width, height, ortho=False, floor=True, margin=1.04)),
              ("FROM THE FRONT, true size", studio.fit((0, -1, 0), width, height, margin=1.04))]
    panels += [(label, studio.eye(at, to, width, height, fov)) for label, at, to, fov in eyes]
    for label, view in (("CLOSE BY", (-0.5, -1, 0.35)), ("CLOSE BY, from the other side", (0.7, -1, 0.35))):
        hidden = [o for n, group_ in objects.items() if n not in near for o in group_]
        for o in hidden:
            o.hide_render = True
        panels.append((label, studio.fit(view, width, height, points(near), ortho=False, floor=True)))
        for o in hidden:
            o.hide_render = False
    if holding and holding["agent"] in objects and holding["weapon"] in objects:
        panels += _holding(studio, objects, folder.parent, width, height, **holding)
    path = folder / f"preview_{folder.name}.png"
    render.save_sheet(path, title, panels, 2)
    print("oc> LOOK AT", path)
    sys.stdout.flush()


def _open(path):
    """The meshes of a GLB, loose from anything else and where the file puts them."""
    old = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path))
    bpy.context.view_layer.update()
    meshes = [o for o in set(bpy.data.objects) - old if o.type == "MESH"]
    for o in meshes:
        at = o.matrix_world.copy()
        o.parent = None
        o.matrix_basis = at
    return meshes


def lineup(title, names, holding=(), gap=2.5, width=900, height=900, columns=3, far=100, stand_up=False):
    """Finished agents next to each other at true size, from the front, side and back, and as black outlines.
    holding: a list of dicts as for group(). far: studs for the small outlines. stand_up: for objects with their origin in the
    middle, so that they stand on the same ground. Then every outline shows them angled as well."""
    folder = Path(inspect.stack()[1].filename).resolve().parent
    bpy.ops.wm.read_factory_settings(use_empty=True)
    objects = {n: _open(folder.parent / n / f"{n}.glb") for n in names}
    for group_ in objects.values() if stand_up else ():
        low = min(p.z for o in group_ for p in render.world_points(o))
        for o in group_:
            o.matrix_basis = Matrix.Translation((0, 0, -low)) @ o.matrix_basis
    rest = {o: o.matrix_basis.copy() for group_ in objects.values() for o in group_}
    studio = render.Studio(SimpleNamespace(kind="group" if stand_up else "agent"), list(rest))
    views = (("FRONT", (0, -1, 0)), ("SIDE, from their own left", (1, 0, 0)), ("BACK", (0, 1, 0)))

    def stand(view):  # the first name on the left of the picture
        right = Vector((0, 0, 1)).cross(Vector(view)).normalized()
        for i, group_ in enumerate(objects.values()):
            for o in group_:
                o.matrix_basis = Matrix.Translation(right * gap * (i - (len(names) - 1) / 2)) @ rest[o]
    panels, layer = [], bpy.context.view_layer
    order = ", ".join(names)
    for label, view in views:
        stand(view)
        panels.append((f"{label}: {order}", studio.fit(view, width, height, margin=1.06)))
    layer.material_override = studio.black
    views += (("ANGLED", (-0.75, -1, 0.55)),) if stand_up else ()
    for label, view in views:
        stand(view)
        panels.append((f"OUTLINE, {label.lower()}", studio.fit(view, width, height, margin=1.06, background=(255, 255, 255))))
    per_stud = 1080 / (2 * far * math.tan(math.radians(render.GAME_FOV / 2)))
    for label, view in views:
        stand(view)
        small = studio.fit(view, 0, 0, per_stud=per_stud, background=(191, 224, 242))
        panels.append((f"OUTLINE FROM {far} STUDS, {label.lower()}", render._enlarge(small, width, height)))
    layer.material_override = None
    for label, view in (("ANGLED, front", (-0.5, -1, 0.25)), ("ANGLED, front, other side", (0.5, -1, 0.25)), ("ANGLED, back", (0.5, 1, 0.3))):
        stand(view)
        panels.append((label, studio.fit(view, width, height, ortho=False, floor=True)))
    for one in holding:
        panels += _holding(studio, objects, folder.parent, width, height, **one)
    path = folder / f"preview_{folder.name}.png"
    render.save_sheet(path, title, panels, columns)
    print("oc> LOOK AT", path)
    sys.stdout.flush()


def arsenal(title, rows, holding, width=1500, height=1000):
    """Finished weapons at true size next to each other: from the side, angled and as outlines, also as small as from 30 and 60 studs.
    rows: names from top to bottom, as a list of columns. holding: (agent, weapon, kind of hold, where the left hand holds or None)."""
    folder = Path(inspect.stack()[1].filename).resolve().parent
    models = folder.parent
    bpy.ops.wm.read_factory_settings(use_empty=True)
    objects = {n: _open(models / n / f"{n}.glb") for column in rows for n in column}
    rest = {o: o.matrix_basis.copy() for group_ in objects.values() for o in group_}
    studio = render.Studio(SimpleNamespace(kind="weapon"), list(rest))
    studio.floor_z = 0
    layer = bpy.context.view_layer

    def lay_out(view, gap=0.35):
        """Every weapon in its own place in the picture, seen from view."""
        rot = Vector(view).to_track_quat("Z", "Y").to_matrix()
        right, up, left_edge = rot.col[0], rot.col[1], 0.0
        for o, m in rest.items():
            o.matrix_basis = m
        for column in rows:
            spans = {}
            for n in column:
                points = [p for o in objects[n] for p in render.world_points(o)]
                spans[n] = [f(p.dot(d) for p in points) for d in (right, up) for f in (min, max)]
            wide, top = max(s[1] - s[0] for s in spans.values()), 0.0
            total = sum(s[3] - s[2] for s in spans.values()) + gap * (len(column) - 1)
            top = total / 2
            for n in column:
                x0, x1, y0, y1 = spans[n]
                shift = right * (left_edge + (wide - (x1 - x0)) / 2 - x0) + up * (top - y1)
                top -= y1 - y0 + gap
                for o in objects[n]:
                    o.matrix_basis = Matrix.Translation(shift) @ rest[o]
            left_edge += wide + gap * 1.5

    order = "; ".join(", ".join(c) for c in rows)
    side, angled = (1, 0, 0), (0.8, 0.75, 0.45)
    panels = []
    for label, view in ((f"FROM THE LEFT, true size: {order}", side), ("ANGLED, as the player sees them", angled), ("ANGLED, from the front", (0.8, -0.9, 0.35))):
        lay_out(view)
        panels.append((label, studio.fit(view, width, height, margin=1.05)))
    layer.material_override = studio.black
    for label, view in (("OUTLINES, from the side", side), ("OUTLINES, angled from the front", (0.8, -0.9, 0.35))):
        lay_out(view)
        panels.append((label, studio.fit(view, width, height, margin=1.05, background=(255, 255, 255))))
    for studs in (30, 60):
        per_stud = 1080 / (2 * studs * math.tan(math.radians(render.GAME_FOV / 2)))
        lay_out(side)
        small = studio.fit(side, 0, 0, per_stud=per_stud, background=(191, 224, 242))
        panels.append((f"OUTLINES FROM {studs} STUDS, as many pixels as on a 1080p screen", render._enlarge(small, width, height)))
    layer.material_override = None
    path = folder / f"preview_{folder.name}.png"
    render.save_sheet(path, title, panels, 2)
    print("oc> LOOK AT", path)
    for o, m in rest.items():
        o.matrix_basis = m
        o.hide_render = True
    panels = []
    for agent, name, kind, left in holding:
        found = hold.pictures(studio, objects[name], models, agent, kind, left, 760, 640)
        for label, picture in found:
            if "BEHIND" not in label and "FROM THE RIGHT" not in label:
                panels.append((f"{name.upper()}: {label}", picture))
    path = folder / "preview_holding.png"
    render.save_sheet(path, f"{title}: held by the agents", panels, 4)
    print("oc> LOOK AT", path)
    sys.stdout.flush()


def _holding(studio, objects, models, width, height, agent, weapon, views, first_person=False, **settings):
    """The agent with the weapon in both hands, alone in the picture. The objects of the group stay hidden afterwards."""
    parts, held = hold.pose(hold.read_rig(hold.fbx(models, agent)), **settings)
    for name, group_ in objects.items():
        for o in group_:
            o.hide_render = name not in (agent, weapon)
    # both are opened again, because the group has moved and turned them
    shown = []
    for name in (agent, weapon):
        for o in objects.get(name, ()):
            o.hide_render = True
        old = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=str(models / name / f"{name}.glb"))
        bpy.context.view_layer.update()
        for o in [o for o in set(bpy.data.objects) - old if o.type == "MESH"]:
            at = (parts[hold.body_part(o)] if name == agent else held) @ o.matrix_world
            o.parent = None
            o.matrix_basis = at
            shown.append(o)
    points = [p for o in shown for p in render.world_points(o)]
    low = min(p.z for p in points)
    for o in shown:
        o.matrix_basis = Matrix.Translation((0, 0, -low)) @ o.matrix_basis
    points = [p for o in shown for p in render.world_points(o)]
    out = [(label, studio.fit(view, width, height, points, ortho=False, floor=True)) for label, view in views]
    if first_person:  # roughly: the arms and the weapon only, from just above the shoulders
        for o in shown:
            o.hide_render = o.data.name.split(".")[0] in r15.MESHES and not any(x in o.data.name for x in ("Arm", "Hand"))
        out.append(("ROUGHLY WHAT THIS PLAYER SEES", studio.eye((0, 0.35, 4.0), (-0.1, -2.6, 3.0), width, height)))
    for o in shown:
        bpy.data.objects.remove(o)
    return out
