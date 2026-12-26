# popup_sign

**Result:** all automatic checks passed

**Request:** `Blender/requests/023-loop-banner-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 14.00 × 0.50 × 12.00 | 14 × 0.5 × 12 |
| Triangles | 1,460 | at most 1,500 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `popup_sign` | 1,336 | 0, 0, 0 |  |
| `popup_sign_cross` | 124 | 0, 0, 0 |  |

## The sign

Measured on the exported file, opened again.

| | Measured | Request |
|---|---|---|
| The sign without the cross, lowest and highest corner | -7.000, -0.150, -2.000 and 7.000, 0.150, 10.000 | 14 × 0.3 × 12, from z = -2 |
| Middle of the cross, in Blender | -5.700, 0.000, 8.700 | x = -5.7, z = 8.7 |
| Middle of the cross, in Roblox | 5.700, 8.700, 0.000 | |
| Size of the cross | 1.800, 0.500, 1.800 | 1.8 × 0.5 × 1.8 |
| Triangles of the sign and the cross | 1336 and 124 | together at most 1,500 |
| Straight lines that pass, one per 0.05 studs | 0 | 0 |
| Lines of sight that pass, of 40,000, up to 87 degrees | 0 | 0 |
| Deepest relief, front and back | 0.050 and 0.050 | at most 0.05 |
| Places where the back has another color than the front | 0.0% | 0% |

What you see of it above the floor: Graphite 58%, Mustard 19%, Banner 17%, Cream 4%, Ink 1%.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Graphite | `#3B4152` | 64% |
| Banner | `#CC70F2` | 12% |
| Mustard Light | `#927031` | 8% |
| Mustard | `#765516` | 6% |
| Banner Dark | `#A24FC8` | 4% |
| Cream Dark | `#CFC0A3` | 3% |
| Mustard Dark | `#5B4010` | 1% |
| Ink | `#262B40` | 1% |
| Cream Light | `#F5EDDC` | 1% |

## Files

- `popup_sign.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- Could not read the colors from the request. Compare them by hand

## Known problems

- Dark clothes in front of the Graphite field differ little in brightness: in gray, the head, the hands and the color of the clothes give a player away, not the outline of the legs.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
