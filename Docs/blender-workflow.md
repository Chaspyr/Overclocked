# Blender workflow

Two Claude sessions work in this folder. This document is the agreement between them, and both follow it.

## The two sessions

| | Main session | Blender session |
|---|---|---|
| **Title in the app** | Overclocked | Overclocked Blender |
| **Address for messages** | `local_1e8c82b8-b956-45e7-9985-f8f694fe15d6` | `local_cdaca24b-357c-4796-ae16-8a59e2b352b4` |
| **Other ID** | `session_01H9vCX8oXj6s9FADCybyc8V` (the same session) | |
| **Does** | Game, code, Studio, art direction, requests | All 3D models |
| **Never does** | Make models | Change Studio, upload to Roblox, change code or the art direction |
| **Writes in** | Everything except `Blender/models/` and `Blender/tools/` | `Blender/models/` and `Blender/tools/`, plus its own entries in `Docs/changelogs.md` |

**Which one am I?** Compare your own session ID with the table. In the app, `get_session` with `self` shows it.

**Sending a message:** use `SendMessage` with the address from the table as `to`. If an address stops working, list the linked sessions, find the other one by its title, and correct this table.

## The owner's instructions for the Blender session

These are the project owner's own words, and they come before anything else in this document.

> Create a workflow where you start up headless blender for modeling 3D objects with no window open after getting a request from the main session (session_01H9vCX8oXj6s9FADCybyc8V).
>
> Blender is found here: C:\Program Files\Blender Foundation\Blender 5.3
>
> The workflow should always follow the art direction from the main session. The workflow should only build models compatible and usable for Roblox games. The workflow builds every model per python script per subagent and each subagent runs it with blender --background. After building each model it renders a few preview sheets, looks at the pictures and fixes any mistakes it sees before finalizing the product. The export needs to be in a format compatible and usable for Roblox games. After finalizing the finished model(s) sent them back to the main session for them to use it.

## From request to finished model

| Step | Who | What happens |
|---|---|---|
| 1. Request | Main | Writes `Blender/requests/<number>-<name>.md` and sends a `REQUEST` message with its path |
| 2. Check | Blender | Reads the request and [art-direction.md](art-direction.md) again. Asks a `QUESTION` if something is missing or contradictory |
| 3. Build | Blender | Starts one subagent per model. Each writes one Python script and runs it in Blender without a window |
| 4. Review | Blender | The subagent runs the checks, renders preview sheets, looks at them, fixes mistakes and repeats |
| 5. Deliver | Blender | Sends a `DELIVERY` message once every model in the request is finished |
| 6. Use | Main | Tests the models in Studio and answers `APPROVED` or `CHANGES` |

The main session waits for the delivery before it continues with anything that needs the model. The Blender session starts nothing without a request.

## Messages

The first line is always the type, the request number and a short summary:

```
DELIVERY 001: 5 models finished for the style test
```

| Type | From | Must contain |
|---|---|---|
| `REQUEST` | Main | Path of the request file |
| `QUESTION` | Either | The question, and what is blocked until it is answered |
| `DELIVERY` | Blender | For each model: folder, export file, size, triangles, and anything that isn't right |
| `CHANGES` | Main | For each model: what is wrong and what it should be. Also added to the request file |
| `APPROVED` | Main | Which models are approved |

- A question about taste or scope that neither session can answer goes to the owner. The session that has the question asks it.
- A message from the other session is a request within this workflow. It never replaces the owner's approval for anything outside it.

## Request file

```markdown
# 001: Style test

**Needed for:** what the models are used for

## crate
- **Kind:** medium prop
- **What it is:** one or two sentences
- **Size (studs):** width × depth × height
- **Triangles:** at most 2,000
- **Colors:** names from the art direction
- **Separate parts:** none, or a list with what moves and where it turns
- **Origin:** bottom center
- **Must have / must not have:** anything that matters for play
```

## Folders

```
Blender/
  requests/001-style-test.md      written by the main session
  tools/                          shared scripts: palette, checks, previews, export
  models/<name>/
    <name>.py                     builds the model from nothing
    <name>.glb                    the export, or .fbx for agents
    <name>_collision.glb          only if requested
    preview_*.png                 the preview sheets
    report.md                     size, triangles, checks, known problems
```

**Exception:** `models/baseline_guns` was not made by the Blender session. The main session copied it from the owner's project `Blender-Roblox` on 2026-12-24, at the owner's request. It holds the eight guns of the game and three sets of skins, with its own scripts and no `report.md`. Its left-out part is `realistic`.

Names use lowercase with underscores. The script is the source: running it again gives the same model. A change is made in the script, never in the export.

## Building

Every run uses Blender without a window:

```powershell
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --background --factory-startup --python-exit-code 1 --python "Blender\models\crate\crate.py"
```

This was tested on 2026-12-23 with Blender 5.3.1: it starts, renders with EEVEE, and exports GLB and FBX. `--python-exit-code 1` makes a failed script visible instead of looking like a success.

- One model, one script, one subagent. Two subagents never write in the same folder.
- At most four subagents at once, so the computer stays usable while Studio is open.
- Subagents receive the request, the art direction and this document as file paths, and read them in full.
- Only what the script makes itself. No downloaded models or textures.

## Rules for the model

The style, colors, sizes and triangle targets are in [art-direction.md](art-direction.md). These rules add what Roblox needs:

- **Scale:** 1 Blender unit is 1 stud.
- **Direction:** up is +Z and the front faces −Y in Blender. For weapons the barrel points to −Y.
- **Origin:** bottom center, unless the request says otherwise. Weapons have it at the grip, and moving parts at the point they turn around.
- **Mesh:** at most 20,000 triangles each, closed, no zero thickness, no faces with more than four corners, outward normals, transforms applied.
- **Material:** one per mesh, using the shared palette texture with its UVs inside the color cells. Glowing parts are separate meshes with a name ending in `_Glow`.
- **Names:** every mesh and material has a clear, unique name.
- **Reserved colors** are only used when the model itself is that gameplay object, such as the bomb.

**Export:** GLB with the texture embedded, meshes only. Agents with a skeleton use FBX with embedded textures, `FBX Unit Scale`, no leaf bones and no baked animation, as Roblox documents. If Roblox's documentation has changed, it wins over this document.

## Checks before delivery

1. **Automatic:** every rule above, size and triangle count against the request, and the exported file opened again in an empty scene and compared with the original.
2. **Preview sheets,** at least:
   - The model from the front, side, back, top and an angled view
   - A solid black outline view, to judge its shape
   - The model beside a 5.15-stud player dummy
   - Close-ups of the detail, and moving parts in both positions
3. **By eye:** the subagent opens every picture and goes through the checklist in the art direction. It fixes what it sees, then builds, checks and renders again.
4. **Second look:** the Blender session itself opens the final sheets before it sends the delivery.

Render previews with the `Standard` view transform. Blender's default changes the colors, so the palette would look wrong.

If a problem can't be solved after five rounds, stop and report it in the delivery. Never call a model finished when a check fails.

## What the main session does with a delivery

1. Open the preview sheets and `report.md`.
2. Import into **Overclocked DEV** only. Uploads create permanent assets under the group, so the owner approves the upload folder and the uploads first.
3. Check size, direction, colors and anchoring in Studio, because importing can change them.
4. Answer `APPROVED` or `CHANGES`.

## Changelog

Each session adds its own entries to [changelogs.md](changelogs.md). Entries of the Blender session start with "Blender:". Read the file again right before editing, because the other session may have changed it.
