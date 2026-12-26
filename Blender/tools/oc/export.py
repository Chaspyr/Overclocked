"""Export for Roblox, then open the file again in an empty scene and compare it with the original."""
import hashlib
import json
import struct
from collections import Counter

import bpy
import numpy as np

from . import palette
from . import rig as r15
from .check import bounds, face_colors, triangles, world_points

NODE = "_Node"  # Roblox makes a Model per GLB object and a MeshPart per mesh. Different names keep them apart


def measure(objects):
    """What must survive the export, per mesh."""
    out = {}
    for o in objects:
        pts = world_points(o)
        o.data.calc_loop_triangles()
        volume, area = 0.0, Counter()
        names = face_colors(o.data)
        for t in o.data.loop_triangles:
            a, b, c = (pts[i] for i in t.vertices)
            volume += a.dot(b.cross(c)) / 6
            area[names[t.polygon_index]] += (b - a).cross(c - a).length / 2
        low, high = bounds([o])
        out[o.data.name] = dict(triangles=triangles(o), low=low, high=high, volume=volume, area=area,
                                origin=np.array(o.matrix_basis.translation),
                                material=[m.name for m in o.data.materials])
    return out


def _select(objects):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objects:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]


def write(objects, path):
    _select(objects)
    if path.suffix == ".glb":
        names = [(o, o.name) for o in objects]
        for o, n in names:
            o.name = n + NODE
        bpy.ops.export_scene.gltf(
            filepath=str(path), export_format="GLB", use_selection=True, export_yup=True, export_apply=True,
            export_materials="EXPORT", export_image_format="AUTO", export_normals=True, export_tangents=False,
            export_texcoords=True, export_vertex_color="NONE", export_attributes=False, export_extras=False,
            export_animations=False, export_skins=False, export_morph=False, export_cameras=False,
            export_lights=False)
        for o, n in names:
            o.name = n
    else:
        # https://create.roblox.com/docs/art/modeling/export-requirements
        bpy.ops.export_scene.fbx(
            filepath=str(path), use_selection=True, object_types={"MESH", "ARMATURE"}, path_mode="COPY",
            embed_textures=True, apply_scale_options="FBX_SCALE_UNITS", add_leaf_bones=False, bake_anim=False,
            mesh_smooth_type="FACE", use_custom_props=False)


def _read_glb(path, expected, textured, picture=palette.FILE):
    """Look inside the file itself, for things Blender would quietly correct when it opens it."""
    errors, data = [], path.read_bytes()
    magic, _, length = struct.unpack("<4sII", data[:12])
    if magic != b"glTF" or length != len(data):
        return [f"{path.name} is not a complete GLB file"]
    size = struct.unpack("<I", data[12:16])[0]
    doc = json.loads(data[20:20 + size])
    binary = data[20 + size + 8:]
    for kind in ("cameras", "animations", "skins", "extensionsRequired"):
        if doc.get(kind):
            errors.append(f"{path.name} contains {kind}")
    if sorted(m["name"] for m in doc.get("meshes", [])) != sorted(expected):
        errors.append(f"{path.name} has meshes {[m['name'] for m in doc.get('meshes', [])]}, expected {expected}")
    for m in doc.get("meshes", []):
        if len(m["primitives"]) != 1:
            errors.append(f"{m['name']} has {len(m['primitives'])} materials in the file, Roblox needs 1")
    images = doc.get("images", [])
    if textured:
        if len(images) != 1 or "bufferView" not in images[0]:
            errors.append(f"{path.name} must contain the palette once, it has {len(images)} pictures")
        else:
            view = doc["bufferViews"][images[0]["bufferView"]]
            start = view.get("byteOffset", 0)
            inside = binary[start:start + view["byteLength"]]
            if hashlib.sha256(inside).digest() != hashlib.sha256(picture.read_bytes()).digest():
                errors.append(f"The picture in {path.name} is not {'the shared palette' if picture == palette.FILE else picture.name}")
    elif images:
        errors.append(f"{path.name} should not contain a picture")
    return errors


def reopen(path, before, textured=True, rig=None, picture=palette.FILE):
    """Open the export in an empty scene and compare. This throws the current scene away."""
    errors = _read_glb(path, list(before), textured, picture) if path.suffix == ".glb" else r15.check_file(path, picture)[0] if rig else []
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if path.suffix == ".glb":
        bpy.ops.import_scene.gltf(filepath=str(path))
    else:
        bpy.ops.import_scene.fbx(filepath=str(path))
    bpy.context.view_layer.update()
    objects = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    extra = [o.name for o in bpy.context.scene.objects if o.type not in ("MESH", "ARMATURE")]
    if extra:
        errors.append(f"{path.name} also contains {extra}")
    if rig:
        errors += r15.check_scene(rig)
    after = {}
    for o in objects:
        o.matrix_basis = o.matrix_world.copy()
        o.parent = None
        if path.suffix == ".fbx":
            o.data.name = o.name  # FBX keeps the object name, which is what Roblox shows
        after.update(measure([o]))
    if sorted(after) != sorted(before):
        errors.append(f"After opening {path.name} the meshes are {sorted(after)}, expected {sorted(before)}")
    for name in set(before) & set(after):
        a, b = before[name], after[name]
        if a["triangles"] != b["triangles"]:
            errors.append(f"{name}: {b['triangles']} triangles in the export, {a['triangles']} in the original")
        for key, text in (("low", "lowest corner"), ("high", "highest corner"), ("origin", "origin")):
            if np.abs(a[key] - b[key]).max() > 0.002:
                errors.append(f"{name}: the {text} moved from {a[key].round(3)} to {b[key].round(3)}")
        if abs(a["volume"] - b["volume"]) > max(0.002 * abs(a["volume"]), 1e-4):
            errors.append(f"{name}: volume changed from {a['volume']:.4f} to {b['volume']:.4f}")
        if a["material"] != b["material"]:
            errors.append(f"{name}: material changed from {a['material']} to {b['material']}")
        if textured:
            for c in set(a["area"]) | set(b["area"]):
                if abs(a["area"][c] - b["area"][c]) > max(0.002 * a["area"][c], 1e-3):
                    errors.append(f"{name}: the area of {c} changed from {a['area'][c]:.3f} to {b['area'][c]:.3f}")
    return errors
