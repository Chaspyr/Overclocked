# harbor_walls_sand

**Result:** all automatic checks passed

**Request:** `Blender/requests/011-quay.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 2,636 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_walls_sand_wall_16` | 988 | 8, 0, 0 |  |
| `harbor_walls_sand_wall_8` | 280 | 24, 0, 0 |  |
| `harbor_walls_sand_wall_4` | 216 | 34, 0, 0 |  |
| `harbor_walls_sand_corner_out` | 124 | 41.5, 0, 0 |  |
| `harbor_walls_sand_corner_in` | 68 | 48, 0, 0 |  |
| `harbor_walls_sand_end` | 176 | 53.5, 0, 0 |  |
| `harbor_walls_sand_upright` | 308 | 58.5, 0, 0 |  |
| `harbor_walls_sand_shop_8` | 476 | 67, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_walls_sand_wall_16` | 988 | 2,500 | -8, -0.65, 0 | 8, 0.5, 12 | 0.15 | 0.20 |  |
| `harbor_walls_sand_wall_8` | 280 | 2,500 | -4, -0.65, 0 | 4, 0.5, 12 | 0.15 | 0.05 |  |
| `harbor_walls_sand_wall_4` | 216 | 2,500 | -2, -0.6, 0 | 2, 0.5, 12 | 0.10 | 0.05 |  |
| `harbor_walls_sand_corner_out` | 124 | 2,500 | -1.5, -1.64, 0 | 1.64, 1.5, 12 | 0.14 | 0.11 |  |
| `harbor_walls_sand_corner_in` | 68 | 2,500 | -1, -1, 0 | 1, 1, 12 | 0.00 |  |  |
| `harbor_walls_sand_end` | 176 | 2,500 | -0.5, -0.74, 0 | 0.5, 0.5, 16 | 0.24 | 0.03 |  |
| `harbor_walls_sand_upright` | 308 | 2,500 | -0.5, -0.74, 0 | 0.5, 0.5, 16 | 0.24 | 0.03 |  |
| `harbor_walls_sand_shop_8` | 476 | 2,500 | -4, -0.63, 0 | 4, 0.5, 12 | 0.13 | 0.17 |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Sand | `#D9C4A0` | 76% |
| Sand Dark | `#BDA682` | 11% |
| Cream Light | `#F5EDDC` | 5% |
| Cream | `#E9DDC6` | 3% |
| Cream Dark | `#CFC0A3` | 3% |
| Sand Light | `#EADBBE` | 2% |
| Teal | `#A3BDBA` | 0% |
| Teal Dark | `#86A19E` | 0% |

## Files

- `harbor_walls_sand.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- Seven pieces are made from the script of `harbor_walls` with another wall color, so the shapes are exactly the same. When `harbor_walls` changes, run this again.
- The roof edges and ridges that go with it are the Clay ones of `harbor_walls`.
- `shop_8`: between 6.95 and 8 the wall is flat. The housing of the shutter lies between 8 and 9.4, up to 0.13 in front of the box, and the shop board between 9.5 and 11.2, up to 0.13. An awning at 8.2 to 9.5 covers the housing. Seen from the street it also hides the lowest part of the board: about 0.25 from 20 studs away, more from closer by.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
