# smoke_vapor

**Result:** all automatic checks passed

**Request:** `Blender/requests/005-effects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 19.84 × 19.81 × 19.90 | 20 × 20 × 20 |
| Triangles | 1,488 | at most 1,500 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `smoke_vapor` | 1,488 | 0, 0, 0 |  |

## Limits of the smoke

Measured on the exported file, opened again.

| | Measured | Limit |
|---|---|---|
| Rays from the center | 20,000 |  |
| Rays that don't cross the surface exactly once | 0 | 0 |
| Faces that point toward the center | 0 | 0 |
| Smallest and largest distance of the rays | 8.843 and 9.998 | 8.8 to 10 |
| Smallest and largest distance of the whole surface | 8.828 and 10.000 | 8.8 to 10 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Mist | `#C3C9CF` | 100% |

## Files

- `smoke_vapor.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
