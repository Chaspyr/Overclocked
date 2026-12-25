# basin_cover

**Result:** all automatic checks passed

**Request:** `Blender/requests/009-basin.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 6,308 | see Pieces |
| Kind | medium prop | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `basin_cover_pipe_valve_west` | 2,656 | 2, 0, 0 |  |
| `basin_cover_pipe_valve_east` | 2,156 | 10, 0, 0 |  |
| `basin_cover_ice_boxes` | 1,496 | 18, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `basin_cover_pipe_valve_west` | 2,656 | 4,000 | -2.24, -3.23, 0 | 2, 3.23, 8.2 | 0.24 | 0.46 | +0.04 to +0.20 |
| `basin_cover_pipe_valve_east` | 2,156 | 4,000 | -2, -3.24, 0 | 2.24, 3.24, 8.23 | 0.24 | 0.49 | -0.09 to +0.23 |
| `basin_cover_ice_boxes` | 1,496 | 1,500 | -2.15, -3.19, 0 | 2, 3.19, 4 | 0.19 | 0.14 | -0.06 to +0.00 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Teal Light | `#BCD1CE` | 30% |
| Mist Light | `#DADFE3` | 15% |
| Teal | `#A3BDBA` | 13% |
| Clay | `#C9AE9C` | 12% |
| Mist Dark | `#A6ADB5` | 8% |
| Mist | `#C3C9CF` | 8% |
| Stone | `#A3A6AB` | 7% |
| Clay Light | `#DBC4B4` | 3% |
| Teal Dark | `#86A19E` | 2% |
| Stone Light | `#AEB1B6` | 0% |
| Cream Light | `#F5EDDC` | 0% |
| Stone Dark | `#8E9197` | 0% |
| Gunmetal | `#555B6A` | 0% |

## Files

- `basin_cover.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- West: a square block with one wide, dark Clay cap, and the wheel high (middle at 5.92). East: cut corners, a sloping white top, two pipe rings below it, and the wheel low (middle at 2.05).
- The pictures use a plain Cream wall that is not part of the model.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
