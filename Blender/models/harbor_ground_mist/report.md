# harbor_ground_mist

**Result:** all automatic checks passed

**Request:** `Blender/requests/014-ferry-post-office.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 4,040 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_ground_mist_yard_a` | 352 | 6.5, 0, 0 |  |
| `harbor_ground_mist_quay_a` | 352 | 40.5, 0, 0 |  |
| `harbor_ground_mist_yard_b` | 456 | 23.5, 0, 0 |  |
| `harbor_ground_mist_quay_b` | 456 | 57.5, 0, 0 |  |
| `harbor_ground_mist_border_26` | 252 | 81, 0, 0 |  |
| `harbor_ground_mist_border_20` | 248 | 108, 0, 0 |  |
| `harbor_ground_mist_border_18` | 252 | 131, 0, 0 |  |
| `harbor_ground_mist_border_corner` | 88 | 145, 0, 0 |  |
| `harbor_ground_mist_street_10` | 468 | 156, 0, 0 |  |
| `harbor_ground_mist_street_8` | 320 | 172, 0, 0 |  |
| `harbor_ground_mist_lane_9` | 320 | 203, 0, 0 |  |
| `harbor_ground_mist_street_turn` | 476 | 188, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_ground_mist_yard_a` | 352 | 1,000 | -6.5, -4.5, -0.5 | 6.5, 4.5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_mist_yard_b` | 456 | 1,500 | -6.5, -4.5, -0.5 | 6.5, 4.5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_mist_quay_a` | 352 | 1,000 | -6.5, -5, -0.5 | 6.5, 5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_mist_quay_b` | 456 | 1,500 | -6.5, -5, -0.5 | 6.5, 5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_mist_border_26` | 252 | 1,000 | -13, -1, -0.5 | 13, 1, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_mist_border_20` | 248 | 1,000 | -10, -1, -0.5 | 10, 1, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_mist_border_18` | 252 | 1,000 | -9, -1, -0.5 | 9, 1, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_mist_border_corner` | 88 | 500 | -1, -1, -0.5 | 1, 1, 0 | 0.00 |  | -0.08 to +0.00 |
| `harbor_ground_mist_street_10` | 468 | 1,000 | -6, -5, -0.5 | 6, 5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_mist_street_8` | 320 | 1,000 | -6, -4, -0.5 | 6, 4, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_mist_street_turn` | 476 | 1,000 | -6, -6, -0.5 | 6, 6, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_mist_lane_9` | 320 | 1,000 | -5, -4.5, -0.5 | 5, 4.5, 0 | 0.00 |  | -0.09 to +0.00 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Stone Dark | `#8E9197` | 51% |
| Stone | `#A3A6AB` | 39% |
| Mist Dark | `#A6ADB5` | 10% |
| Sand Dark | `#BDA682` | 0% |

## Files

- `harbor_ground_mist.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- Best order of the quay, rows from north to south and from west to east (a, b: as built, A, B: turned by 180 degrees): AaAa, aAaB. In the first order of ferry_area.py (aAbA, AaAa) most of quay_b lies under the ticket booth.
- Best order of the yard: aAaA, bAaA, aAaB, AaAa. In the first order of post_area.py (aAaA, AbAa, aAaB, AaAa) one yard_b lies wholly under the sorting kiosk.
- Borders and streets as in the two area scripts. With these orders the ends of the seams of neighbors stay at least 0.8 apart everywhere. street_8 behind street_8, and lane_9 behind lane_9, must be turned every other time, or their long seams run on.
- Measured in the pictures, brightness of 255: floor 164 and walls 173 in the sun, floor 119 and walls 144 in the shade. The Stone is less blue than the Mist in both.
- The examples use the lists of the areas and the finished pieces around them. The booth and the kiosk are plain blocks in them.

## Known problems

- In the sun the floor is only a small step darker than the Mist walls, because the high sun lights a floor more than a wall. In the shade the step is clear.
- The seams between the tiles themselves run on in straight lines, because every tile is a rectangle in a grid. The seams inside the tiles never do.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
