# harbor_ground

**Result:** all automatic checks passed

**Request:** `Blender/requests/007-bakery.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 3,976 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_ground_tile_a` | 288 | 8, 0, 0 |  |
| `harbor_ground_tile_b` | 776 | 28, 0, 0 |  |
| `harbor_ground_border_16` | 308 | 48, 0, 0 |  |
| `harbor_ground_border_corner` | 88 | 61, 0, 0 |  |
| `harbor_ground_quay_16` | 612 | 74, 0, 0 |  |
| `harbor_ground_quay_4` | 172 | 88, 0, 0 |  |
| `harbor_ground_railing_16` | 1,124 | 106.5, 0, 0 |  |
| `harbor_ground_railing_4` | 320 | 120.5, 0, 0 |  |
| `harbor_ground_railing_end` | 208 | 128.25, 0, 0 |  |
| `harbor_ground_quay_corner` | 80 | 94.25, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_ground_tile_a` | 288 | 1,500 | -8, -8, -0.5 | 8, 8, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_tile_b` | 776 | 1,500 | -8, -8, -0.5 | 8, 8, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_border_16` | 308 | 1,500 | -8, -1, -0.5 | 8, 1, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_border_corner` | 88 | 1,500 | -1, -1, -0.5 | 1, 1, 0 | 0.00 |  | -0.08 to +0.00 |
| `harbor_ground_quay_16` | 612 | 1,500 | -8, -0.35, -6.5 | 8, 0.25, 0 | 0.10 |  |  |
| `harbor_ground_quay_4` | 172 | 1,500 | -2, -0.35, -6.5 | 2, 0.25, 0 | 0.10 |  |  |
| `harbor_ground_quay_corner` | 80 | 1,500 | -0.25, -0.25, -6.5 | 0.25, 0.25, 3 | 0.00 |  |  |
| `harbor_ground_railing_16` | 1,124 | 1,500 | -8, -0.25, 0 | 8, 0.25, 3 | 0.00 | 0.14 |  |
| `harbor_ground_railing_4` | 320 | 1,500 | -2, -0.25, 0 | 2, 0.25, 3 | 0.00 | 0.14 |  |
| `harbor_ground_railing_end` | 208 | 1,500 | -1.75, -0.25, 0 | 1.75, 0.25, 3 | 0.00 | 0.14 |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Stone Dark | `#8E9197` | 41% |
| Sand Dark | `#BDA682` | 40% |
| Clay Dark | `#AD9180` | 11% |
| Clay | `#C9AE9C` | 5% |
| Stone | `#A3A6AB` | 1% |
| Clay Light | `#DBC4B4` | 1% |
| Cream Light | `#F5EDDC` | 0% |
| Stone Light | `#AEB1B6` | 0% |

## Files

- `harbor_ground.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Cream is not among the colors in the request: one step darker than the walls. Sand Dark and Clay Dark, with Stone for small parts. Calm, without a checker pattern.

## Notes

- Tiles fit in every quarter turn. Use mostly tile_a, and only tile_a below the lines of the bomb site. tile_b has the lines of the circuit and one Clay stone, so about one in three or four keeps the floor calm.
- border_16, border_corner and quay_corner may be turned freely. The railing is the same on both sides, so railing_end turned by 180 degrees is the end at the other side of an opening.
- Posts and fenders stand 4 studs apart, also over the joints: quay_16 and quay_4 lined up with the railing on top of them keep one rhythm.
- The edge of the quay sticks out 0.1 toward the water, and quay_corner does not, so there is a step of 0.1 at an outer corner.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
