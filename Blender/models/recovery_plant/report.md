# recovery_plant

**Result:** all automatic checks passed

**Request:** `Blender/requests/024-byte-branch-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 1.50 × 1.50 × 2.50 | 1.5 × 1.5 × 2.5 |
| Triangles | 1,454 | at most 1,500 |
| Kind | effect | |
| Origin | bottom center | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `recovery_plant` | 1,454 | 0, 0, 0 |  |

## On the map

Measured on the exported file, opened again.

| | Measured | Request |
|---|---|---|
| Lowest and highest corner | -0.750, -0.750, 0.000 and 0.750, 0.750, 2.500 | inside 1.6 × 1.6 × 2.6, standing on 0 |
| Triangles | 1,454 | at most 1,500 |
| Gaps within 0.35 of the middle, from 48 directions | 0% | 0% |
| Its width and height that is filled, from the side: least and average | 52% and 53% | |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Branch Dark | `#4A8F0C` | 34% |
| Branch | `#62B811` | 28% |
| Branch Light | `#7CCB34` | 12% |
| Hair Ginger | `#B9582B` | 9% |
| Hair Ginger Dark | `#96431F` | 8% |
| Leather | `#54403A` | 6% |
| Hair Ginger Light | `#CF7142` | 2% |
| Hair Blonde | `#D0A552` | 1% |
| Hair Blonde Light | `#E0BC72` | 0% |

## Files

- `recovery_plant.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand
- Standing: from one side only 52% of its width and height is filled, aim for 55%

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
