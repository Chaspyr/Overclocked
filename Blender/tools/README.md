# Blender tools

For the Blender session: how a request becomes finished models. The agreement with the main session is in [blender-workflow.md](../../Docs/blender-workflow.md), and the style is in [art-direction.md](../../Docs/art-direction.md). Those two come first.

| File | What it does |
|---|---|
| `SUBAGENT.md` | The instructions every subagent gets |
| `template.py` | The start of every model script |
| `oc/palette.py` | The color table. `palette.png` is made from it by `make_palette.py`. The second table there, `AGENT`, makes `agent_palette.png`: see "The agent palette" below. It also makes the own small picture of a model with `own_colors`, in the tones of the baseline guns. Only for a model whose request says so |
| `oc/shapes.py` | Building blocks: box, cylinder, lathe, pipe, bolt, louvers, cut and more |
| `oc/body.py` | Building blocks for natural shapes: bodies, limbs, clothes, and things that lie on them |
| `oc/model.py` | Settings of a model, its parts, and reading the request file |
| `oc/rig.py` | Roblox's R15 skeleton for agents: joints, checks, poses and the armature in the FBX |
| `oc/check.py` | Automatic checks |
| `oc/agent.py` | Checks for an agent that must fit what was made for another: the same skeleton and hold points, largest sizes, room for the turning head |
| `oc/weapon.py` | Measures the grip, left hand, muzzle, flat strip and the paths of moving parts of a weapon, for the report |
| `oc/plan.py` | Whole maps in blocks from a layout file: meshes, collision list, comparison with the plan and map sheets. When the layout changes, running the model script again is enough, unless landmarks, letters or picture places have to move along |
| `oc/cloud.py` | Smoke clouds: one surface of round puffs, its fair limits measured on the export, and pictures at the height of the game |
| `oc/game.py` | Small things as they appear in the game. `Field`: a round field of loose pieces, measured and put together. `Thrown`: an object in the air in front of walls |
| `oc/inhand.py` | A small object in the right hand of an agent, such as an ability. `InHand` measures the hand on the export, bends the arm as `HeldWeapons.luau` and `ViewModel.luau` do, and writes `RightHold` and `View` for the game in the report. When those two files or `Carry` in `WeaponModels.luau` change, change the numbers at the top as well |
| `find_hold.py` | Looks for a natural hold for such an object and prints the best ones |
| `oc/screens.py` | Things on the map that hide players. `Sign`: a flat sign with a part that players must hit. `Dome`: part of a hollow sphere. Both measure on the export that the size is exact and that nobody can look through, and make the pictures from the distances of the game |
| `oc/ground.py` | Things on the ground of the map. `Standing`: something that can be shot, measured against the box that bullets hit. `LaidCable`: the loose pieces of a cable, put together in bends and laid as `BranchView.luau` does. When `CABLE_...` in that file changes, change the numbers in `LaidCable` as well. `turn_free`: whether a turning part stays free of the rest |
| `oc/barrier.py` | A wall that a player puts down, in panels that fold out and in steps from whole to nearly broken. `Barrier` measures on the export that it fills its box and that nobody can look through it, and makes the pictures of the steps and the folds. `states=` in `Model` is for all models with steps that stand in the same place |
| `oc/kit.py` | Sets of loose pieces, such as walls and street tiles, and everything that must fill a collision box. `Item` gives each piece its box, limit and joints, `Show` puts some together for a picture |
| `oc/area.py` | A finished area of a map: places the exported pieces, writes the list for the main session, and checks it against the plan, the collision boxes, the lines of sight and the plain blocks around it. Example: `Blender/models/bakery_area/`, with the sizes of all pieces in `pieces.md`. `Blender/models/basin_area/` shows an area with two floor levels, ramps, a finished neighbor and things that stand there already. `Blender/models/cold_hall_area/` has thin shared walls, beams over a hall and a landmark inside it |
| `oc/recolor.py` | The pieces of a finished kit in other colors, made from its own script without changing it, so the shapes stay the same. Example: `Blender/models/harbor_walls_teal/` |
| `oc/render.py` | Preview sheets |
| `oc/export.py` | GLB or FBX export, and the check that opens it again |
| `oc/group.py` | One sheet with several finished models together at true size. Example: `Blender/models/style_test/style_test.py`. `lineup()` puts agents side by side, with their outlines: `Blender/models/agents/agents.py`. Add a new agent to `AGENTS` there. `arsenal()` compares weapons: `Blender/models/weapons/weapons.py`. With `stand_up=True`, `lineup()` compares small objects: `Blender/models/ability_objects/ability_objects.py` |
| `oc/hold.py` | `GUNS` has the baseline guns as the game places them, for `holds="ak47"` of an agent. The poses of an agent that holds a rifle, pistol or knife, and the first-person view, placed as in `Code/Client/Client/ViewModel.luau`. For a knife it also measures the air between the handle and the hands of every agent, and writes the value for `RightHold` in the report |
| `oc/run.py` | Runs everything for one model and writes `report.md` |
| `selftest.py` | Feeds the tools good shapes and broken meshes, and says whether they are judged right |

## The agent palette

`agent_palette.png` lies next to `palette.png`. It is one picture for the agents from Ping on (Ping, Patch, Loop, Banner, Byte and Branch) and for the things they hold. The shared palette stays as it is, so no finished model has to be exported again.

- **Format:** 512 × 512 pixels with cells of 32 × 32, filled from left to right and from top to bottom. 85 of the 256 places are used. Empty places are bright pink.
- **What is in it:** the tones these agents share with everyone (Ink, Graphite, Gunmetal, Leather, Cream, Pine, six skins, five hair colors) with exactly the same values as in the shared palette, ten clothing colors in three tones, and the six accents with a darker tone. No reserved gameplay colors.
- **Using it:** `palette="agent"` in `Model`. The names of the colors are the same everywhere, and the run refuses a color that isn't in the palette of the model.
- **Finding a color without the tools:** the UV of a color is the middle of its cell. `AGENT_CELLS` in `oc/palette.py` has the upper left corner of every cell in pixels, so the middle is at ((x + 16) / 512, 1 − (y + 16) / 512) with v upwards, as in Blender.
- **Adding a color:** only at the end of `AGENT`, then run `make_palette.py`. The cells never move after the first delivery. Files made before that carry the older picture, so export the models with this palette again.

## Handling a request

1. Read the request file, the art direction and the agreement again. They may have changed.
2. Look for wishes the tools don't cover, such as an extra sheet, a pose or special names. Add those to the tools first. If the size isn't written as width × depth × height, compare it by hand, because the check then only warns.
   Add new clothing colors at the end of `MORE` in `oc/palette.py`, run `make_palette.py`, and export every delivered model again, so all files hold the same picture.
3. Send a `QUESTION` if something is missing or contradictory. Otherwise start.
4. Start one subagent per model, all in one message, at most four at once. Each gets this prompt and nothing that repeats the files:

   > Build one 3D model: `<name>`.
   > Work in `C:\Users\caspe\Documents\GitHub\Overclocked`. Read `Blender/tools/SUBAGENT.md` first and follow it exactly.
   > Request: `Blender/requests/<number>-<name>.md`, section `## <name>`.
   > Your folder: `Blender/models/<name>/`.

   For a `CHANGES` message, continue the subagent that made the model if it still exists. Otherwise add: "The model exists. Change its script so that: …".
5. When a subagent is done, look at everything yourself:
   - Compare the settings at the top of the script with the request, including moving parts and origins.
   - Open **every** sheet and go through the table in `SUBAGENT.md`. The subagent has looked at its own work, so look for what it stopped noticing.
   - Read `report.md`. Send the subagent back with concrete points if something isn't right.
   - Put models of one request next to each other in your mind: the same bevels, the same bolts, the same amount of detail.
6. If the request has several models, make the sheet with all of them together and compare: the same bevels, bolts and amount of detail.
7. When all models are finished, add a changelog entry that starts with "Blender:" and send the `DELIVERY`.

## Good to know

- **After changing a tool,** run the selftest. Its thirteen parts can run at the same time. Twelve of them take about a minute. `area` takes the better part of an hour, so run it in the background, and only after a change to `area.py` or to something it uses. No `SELFTEST` line for a part means that it crashed:

  ```powershell
  $ps = foreach ($part in "shapes", "broken", "export", "rig", "weapon", "map", "cloud", "game", "barrier", "kit", "area") { $p = Start-Process "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" "--background --factory-startup --python-exit-code 1 --python Blender\tools\selftest.py -- $part" -NoNewWindow -PassThru -RedirectStandardOutput "$env:TEMP\oc_$part.txt"; $null = $p.Handle; $p }; $ps | ForEach-Object { $_.WaitForExit() }; Get-Content "$env:TEMP\oc_shapes.txt", "$env:TEMP\oc_broken.txt", "$env:TEMP\oc_export.txt", "$env:TEMP\oc_rig.txt", "$env:TEMP\oc_weapon.txt", "$env:TEMP\oc_map.txt", "$env:TEMP\oc_cloud.txt", "$env:TEMP\oc_game.txt", "$env:TEMP\oc_barrier.txt", "$env:TEMP\oc_kit.txt", "$env:TEMP\oc_area.txt" | Select-String "SELFTEST|FAILED"
  ```
  Models made with the older tools can change when their script runs again. Run them all again and look at them.
- **A next area** starts with a sheet like `bakery_area/pieces.md`. Work out there which piece goes where, so that subagents can build at the same time. Then try the area with plain boxes: `$env:OC_STANDIN` is a folder with stand-ins, `<model>/<model>.glb`, that are used in the place of the finished files. Clear it before the real run.
- **Nothing in an area may float.** Every piece must stand on something solid over its whole length, hang on a wall, or rest with both ends on something, such as a beam or a cable. The check follows the plan and the collision boxes, so a ridge that is too long for its roof is an error, also when the plain blocks hide the mistake.
- **An opening may have its two posts on different sides,** as B3 of the Cold Hall, where one side belongs to another wall. The check measures the free width between them.
- **Something from the game in a picture of an area:** `Seen(..., field=("coolant_field", (x, z)))` lays the whole field there, for that picture only.
- **Also in the pictures of an area:** `crouch=("surge",)` lets agents crouch, and `outline="quay_lighthouse"` shows one piece in black with all else in light gray. Outlines are judged from places where players can stand and really see the piece, so work out those places first.
- **An opening that is not in the list of the plan,** such as one to an area without a name there: `passages=(dict(id="Nets", name="Quay to Nets", line=[...]),)`.
- **Lines of sight to a finished neighbor:** `sight_to=("bakery",)` checks as many pairs again with one eye in each of the two areas. For only a part of an area, or several neighbors at once: `("what the report says", ("steps", "steps_n"), ("square", "basin"))` with ids of the plan, first on this side and then on the other. `()` is this whole area. The report says how many of the pairs see each other at all.
- **Two groups finished together:** `group=("nets", "steps")`, also in `rest()`. The buildings between them become one shape, and the check knows which walls belong to them. Example: `Blender/models/nets_area/nets_area.py`.
- **A landmark on several legs:** `legs={"steps_clock": (2, 17.9)}` checks that below that height it has two loose parts, and that each stands on a building by itself. A leg that ends exactly on the edge of a roof fails, so keep it 0.05 inside.
- **A fault in an uploaded model that may stay:** `known_faults=(dict(piece=, low=, high=, behind=, what=),)`, only after the main session agrees. It accepts the inside of a face in that one box of that one piece (in the space of the model), and only when the piece's own surface lies at most `behind` further on, because then nothing is missing in the game. Every other fault still counts, and the self-test shows that. Example: the cab of `nets_crane` in `nets_area.py`.
- **A single hole in the seams of an area** is either real or a look that hits an edge within a millionth of a stud. `rounding()` in `oc/area.py` tells them apart, so a hole in the report is a real one. Usually a shape folds over itself: a bevel, cut corner or panel on a strip that is too narrow for it.
- **The two lists of an area keep their format:** `<area>.json` (`piece`, `position`, `rotation`) and `<area>_pieces.json` (`piece`, `file`, `size`, `center`). The map builder of the main session reads them, so ask there before changing a name or a meaning.
- **Trying something out:** a script outside `Blender/models/` finds the tools when `$env:OC_TOOLS` holds the full path of `Blender\tools`.
- **Palette cells never move** after the first delivery, because models point at them. New colors go at the end of `MORE` and get a quarter of an empty cell. Empty places are bright pink. A file made before that carries the older picture: it looks the same, but run its script again so that all files hold the same one.
- **Names in Studio:** Roblox turns a GLB into a Model per object with a MeshPart per mesh inside. The export calls them `crate_Node` and `crate`, so the MeshPart always has the clean name.
- **Which way it faces in Studio** can't be checked here. A model that faces −Y in Blender faces +Z inside a GLB.
- **Every new agent has exactly Surge's skeleton and hold points,** because the game's animations, crouch, weapon holding and hitboxes are made for them. `like="surge"` compares the FBX files.
- **The crouch pose** in `oc/rig.py` is copied from `Code/Shared/Shared/Combat/BodyShape.luau`. Compare them when that file changes.
- **Agents** have an R15 skeleton and get two exports: the FBX with it and the GLB without. `Root` lies on the ground at 0, 0, 0, and `LowerTorso` at 0, 0, 0 seen from its parent. All bones point straight up, because that is a rotation of zero in Roblox. Whether Studio accepts the skeleton is only known after an import.
