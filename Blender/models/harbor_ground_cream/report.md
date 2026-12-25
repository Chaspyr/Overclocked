# harbor_ground_cream

**Result:** all automatic checks passed

**Request:** `Blender/requests/009-basin.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 1,900 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 2 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_ground_cream_street_16` | 396 | 8, 0, 0 |  |
| `harbor_ground_cream_side_11` | 384 | 25.5, 0, 0 |  |
| `harbor_ground_cream_turn_a` | 320 | 40, 0, 0 |  |
| `harbor_ground_cream_turn_b` | 580 | 54, 0, 0 |  |
| `harbor_ground_cream_sill` | 220 | 64, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_ground_cream_street_16` | 396 | 1,000 | -8, -4.5, -0.5 | 8, 4.5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_cream_side_11` | 384 | 1,000 | -5.5, -6.5, -0.5 | 5.5, 6.5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_cream_turn_a` | 320 | 1,000 | -5, -4.5, -0.5 | 5, 4.5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_cream_turn_b` | 580 | 1,000 | -5, -4.5, -0.5 | 5, 4.5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_cream_sill` | 220 | 500 | -1, -5, -0.5 | 1, 5, 0 | 0.00 |  | -0.09 to +0.00 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Stone Dark | `#8E9197` | 51% |
| Cream Dark | `#CFC0A3` | 41% |
| Sand Dark | `#BDA682` | 7% |
| Stone | `#A3A6AB` | 1% |

## Files

- `harbor_ground_cream.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- street_16 has its wall at +Y, side_11 at +X, the turn tiles at both sides. All of them may be turned by 180 degrees.
- For a turn of five tiles, this order looks calm: turn_a, turn_b, turn_a turned 180, turn_a, turn_b turned 180. For seven, add turn_a and turn_a turned 180. Never two turn_b next to each other.
- side_11 is the same at both ends of its border, so the end that joins street_16 does not matter.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
