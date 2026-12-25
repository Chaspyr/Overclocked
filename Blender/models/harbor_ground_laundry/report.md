# harbor_ground_laundry

**Result:** all automatic checks passed

**Request:** `Blender/requests/013-laundry-alley.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 2,104 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_ground_laundry_yard_a` | 144 | 6, 0, 0 |  |
| `harbor_ground_laundry_yard_b` | 380 | 22, 0, 0 |  |
| `harbor_ground_laundry_border_18` | 176 | 41, 0, 0 |  |
| `harbor_ground_laundry_border_corner` | 88 | 55, 0, 0 |  |
| `harbor_ground_laundry_gate` | 100 | 62.25, 0, 0 |  |
| `harbor_ground_laundry_alley_10` | 276 | 74.5, 0, 0 |  |
| `harbor_ground_laundry_alley_9` | 276 | 90.5, 0, 0 |  |
| `harbor_ground_laundry_alley_turn` | 476 | 106.5, 0, 0 |  |
| `harbor_ground_laundry_alley_6` | 188 | 119.5, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_ground_laundry_yard_a` | 144 | 1,000 | -6, -4.5, -0.5 | 6, 4.5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_laundry_yard_b` | 380 | 1,500 | -6, -4.5, -0.5 | 6, 4.5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_laundry_border_18` | 176 | 1,000 | -9, -1, -0.5 | 9, 1, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_laundry_border_corner` | 88 | 500 | -1, -1, -0.5 | 1, 1, 0 | 0.00 |  | -0.08 to +0.00 |
| `harbor_ground_laundry_gate` | 100 | 1,000 | -2.25, -5, -0.5 | 2.25, 5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_laundry_alley_10` | 276 | 1,000 | -6, -5, -0.5 | 6, 5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_laundry_alley_9` | 276 | 1,000 | -6, -4.5, -0.5 | 6, 4.5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_laundry_alley_turn` | 476 | 1,000 | -6, -5.5, -0.5 | 6, 5.5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_laundry_alley_6` | 188 | 1,000 | -3, -5.5, -0.5 | 3, 5.5, 0 | 0.00 |  | -0.09 to +0.00 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Stone Dark | `#8E9197` | 51% |
| Stone | `#A3A6AB` | 41% |
| Sage Dark | `#98A389` | 8% |

## Files

- `harbor_ground_laundry.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- Best order of the yard, rows from north to south and from west to east (a, b: as built, A, B: turned by 180 degrees): aAa, AbA, aAB, AaA. It differs from laundry_area.py in one tile: the east one of the second row is turned. Otherwise its seam runs on into the tile north of it, 18 studs long.
- Street and Alley as in laundry_area.py. The seams of alley_10 only stay apart when every other one is turned.
- Measured in the pictures, brightness of 255: floor 120 and walls 134 in the shade, floor 164 and walls 161 in the sun.

## Known problems

- In the sun the floor is as bright as the Sage walls, not a step darker, because the high sun lights a floor more than a wall. In the shade it is darker. Stone Dark slabs would solve it, but then the floor no longer matches harbor_ground_cool in the street and at B1.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
