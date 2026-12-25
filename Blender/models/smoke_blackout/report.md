# smoke_blackout

**CANCELLED on 2026-12-24. Don't use anything in this folder.** The project owner decided that Blackout becomes a straight void wall, which the main session builds in Studio without a model. The model was never finished: there is no export, and `smoke_blackout.py` was changed after the run below.

**Result:** checks failed, not finished

**Request:** `Blender/requests/005-effects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 4.00 × 119.97 × 40.00 | 4 × 120 × 40 |
| Triangles | 5,976 | at most 6,000 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 1 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `smoke_blackout` | 5,976 | 0, 0, 0 |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Mist | `#C3C9CF` | 100% |

## Files

- No export, because a check failed.
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Failed checks

- smoke_blackout near (-0.00, 0.02, -0.00): only 0.001 studs thick, the least is 0.02

## Warnings

- Could not read size from the request. Compare it by hand

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
