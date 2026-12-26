"""Shows that the tools work: good shapes must pass, and each deliberately broken mesh must be caught.

Run it after every change in Blender/tools/oc:
  & "C:\\Program Files\\Blender Foundation\\Blender 5.3\\blender.exe" --background --factory-startup --python-exit-code 1 --python "Blender\\tools\\selftest.py"
Add  -- shapes, -- broken, -- export,  -- rig,  -- weapon,  -- map,  -- cloud,  -- game,  -- barrier,  -- screens,  -- ground,  -- kit  or  -- area  to run one part. The parts can run at the same time.
It writes only in the temporary folder of the computer.
"""
import json
import math
import random
import re
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bmesh
import bpy
from mathutils import Matrix, Vector

from oc import *
from oc import agent, check, export, ground, hold, inhand, palette, plan, rig
from oc.model import Moved, make_object, motion, read_request
from oc.run import ROOT

PARTS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["shapes", "broken", "export", "rig", "weapon", "map", "cloud", "game", "barrier", "screens", "ground", "kit", "area"]
if not PARTS or set(PARTS) - {"shapes", "broken", "export", "rig", "weapon", "map", "cloud", "game", "barrier", "screens", "ground", "kit", "area"}:
    raise SystemExit(f"Unknown part in {PARTS}")
failed = []


AGENT_SPOTS = {"Ink": (0, 0, 32), "Cream Light": (160, 0, 32), "Pine Dark": (320, 0, 32), "Skin Olive Dark": (384, 32, 32), "Hair Brown": (288, 64, 32),
               "Rust Light": (320, 64, 32), "Mulberry Dark": (224, 128, 32), "Ping": (256, 128, 32), "Byte Dark": (32, 160, 32), "Branch Dark": (128, 160, 32)}


def fresh(**changes):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    settings = dict(name="test", kind="small prop", size=(2, 2, 2), max_triangles=500, colors=["Cream", "Teal"],
                    closeups=[Closeup("a", (0, 0, 1), 1), Closeup("b", (0, 0, 1), 1)])
    return Model(**{**settings, **changes})


def base():
    return box((2, 2, 2), base=(0, 0, 0), color="Cream", bevel=0.1, edge="Cream Light")


def expect(label, text, model, edit=None):
    """text: part of the error that must appear, or None if there must be no error."""
    objects = [make_object(model, p) for p in model.parts]
    if edit:
        edit(objects)
    errors = check.check(model, objects, ROOT).errors
    good = not errors if text is None else any(text in e for e in errors)
    print("ok    " if good else "FAILED", label, "" if good else f"-> {errors}")
    if not good:
        failed.append(label)


def mesh_edit(change):
    def edit(objects):
        mesh = objects[0].data
        bm = bmesh.new()
        bm.from_mesh(mesh)
        bm.faces.ensure_lookup_table()
        bm.verts.ensure_lookup_table()
        change(bm)
        bm.to_mesh(mesh)
        bm.free()
    return edit


def with_shapes(*shapes, **changes):
    m = fresh(**changes)
    m.part().add(base(), *shapes)
    return m



def test_shapes():
    # --- the palette file is what the color table says ---
    image = bpy.data.images.load(str(palette.FILE))
    px = image.pixels[:]
    for name in palette.CELLS:
        u, v = palette.uv_center(name)
        i = (int(v * palette.SIZE) * palette.SIZE + int(u * palette.SIZE)) * 4
        if tuple(round(c * 255) for c in px[i:i + 3]) != palette.rgb(name) or palette.name_at(u, v) != name:
            failed.append(f"palette {name}")
    # the first cells may never move: delivered models point at them
    for name, spot in {"Cream Light": (0, 0, 64), "Stone Dark": (384, 128, 64), "Surge": (128, 192, 64), "White": (320, 256, 64),
                       "Skin Brown": (64, 384, 64), "Leather": (448, 384, 64), "Skin Olive Light": (448, 0, 32), "Hair White Dark": (448, 288, 32),
                       "Pine Light": (480, 288, 32), "Plum Dark": (256, 448, 32)}.items():
        if palette.CELLS[name] != spot:
            failed.append(f"palette {name} moved to {palette.CELLS[name]}")
    # the agent palette: the picture is what the table says, tones shared by both are the same, and the first cells never move
    image = bpy.data.images.load(str(palette.AGENT_FILE))
    px = image.pixels[:]
    for name in palette.AGENT_CELLS:
        u, v = palette.uv_center(name, True)
        i = (int(v * palette.SIZE) * palette.SIZE + int(u * palette.SIZE)) * 4
        if tuple(round(c * 255) for c in px[i:i + 3]) != palette.rgb(name) or palette.name_at(u, v, agent=True) != name:
            failed.append(f"agent palette {name}")
    for name, spot in AGENT_SPOTS.items():
        if palette.AGENT_CELLS[name] != spot:
            failed.append(f"agent palette {name} moved to {palette.AGENT_CELLS[name]}")
    if set(palette.RESERVED) & set(palette.AGENT_CELLS):
        failed.append("a reserved color in the agent palette")
    second = dict(palette="agent", size=(2, 2, 2), colors=["Cream", "Rust"])
    expect("a color of the agent palette", None, with_shapes(box((0.6, 0.6, 0.6), at=(0, 0, 1.6), color="Rust Dark"), **second))
    for label, changes, color in (("Teal on a model with the agent palette", second, "Teal"), ("Rust on a model with the shared palette", {}, "Rust")):
        try:
            expect(label, None, with_shapes(box((0.6, 0.6, 0.6), at=(0, 0, 1.6), color=color), **changes))
        except ValueError as e:
            print("ok    ", label, "is refused")
        else:
            failed.append(label)
    expect("color in a quarter of a cell", None, with_shapes(box((0.6, 0.6, 0.6), at=(0, 0, 1.6), color="Hair Blonde"),
                                                           colors=["Cream", "Hair Blonde"], size=(2, 2, 2)))
    print("ok     palette" if not failed else f"FAILED {failed}")

    # --- good shapes ---
    expect("bevelled box", None, with_shapes())
    big = dict(size=(10, 10, 10), max_triangles=20000, kind="landmark")
    shapes = {
        "cylinder": lambda: cylinder(1, 2, bevel=0.1, edge="Teal Light"),
        "cone": lambda: cylinder(1, 2, r2=0, bevel=0.1),
        "tube": lambda: tube(1, 0.7, 2, axis="Y", bevel=0.08),
        "tire": lambda: lathe([(1, -0.2), (1.3, -0.1), (1.3, 0.1), (1, 0.2)], 12, ring=True, axis="X"),
        "concave prism": lambda: prism([(-2, 0), (-1, 0), (-1, 2), (1, 2), (1, 0), (2, 0), (2, 3), (-2, 3)], 0.6, bevel=0.06),
        "pipe": lambda: pipe([(0, 0, 0), (2, 0, 0), (2, 2, 0), (2, 2, 2)], 0.2),
        "cable": lambda: cable((-2, 0, 2), (2, 0, 2), 0.8),
        "blob": lambda: blob((2, 2, 1.5), uneven=0.15),
        "bolt": lambda: bolt((0, 0, 0), "left"),
        "louvers": lambda: louvers(2, 1.5).face("right"),
        "sunk panel": lambda: box((2, 1, 2)).panel("front", 0.2, 0.15, "Teal", "Teal Dark"),
        "raised panel": lambda: box((2, 1, 2), bevel=0.1).panel("top", 0.2, -0.15, "Teal"),
        "cut": lambda: box((2, 1, 2)).cut(cylinder(0.5, 3, axis="Y", color="Teal")),
        "cut with bevel": lambda: box((2, 1, 2)).cut(box((1, 3, 1), color="Teal")).bevel(0.05),
        "join": lambda: box((2, 1, 2)).join(box((1, 3, 1), color="Teal")),
        "mirrored": lambda: box((1, 1, 1), at=(2, 0, 0), taper=0.5).mirrored("X"),
        "loft": lambda: loft([sec(0, 0.3, 0.2), sec(1, 0.5, 0.4, front=None), sec(2, 0.2, 0.2, tilt=0.2)], ["Teal", "Cream"]),
        "limb end": lambda: loft([*cap((0, 0, 0), 0.4, False), sec(0, 0.4, 0.4), sec(2, 0.4, 0.4), *cap((0, 0, 2), 0.4, True)], "Teal"),
        "strap": lambda: strap(((0, 0.4, 0.4, 0, 0, 0), (0.3, 0.45, 0.45, 0, 0, 0.1)), "Teal"),
        "spring": lambda: coil((0, 0), 0.4, 0.08, 0, 1.2, 3, "Teal"),
        "radial": lambda: box((0.5, 0.2, 2), at=(0, 0, 2), rot=(0, 0, 20)).radial(5, "Y"),
    }
    for label, make in shapes.items():
        m = fresh(**big, allow_floating=("Probe",))
        m.part("Probe").add(make())
        objects = [make_object(m, p) for p in m.parts]
        r = check.Result()
        pieces = [p for o in objects for p in check._split(o, r)]
        for p in pieces:
            check._thickness(p, r)
        check._flicker(objects, r)
        print("ok    " if not r.errors else "FAILED", label, r.errors or "")
        if r.errors:
            failed.append(label)
    cube = box((2, 2, 2))
    p, n = surface(cube, (3, 0.4, 0.2), (-1, 0, 0))
    low, high = place(box((0.2, 1, 0.4), at=(0, -0.5, 0)), p, n).bounds()  # one stud deep, so it reaches x = 2
    if (p - Vector((1, 0.4, 0.2))).length > 1e-5 or abs(high[0] - 2) > 1e-5 or abs(low[0] - 1) > 1e-5 or abs(high[2] - 0.4) > 1e-5:
        failed.append("surface() and place()")
    hollow = box((2, 2, 2)).panel("top", 0.2, 1.5).panel("front", 0.3, 0.1, "Teal")
    if sum(c == "Teal" for c in hollow.c) != 1:
        failed.append("panel() also changed the inside of a hollow box")
    for label in ("cut", "cut with bevel", "join"):
        if set(shapes[label]().c) != {"Cream", "Teal"}:
            failed.append(f"colors after {label}")
    if abs(shapes["cut"]().volume() - (4 - 0.5 * 10 * 0.25 * 0.5878)) > 0.01:  # a ten-sided hole
        failed.append("volume after cut")
    for side, axis, sign in (("front", 1, -1), ("back", 1, 1), ("left", 0, -1), ("right", 0, 1), ("top", 2, 1), ("bottom", 2, -1)):
        low, high = box((0.2, 1, 0.2), at=(0, -2, 0)).face(side).bounds()
        if (low if sign < 0 else high)[axis] * sign < 2.4:
            failed.append(f"face({side})")


def test_broken():
    # --- broken on purpose: every one must be caught ---
    expect("missing face", "hole", with_shapes(), mesh_edit(lambda bm: bm.faces.remove(bm.faces[0])))
    expect("face turned around", "points in", with_shapes(), mesh_edit(lambda bm: bm.faces[0].normal_flip()))
    expect("whole shape inside out", "inside out", with_shapes(),
           mesh_edit(lambda bm: bmesh.ops.reverse_faces(bm, faces=bm.faces)))
    expect("loose point", "loose points", with_shapes(), mesh_edit(lambda bm: bm.verts.new((0, 0, 1))))
    expect("extra face on an edge", "more than two faces", with_shapes(),
           mesh_edit(lambda bm: bm.faces.new([*bm.edges[:][0].verts, bm.verts.new((0, 0, 1))])))
    expect("five corners", "more than four corners", with_shapes(), mesh_edit(
        lambda bm: bmesh.ops.create_circle(bm, cap_ends=True, segments=5, radius=0.3)))
    expect("face without area", "without area", with_shapes(), mesh_edit(
        lambda bm: bm.faces.new([bm.verts.new((0, 0, 1)), bm.verts.new((0, 0, 1.2)), bm.verts.new((0, 0, 1.4))])))
    expect("smooth shading", "smooth", with_shapes(), lambda o: o[0].data.polygons[0].__setattr__("use_smooth", True))
    expect("zero thickness", "thick", with_shapes(box((1, 1, 0.001), at=(0, 0, 2))))
    expect("paper thin", "studs thick", with_shapes(box((1, 1, 0.015), at=(0, 0, 2))))
    expect("floating shape", "float free", with_shapes(box((0.2, 0.2, 0.2), at=(0, 0, 2.5)), size=(2, 2, 2.6)))
    expect("shape there twice", "there twice", with_shapes(box((0.4, 0.4, 0.4), at=(0, 0, 2)), box((0.4, 0.4, 0.4), at=(0, 0, 2))))
    expect("two colors in one plane", "Flicker", with_shapes(box((0.6, 0.2, 0.6), at=(0, -0.9, 1), color="Teal")))
    expect("reserved color", "reserved", with_shapes(box((0.4, 0.4, 0.4), at=(0, 0, 1.9), color="Enemy")))
    expect("color not requested", "is used", with_shapes(box((0.4, 0.4, 0.4), at=(0, 0, 1.9), color="Clay")))
    expect("agent color on a weapon", "belongs to an agent", with_shapes(
        box((0.4, 0.4, 0.4), at=(0, 0, 1.9), color="Surge"), kind="weapon", colors=["Cream", "Surge"]))
    m = with_shapes(box((0.4, 0.4, 0.4), at=(0, 0, 1.9), color="Gunmetal"), kind="weapon", colors=["Cream", "Gunmetal"])
    objects = [make_object(m, p) for p in m.parts]
    warnings = check.check(m, objects, ROOT).warnings
    print("ok    " if any("a base weapon has only" in w for w in warnings) else "FAILED", "light color on a base weapon")
    if not any("a base weapon has only" in w for w in warnings):
        failed.append("light color on a base weapon")
    expect("wrong size", "width is", with_shapes(size=(3, 2, 2)))
    expect("too many triangles", "the request allows", with_shapes(max_triangles=20))
    expect("not on the floor", "lowest point", with_shapes(), mesh_edit(lambda bm: bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, 0.5))))
    expect("origin not in the middle", "from the center", with_shapes(), mesh_edit(lambda bm: bmesh.ops.translate(bm, verts=bm.verts, vec=(0.5, 0, 0))))
    expect("scale not applied", "not applied", with_shapes(), lambda o: setattr(o[0], "scale", (2, 1, 1)))
    expect("rotation not applied", "not applied", with_shapes(), lambda o: setattr(o[0], "rotation_euler", (0, 0, 1)))
    expect("second material", "it must be only", with_shapes(), lambda o: o[0].data.materials.append(bpy.data.materials.new("x")))
    expect("second UV map", "UV maps", with_shapes(), lambda o: o[0].data.uv_layers.new(name="b"))
    expect("UV over the cell edge", "one color cell", with_shapes(), lambda o: setattr(o[0].data.uv_layers[0].data[0], "uv", (0.2, 0.9)))
    expect("UV outside the picture", "one color cell", with_shapes(), lambda o: [setattr(d, "uv", (1.5, 0.9)) for d in o[0].data.uv_layers[0].data])
    expect("wrong name", "must start with", with_shapes(), lambda o: setattr(o[0], "name", "Cube.001"))
    expect("modifier left on it", "modifier", with_shapes(), lambda o: o[0].modifiers.new("m", "BEVEL"))
    expect("empty mesh", "empty", with_shapes(), lambda o: o[0].data.clear_geometry())
    expect("not a number", "no valid position", with_shapes(), lambda o: setattr(o[0].data.vertices[0], "co", (float("nan"), 0, 0)))
    expect("agent outside its hitbox", "outside the hitboxes", with_shapes(kind="agent"))
    for slide, text in ((0.5, None), (0.75, "Flicker when Slider has moved")):
        m = with_shapes(moves=[Move("Slider", slide=(0, slide, 0))])  # its front ends up in the back wall at 0.75
        m.part("Slider").add(box((0.4, 0.4, 0.4), at=(0, 0.05, 1), color="Teal"))
        expect(f"flicker after a move of {slide}", text, m)
    expect("closeup of a move that is missing", "no Move has", with_shapes(
        closeups=[Closeup("a", (0, 0, 1), 1, moved="Lid"), Closeup("b", (0, 0, 1), 1)]))
    m = with_shapes()
    m.collision().add(prism([(-1, 0), (1, 0), (1, 2), (0, 1), (-1, 2)], 2))
    expect("hollow collision shape", "bulge outward", m)


def test_export():
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        # --- request file against script ---
        (tmp / "r.md").write_text("# 009: Test\n\n## Test\n- **Kind:** small prop\n- **Size (studs):** 2 × 2 × 2\n"
                                  "- **Triangles:** at most 1,500\n- **Colors:** Cream with Teal\n", encoding="utf-8")
        expect("matches the request", None, with_shapes(request=str(tmp / "r.md"), max_triangles=1500))
        expect("triangles differ from the request", "The request says", with_shapes(request=str(tmp / "r.md")))
        expect("colors differ from the request", "not among the colors", with_shapes(
            request=str(tmp / "r.md"), max_triangles=1500, colors=["Cream", "Clay"]))

        # --- the ways a size can be written ---
        for text, want in (("4 × 4 × 4. The top is flat", (4, 4, 4)), ("16 wide × 2 deep × 12 high", (16, 2, 12)),
                           ("2.4x1.2x1.4", (2.4, 1.2, 1.4)), ("30 high, base about 8 × 8, fan 16 across", None),
                           ("about 3.2 long, 0.4 wide and 1.0 high", None)):
            (tmp / "s.md").write_text(f"## Test\n- **Size (studs):** {text}\n", encoding="utf-8")
            got = read_request(tmp / "s.md", "test")["size"]
            print("ok    " if got == want else "FAILED", "size in request:", text, "" if got == want else got)
            if got != want:
                failed.append(f"size {text}")

        # --- exports ---
        for end in (".glb", ".fbx"):
            m = with_shapes(size=(2, 2, 2.2))
            m.part("Lid", origin=(1, 0, 2)).add(box((1, 1, 0.2), base=(0.5, 0, 2), color="Teal"))
            objects = [make_object(m, p) for p in m.parts]
            before, path = export.measure(objects), tmp / f"test{end}"
            export.write(objects, path)
            errors = export.reopen(path, before)
            print("ok    " if not errors else "FAILED", "export and open again", end, errors or "")
            if errors:
                failed.append(end)
            m = with_shapes(palette="agent", colors=["Cream", "Rust"], size=(2, 2, 2.2))
            m.part("Lid", origin=(1, 0, 2)).add(box((1, 1, 0.2), base=(0.5, 0, 2), color="Rust"))
            objects = [make_object(m, p) for p in m.parts]
            colored, second = export.measure(objects), tmp / f"agent{end}"
            export.write(objects, second)
            errors = export.reopen(second, colored, picture=palette.AGENT_FILE)
            wrong = export.reopen(second, colored)
            if errors or not colored["test_Lid"]["area"]["Rust"] or (end == ".glb" and not wrong):
                failed.append(f"agent palette in {end}: {errors}")
            before["test"]["high"] = before["test"]["high"] + 0.1
            before["test_Lid"]["triangles"] += 1
            found = export.reopen(path, before)
            print("ok    " if len(found) == 2 else "FAILED", "a changed export is noticed", end)
            if len(found) != 2:
                failed.append(f"noticing {end}")


def figure(rounded=True, joints=None, **changes):
    """A rough agent of simple shapes that passes every check."""
    at = dict(root=(0, 0, 2.15), waist=(0, 0, 2.5), neck=(0, 0, 3.95), shoulder=(0.78, 0, 3.6), elbow=(0.8, 0, 3),
              wrist=(0.8, 0, 2.45), hip=(0.35, 0, 2), knee=(0.35, 0, 1.15), ankle=(0.35, 0, 0.3))
    m = fresh(**{**dict(kind="agent", size=(2, 1, 5.15), max_triangles=10000, colors=["Ink", "Surge"], origin="custom",
                        export="fbx", rig=Rig(**{**at, **(joints or {})})), **changes})

    def limb(x, top, bottom, r):
        e = r if rounded else 0.02
        return lathe([(0, bottom - e), (r * 0.6, bottom - e * 0.8), (r, bottom), (r, top), (r * 0.6, top + e * 0.8),
                      (0, top + e)], 8, color="Ink").move(x, 0, 0)

    m.body("Head").add(box((0.8, 0.8, 1), base=(0, 0, 4.15), color="Ink"), cylinder(0.25, 0.6, at=(0, 0, 4.05), color="Ink"))
    m.body("UpperTorso").add(box((1.3, 0.8, 1.3), base=(0, 0, 2.65), color="Surge"), box((0.9, 0.6, 0.5), at=(0, 0, 2.6), color="Ink"),
                             cylinder(0.2, 0.3, at=(0, 0, 3.95), color="Ink"), box((1.7, 0.3, 0.3), at=(0, 0, 3.6), color="Ink"))
    m.body("LowerTorso").add(box((1.1, 0.7, 0.6), at=(0, 0, 2.2), color="Ink"))
    for side, x in (("Left", 1), ("Right", -1)):
        m.body(side + "UpperArm").add(limb(0.8 * x, 3.6, 3, 0.2))
        m.body(side + "LowerArm").add(limb(0.8 * x, 3, 2.45, 0.18))
        m.body(side + "Hand").add(box((0.3, 0.3, 0.4), at=(0.8 * x, 0, 2.35), color="Surge"))
        m.body(side + "UpperLeg").add(limb(0.35 * x, 2, 1.15, 0.26))
        m.body(side + "LowerLeg").add(limb(0.35 * x, 1.15, 0.3, 0.24))
        m.body(side + "Foot").add(box((0.56, 1, 0.45), base=(0.35 * x, 0, 0), color="Surge"))
    return m


def test_rig():
    expect("standard R15 figure", None, figure())
    expect("joint outside the body", "lies outside LeftLowerArm_Geo", figure(joints=dict(elbow=(0.8, 0.4, 3))))
    expect("flat ends at the joints", "open when it bends", figure(rounded=False))
    m = figure()
    m.parts = m.parts[:-1]
    expect("missing foot", "Missing body parts: RightFoot_Geo", m)
    m = figure()
    m.parts[2].add(*[box((0.1, 0.1, 0.1), at=(-0.5 + (i % 10) * 0.11, -0.35, 2 + (i // 10) * 0.03), color="Ink") for i in range(150)])
    expect("torso with too many triangles", "Torso: 1,884 triangles", m)
    m = figure()
    m.parts[1].add(box((0.1, 0.1, 0.1), at=(0.8, 0, 3.2), color="Ink"))  # inside the arm, but it moves with the torso
    expect("shape that only touches another body part", "float free", m)
    for label, make in (("joint on the wrong side", lambda: figure(joints=dict(knee=(-0.35, 0, 1.15)))),
                        ("unknown body part", lambda: figure().body("Tail")), ("loose part on an agent", lambda: figure().part("Bag"))):
        try:
            make()
        except ValueError:
            print("ok    ", label)
        else:
            failed.append(label)

    # the share of a color counts only what you can see: the Skin box hides inside the head, the Hair box covers its top
    m = figure(colors=["Ink", "Surge", "Skin Brown", "Hair Black"])
    m.parts[0].add(box((0.5, 0.5, 0.5), at=(0, 0, 4.6), color="Skin Brown"), box((0.9, 0.9, 0.3), at=(0, 0, 5), color="Hair Black"))
    objects = [make_object(m, p) for p in m.parts]
    shares = check.check(m, objects, ROOT).facts["shares"]
    good = shares["Skin"][0] == 0 and 0.1 < shares["Accent"][0] < 1
    print("ok    " if good else "FAILED", "share of the visible surface", "" if good else shares)
    if not good:
        failed.append("share of the visible surface")

    # an agent that must fit what was made for another one
    hand = lambda x: [box((0.08, 0.3, 0.3), at=(x + 0.14, 0, 2.2), color="Surge"), box((0.3, 0.3, 0.08), at=(x + 0.03, 0, 2.06), color="Surge"),
                      box((0.08, 0.3, 0.2), at=(x - 0.14, 0, 2.12), color="Surge"), box((0.3, 0.3, 0.2), at=(x + 0.03, 0, 2.39), color="Surge")]

    def dressed(top=3.9, **changes):
        m = figure(**{**dict(head_turn=15, grip=(0.8, 0, 2.2), limits=[Limit("Torso", ("UpperTorso", "LowerTorso"), 1.75, 0.85, without=("pack",)),
                                                                        Limit("Pack", ("UpperTorso",), width=0.5, back=0.5, only=("pack",))]), **changes})
        parts = {p.name: p for p in m.parts}
        parts["LeftHand"].shells, parts["RightHand"].shells = [], []
        parts["LeftHand"].add(*hand(0.8))
        parts["RightHand"].add(*hand(0.8))
        parts["RightHand"].mirror("X")
        parts["UpperTorso"].add(box((0.4, 0.2, 0.5), at=(0, 0.4, 3), color="Ink"), label="pack")
        parts["UpperTorso"].add(box((0.6, 0.12, top - 3.3), base=(0, 0.33, 3.3), color="Ink"))  # a collar behind the head
        return m
    expect("an agent within its limits", None, dressed())
    expect("a collar that cuts into the turning head", "cut", dressed(top=4.4))
    expect("a pack that is too deep", "to the back", dressed(limits=[Limit("Pack", ("UpperTorso",), back=0.45, only=("pack",))]))
    expect("a torso that is too wide", "wide, the request allows", dressed(limits=[Limit("Torso", ("UpperTorso",), width=1.6)]))
    expect("a label that is missing", "no shape has the label", dressed(limits=[Limit("Bag", ("UpperTorso",), back=1, only=("bag",))]))
    expect("a hand without room for a bar", "hand:", figure(grip=(0.8, 0, 2.35)))

    # turning a joint moves what hangs from it, in the right direction
    r = figure().rig
    at = lambda turns, b, p: r.pose(turns)[b] @ Vector(p)
    for label, got, want in (("elbow bends forward", at({"LeftLowerArm": (-90, 0, 0)}, "LeftHand", (0.8, 0, 2)), (0.8, -1, 3)),
                             ("knee bends back", at({"LeftLowerLeg": (90, 0, 0)}, "LeftFoot", (0.35, 0, 0.15)), (0.35, 1, 1.15)),
                             ("the other side stays", at({"LeftLowerArm": (-90, 0, 0)}, "RightHand", (-0.8, 0, 2)), (-0.8, 0, 2))):
        good = (got - Vector(want)).length < 1e-4
        print("ok    " if good else "FAILED", label, "" if good else tuple(got))
        if not good:
            failed.append(label)

    # holding a weapon: both palms lie on it, and every joint stays where two parts meet
    palm, grip, left = Vector((0.8, 0, 2.2)), Vector((-0.3, -0.6, 3.2)), Vector((0, -0.7, 0.1))
    parts, weapon = hold.pose(r, palm, at=grip, left=left, aim=(5, 0, 10))
    for label, got, want in (("left palm on the weapon", parts["LeftHand"] @ palm, weapon @ left),
                             ("right palm on the grip", parts["RightHand"] @ Vector((-palm.x, palm.y, palm.z)), grip),
                             *((f"{b} stays attached", parts[b] @ r.joints[b], parts[rig.PARENT[b]] @ r.joints[b]) for b in rig.PARENT)):
        good = (got - want).length < 1e-4
        if not good or "palm" in label:
            print("ok    " if good else "FAILED", label, "" if good else (tuple(got), tuple(want)))
        if not good:
            failed.append(label)

    # the crouch of the game: every joint stays closed, and the ankles go where the game puts them
    parts = rig.crouch(r)
    spots = [(f"{b} stays attached", parts[b] @ r.joints[b], parts[rig.PARENT[b]] @ r.joints[b]) for b in rig.PARENT]
    spots += [("left ankle in a crouch", parts["LeftFoot"] @ r.joints["LeftFoot"], r.joints["LeftFoot"] + Vector((0.08, -0.45, 0))),
              ("right ankle in a crouch", parts["RightFoot"] @ r.joints["RightFoot"], r.joints["RightFoot"] + Vector((-0.1, 0.35, 0.2)))]
    wrong = [label for label, got, want in spots if (got - want).length > 1e-4]
    if (parts["LeftLowerLeg"] @ r.joints["LeftLowerLeg"]).y > -0.4:
        wrong.append("left knee does not point to the front")
    print("ok    " if not wrong else "FAILED", "crouch", wrong or "")
    failed.extend(wrong)

    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "test.fbx"
        for label, joints, count in (("the same skeleton", None, 0), ("another skeleton is noticed", dict(neck=(0, 0, 3.94)), 1)):
            for name, at in (("one.fbx", None), ("two.fbx", joints)):
                m = figure(joints=at)
                objects = [make_object(m, p) for p in m.parts]
                export.write([rig.armature(m.rig, objects), *objects], Path(tmp) / name)
            errors = agent.check_skeleton(Path(tmp) / "two.fbx", Path(tmp) / "one.fbx")
            good = bool(errors) == bool(count)
            print("ok    " if good else "FAILED", label, "" if good else errors)
            if not good:
                failed.append(label)

        def through(change=None):
            m = figure()
            objects = [make_object(m, p) for p in m.parts]
            before = export.measure(objects)
            arm = rig.armature(m.rig, objects)
            if change:
                change(arm, objects)
            export.write([arm, *objects], path)
            return export.reopen(path, before, True, m.rig)

        def edit_bones(change):
            def edit(arm, _):
                bpy.context.view_layer.objects.active = arm
                bpy.ops.object.mode_set(mode="EDIT")
                change(arm.data.edit_bones)
                bpy.ops.object.mode_set(mode="OBJECT")
            return edit

        for label, text, change in (
                ("skeleton survives the FBX", None, None),
                ("weight on another bone", "belong fully", lambda a, o: o[3].vertex_groups.new(name="Head").add([0], 0.5, "REPLACE")),
                ("turned bone", "has rotation", edit_bones(lambda b: setattr(b["LeftHand"], "roll", 1))),
                ("moved bone", "moved from", edit_bones(lambda b: b["Head"].head.__setitem__(0, 0.2))),
                ("renamed bone", "The bones in the FBX", edit_bones(lambda b: setattr(b["Head"], "name", "Skull"))),
                ("LowerTorso away from its parent", "Roblox wants 0, 0, 0", edit_bones(
                    lambda b: [setattr(b["HumanoidRootNode"], k, getattr(b["HumanoidRootNode"], k) + Vector((0, 0, 0.5))) for k in ("head", "tail")]))):
            errors = through(change)
            good = not errors if text is None else any(text in e for e in errors)
            print("ok    " if good else "FAILED", label, "" if good else f"-> {errors}")
            if not good:
                failed.append(label)


def pistol(grip=0.17, bump=False, blocked=False, moves=(), **weapon):
    """A rough gun of simple shapes that passes every check."""
    points = dict(muzzle=(0, -1.2, 0.3), strip=((0, -0.4, 0.4), 0.1, 1.2), left=((0, -0.9, 0.3), 0.2, 0.2))
    m = fresh(kind="weapon", size=(0.2, 1.4, 0.8), colors=["Ink", "Graphite", "Gunmetal"], origin="custom", moves=list(moves),
              weapon=Weapon("rifle", **{**points, **weapon}))
    barrel = box((0.2, 1.4, 0.2), at=(0, -0.5, 0.3), color="Graphite")
    if not blocked:
        barrel.cut(cylinder(0.04, 0.3, at=(0, -1.2, 0.3), axis="Y", color="Graphite"))
    m.part("body").add(barrel, box((grip, 0.25, 0.65), at=(0, 0, -0.075), color="Ink"))
    if bump:
        m.parts[0].add(box((0.05, 0.05, 0.1), at=(0, -0.3, 0.4), color="Graphite"))
    m.part("arm", origin=(0, -0.6, 0.15)).add(box((0.06, 0.1, 0.2), at=(0, -0.6, 0.12), color="Gunmetal"))
    m.part("drum", origin=(0, -0.6, 0)).add(box((0.1, 0.2, 0.1), at=(0, -0.6, 0), color="Gunmetal"))
    return m


def test_weapon():
    expect("rough gun", None, pistol())
    expect("grip too thick for a hand", "The grip is", pistol(grip=0.3))
    expect("something above the flat strip", "higher than the flat strip", pistol(bump=True))
    expect("strip longer than the top", "not flat", pistol(strip=((0, -0.4, 0.4), 0.1, 1.6)))
    expect("barrel without an opening", "no opening", pistol(blocked=True))
    expect("muzzle in the wrong place", "the weapon ends at", pistol(muzzle=(0, -1.1, 0.3)))
    expect("left hand out of reach", "the arms reach", pistol(left=((0, -1.1, 0.3), 0.2, 0.2)))
    expect("wrong size at the left hand", "the script says", pistol(left=((0, -0.9, 0.3), 0.3, 0.2)))
    expect("carrying a part that is missing", "does not exist", pistol(moves=[Move("arm", turn=90, axis="Y", carry=("lid",))]))
    expect("a movement of another part in between", "must all be of that part", pistol(moves=[Move("arm", turn=90, axis="Y", then=Move("drum", slide=(0, 0, 1)))]))

    # --- its own small color picture, and the room around the hands ---
    TONES = {"Steel": "282A2E", "Hole": ("060607",)}

    def dagger(thick=0.23, guard=-0.28, colors=("Steel", "Hole"), **changes):
        m = fresh(kind="weapon", size=(0.3, 1.02, 0.3), slack=0.1, origin="custom", own_colors=TONES, colors=list(colors),
                  weapon=Weapon("knife", agents=("surge", "haze"), free=(-0.22, 0.2), right=((0.01, 0, -0.015), (-11, 20, 7))), **changes)
        m.part().add(box((thick, 0.6, thick - 0.02), color="Steel", bevel=0.05, edge="Steel Edge"), box((0.3, 0.08, 0.3), at=(0, guard, 0), color="Steel"),
                     box((0.04, 0.5, 0.1), at=(0, -0.56, 0), color="Hole"))
        return m

    expect("own colors", None, dagger())
    expect("an own color that the request doesn't name", "is used", dagger(colors=("Steel",)))
    m = dagger()
    o = make_object(m, m.parts[0])
    seen = set(check.face_colors(o.data))
    good = seen == {"Steel", "Steel Up", "Steel Down", "Steel Edge", "Steel Edge Up", "Steel Edge Down", "Hole"}
    print("ok    " if good else "FAILED", "tones by the direction of a face", "" if good else seen)
    with tempfile.TemporaryDirectory() as tmp:
        from oc.model import own_picture
        path, before = Path(tmp) / "test.glb", export.measure([o])
        export.write([o], path)
        right = export.reopen(path, before, picture=own_picture("test"))
        wrong = export.reopen(path, before)
    fine = not right and any("not the shared palette" in e for e in wrong)
    print("ok    " if fine else "FAILED", "own picture in the export", "" if fine else (right, wrong))
    failed.extend(["own colors"] * (not good or not fine))
    models = ROOT / "Blender" / "models" / "any"
    spike = dagger()
    spike.weapon.free = (-0.05, 0.2)
    spike.part("pin").add(box((0.35, 0.03, 0.03), at=(0, -0.1, 0), color="Hole"))
    for label, text, m in (("a handle that fits", None, dagger()), ("a thin handle", "is loose", dagger(0.16)), ("a guard where the hand holds", "not bare", dagger(guard=-0.2)), ("a pin that sticks into the hand", "inside each other", spike)):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        r = check.Result()
        hold.check_hands(m, [make_object(m, p) for p in m.parts], models, r)
        said = r.errors + r.warnings
        good = not said if text is None else any(text in e for e in said)
        print("ok    " if good else "FAILED", label, "" if good else f"-> {said}, {r.facts}")
        if not good:
            failed.append(label)

    # an arm that turns to the side with its drum, and slides forward after that
    swing = Move("arm", turn=-90, axis="Y", carry=("drum",), then=Move("arm", slide=(0, -0.5, 0)))
    m = pistol(moves=[swing])
    objects = [make_object(m, p) for p in m.parts]
    drum = objects[2]
    wrong = []
    for label, stage, t, want in (("at rest", 0, 0, (0, -0.6, 0)), ("turned", 0, 1, (0.15, -0.6, 0.15)), ("turned and slid", None, 1, (0.15, -1.1, 0.15))):
        with Moved(m, swing, stage, t):
            if (drum.matrix_basis.translation - Vector(want)).length > 1e-5:
                wrong.append(f"{label}: {tuple(drum.matrix_basis.translation)}")
    if (drum.matrix_basis.translation - Vector((0, -0.6, 0))).length > 1e-6:
        wrong.append("the drum did not go back")
    print("ok    " if not wrong else "FAILED", "movements in steps, with a part that comes along", wrong or "")
    failed.extend(wrong)
    for label, move, bad in (("a clear path", Move("drum", slide=(0, 0, -0.5)), False), ("a path through the body", Move("drum", slide=(0, 0, 0.3)), True)):
        m = pistol(moves=[move])
        objects = [make_object(m, p) for p in m.parts]
        found = any("studs inside something" in w for w in check.check(m, objects, ROOT).warnings)
        print("ok    " if found == bad else "FAILED", label)
        if found != bad:
            failed.append(label)


LAYOUT = {
    "water": [[-60, -60, -20, 60]],
    "areas": [
        {"id": "yard", "rect": [-24, -20, 10, 12], "height": 0},       # hangs 4 studs over the water
        {"id": "pit", "rect": [-10, -12, 6, 4], "height": -4},
        {"id": "ramp_x", "rect": [-18, -6, -10, 2], "ramp": {"axis": "x", "from": 0, "to": -4}},
        {"id": "ramp_z", "rect": [-4, 4, 4, 12], "ramp": {"axis": "z", "from": -4, "to": 0}},
        {"id": "lane", "rect": [10, -8, 40, 2], "height": 0},
        {"id": "hall", "rect": [40, -20, 60, 2], "height": 0},
    ],
    "cover": [{"what": "Crate", "rect": [44, -16, 48, -10], "height": 4}, {"what": "Post", "rect": [-22, 6, -18, 10], "height": 8},
              {"what": "Post", "rect": [52, -4, 56, 0], "height": 8}, {"what": "Tower", "rect": [-2, -6, 2, -2], "height": 30}],
    "openings": [{"id": "H", "name": "into the hall", "line": [40, -8, 40, 2], "site": "A"}],
}


def test_map():
    path = Path(tempfile.gettempdir()) / "oc_layout.json"
    path.write_text(json.dumps(LAYOUT), encoding="utf-8")
    look = dict(file=str(path), groups={"yard": ("yard", "pit", "ramp_x", "ramp_z", "lane"), "hall": ("hall",)}, walls={"yard": "Cream", "hall": "Teal"},
                floors={"yard": ("Cream Dark", "Sand Dark"), "hall": ("Teal Dark", "Stone Dark")}, roofs={"yard": "Clay", "hall": "Clay"},
                rooms=("hall",), leave_out=("Tower",), bands={"lane": "Clay"})

    def built(landmark=(46, 20, -40)):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        m = Model(name="test", kind="map", size=(136, 120, 33), max_triangles=5000, colors=["Cream", "Sand", "Clay", "Teal", "Stone", "Mist", "Ink"],
                  origin="custom", map=Map(**look))
        parts = m.map.build(m)
        m.map.letter(parts["hall"], "A", (52, 8, -20), "south")
        m.part("landmark_mast").add(pbox((2, 9, 2), base=(landmark[0], 16, landmark[2])))
        return m, [make_object(m, p) for p in m.parts]

    def judge(label, text, m, objects, boxes):
        r = check.Result()
        m.map.verify(objects, boxes, r)
        good = not r.errors if text is None else any(text in e for e in r.errors)
        print("ok    " if good else "FAILED", label, "" if good else f"-> {r.errors}")
        if not good:
            failed.append(label)

    m, objects = built((46, 16, -30))
    errors = check.check(m, objects, ROOT).errors
    names = {o.name for o in objects}
    print("ok    " if not errors else "FAILED", "a small map", errors or "")
    failed.extend(errors)
    if not {"test_cover_post_west", "test_cover_post_east", "test_water"} <= names or "test_cover_tower" in names:
        failed.append(f"names of the cover: {sorted(names)}")
    boxes = m.map.collision()
    judge("a map that follows its plan", None, m, objects, boxes)
    moved = [dict(b, center=[b["center"][0] + 0.1, *b["center"][1:]]) if b["name"] == "cover_crate" else b for b in boxes]
    judge("cover 0.1 out of place in the collision", "collision list", m, objects, moved)
    turned = [dict(b, rotation=[-v for v in b["rotation"]]) for b in boxes]
    judge("ramps that go the wrong way", "collision list", m, objects, turned)
    ramp = next(b for b in boxes if b["name"] == "ramp_ramp_x")
    judge("a missing ramp", "collision list", m, objects, [b for b in boxes if b is not ramp])
    for o in objects:  # a mirror image: x the other way around
        for v in o.data.vertices:
            v.co.x = -v.co.x
        o.location.x = -o.location.x
    judge("a mirrored map", "visible model", m, objects, boxes)
    m, objects = built((46, 16, 1))
    judge("a landmark above the playable part", "hangs above", m, objects, boxes)
    path.unlink()


def test_cloud():
    """A ball and a wall of puffs, and the ways in which they could be unfair."""
    def ball(low=8.92, high=9.98):
        base, sizes = Ball(low, high), [4.2] * 8 + [3.3] * 11 + [2.3] * 14
        return puffs(base, [Puff(p, s, 1, 2.4) for p, s in zip(spread(base, sizes, 5), sizes)], 1.8)

    def judge(label, text, shape, cloud):
        m = fresh(kind="effect", colors=["Mist"], origin="custom", max_triangles=6000, cloud=cloud)
        m.part().add(shape)
        objects = [make_object(m, p) for p in m.parts]
        r = check.Result()
        check._split(objects[0], r)
        cloud.verify(objects, r)
        good = not r.errors if text is None else any(text in e for e in r.errors)
        print("ok    " if good else "FAILED", label, f"{len(shape.f)} triangles" if good else f"-> {r.errors} {r.facts}")
        if not good:
            failed.append(label)

    round_one = Cloud(stands=4, ball=(8.8, 10))
    judge("a ball of puffs", None, ball(), round_one)
    judge("a groove that is too deep", "too deep", ball(low=8.5), round_one)
    judge("a puff that sticks out", "sticks out", ball(high=10.1), round_one)
    folded = ball()
    folded.v[0] = folded.v[0] * 0.3 + folded.v[40] * 0.65
    judge("a surface that folds over itself", "exactly once", folded, round_one)
    judge("faces that point toward the center", "folds over itself", folded, round_one)
    wall = Cloud(stands=3, wall=(4, 20, 12), side=(1.45, 2), core=(2.8, 17, 9))
    judge("a wall", None, box((3.8, 20, 12), color="Mist", bevel=0.4), wall)
    judge("a wall that is too thin", "too deep", box((2.88, 20, 12), color="Mist"), wall)
    judge("a wall that is too short", "enter the", box((3.8, 16.8, 12), color="Mist"), wall)
    judge("a wall that sticks out", "out of the box", box((3.8, 20, 12.2), color="Mist"), wall)
    base = Slab((4, 40, 24), 1.5, 0.8)
    rim = [Puff(p, 4.5, edge=1.5) for p in [(0, y, z) for y in (-14, -7, 0, 7, 14) for z in (-12, 12)] + [(0, y, z) for y in (-20, 20) for z in (-6.5, 0, 6.5)]
           + [(0, y, z) for y in (-20, 20) for z in (-12, 12)]]
    sizes = [5] * 12 + [3.5] * 14
    judge("a wall of puffs", None, puffs(base, rim + [Puff(p, s, 1, 3) for p, s in zip(spread(base, sizes, 2, rim), sizes)], 1.8, clear=(2.8, 37, 21)),
          Cloud(stands=3, wall=(4, 40, 24), side=(1.45, 2), core=(2.8, 37, 21)))
    try:
        puffs(Ball(8.9, 10), [Puff((0, 0, 9), 3), Puff((0, 0, -9), 3), Puff((9, 0, 0), 20), Puff((8.9, 0.3, 0), 0.5)], 1.8)
        print("FAILED a puff inside another one")
        failed.append("a puff inside another one")
    except ValueError as e:
        print("ok     a puff inside another one:", e)


def test_game():
    """The pieces of a round field, and the ways in which its border could be wrong."""
    def judge(label, text, inner=11.5, outer=12, angle=15, high=0.2, across=2.4, off=0.0, lift=0.0):
        field = Field(edge="edge", plates=("plate",), inner=11.5, outer=12, edge_height=0.2, plate=2.4, plate_height=0.15, step=2.5,
                      most={"edge": 80, "plate": 60})
        m = fresh(kind="effect", origin="custom", game=field)
        ways = [math.radians(-90 + angle * (k / 4 - 0.5)) for k in range(5)]
        arc = [(math.cos(a) * outer, math.sin(a) * outer) for a in ways] + [(math.cos(a) * inner, math.sin(a) * inner) for a in reversed(ways)]
        middle = (-outer - inner * math.cos(math.radians(angle / 2))) / 2
        ring = prism(arc, high, axis="Z", at=(0, 0, high / 2))
        ring.v[0].z += lift
        m.part("edge", (off, middle, high / 2)).add(ring)
        m.part("plate", (0, 0, 0.075)).add(prism([(across / math.sqrt(3) * math.cos(k * math.pi / 3), across / math.sqrt(3) * math.sin(k * math.pi / 3)) for k in range(6)],
                                                 0.15, axis="Z", at=(0, 0, 0.075)))
        r = check.Result()
        field.verify([make_object(m, p) for p in m.parts], r)
        good = not r.errors if text is None else any(text in e for e in r.errors)
        print("ok    " if good else "FAILED", label, "" if good else f"-> {r.errors} {r.facts}")
        if not good:
            failed.append(label)

    judge("a border of 24 pieces", None)
    judge("pieces that are too narrow", "apart", angle=14.9)
    judge("pieces that overlap", "overlap", angle=15.1)
    judge("a border that lies too far out", "border runs", outer=12.05)
    judge("a border that is too wide", "border runs", inner=11.4)
    judge("a border that is too high", "edge is", high=0.22)
    judge("a plate that is too small", "plate is", across=2.35)
    judge("an origin that is not in the center", "origin of edge", off=0.05)
    judge("a bottom that is not flat", "bottom of edge", lift=0.05)
    whole, every, reach = Field("edge", ("plate",), 11.5, 12, 0.2, 2.4, 0.15, 2.5, {}).grid()
    print(f"       {len(whole)} plates fit whole, {len(every)} have their center inside and reach to {reach:.2f}")

    # something in the hand: the hold point of every agent lies in the middle of a bar of about 0.2 thick
    def grab(label, text, radius=0.095, at=(0, 0, 0), off=0.0, sleeve=None, look=False, plate=False):
        hand = InHand("ping", at, (-90, 0, 0), also=("patch",))
        hand.sleeve = {"in first person": sleeve} if sleeve else {}
        m = fresh(kind="effect", origin="custom", game=hand)
        m.part().add(box((0.6, 0.05, 0.8)) if plate else cylinder(radius, 0.8, at=(0, 0, off), sides=10))
        r = check.Result()
        objects = [make_object(m, p) for p in m.parts]
        bpy.context.view_layer.update()
        if look:
            _, hand.at, hand.turn, _, _ = inhand.search(hand, inhand.shells(*inhand.flat(objects)), tries=6, near=True)[0]
        hand.verify(objects, r)
        good = not r.errors if text is None else any(text in e for e in r.errors)
        print("ok    " if good else "FAILED", label, "" if good else f"-> {r.errors}")
        if not good:
            failed.append(label)

    grab("a bar in the closed hand, with the hold that the search finds", None, look=True)
    grab("a bar that is too thick for the hand", "into each other", radius=0.16)
    grab("a bar that is too thin for the hand", "of air between the palm", radius=0.04)
    grab("a bar beside the hand", "of air between the palm", at=(-0.4, 0, 0))
    grab("an object whose origin is not in the center", "it must be the origin", off=0.05)
    grab("a thin plate right through the fingers", "goes right through", plate=True)
    grab("a forearm in the object", "forearm sinks", sleeve=(0.03, 10, -0.1))
    grab("an arm that is too short", "too short", sleeve=(0, 10, 0.1))

    # the text for the game against the same place in Blender, both as a matrix. Blender x, y, z is -x, z, y in Roblox
    at, turn = (-0.2, -0.3, 0.4), (-81, 12, -22.5)
    text = inhand.cframe(at, turn)
    game = Matrix.Identity(4)
    for kind, a, b, c in re.findall(r"CFrame\.(new|Angles)\(([^,]+), ([^,]+), (.+?)\)(?= \*|$)", text):
        a, b, c = (float(re.search(r"-?\d[\d.]*(?=\)?$)", x)[0]) for x in (a, b, c))
        game = game @ (Matrix.Translation((a, b, c)) if kind == "new" else Matrix.Rotation(math.radians(a), 4, "X") @ Matrix.Rotation(math.radians(b), 4, "Y") @ Matrix.Rotation(math.radians(c), 4, "Z"))
    swap = Matrix(((-1, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
    want = swap @ inhand.place(at, turn) @ swap.inverted()
    good = max(abs(game[i][j] - want[i][j]) for i in range(4) for j in range(4)) < 1e-4
    print("ok    " if good else "FAILED", "a place written for the game", "" if good else f"-> {text}")
    if not good:
        failed.append("a place written for the game")


def test_barrier():
    """A wall of four panels in two steps, and the ways in which a step could be wrong."""
    def judge(label, text, *extra, thick=0.7, wide=1.5, high=10.0, change=None, triangles=600, warns=False, which=1):
        wall = Barrier(folds=((-1.5, 0.3), (0, -0.3), (1.5, 0.3)), most=triangles)
        m = fresh(kind="effect", colors=["Gunmetal", "Ink"], size=(6, 0.8, 10), origin="custom", palette="agent", max_triangles=2400, states=("whole", "damaged"), game=wall)
        for state in m.states:
            for i in range(4):
                wrong = state == "damaged" and i == which
                panel = box((wide, thick, high) if wrong else (1.5, 0.7, 10), base=(-2.25 + 1.5 * i, 0, -2), color=("Gunmetal", "Gunmetal Light")[i % 2])
                part = m.part(f"{state}_{i + 1}")
                part.add(change(panel) if wrong and change else panel, *(extra if wrong else ()))
        r = check.Result()
        wall.verify([make_object(m, p) for p in m.parts], r)
        said = r.warnings if warns else r.errors
        good = not r.errors and not r.warnings if text is None else any(text in e and (warns or "damaged" in e) for e in said) and not any("Step whole" in e for e in r.errors)
        print("ok    " if good else "FAILED", label, "" if good else f"-> {r.errors} {r.warnings}")
        if not good:
            failed.append(label)
        return wall, m

    wall, m = judge("a plain wall in two steps", None)
    groove = lambda w, d, y=-0.35: lambda p: p.cut(box((w, 2 * d, 3), at=(-0.75, y, 4), color="Ink"))
    judge("narrow grooves on both sides", None, change=lambda p: groove(0.2, 0.1, 0.35)(groove(0.2, 0.1)(p)))
    judge("a groove that is too wide", "wide lies deeper", change=groove(0.5, 0.2))
    judge("a hole", "straight lines pass", change=groove(0.1, 0.8))
    judge("a slit between two panels", "straight lines pass", wide=1.49)
    slant = lambda p: p.cut(box((0.05, 3, 3), at=(-0.75, 0, 4), rot=(0, 0, 50), color="Ink"))
    judge("a slit that is open only at an angle", "lines of sight", change=slant)
    judge("a crack that runs off the side", "seen at an angle", change=lambda p: p.cut(box((0.6, 0.3, 0.2), at=(-3, -0.35, 4), color="Ink")), which=0)
    judge("a panel that is too low", "straight lines pass", high=9.95)
    judge("a hinge that sticks out", "out of the box", box((0.2, 0.1, 0.2), at=(-0.75, -0.4, 5), color="Ink"))
    judge("a wall that is too thin", "wide lies deeper", thick=0.4)
    judge("too much of the accent", "has the accent", box((1.5, 0.76, 4), at=(-0.75, 0, 6), color="Patch"))
    judge("small parts in the calm area", "must be calm", box((0.4, 0.76, 0.4), at=(-0.75, 0, 4), color="Leather"), warns=True)
    judge("a part under the floor", "not plain under the floor", box((0.4, 0.76, 0.4), at=(-0.75, 0, -1), color="Cream"))
    judge("a side that is different", "different from the front", box((1.4, 0.1, 5), at=(-0.75, -0.34, 4), color="Ink"), warns=True)
    judge("too many triangles", "triangles, at most", triangles=11)

    # the folds: the lines stay together, both ends come closer, and flat is exactly the wall as it was made
    flat, half, shut = wall.pose(1), wall.pose(0.5), wall.pose(0)
    apart = max((p[i] @ Vector((x, y, 3)) - p[i + 1] @ Vector((x, y, 3))).length for p in (flat, half, shut) for i, (x, y) in enumerate(wall.folds))
    width = lambda p: max((m @ Vector((-3 + 1.5 * i + e, 0, 0))).x for i, m in enumerate(p) for e in (0, 1.5)) - min((m @ Vector((-3 + 1.5 * i + e, 0, 0))).x for i, m in enumerate(p) for e in (0, 1.5))
    # the backs come together at a fold at the back
    a, b = (shut[i] @ Vector((-1.5 + e, 0.3, 0)) for i, e in ((0, -1), (1, 1)))
    good = apart < 1e-5 and abs(width(flat) - 6) < 1e-5 and width(shut) < width(half) < 6 and (a - b).length < 0.5 and max(abs(flat[i][j][k] - (j == k)) for i in range(4) for j in range(4) for k in range(4)) < 1e-6
    print("ok    " if good else "FAILED", "the folds", f"{width(flat):.2f}, {width(half):.2f}, {width(shut):.2f} wide")
    if not good:
        failed.append("the folds")

    # steps are looked at one by one: the same place is allowed between them, but not within one
    m.size = (6, 0.7, 10)

    def clear():
        for o in list(bpy.data.meshes):          # takes the objects with it
            bpy.data.meshes.remove(o)
    clear()
    expect("two steps in the same place", None, m)
    clear()
    m.parts[0].add(box((0.4, 0.7, 0.4), at=(-2.25, 0, 5), color="Ink"))
    expect("flicker within one step", "Flicker", m)


def dome_shape(inner=20.0, outer=20.6, bottom=-10.0, around=24, gap=0, colors=("Wine", "Wine Dark"), eyes=(0, 120, 240), eye_z=(9.5, 14.5), wide=9):
    """A plain dome of flat panels whose inside lies at inner or further. gap: this many panels are left out of the wall, closed at the sides."""
    rows = 10
    low = math.asin(bottom / inner)
    ups = [low + (math.pi / 2 - low) * k / rows for k in range(rows + 1)]
    step = 2 * math.pi / around
    flat = 1 / math.cos(step / 2) / math.cos((ups[1] - ups[0]) / 2)
    v, f, c = [], [], []
    for r in (inner * flat, outer):
        for u in ups[:-1]:
            z = bottom if u == ups[0] else r * math.sin(u)
            w = math.sqrt(r * r - z * z)
            v += [(w * math.cos(step * i), w * math.sin(step * i), z) for i in range(around)]
        v.append((0, 0, r))
    n = rows * around + 1
    for side in (0, 1):
        for k in range(rows):
            for i in range(around):
                j, base = (i + 1) % around, side * n
                a, b = base + k * around + i, base + k * around + j
                top = (base + n - 1,) if k == rows - 1 else (base + (k + 1) * around + j, base + (k + 1) * around + i)
                face = (a, b, *top)
                f.append(face if side else tuple(reversed(face)))
                c.append(colors[0] if side else colors[1])
    f += [(i, (i + 1) % around, n + (i + 1) % around, n + i) for i in range(around)]
    c += [colors[0]] * around
    shell = Shell(v, f, c)
    marks = []
    for turn in eyes:                           # a plain bent strip on the outside
        a0, half, nx, nz = math.radians(turn - 90), wide / 2 / 16, 8, 6
        pts, g = [], []
        for r in (outer - 0.3, outer):
            for k in range(nz + 1):
                z = eye_z[0] + (eye_z[1] - eye_z[0]) * k / nz
                w = math.sqrt(r * r - z * z)
                pts += [(w * math.cos(a0 + half * q), w * math.sin(a0 + half * q), z) for q in (2 * i / nx - 1 for i in range(nx + 1))]
        q = lambda r, z, i: (r * (nz + 1) + z) * (nx + 1) + i
        for z in range(nz):
            for i in range(nx):
                g += [(q(1, z, i), q(1, z, i + 1), q(1, z + 1, i + 1), q(1, z + 1, i)), (q(0, z, i + 1), q(0, z, i), q(0, z + 1, i), q(0, z + 1, i + 1))]
            g += [(q(0, z, 0), q(1, z, 0), q(1, z + 1, 0), q(0, z + 1, 0)), (q(1, z, nx), q(0, z, nx), q(0, z + 1, nx), q(1, z + 1, nx))]
        for i in range(nx):
            g += [(q(1, nz, i), q(1, nz, i + 1), q(0, nz, i + 1), q(0, nz, i)), (q(0, 0, i), q(0, 0, i + 1), q(1, 0, i + 1), q(1, 0, i))]
        marks.append(raw(pts, g, "Cream"))
    return shell, marks


def test_screens():
    """A sign and a dome, and the ways in which players could look through them or misjudge them."""
    def judge(label, text, game, parts, warns=False, spoil=None):
        m = fresh(kind="effect", origin="custom", palette="agent", colors=["Graphite", "Wine"], game=game)
        for name, shapes in parts.items():
            m.part(name).add(*shapes)
        r = check.Result()
        objects = [make_object(m, p) for p in m.parts]
        if spoil:
            spoil(objects)
        game.verify(objects, r)
        said = r.warnings if warns else r.errors
        good = not r.errors and not r.warnings if text is None else any(text in e for e in said)
        print("ok    " if good else "FAILED", label, "" if good else f"-> {r.errors} {r.warnings}")
        if not good:
            failed.append(label)

    board = lambda size=(14, 0.3, 12), x=0, z=-2: box(size, base=(x, 0, z), color="Graphite")
    cross = lambda x=-5.7, z=8.7, size=(1.8, 0.5, 1.8): box(size, at=(x, 0, z), color="Cream")
    sign = lambda label, text, *shapes, target=None, **k: judge(label, text, Sign(), {"": shapes or (board(),), "cross": (target or cross(),)}, **k)
    sign("a plain sign", None)
    sign("a sun and shallow relief", None, board().cut(box((3, 0.08, 3), at=(0, -0.15, 7), color="Mustard")).cut(box((3, 0.08, 3), at=(0, 0.15, 7), color="Mustard")))
    sign("a sign that is too narrow", "it runs from", board((13.96, 0.3, 12)))
    sign("a cross on the wrong side", "has its middle at", target=cross(x=5.7))
    sign("a cross that is too small", "has its middle at", target=cross(size=(1.7, 0.5, 1.7)))
    sign("a hole in the sign", "straight lines pass", board().cut(box((0.2, 1, 0.2), at=(3, 0, 6), color="Ink")))
    sign("a slit that is open only at an angle", "lines of sight", board().cut(box((0.1, 3, 6), at=(2, 0, 4), rot=(0, 0, 60), color="Ink")))
    sign("relief that is too deep", "relief goes", board().cut(box((1, 0.2, 1), at=(3, -0.15, 7), color="Ink")))
    sign("another picture on the back", "back differs", board().cut(box((3, 0.08, 3), at=(3, -0.15, 8), color="Mustard")))
    sign("small things where heads appear", "only large surfaces", board().cut(box((1, 0.08, 1), at=(3, -0.15, 4), color="Cream")).cut(box((1, 0.08, 1), at=(3, 0.15, 4), color="Cream")), warns=True)
    sign("a picture under the floor", "under the floor", board().cut(box((1, 0.08, 1), at=(3, -0.15, -1), color="Mustard")).cut(box((1, 0.08, 1), at=(3, 0.15, -1), color="Mustard")))

    def dome(label, text, spoil=None, most=4000, **k):
        shell, marks = dome_shape(**k)
        judge(label, text, Dome(most=most), {"": (shell, *marks)}, spoil=spoil)
    dome("a plain dome", None)
    dome("panels that are too large", "a panel comes to", around=12, outer=20.6, inner=19.5)
    dome("a dome that is too large", "a corner lies", outer=20.7)
    dome("a dome that ends too high", "the lowest point", bottom=-9)
    dome("an inside that is as light as the outside", "must be darker", colors=("Wine", "Wine Light"))
    dome("an accent that is no seam", "only narrow seams", colors=("Banner", "Wine Dark"))
    dome("a dome with two eyes", "no eye at 240", eyes=(0, 120))
    dome("eyes at unequal distances", "equal distances", eyes=(0, 120, 250))
    dome("an eye that is too low", "it must be between", eye_z=(7, 12))
    dome("an eye that is too small", "wide, at least", wide=4)
    dome("too many triangles", "the request allows", most=400)

    def slit(objects):                          # one panel shrinks a little, on both sides
        bm = bmesh.new()
        bm.from_mesh(objects[0].data)
        bm.faces.ensure_lookup_table()
        picked = [f for f in bm.faces if (f.calc_center_median().normalized() - Vector((0.05, 0.85, 0.53)).normalized()).length < 0.14]
        near = min(picked, key=lambda f: (f.calc_center_median().normalized() - Vector((0.05, 0.85, 0.53)).normalized()).length)
        d = near.calc_center_median().normalized()
        both = [f for f in picked if (f.calc_center_median().normalized() - d).length < 0.02]
        for f in both:
            c = f.calc_center_median()
            new = bmesh.ops.split(bm, geom=[f])["geom"]
            for v in {v for g in new if isinstance(g, bmesh.types.BMFace) for v in g.verts}:
                v.co = c + (v.co - c) * 0.96
        bm.to_mesh(objects[0].data)
        bm.free()
    dome("a narrow gap around one panel", "lines of sight", spoil=slit)

    # something that floats above the open hand
    def above(label, text, at):
        hand = InHand("banner", at, (-90, -80, 0), above=0.4)
        m = fresh(kind="effect", origin="custom", game=hand)
        m.part().add(box((0.5, 0.5, 0.3)))
        r = check.Result()
        objects = [make_object(m, p) for p in m.parts]
        bpy.context.view_layer.update()
        hand.verify(objects, r)
        good = not r.errors if text is None else any(text in e for e in r.errors)
        print("ok    " if good else "FAILED", label, "" if good else f"-> {r.errors}")
        if not good:
            failed.append(label)
    above("something above the open hand", None, (0, 0.05, -0.42))
    above("something that rests on the hand", "must float above", (0, 0.05, -0.2))
    above("something far above the hand", "it must be 0.03 to", (0, 0.05, -0.8))


def cable_piece(m, name, x, ends="round", wide=0.13, extra=0.0, long=1.4, sides=4):
    """A piece of cable with half round ends, lying along Y at this x."""
    reach, rings = long / 2 - 0.13, []
    for inward, z in ((0, 0), (0, 0.07), (0.06, 0.16)):
        r = wide - inward
        half = [(math.cos(math.pi * k / sides) * r, math.sin(math.pi * k / sides) * r) for k in range(sides + 1)]
        if ends == "square":
            half = [(r, 0.13 - inward), (-r, 0.13 - inward)]
        rings.append([(x + a, reach + b, z) for a, b in half] + [(x - a, -reach - b, z) for a, b in half])
    n = len(rings[0])
    v = [p for ring in rings for p in ring]
    f = [tuple(range(n))[::-1], tuple(range(2 * n, 3 * n))] + [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(2) for i in range(n)]
    high = 0.16 + (0.08 if extra else 0)
    part = m.part(name, (x, 0, high / 2))
    part.add(raw(v, f, "Branch"))
    if extra:
        part.add(box((0.26 + extra, 0.2, high), base=(x, 0, 0), color="Leather"))


def test_ground():
    """Loose pieces of cable, a part that turns, and something that stands on the map, and how each could be wrong."""
    def judge(label, text, game, build):
        m = fresh(kind="effect", origin="custom", palette="agent", game=game)
        build(m)
        r = check.Result()
        objects = [make_object(m, p) for p in m.parts]
        bpy.context.view_layer.update()
        game.verify(objects, r)
        good = not r.errors if text is None else any(text in e for e in r.errors)
        print("ok    " if good else "FAILED", label, "" if good else f"-> {r.errors} {r.facts}")
        if not good:
            failed.append(label)
        return r.facts.get("game")

    def cable(a={}, b={}, plug=(0.42, 0.8, 0.26)):
        def build(m):
            cable_piece(m, "piece_a", -1, **a)
            cable_piece(m, "piece_b", 0, **{"extra": 0.04, **b})
            m.part("plug", (1, 0, plug[2] / 2)).add(box(plug, base=(1, 0, 0), color="Gunmetal"))
        return build
    f = judge("a cable with round ends", None, LaidCable(), cable())
    print("       bends:", [tuple(round(x, 4) for x in b) for b in f["bends"]], "scale", [round(x, 3) for x in f["scale"]])
    judge("square ends, which leave a corner", "in a bend", LaidCable(), cable(dict(ends="square"), dict(ends="square")))
    judge("ends with too few facets", "inside the full round", LaidCable(), cable(dict(sides=2), dict(sides=2)))
    judge("a second piece that is narrower", "cross-section of piece_b", LaidCable(), cable(b=dict(wide=0.115)))
    judge("a piece that is too short", "piece_a is", LaidCable(), cable(dict(long=1.35)))
    judge("a clip that is too wide", "piece_b is", LaidCable(), cable(b=dict(extra=0.08)))
    judge("a plug that is too small", "plug is", LaidCable(), cable(plug=(0.42, 0.7, 0.26)))

    def plant(leaves=((0, 0, 1.75, 1.5, 1.5, 1.5),), off=0.0):
        def build(m):
            p = m.part()
            p.add(cylinder(0.5, 1.05, base=(0, 0, off), sides=10, color="Branch"))
            for x, y, z, a, b, c in leaves:
                p.add(box((a, b, c), at=(x, y, z), color="Branch"))
        return build
    judge("a plant that fills its box", None, Standing(), plant())
    judge("a plant that sticks out", "out of the box", Standing(), plant(((0, 0, 1.75, 1.7, 1.5, 1.5),)))
    judge("a plant that is too high", "out of the box", Standing(), plant(((0, 0, 1.95, 1.5, 1.5, 1.5),)))
    judge("a plant that floats", "lowest point", Standing(), plant(off=0.05))
    judge("a plant with a gap in the middle", "of the middle is a gap", Standing(), plant(((0.6, 0, 1.6, 0.2, 0.2, 1.8), (-0.6, 0, 1.6, 0.2, 0.2, 1.8), (0, 0, 2.3, 1.4, 0.2, 0.2))))

    def toy(wing=0.1, ear=-0.2, high=0.3):
        def build(m):
            m.part().add(box((0.3, 0.6, 0.2), at=(0, 0, 0), color="Gunmetal"), box((0.3, 0.05, 0.3), at=(0, ear, 0.2), color="Gunmetal"))
            m.part("key", (0, 0.05, 0.1)).add(cylinder(0.03, 0.3, at=(0, 0.05, 0.17), color="Byte"), box((2 * wing, 0.04, 0.12), at=(0, 0.05, high), color="Byte"))
        return build

    def spins(label, right, build):
        m = fresh(kind="effect", origin="custom", palette="agent")
        build(m)
        objects = [make_object(m, p) for p in m.parts]
        bpy.context.view_layer.update()
        free = ground.turn_free(objects, "key", 0.045)
        good = right(dict(free))
        print("ok    " if good else "FAILED", label, "" if good else f"-> {free}")
        if not good:
            failed.append(label)
    spins("a key with room all the way around", lambda d: len(d) == 24 and 0.05 < min(d.values()) < 0.2, toy())
    spins("a key that hits an ear when it has turned", lambda d: d[0] > 0.01 and d[90] < 0, toy(wing=0.28))
    spins("a key that lies on the body", lambda d: min(d.values()) < 0, toy(high=0.15))


def test_kit():
    """A set with a wall, and the ways in which a piece could leave its box."""
    def judge(label, text, *shapes, sides=("left", "right"), **item):
        m = fresh(kind="building piece", size=None, max_triangles=0, origin="custom",
                  kit=Kit([Item("wall", (-4, -0.5, 0, 4, 0.5, 12), item.pop("most", 200), dents=("front",), exact=sides, **item), Item("post", (-1, -1, 0, 1, 1, 4), 50, top=0.1)]))
        m.part("wall").add(*shapes)
        m.part("post").add(box((2, 2, 4), base=(0, 0, 0)))
        m.kit.arrange(m)
        r = check.Result()
        m.kit.verify([make_object(m, p) for p in m.parts], r)
        good = not r.errors if text is None else any(text in e for e in r.errors)
        print("ok    " if good else "FAILED", label, "" if good else f"-> {r.errors}")
        if not good:
            failed.append(label)

    wall = lambda w=8, deep=1.0, y=0.0, z=12: box((w, deep, z), base=(0, y, 0))
    judge("a wall that fills its box", None, wall())
    judge("a panel that sticks out 0.2", None, wall(), box((2, 0.4, 2), (0, -0.5, 8)))
    judge("a panel that sticks out 0.3", "sticks 0.300 out", wall(), box((2, 0.4, 2), (0, -0.6, 8)))
    judge("a wall that is too short for its neighbor", "must end exactly", wall(7.9))
    judge("a front that lies too deep", "deeper than", wall(8, 0.4, 0.3))
    judge("a gap at the foot", "deeper than", box((8, 1, 11.6), base=(0, 0, 0.4)))
    judge("too many triangles", "at most 10", wall(), most=10)
    judge("a top that is too low", "points of the top", wall(z=11.5), top=0.1)


def test_area():
    """The Bakery, the Basin, the Cold Hall, the Quay and Nets with Steps, with their finished pieces, and the ways in which an area could be put together wrong."""
    import runpy
    from oc.area import Scene, rounding

    # a hole that is only a rounding error along an edge, and slits that are not. Seen from 30 and from 100 studs, at many angles
    for far in (30, 100):
        eye, right = Vector((0, -far, 0)), []
        for turn in range(0, 180, 5):
            along = Vector((math.cos(math.radians(turn)), 0, math.sin(math.radians(turn))))
            across = Vector((-along.z, 0, along.x))
            offset = lambda e, w: (e + w * (-e.y / w.y)).dot(across)
            for wide in (0.003, 0.02):
                for at in (0.02, 0.5, 0.98):                    # how far across the slit the look goes
                    slit = lambda e, w: 0 < offset(e, w) < wide
                    right.append(not rounding(slit, eye, (across * wide * at - eye).normalized()))
            edge = lambda e, w: abs(offset(e, w)) < 2e-5        # a line that gives a wrong answer
            right.append(rounding(edge, eye, (-eye).normalized()))
        good = all(right)
        print("ok    " if good else "FAILED", f"a slit or only an edge, from {far} studs, {len(right)} looks", "" if good else f"-> {right.count(False)} wrong")
        if not good:
            failed.append(f"a slit or only an edge, from {far} studs")

    def start(name):
        area = runpy.run_path(str(ROOT / "Blender" / "models" / name / f"{name}.py"))["AREA"]
        return area, area.places
    area, places = start("bakery_area")

    def judge(label, text, change=lambda p: None, spoil=lambda mesh: None):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        area.places, area.errors, area.facts = json.loads(json.dumps(places)), [], {}
        change(area.places)
        area.load()
        spoil(area.mesh)
        area.verify()
        good = not area.errors if text is None else any(text in e for e in area.errors)
        print("ok    " if good else "FAILED", label, "" if good else f"-> {area.errors}")
        if not good:
            failed.append(label)

    find = lambda p, name, n=0: [q for q in p if q["piece"] == name][n]

    def shift(name, k, by, n=0):
        def change(p):
            find(p, name, n)["position"][k] += by
        return change

    judge("the Bakery", None)
    judge("a wall 0.2 out of line", "behind the box", shift("harbor_walls_wall_16", 0, 0.2))
    judge("a missing piece of roof edge", "behind the box", lambda p: p.remove(find(p, "harbor_walls_roof_16")))
    judge("a tile that is missing", "another height", lambda p: p.remove(find(p, "harbor_ground_tile_a")))
    judge("a tile that lies twice", "Overlapping", lambda p: p.append(dict(find(p, "harbor_ground_tile_a"))))
    judge("cover 1 stud out of place", "another height", shift("bakery_cover_flour_silo", 0, 1))
    judge("a slit between two crates", "see through", shift("bakery_cover_crate_half", 0, 0.6))
    judge("a light post in the opening", "Opening A", shift("harbor_walls_upright", 2, 0.2, 2))
    judge("a mirrored turn", "behind the box", lambda p: find(p, "harbor_walls_corner_out").update(rotation=[0, 270, 0]))

    area, places = start("basin_area")
    judge("the Basin", None)
    judge("a rim that sticks up 0.05", "The rim lies", shift("harbor_basin_edge_8", 1, 0.05, 5))
    judge("a ramp the wrong way round", "another height", lambda p: find(p, "harbor_basin_ramp").update(rotation=[0, 180, 0]))
    judge("a floor tile 0.3 too deep", "another height", shift("harbor_basin_floor", 1, -0.3))
    judge("a missing edge under a wall", "Holes", lambda p: p.remove(find(p, "harbor_basin_edge_4")))
    judge("a wall over the plain wall of a neighbor", "Overlapping", lambda p: p.append(dict(find(p, "harbor_walls_cream_face_4"), piece="harbor_walls_cream_wall_4", position=[-1, 0, 24.55])))
    judge("a ridge above the street of a neighbor", "teal_ridge floats", lambda p: find(p, "harbor_walls_teal_ridge").update(position=[66.5, 16, -47], rotation=[0, 90, 0]))
    judge("a ridge that stands half on a building", "teal_ridge floats", lambda p: find(p, "harbor_walls_teal_ridge").update(position=[66.5, 16, -14], rotation=[0, 90, 0]))
    judge("a cable without a ridge at one end", "cable floats", lambda p: p.remove(max((q for q in p if q["piece"] == "harbor_walls_teal_ridge"), key=lambda q: q["position"][0])))
    judge("a vent that hangs in the air", "vent floats", shift("harbor_details_vent", 0, -2))
    known = area._file_known
    area._file_known = lambda: {**known(), "crate/crate.glb": "0"}
    judge("an uploaded file that changed", "not the uploaded file")

    area, places = start("cold_hall_area")
    judge("the Cold Hall", None)
    judge("a post in an opening with its sides on different walls", "Opening B3", shift("harbor_walls_cool_upright", 2, 0.2))
    judge("a snowman beside the roof", "snowman floats", shift("cold_hall_details_snowman", 0, -6))
    judge("a beam that hangs above its walls", "beam floats", shift("cold_hall_details_beam", 1, 1))

    area, places = start("quay_area")
    judge("the Quay", None)
    judge("a post in the passage to Nets", "Opening Nets", shift("harbor_walls_sand_upright", 2, 0.3, 1))
    judge("a railing that stands in A1", "Opening A1", shift("harbor_ground_railing_16", 0, 0.3))
    judge("a post beside A1 that sticks out of its wall", "sticks", shift("harbor_walls_sand_upright", 0, -0.3))
    judge("a gull beside its lamp", "gull floats", shift("quay_details_gull", 2, 3))
    judge("a lighthouse that hangs over the street", "lighthouse floats", shift("quay_lighthouse", 0, -5))
    judge("the quay wall in one plane with that of the Bakery", "Overlapping", lambda p: [q["position"].__setitem__(0, -112.25) for q in p if q["piece"].startswith("harbor_ground_quay_")])
    judge("the stall 1 stud into the line to the Bakery", "lines of sight differ", shift("quay_cover_fish_stall", 0, 1))

    area, places = start("nets_area")                           # two groups of the block version in one area
    judge("Nets and Steps", None)
    judge("a post that narrows the way into Steps", "Opening Street-E", shift("harbor_walls_cream_upright", 2, 0.3, 4))
    judge("a skin in one plane with the plain wall under it", "Overlapping", shift("harbor_walls_nets_face_3", 2, -0.25))
    judge("a clock with one leg over the passage", "steps_clock floats", shift("steps_clock", 0, 2))
    judge("a clock that hangs above both its roofs", "steps_clock floats", shift("steps_clock", 1, 0.5))
    judge("a crane over the water", "nets_crane floats", shift("nets_crane", 0, -4))
    judge("spools 1 stud out of place", "another height", shift("nets_cover", 0, 1))

    # one known fault of the crane may stay: the fold above the window of its cab. Nothing else
    known = area.known_faults

    def flip(piece, where):
        """Turns faces inside out. where: (middle, normal) of a face, in the space of the model."""
        def spoil(mesh):
            m = mesh[piece]
            gone = [p for p in m.polygons if where(p.center, p.normal)]
            assert gone, f"nothing to flip on {piece}"
            for p in gone:
                p.flip()
            m.update()
        return spoil
    inside = lambda c, k: all(a - 0.1 <= v <= b + 0.1 for a, v, b in zip(k["low"], c, k["high"]))

    # look straight at the known place from many sides. The random looks of the area check don't always hit something this small
    bpy.ops.wm.read_factory_settings(use_empty=True)
    area.places = places
    area.load()
    area.world = Scene([*area.new, *area.around])
    crane, rand, hits = next(o for o in area.new if o.name.startswith("nets_crane#")), random.Random(5), []
    for _ in range(20000):
        at = crane.matrix_basis @ Vector([rand.uniform(a, b) for a, b in zip(known[0]["low"], known[0]["high"])])
        way = Vector([rand.gauss(0, 1) for _ in range(3)]).normalized()
        hit = area.world.tree.ray_cast(at - way * 3, way)
        if hit[0] is not None and hit[1].dot(way) > 1e-3 and area.world.owner[hit[2]] == crane.name:
            p = crane.matrix_basis.inverted() @ hit[0]
            if all(a <= v <= b for a, v, b in zip(known[0]["low"], p, known[0]["high"])):
                hits.append((hit, way))

    def accepts(label, faults, right):
        area.known_faults = faults
        n = sum(area._known_fault(*h) for h in hits)
        good = bool(hits) and right(n)
        print("ok    " if good else "FAILED", f"{label}, {n} of {len(hits)} looks accepted")
        if not good:
            failed.append(label)
    accepts("the fold on the crane with its exception", known, lambda n: n > 0)
    accepts("the fold on the crane without its exception", (), lambda n: n == 0)
    accepts("an exception that belongs to another piece", (dict(known[0], piece="steps_clock"),), lambda n: n == 0)
    accepts("the known place with nothing right behind it", (dict(known[0], behind=0.001),), lambda n: n < len(hits) / 100)    # at the crease it does lie that close
    accepts("the same fault just outside the known place", (dict(known[0], low=(-3.70, 0.12, 7.33), high=(-2.59, 0.97, 7.44)),), lambda n: n == 0)
    area.known_faults = known
    judge("a second fault on the crane, on its spool", "Holes: {'nets_crane'", spoil=flip("nets_crane", lambda c, n: 7 < c.z < 12 and c.x * 0.6 - c.y * 0.8 > 4.5))
    judge("a second fault on the crane, on its cab", "Holes: {'nets_crane'", spoil=flip("nets_crane", lambda c, n: 5.5 < c.z < 7.2 and -5.1 < c.x < -4.2 and c.y < 1.8 and n.x * -0.8 - n.y * 0.6 > 0.99 and not inside(c, known[0])))


    area, places = start("laundry_area")
    judge("Laundry and the Alley", None)
    judge("a washing line with a post beside its roof", "laundry_line floats", shift("laundry_line", 2, 4))
    judge("a washing line that hangs above the roofs", "laundry_line floats", shift("laundry_line", 1, 0.5))
    judge("a post that narrows the way into the yard", "Opening Street-E", shift("harbor_walls_sage_upright", 2, 0.3))
    judge("a cable that ends beside its ridge", "cable floats", shift("harbor_details_cable", 2, -8))
    judge("the washing machines 1 stud out of place", "another height", shift("laundry_cover_washing_machines", 0, 1))
    judge("a floppy disk that hangs in the air", "floppy floats", shift("laundry_details_drying_floppy", 2, 1))

for part in PARTS:
    {"shapes": test_shapes, "broken": test_broken, "export": test_export, "rig": test_rig, "weapon": test_weapon, "map": test_map, "cloud": test_cloud, "game": test_game, "barrier": test_barrier, "screens": test_screens, "ground": test_ground, "kit": test_kit, "area": test_area}[part]()
print(f"\nSELFTEST {" ".join(PARTS)} {'PASSED' if not failed else 'FAILED: ' + ', '.join(failed)}")
if failed:
    raise SystemExit(1)
