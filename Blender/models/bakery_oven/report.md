# bakery_oven

**Result:** all automatic checks passed

**Request:** `Blender/requests/007-bakery.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 9,120 | see Pieces |
| Kind | landmark | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `bakery_oven_oven` | 6,424 | 0, 0, 0 |  |
| `bakery_oven_chimney` | 2,696 | 0, 0, 14 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `bakery_oven_oven` | 6,424 | 8,500 | -6.2, -6.25, 0 | 6.23, 6.25, 14 | 0.25 | 0.30 | -0.00 to +0.00 |
| `bakery_oven_chimney` | 2,696 | 6,000 | -5.3, -5.3, 0 | 5.3, 5.3, 17.52 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Stone Dark | `#8E9197` | 33% |
| Stone | `#A3A6AB` | 15% |
| Cream Light | `#F5EDDC` | 11% |
| Mist | `#C3C9CF` | 9% |
| Cream | `#E9DDC6` | 9% |
| Clay | `#C9AE9C` | 7% |
| Gunmetal | `#555B6A` | 7% |
| Clay Dark | `#AD9180` | 6% |
| Mist Dark | `#A6ADB5` | 1% |
| Stone Light | `#AEB1B6` | 1% |
| Mist Light | `#DADFE3` | 1% |
| Hair Blonde | `#D0A552` | 1% |
| Clay Light | `#DBC4B4` | 0% |
| Hair Blonde Light | `#E0BC72` | 0% |
| Gunmetal Light | `#6B7180` | 0% |

## Files

- `bakery_oven.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_pieces.png`
- `preview_5_examples.png`
- `preview_6_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Hair Blonde is not among the colors in the request: the oven light, mostly Cream Light, with Clay and Mist. The chimney may be dark (Gunmetal, Stone Dark), because it stands far above the players.

## Notes

- The two meshes stand on each other: `bakery_oven_chimney` has its origin in the middle of its underside, 14 studs above that of `bakery_oven_oven`.
- The front (-Y) is the arched oven door, +X the controls, +Y the pipes, and -X the bread window.
- The bread behind the window and on the lowest fin is Hair Blonde, as asked for bread elsewhere in the request. The window has no pane, because the material can not be see-through.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
