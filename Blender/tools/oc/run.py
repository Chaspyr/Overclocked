"""The whole chain for one model: build, check, preview sheets, export, open again, report."""
import copy
import inspect
import json
import sys
import time
from pathlib import Path

import bpy

from . import agent, check, export, hold, palette, render, rig as r15, weapon
from .model import chain, make_object, signature

ROOT = Path(__file__).resolve().parents[3]


def _built(model, build):
    m = copy.deepcopy(model)
    m.parts = []
    build(m)
    m.parts = [p for p in m.parts if p.shells]
    if m.kit:
        m.kit.arrange(m)
    return m


def run(model, build):
    start = time.time()
    script = Path(inspect.getfile(build)).resolve()
    also = model.map.also if model.map else {}
    folder = script.parent
    if script.stem != model.name or folder.name != model.name:
        raise ValueError(f"Expected {model.name}/{model.name}.py, this is {folder.name}/{script.name}")
    # old results would look finished if this run fails
    for old in [*folder.glob("preview_*.png"), folder / "report.md", folder / f"{model.name}_colors.png",
                *(folder / f"{model.name}{end}" for end in (".glb", ".fbx", "_collision.glb", "_collision.json", *(f"_{end}.glb" for end in also)))]:
        old.unlink(missing_ok=True)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    model = _built(model, build)
    same = signature(model) == signature(_built(model, build))
    objects = [make_object(model, p) for p in model.parts]
    result = check.check(model, objects, ROOT)
    if not same:
        result.error("The script gives a different model each time. Use a fixed seed for random numbers")

    if model.weapon and model.weapon.agents and objects and result.facts:
        hold.check_hands(model, objects, folder, result)
    boxes = json.loads(json.dumps(model.map.collision())) if model.map else []
    sheets = []
    if objects and result.facts:
        studio = render.Studio(model, objects)
        sheets = model.map.sheets(studio, folder, boxes) if model.map else studio.sheets(folder)
        studio.clean()

    exports, picture = [], model.picture
    if model.own_colors:
        picture = folder / f"{model.name}_colors.png"
        palette.write_own(picture)
    if not result.errors:
        visible = [o for o in objects if not o.name.endswith("_Collision")]
        collision = [o for o in objects if o.name.endswith("_Collision")]
        jobs = [(folder / f"{model.name}.{model.export}", visible, True)]
        if model.rig:  # the GLB has no skeleton, so it is written before the skeleton is made
            jobs.insert(0, (folder / f"{model.name}.glb", visible, True))
        if collision:
            jobs.append((folder / f"{model.name}_collision.glb", collision, False))
        for end, names in also.items():  # before the whole map, because the map is measured on the file opened last
            group = [o for o in visible if o.name in {f"{model.name}_{n}" for n in names}]
            if len(group) != len(names):
                raise ValueError(f"{model.name}_{end}.glb: not every mesh in its list exists")
            jobs.insert(0, (folder / f"{model.name}_{end}.glb", group, True))
        jobs = [(path, export.measure(group), group, textured) for path, group, textured in jobs]
        for path, _, group, _ in jobs:
            if model.rig and path.suffix == ".fbx":
                group = [r15.armature(model.rig, group), *group]
            export.write(group, path)
        for path, before, _, textured in jobs:  # opening a file throws the scene away, so this comes last
            problems = export.reopen(path, before, textured, model.rig if path.suffix == ".fbx" else None, picture)
            result.errors += problems
            exports.append((path, not problems))
        if model.map and not result.errors:  # measured on the files themselves: the scene holds the export that was just opened
            plain = folder / f"{model.name}_collision.json"
            plain.write_text("[\n" + ",\n".join("  " + json.dumps(b) for b in boxes) + "\n]\n", encoding="utf-8", newline="\n")
            meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
            model.map.verify(meshes, json.loads(plain.read_text(encoding="utf-8")), result)
            exports.append((plain, not result.errors))
            jobs.append((plain, None, None, None))
        for limits in (model.cloud, model.game, model.kit):
            if limits and not result.errors:
                limits.verify([o for o in bpy.context.scene.objects if o.type == "MESH"], result)
        if model.like and not result.errors:
            result.errors += agent.check_skeleton(folder / f"{model.name}.fbx", folder.parent / model.like / f"{model.like}.fbx")
            result.facts["same skeleton"] = not result.errors
        if result.errors:
            exports = [(path, False) for path, _ in exports]
            for path, _, _, _ in jobs:
                path.unlink(missing_ok=True)

    write_report(model, folder, result, sheets, exports)
    parts = ", ".join(f"{n} {c:,}" for n, c in result.facts.get("triangles", {}).items())
    print(f"\noc> {model.name}: {'FAILED' if result.errors else 'CHECKS PASSED'} in {time.time() - start:.0f} s")
    if result.facts:
        f = result.facts
        for label, (got, least, most) in f.get("shares", {}).items():
            print(f"oc> {label}: {got:.0%} of the visible surface, target {least:.0%} to {most:.0%}")
        print(f"oc> Size {' x '.join(f'{x:.2f}' for x in f['size'])} studs, {f['total']:,} triangles, {f['shapes']} shapes ({parts})")
    for text in result.errors:
        print("oc> ERROR  ", text)
    for text in result.warnings:
        print("oc> WARNING", text)
    for path in sheets:
        print("oc> LOOK AT", path)
    for path, ok in exports:
        print("oc> EXPORT ", path, "ok" if ok else "REMOVED")
    sys.stdout.flush()
    if result.errors:
        raise SystemExit(1)  # Blender passes this on as its exit code


def write_report(model, folder, result, sheets, exports):
    f = result.facts
    lines = [f"# {model.name}", "",
             f"**Result:** {'checks failed, not finished' if result.errors else 'all automatic checks passed'}", ""]
    if model.request:
        lines += [f"**Request:** `{model.request}`", ""]
    if f:
        want = " × ".join(f"{x:g}" for x in model.size) if model.size else "see Pieces"
        lines += [
            "| | Result | Request |", "|---|---|---|",
            f"| Size (width × depth × height, studs) | {' × '.join(f'{x:.2f}' for x in f['size']) if model.size else 'see Pieces'} | {want}{f', give or take {model.slack:.0%}' if model.slack else ''} |",
            f"| Triangles | {f['total']:,} | {'see Pieces' if model.kit else f'at most {model.max_triangles:,}' + (' per step' if model.states else '')} |",
            f"| Kind | {model.kind} | |",
            f"| Origin | {model.origin} | |",
            f"| Build rounds | {model.rounds} | |", "",
            "## Meshes", "", "Positions are in Blender: +Z is up and the front faces −Y.", "",
            "| Mesh | Triangles | Origin | |", "|---|---|---|---|"]
        moves = {}
        for m in model.moves:
            for step in chain(m):
                text = []
                if step.turn:
                    text.append(f"turns {step.turn:g}° around {step.axis}")
                if any(step.slide):
                    text.append(f"slides {tuple(step.slide)}")
                moves.setdefault(m.part, []).append(" and ".join(text))
        for p in model.parts:
            note = ", ".join(moves.get(p.name, [])) or ("collision" if p.is_collision else "glows" if p.glow else "")
            lines.append(f"| `{p.full}` | {f['triangles'][p.full]:,} | {', '.join(f'{x:g}' for x in p.origin)} | {note} |")
        if model.rig:
            lines += ["", "## Skeleton", "", "Roblox's standard R15. Every mesh belongs fully to the bone with its own name. "
                      "All bones have rotation 0. `Root` lies on the ground at 0, 0, 0, and `HumanoidRootNode` and `LowerTorso` "
                      "lie at the hips. The pivot of every mesh is 0, 0, 0.", "",
                      "| Bone | Parent | Position (Blender) |", "|---|---|---|"]
            lines += [f"| `{b}` | {r15.BONES[b] or ''} | {', '.join(f'{x:g}' for x in p.to_tuple(3))} |"
                      for b, p in r15.heads(model.rig).items()]
            lines += ["", "| Part | Triangles | Roblox allows |", "|---|---|---|"]
            lines += [f"| {k} | {n:,} | {most:,} |" for k, (n, most) in f.get("groups", {}).items()]
        lines += agent.report(model, f) + weapon.report(model, f) + hold.report(f)
        lines += model.map.report(f) if model.map else []
        lines += model.cloud.report(f) if model.cloud else []
        lines += model.game.report(f) if model.game else []
        lines += model.kit.report(f) if model.kit else []
        total = sum(f["area"].values()) or 1
        lines += ["", "## Colors", ""]
        if "shares" in f:
            lines += ["Measured on the visible surface.", "", "| | Share | Target |", "|---|---|---|"]
            lines += [f"| {k} | {got:.0%} | {least:.0%} to {most:.0%} |" for k, (got, least, most) in f["shares"].items()] + [""]
        lines += ["| Color | Hex | Share of the surface |", "|---|---|---|"]
        lines += [f"| {c} | `#{palette.HEX[c]}` | {a / total:.0%} |" for c, a in f["area"].most_common() if c]
    lines += ["", "## Files", ""]
    lines += [f"- `{path.name}`: " + (("written and read back" if path.suffix == ".json" else "opened again in an empty scene, the same as the original")
                                       if ok else "NOT right, removed") for path, ok in exports] or ["- No export, because a check failed."]
    lines += [f"- `{model.name}_colors.png`: its own colors, also inside the export"] if model.own_colors else []
    lines += ["- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports"] if model.palette == "agent" else []
    lines += [f"- `{p.name}`" for p in sheets]
    if result.errors:
        lines += ["", "## Failed checks", ""] + [f"- {t}" for t in result.errors]
    if result.warnings:
        lines += ["", "## Warnings", ""] + [f"- {t}" for t in result.warnings]
    if model.notes:
        lines += ["", "## Notes", ""] + [f"- {t}" for t in model.notes]
    lines += ["", "## Known problems", ""] + ([f"- {t}" for t in model.known_problems] or ["None."])
    lines += ["", "## Not checked", "",
              "- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.", ""]
    (folder / "report.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
