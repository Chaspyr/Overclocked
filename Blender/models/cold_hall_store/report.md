# cold_hall_store

**Result:** all automatic checks passed

**Request:** `Blender/models/cold_hall_area/pieces.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 4,372 | see Pieces |
| Kind | landmark | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `cold_hall_store` | 4,372 | 8, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `cold_hall_store` | 4,372 | 6,000 | -8, -4.24, 0 | 8.24, 4, 14.18 | 0.24 | 0.30 | -0.14 to +0.18 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 35% |
| Mist Dark | `#A6ADB5` | 25% |
| Mist Light | `#DADFE3` | 16% |
| Teal | `#A3BDBA` | 7% |
| Mist | `#C3C9CF` | 4% |
| Teal Light | `#BCD1CE` | 4% |
| Stone | `#A3A6AB` | 4% |
| Teal Dark | `#86A19E` | 2% |
| Clay | `#C9AE9C` | 2% |
| Stone Light | `#AEB1B6` | 1% |
| Clay Light | `#DBC4B4` | 0% |
| Stone Dark | `#8E9197` | 0% |
| Clay Dark | `#AD9180` | 0% |

## Files

- `cold_hall_store.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- The front (−Y) belongs to the north and its own left (+X) to the west. The back and its own right side are plain and stand against the walls.
- The top is flat at exactly 14 for x from −0.4 to 7.5 and y from −3.7 to 3.7.
- The Teal walls and the agents in the pictures are not part of the model.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
