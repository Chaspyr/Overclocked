# harbor_walls_teal

**Result:** all automatic checks passed

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 1,268 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 1 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_walls_teal_roof_16` | 408 | 8, 0, 0 |  |
| `harbor_walls_teal_roof_8` | 224 | 24, 0, 0 |  |
| `harbor_walls_teal_roof_4` | 132 | 34, 0, 0 |  |
| `harbor_walls_teal_roof_out` | 72 | 41.5, 0, 0 |  |
| `harbor_walls_teal_roof_in` | 56 | 48, 0, 0 |  |
| `harbor_walls_teal_ridge` | 376 | 57, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_walls_teal_roof_16` | 408 | 2,500 | -8, -0.74, 0 | 8, 0.5, 4 | 0.24 |  |  |
| `harbor_walls_teal_roof_8` | 224 | 2,500 | -4, -0.74, 0 | 4, 0.5, 4 | 0.24 |  |  |
| `harbor_walls_teal_roof_4` | 132 | 2,500 | -2, -0.74, 0 | 2, 0.5, 4 | 0.24 |  |  |
| `harbor_walls_teal_roof_out` | 72 | 2,500 | -1.5, -1.74, 0 | 1.74, 1.5, 4 | 0.24 |  |  |
| `harbor_walls_teal_roof_in` | 56 | 2,500 | -1, -1, 0 | 1, 1, 4 | 0.00 |  |  |
| `harbor_walls_teal_ridge` | 376 | 2,500 | -4, -1.5, 0 | 4, 1.5, 3.5 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Teal | `#A3BDBA` | 62% |
| Teal Dark | `#86A19E` | 25% |
| Mist Light | `#DADFE3` | 6% |
| Teal Light | `#BCD1CE` | 5% |
| Mist | `#C3C9CF` | 2% |

## Files

- `harbor_walls_teal.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- No request file given, so size, triangles and colors are only checked against the script

## Notes

- Asked for in `Blender/requests/009-basin.md`, under Roof edges.
- Made from the script of `harbor_walls` with other color settings, so the shapes are exactly the same. When `harbor_walls` changes, run this again.
- The coping is Mist Light, like frost on a roof edge.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
