# orb

**Result:** all automatic checks passed

**Request:** `Blender/requests/016-orb.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 1.70 × 1.70 × 3.75 | 1.7 × 1.7 × 3.75 |
| Triangles | 1,368 | at most 1,700 |
| Kind | effect | |
| Origin | bottom center | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `orb_core` | 356 | 0, 0, 3 |  |
| `orb_glow` | 168 | 0, 0, 3 |  |
| `orb_cage` | 528 | 0, 0, 3 |  |
| `orb_base` | 316 | 0, 0, 0 |  |

## Measured per mesh

On the exported file, opened again.

| Mesh | Size (studs) | Triangles | At most | Origin | Colors |
|---|---|---|---|---|---|
| `orb_base` | 1.70 × 1.70 × 0.22 | 316 | 350 | 0, 0, 0 | Graphite, Gunmetal, Gunmetal Light |
| `orb_cage` | 1.49 × 1.49 × 1.50 | 528 | 600 | 0, 0, 3 | Gunmetal, Gunmetal Light |
| `orb_core` | 0.85 × 0.85 × 0.85 | 356 | 500 | 0, 0, 3 | Graphite, Ink |
| `orb_glow` | 0.82 × 0.82 × 0.82 | 168 | 250 | 0, 0, 3 | Cream |

Core, cage and base each hold together by themselves, and every light part is attached to the core.

## Room to turn

From their shared center the core reaches 0.587 and its light 0.475 studs. The nearest point of the cage, also on its faces and edges, lies at 0.640. That leaves **0.053 studs** in every position, also tilted. At least 0.04 is needed.

## The light behind the bars

Seen from the eye height of a player, with both upright, for every 5 degrees of the cage and of the core. The best window is the one with the largest free share.

| From | Free share of the best window, worst position | On average |
|---|---|---|
| 3 studs | 60%, cage at 5 and core at 0 degrees | 92% |
| 8 studs | 60%, cage at 5 and core at 0 degrees | 94% |
| 20 studs | 60%, cage at 5 and core at 0 degrees | 95% |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Graphite | `#3B4152` | 36% |
| Gunmetal | `#555B6A` | 33% |
| Cream | `#E9DDC6` | 12% |
| Ink | `#262B40` | 12% |
| Gunmetal Light | `#6B7180` | 7% |

## Files

- `orb.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- Could not read size from the request. Compare it by hand
- Could not read max_triangles from the request. Compare it by hand

## Notes

- **Color:** `orb_glow` has the palette color Cream in the file. On the sheets it is shown in `#78FFAA`, as the main session colors it.
- **Turning:** `orb_core` and `orb_glow` always need the same position and turn. The cage may turn around the vertical axis as far as it likes.
- **Keep the cage upright.** Tilting it is safe, because nothing touches, but then its bars run slanted across the light, which looks like a prohibition sign. The core may tilt freely.

## Known problems

- The palette has no Blue, and the Quay has Sand walls. The sheet shows Sand for the Quay, Sage for the Alley, Cream, and Mist as the bluest wall of the map.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
