# cold_hall_cover

**Result:** all automatic checks passed

**Request:** `Blender/requests/010-cold-hall.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 12,874 | see Pieces |
| Kind | medium prop | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `cold_hall_cover_freezer_row` | 3,624 | 3, 0, 0 |  |
| `cold_hall_cover_stacked_freezers` | 2,040 | 13, 0, 0 |  |
| `cold_hall_cover_shelf` | 3,956 | 23, 0, 0 |  |
| `cold_hall_cover_cool_boxes` | 1,492 | 33, 0, 0 |  |
| `cold_hall_cover_counter` | 1,762 | 42, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `cold_hall_cover_freezer_row` | 3,624 | 4,000 | -3.24, -4.22, 0 | 3.24, 4.15, 8.2 | 0.24 | 0.24 | -0.13 to +0.20 |
| `cold_hall_cover_stacked_freezers` | 2,040 | 4,000 | -3.25, -5, 0 | 3.25, 5.2, 8.14 | 0.25 | 0.19 | -0.10 to +0.14 |
| `cold_hall_cover_shelf` | 3,956 | 4,000 | -3.24, -3.24, 0 | 3.24, 3.24, 8.22 | 0.24 | 0.46 | -0.14 to +0.22 |
| `cold_hall_cover_cool_boxes` | 1,492 | 1,500 | -3.16, -2.15, 0 | 3.16, 2.15, 4 | 0.16 | 0.13 | -0.05 to +0.00 |
| `cold_hall_cover_counter` | 1,762 | 2,000 | -2.2, -5.2, 0 | 2.2, 5.2, 4.02 | 0.20 | 0.21 | -0.07 to +0.02 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 21% |
| Mist Dark | `#A6ADB5` | 14% |
| Mist Light | `#DADFE3` | 11% |
| Cream | `#E9DDC6` | 9% |
| Clay | `#C9AE9C` | 9% |
| Stone | `#A3A6AB` | 9% |
| Cream Dark | `#CFC0A3` | 7% |
| Clay Dark | `#AD9180` | 4% |
| Mist | `#C3C9CF` | 4% |
| Teal | `#A3BDBA` | 4% |
| Sage Light | `#C8D1BC` | 3% |
| Sage | `#B4BFA6` | 2% |
| Clay Light | `#DBC4B4` | 1% |
| Teal Light | `#BCD1CE` | 1% |
| Stone Light | `#AEB1B6` | 1% |
| Teal Dark | `#86A19E` | 0% |
| Sage Dark | `#98A389` | 0% |
| Stone Dark | `#8E9197` | 0% |
| Hair Blonde | `#D0A552` | 0% |
| Hair Blonde Light | `#E0BC72` | 0% |

## Files

- `cold_hall_cover.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Stone is not among the colors in the request: high cover mostly Cream Light, low cover mostly light Mist, so they stand out from the Teal walls. Teal, Clay and Sage for trim.
- Hair Blonde is not among the colors in the request: high cover mostly Cream Light, low cover mostly light Mist, so they stand out from the Teal walls. Teal, Clay and Sage for trim.

## Notes

- The pictures use a plain Teal wall and a Stone floor that are not part of the model.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
