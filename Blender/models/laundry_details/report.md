# laundry_details

**Result:** all automatic checks passed

**Request:** `Blender/requests/013-laundry-alley.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 486 | see Pieces |
| Kind | small prop | |
| Origin | custom | |
| Build rounds | 6 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `laundry_details_drying_floppy` | 486 | 2, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `laundry_details_drying_floppy` | 486 | 500 | -1.99, -0.76, 0.35 | 1.99, 0, 3.14 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Graphite | `#3B4152` | 33% |
| Cream Light | `#F5EDDC` | 13% |
| Sand Light | `#EADBBE` | 11% |
| Stone Dark | `#8E9197` | 7% |
| Clay Dark | `#AD9180` | 7% |
| Teal | `#A3BDBA` | 6% |
| Ink | `#262B40` | 6% |
| Mist Dark | `#A6ADB5` | 5% |
| Teal Dark | `#86A19E` | 4% |
| Clay Light | `#DBC4B4` | 4% |
| Cream | `#E9DDC6` | 2% |
| Mist | `#C3C9CF` | 1% |
| Stone | `#A3A6AB` | 1% |

## Files

- `laundry_details.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- 39% of the surface has a player color. Scenery may use those only on small parts
- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- drying_floppy: the two brackets touch the wall at y = 0. Nothing else does.
- The wall in the pictures is not part of the model.

## Known problems

- As a black outline alone it is washing on a line with one cut corner: the shutter, hub and label tell that it is a floppy disk.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
