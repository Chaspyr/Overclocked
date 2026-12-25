# harbor_walls_nets

**Result:** all automatic checks passed

**Request:** `Blender/models/nets_area/pieces.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 1,018 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_walls_nets_roof_4` | 132 | 2, 0, 0 |  |
| `harbor_walls_nets_face_3` | 364 | 9.5, 0, 0 |  |
| `harbor_walls_nets_face_end` | 176 | 15.5, 0, 0 |  |
| `harbor_walls_nets_face_corner` | 346 | 21, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_walls_nets_roof_4` | 132 | 2,500 | -2, -0.74, 0 | 2, 0.5, 4 | 0.24 |  |  |
| `harbor_walls_nets_face_3` | 364 | 2,500 | -1.5, -0.24, 0 | 1.5, 0, 16 | 0.00 | 0.22 |  |
| `harbor_walls_nets_face_end` | 176 | 2,500 | -0.5, -0.24, 0 | 0.5, 0, 16 | 0.00 | 0.12 |  |
| `harbor_walls_nets_face_corner` | 346 | 2,500 | -1, -0.24, 0 | 0.01, 2, 15.98 | 0.00 | 0.10 |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 28% |
| Cream | `#E9DDC6` | 26% |
| Sand | `#D9C4A0` | 23% |
| Cream Dark | `#CFC0A3` | 9% |
| Clay | `#C9AE9C` | 8% |
| Clay Dark | `#AD9180` | 3% |
| Sand Dark | `#BDA682` | 2% |
| Sand Light | `#EADBBE` | 0% |
| Clay Light | `#DBC4B4` | 0% |

## Files

- `harbor_walls_nets.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- harbor_walls_nets_face_3 near (9.50, -0.12, 8.00): only 0.030 studs thick, which may look spindly
- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- Made from the scripts of `harbor_walls` and `harbor_walls_cream`, with their profiles and colors. When one of those changes, run this again.
- `face_3`, `face_end` and `face_corner` lie on a plain wall that has to stay. Their origin lies on that wall, for `face_corner` on its corner.
- The calm wall of `face_3` lies 0.08 further forward than that of a real wall, as with `harbor_walls_cream_face_4`, because it can't go behind the plain wall. All bands lie at the same depth.
- `face_corner` reaches 0.015 past the corner and ends at 15.98. The hidden back of its skin goes 0.05 into the plain building, so it is thick enough for the checks.

## Known problems

- Between `face_end` and the pieces beside it is a groove of 0.03 on each side, as with a real `end`. Behind it lies the plain wall of the neighbor, so close by a hairline of its color shows.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
