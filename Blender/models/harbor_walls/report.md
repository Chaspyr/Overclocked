# harbor_walls

**Result:** all automatic checks passed

**Request:** `Blender/requests/007-bakery.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 3,428 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_walls_wall_16` | 988 | 8, 0, 0 |  |
| `harbor_walls_wall_8` | 280 | 24, 0, 0 |  |
| `harbor_walls_wall_4` | 216 | 34, 0, 0 |  |
| `harbor_walls_corner_out` | 124 | 41.5, 0, 0 |  |
| `harbor_walls_corner_in` | 68 | 48, 0, 0 |  |
| `harbor_walls_end` | 176 | 53.5, 0, 0 |  |
| `harbor_walls_upright` | 308 | 58.5, 0, 0 |  |
| `harbor_walls_roof_16` | 408 | 71, 0, 0 |  |
| `harbor_walls_roof_8` | 224 | 87, 0, 0 |  |
| `harbor_walls_roof_4` | 132 | 97, 0, 0 |  |
| `harbor_walls_roof_out` | 72 | 104.5, 0, 0 |  |
| `harbor_walls_roof_in` | 56 | 111, 0, 0 |  |
| `harbor_walls_ridge` | 376 | 120, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_walls_wall_16` | 988 | 2,500 | -8, -0.65, 0 | 8, 0.5, 12 | 0.15 | 0.20 |  |
| `harbor_walls_wall_8` | 280 | 2,500 | -4, -0.65, 0 | 4, 0.5, 12 | 0.15 | 0.05 |  |
| `harbor_walls_wall_4` | 216 | 2,500 | -2, -0.6, 0 | 2, 0.5, 12 | 0.10 | 0.05 |  |
| `harbor_walls_corner_out` | 124 | 2,500 | -1.5, -1.64, 0 | 1.64, 1.5, 12 | 0.14 | 0.11 |  |
| `harbor_walls_corner_in` | 68 | 2,500 | -1, -1, 0 | 1, 1, 12 | 0.00 |  |  |
| `harbor_walls_end` | 176 | 2,500 | -0.5, -0.74, 0 | 0.5, 0.5, 16 | 0.24 | 0.03 |  |
| `harbor_walls_upright` | 308 | 2,500 | -0.5, -0.74, 0 | 0.5, 0.5, 16 | 0.24 | 0.03 |  |
| `harbor_walls_roof_16` | 408 | 2,500 | -8, -0.74, 0 | 8, 0.5, 4 | 0.24 |  |  |
| `harbor_walls_roof_8` | 224 | 2,500 | -4, -0.74, 0 | 4, 0.5, 4 | 0.24 |  |  |
| `harbor_walls_roof_4` | 132 | 2,500 | -2, -0.74, 0 | 2, 0.5, 4 | 0.24 |  |  |
| `harbor_walls_roof_out` | 72 | 2,500 | -1.5, -1.74, 0 | 1.74, 1.5, 4 | 0.24 |  |  |
| `harbor_walls_roof_in` | 56 | 2,500 | -1, -1, 0 | 1, 1, 4 | 0.00 |  |  |
| `harbor_walls_ridge` | 376 | 2,500 | -4, -1.5, 0 | 4, 1.5, 3.5 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Clay | `#C9AE9C` | 72% |
| Clay Dark | `#AD9180` | 16% |
| Cream Light | `#F5EDDC` | 4% |
| Cream | `#E9DDC6` | 4% |
| Clay Light | `#DBC4B4` | 3% |
| Cream Dark | `#CFC0A3` | 1% |

## Files

- `harbor_walls.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand

## Notes

- The wall color is one setting at the top of the script, `WALL`. The trim is `TRIM`.
- The band at height 12 is one shape over two pieces: its lower half is on the wall, its upper half on the roof edge.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
