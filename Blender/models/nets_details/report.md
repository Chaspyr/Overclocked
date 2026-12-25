# nets_details

**Result:** all automatic checks passed

**Request:** `Blender/requests/012-nets-steps.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 498 | see Pieces |
| Kind | small prop | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `nets_details_prize_plug` | 498 | 2, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `nets_details_prize_plug` | 498 | 500 | -1.96, -0.88, 0.03 | 1.89, 0, 3.57 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Hair Light Brown Dark | `#614229` | 43% |
| Mist Light | `#DADFE3` | 16% |
| Hair Blonde Dark | `#AD853B` | 9% |
| Mist | `#C3C9CF` | 8% |
| Clay | `#C9AE9C` | 7% |
| Teal Light | `#BCD1CE` | 4% |
| Teal | `#A3BDBA` | 4% |
| Gunmetal | `#555B6A` | 4% |
| Teal Dark | `#86A19E` | 3% |
| Mist Dark | `#A6ADB5` | 1% |
| Ink | `#262B40` | 1% |
| Hair Blonde | `#D0A552` | 0% |

## Files

- `nets_details.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- 57% of the surface has a player color. Scenery may use those only on small parts
- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- prize_plug: the board touches the wall at y = 0. The nose of the plug points to -X.
- The wall in the pictures is not part of the model.

## Known problems

- As a black outline alone it is a board with something sticking out on both sides: the plug lies in front of the board, so its colors tell what it is.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
