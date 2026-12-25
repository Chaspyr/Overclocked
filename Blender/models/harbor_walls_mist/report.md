# harbor_walls_mist

**Result:** all automatic checks passed

**Request:** `Blender/requests/014-ferry-post-office.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 2,744 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 1 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_walls_mist_wall_16` | 988 | 8, 0, 0 |  |
| `harbor_walls_mist_wall_8` | 280 | 24, 0, 0 |  |
| `harbor_walls_mist_wall_4` | 216 | 34, 0, 0 |  |
| `harbor_walls_mist_corner_out` | 124 | 41.5, 0, 0 |  |
| `harbor_walls_mist_corner_in` | 68 | 48, 0, 0 |  |
| `harbor_walls_mist_end` | 176 | 53.5, 0, 0 |  |
| `harbor_walls_mist_upright` | 308 | 58.5, 0, 0 |  |
| `harbor_walls_mist_face_4` | 408 | 65, 0, 0 |  |
| `harbor_walls_mist_face_end` | 176 | 71.5, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_walls_mist_wall_16` | 988 | 2,500 | -8, -0.65, 0 | 8, 0.5, 12 | 0.15 | 0.20 |  |
| `harbor_walls_mist_wall_8` | 280 | 2,500 | -4, -0.65, 0 | 4, 0.5, 12 | 0.15 | 0.05 |  |
| `harbor_walls_mist_wall_4` | 216 | 2,500 | -2, -0.6, 0 | 2, 0.5, 12 | 0.10 | 0.05 |  |
| `harbor_walls_mist_corner_out` | 124 | 2,500 | -1.5, -1.64, 0 | 1.64, 1.5, 12 | 0.14 | 0.11 |  |
| `harbor_walls_mist_corner_in` | 68 | 2,500 | -1, -1, 0 | 1, 1, 12 | 0.00 |  |  |
| `harbor_walls_mist_end` | 176 | 2,500 | -0.5, -0.74, 0 | 0.5, 0.5, 16 | 0.24 | 0.03 |  |
| `harbor_walls_mist_upright` | 308 | 2,500 | -0.5, -0.74, 0 | 0.5, 0.5, 16 | 0.24 | 0.03 |  |
| `harbor_walls_mist_face_4` | 408 | 2,500 | -2, -0.24, 0 | 2, 0, 16 | 0.00 | 0.22 |  |
| `harbor_walls_mist_face_end` | 176 | 2,500 | -0.5, -0.24, 0 | 0.5, 0, 16 | 0.00 | 0.12 |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Mist | `#C3C9CF` | 76% |
| Mist Dark | `#A6ADB5` | 10% |
| Cream Light | `#F5EDDC` | 5% |
| Cream | `#E9DDC6` | 3% |
| Clay | `#C9AE9C` | 2% |
| Mist Light | `#DADFE3` | 2% |
| Clay Dark | `#AD9180` | 1% |
| Cream Dark | `#CFC0A3` | 1% |
| Clay Light | `#DBC4B4` | 0% |

## Files

- `harbor_walls_mist.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- harbor_walls_mist_face_4 near (65.00, -0.12, 8.00): only 0.030 studs thick, which may look spindly
- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- Made from the script of `harbor_walls` with another wall color, so the shapes are exactly the same. When `harbor_walls` changes, run this again.
- The roof edges and ridges that go with it are those of `harbor_walls` (Clay), `harbor_walls_teal` and `harbor_walls_cream`.
- `face_4` and `face_end` lie on the plain walls beside the openings to Nets and Laundry, which are part of the finished `nets_rest` and `laundry_rest`. They are at most 0.25 thick and their origin lies on that wall. `face_4` has its own Clay roof edge.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
