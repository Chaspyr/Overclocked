"""boardwalk_finished: checks the whole finished map at once. It reads the lists of all eight areas as they are, and writes only a report and pictures."""
import json
import os
import runpy
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy  # noqa: E402
import numpy as np  # noqa: E402
from mathutils import Vector  # noqa: E402
from oc.area import FLOOR, MODELS, Area, Scene, spot, to_plan  # noqa: E402

AREAS = ("quay_area", "bakery_area", "nets_area", "basin_area", "cold_hall_area", "laundry_area", "ferry_area", "post_area")
PLAIN = ("water",)                                                              # the only mesh of the block version that is left
FOLDER = Path(__file__).resolve().parent
parts = {n: runpy.run_path(str(MODELS / n / f"{n}.py"))["AREA"] for n in AREAS}
together = lambda key: tuple(dict.fromkeys(v for a in parts.values() for v in getattr(a, key)))

MAP = Area(
    name="boardwalk_finished",
    group=tuple(g for a in parts.values() for g in a.groups),
    replaces=together("replaces"),
    models=together("models"),
    overhead=together("overhead"),
    free=together("free"),
    openings=tuple(o["id"] for o in parts["ferry_area"].plan.data["openings"]),
    passages=tuple({tuple(p["line"]): p for a in parts.values() for p in a.passages}.values()),    # two neighbors both name the opening between them
    legs={k: v for a in parts.values() for k, v in a.legs.items()},
    plain=tuple(r for a in parts.values() for r in a.plain),
    still=(("fan_windmill", (0, -4, -4)),),
    known_faults=tuple(f for a in parts.values() for f in a.known_faults),
    most=10 ** 9,
    meshes=10 ** 9,
    far=215,
    views=(("FROM THE SOUTHWEST", (-0.55, 0.8, 0.6)), ("FROM THE NORTHEAST", (0.55, 0.8, -0.6)),
           ("FROM THE SOUTH, over the water", (0.1, 0.65, 0.85)), ("FROM THE SOUTHEAST, with the sun", (0.65, 0.65, 0.6))),
)
lists = {n: json.loads((MODELS / n / f"{n}.json").read_text(encoding="utf-8")) for n in AREAS}
MAP.places = [p for places in lists.values() for p in places]


def floors():
    """How many finished pieces make the floor at five points of every square: their upper side lies on the height of the plan, within 0.11."""
    plan, up = MAP.plan, Vector((0, 0, 1))
    floor = {n for n, mesh in MAP.mesh.items() if min(v.co.z for v in mesh.vertices) < -0.02}   # cover starts at 0, on the floor. Looking down through it would miss a floor in the same plane
    grounds = Scene([o for o in MAP.new if (n := o.name.split("#")[0]) in floor and n not in MAP.overhead and not n.endswith("_rest")])
    count, wrong = Counter(), []
    for i, j in np.argwhere(MAP.own):
        for u, w in ((0.5, 0.5), (0.27, 0.31), (0.73, 0.29), (0.29, 0.71), (0.71, 0.73)):
            x, z = i + plan.x0 + u + 3e-4, j + plan.z0 + w + 2e-4
            if not MAP.mine(x, z):
                continue
            level = MAP.ground(x, z)
            at, found = spot(x, level + 0.11, z), set()
            while True:
                hit = grounds.tree.ray_cast(at, -up, at.z - (level - 0.11))
                if hit[0] is None:
                    break
                if hit[1].z > 0.5:
                    found.add(grounds.owner[hit[2]])
                at = hit[0] - up * 1e-4
            count[len(found)] += 1
            if len(found) != 1:
                wrong.append((round(float(x), 1), round(float(z), 1), sorted(found)))
    return count, wrong


def main():
    for old in [*FOLDER.glob("preview_*.png"), FOLDER / "report.md"]:
        old.unlink(missing_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MAP.load()
    left = sorted(o.data.name.removeprefix("boardwalk_blocks_") for o in MAP.around if o not in MAP.standing)
    if left != sorted(PLAIN):
        MAP.errors.append(f"These meshes of the block version are left: {left}")
    MAP.verify()
    count, wrong = floors()
    if wrong:
        MAP.errors.append(f"{len(wrong)} points don't have exactly one floor. First: {wrong[:6]}")
    f = MAP.facts
    fan = sum(len(p.vertices) - 2 for o in MAP.standing for p in o.data.polygons)
    water = sum(len(p.vertices) - 2 for o in MAP.around if o not in MAP.standing for p in o.data.polygons)
    MAP.sizes = {}
    sheets = MAP.pictures(FOLDER)
    n, bad, worst = f["heights"]
    tris = lambda places: sum(f["tris"][p["piece"]] for p in places)
    lines = ["# boardwalk_finished", "", f"**Result:** {'checks failed' if MAP.errors else 'all automatic checks passed'}", "",
             "The whole finished map at once: the lists of all eight areas as they are, `fan_windmill` at (0, -4, -4), and only `water` of the block version. This folder has no model and no list of its own.", "",
             "| Area | Pieces | Triangles | Different meshes |", "|---|---|---|---|"]
    lines += [f"| `{k}` | {len(p)} | {tris(p):,} | {len({q['piece'] for q in p})} |" for k, p in lists.items()]
    lines += [f"| `fan_windmill` | {len(MAP.standing)} | {fan:,} | {len(MAP.standing)} |", f"| `water` | 1 | {water:,} | 1 |",
              f"| **Whole map** | **{len(MAP.places) + len(MAP.standing) + 1:,}** | **{f['triangles'] + fan + water:,}** | **{f['meshes'] + len(MAP.standing) + 1}** |", "",
              "## Checks", "",
              f"1. **Holes:** {f['holes'][1]} in {f['holes'][0]:,} looks from places where a player can stand, at every seam and all around. {f['known']} looks met the known fault of `nets_crane` that may stay.",
              f"2. **Floor:** {count[1]:,} of {sum(count.values()):,} points, five in every square, have exactly one piece as their floor. {count[0]} have none, {sum(c for k, c in count.items() if k > 1)} have two or more.",
              f"3. **Compared with the plan:** {bad} of {n:,} squares differ. Largest difference: floor {worst['floor']:.3f}, low cover {worst['low cover']:.3f}, high cover {worst['high cover']:.3f}.",
              f"4. **Overlapping faces** that can be seen, also between pieces of different areas: {f['double']}.",
              f"5. **Nothing floats:** {f['floating'][1]} pieces do.",
              f"6. **Boxes:** walls and cover stick out at most {f['outside']:.2f}. The deepest dent in the walls is {f['walls'][1]:.2f}, at {f['walls'][0]:,} points.",
              "7. **Lines of sight** between random pairs of points anywhere on the map, through the pieces and through the collision boxes:", "",
              "| Eye height | Pairs | See each other | Differ | Of these, right at an edge |", "|---|---|---|---|---|"]
    lines += [f"| {e} | {k:,} | {see:,} | {d} | {edge} |" for e, k, d, edge, w, see in f["sight"]]
    lines += ["", "| Opening | Plan | Now | Narrower than the boxes |", "|---|---|---|---|"]
    lines += [f"| {a} | {b:g} | {c:.2f} | {max(e, 0):.3f} |" for a, b, c, d, e in f["openings"]]
    lines += ["", "## Files", ""] + [f"- `{p.name}`" for p in sheets]
    if MAP.errors:
        lines += ["", "## Failed checks", ""] + [f"- {t}" for t in MAP.errors]
    lines += ["", "## Not checked", "", "- How it looks in Roblox Studio, and how fast it runs there.", ""]
    (FOLDER / "report.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"\noc> boardwalk_finished: {'FAILED' if MAP.errors else 'CHECKS PASSED'}, {len(MAP.places)} pieces and {f['triangles']:,} triangles in eight areas, {f['meshes']} meshes. Floors: {dict(count)}")
    for t in MAP.errors:
        print("oc> ERROR  ", t)
    for p in sheets:
        print("oc> LOOK AT", p)
    sys.stdout.flush()
    if MAP.errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
