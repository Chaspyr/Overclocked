# incognito_dome

**Result:** all automatic checks passed

**Request:** `Blender/requests/023-loop-banner-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 40.70 × 40.57 × 30.59 | 40.7 × 40.57 × 30.59 |
| Triangles | 1,774 | at most 4,000 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `incognito_dome` | 1,774 | 0, 0, 0 |  |

## The dome

Measured on the exported file, opened again.

| | Measured | Request |
|---|---|---|
| Smallest distance to the middle, on the surfaces | 20.004 | at least 20 |
| Largest distance to the middle | 20.590 | at most 20.6 |
| Lowest point | -10.000 | -10 |
| Triangles | 1,774 | at most 4,000 |
| Lines of sight that pass, of 187,237, most of them along an edge between panels | 0 | 0 |
| Eye at 0 degrees from the front | 10.8 wide, z = 9.80 to 14.21 | at least 6 wide, z = 9 to 15 |
| Eye at 120 degrees from the front | 11.1 wide, z = 9.76 to 14.18 | at least 6 wide, z = 9 to 15 |
| Eye at 240 degrees from the front | 10.8 wide, z = 9.83 to 14.20 | at least 6 wide, z = 9 to 15 |
| Accent below 8 studs, outside and inside | 1.2% and 0.0% | only narrow seams |

- **Outside,** seen from all around: Wine Light 48%, Wine 48%, Banner 2%, Cream Light 2%, Banner Dark 0%. Average brightness 70 of 255.
- **Inside,** seen from the middle: Wine Dark 100%. Average brightness 42 of 255.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Wine Dark | `#481A2A` | 49% |
| Wine Light | `#76344B` | 24% |
| Wine | `#5E2438` | 24% |
| Banner | `#CC70F2` | 1% |
| Cream Light | `#F5EDDC` | 1% |
| Banner Dark | `#A24FC8` | 0% |
| Cream Dark | `#CFC0A3` | 0% |

## Files

- `incognito_dome.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- Could not read size from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
