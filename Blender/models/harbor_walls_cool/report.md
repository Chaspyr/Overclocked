# harbor_walls_cool

**Result:** all automatic checks passed

**Request:** `Blender/requests/010-cold-hall.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 2,036 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 1 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_walls_cool_wall_16` | 988 | 8, 0, 0 |  |
| `harbor_walls_cool_wall_8` | 280 | 24, 0, 0 |  |
| `harbor_walls_cool_wall_4` | 216 | 34, 0, 0 |  |
| `harbor_walls_cool_corner_in` | 68 | 41, 0, 0 |  |
| `harbor_walls_cool_end` | 176 | 46.5, 0, 0 |  |
| `harbor_walls_cool_upright` | 308 | 51.5, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_walls_cool_wall_16` | 988 | 2,500 | -8, -0.65, 0 | 8, 0.5, 12 | 0.15 | 0.20 |  |
| `harbor_walls_cool_wall_8` | 280 | 2,500 | -4, -0.65, 0 | 4, 0.5, 12 | 0.15 | 0.05 |  |
| `harbor_walls_cool_wall_4` | 216 | 2,500 | -2, -0.6, 0 | 2, 0.5, 12 | 0.10 | 0.05 |  |
| `harbor_walls_cool_corner_in` | 68 | 2,500 | -1, -1, 0 | 1, 1, 12 | 0.00 |  |  |
| `harbor_walls_cool_end` | 176 | 2,500 | -0.5, -0.74, 0 | 0.5, 0.5, 16 | 0.24 | 0.03 |  |
| `harbor_walls_cool_upright` | 308 | 2,500 | -0.5, -0.74, 0 | 0.5, 0.5, 16 | 0.24 | 0.03 |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Teal | `#A3BDBA` | 78% |
| Teal Dark | `#86A19E` | 11% |
| Cream Light | `#F5EDDC` | 6% |
| Cream | `#E9DDC6` | 2% |
| Teal Light | `#BCD1CE` | 2% |
| Cream Dark | `#CFC0A3` | 1% |

## Files

- `harbor_walls_cool.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- Made from the script of `harbor_walls` with another wall color, so the shapes are exactly the same. When `harbor_walls` changes, run this again.
- The roof edges and ridges that go with it are those of `harbor_walls_teal`.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
