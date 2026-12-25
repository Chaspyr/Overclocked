# harbor_ground_cool

**Result:** all automatic checks passed

**Request:** `Blender/requests/010-cold-hall.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 952 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_ground_cool_tile_a` | 144 | 5.5, 0, 0 |  |
| `harbor_ground_cool_tile_b` | 412 | 20.5, 0, 0 |  |
| `harbor_ground_cool_border_11` | 208 | 35.5, 0, 0 |  |
| `harbor_ground_cool_border_10` | 100 | 50, 0, 0 |  |
| `harbor_ground_cool_border_corner` | 88 | 60, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_ground_cool_tile_a` | 144 | 1,000 | -5.5, -5, -0.5 | 5.5, 5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_cool_tile_b` | 412 | 1,500 | -5.5, -5, -0.5 | 5.5, 5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_cool_border_11` | 208 | 1,000 | -5.5, -1, -0.5 | 5.5, 1, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_cool_border_10` | 100 | 1,000 | -5, -1, -0.5 | 5, 1, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_cool_border_corner` | 88 | 500 | -1, -1, -0.5 | 1, 1, 0 | 0.00 |  | -0.08 to +0.00 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Stone Dark | `#8E9197` | 52% |
| Stone | `#A3A6AB` | 40% |
| Teal Dark | `#86A19E` | 8% |

## Files

- `harbor_ground_cool.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- Order of the 4 x 4 tiles that looks best, seen in Blender with the wall of x = 24 at the right (a, b: as built, A, B: turned by 180 degrees), from y = 15 down: A a A a / a A a b / A a A a / B A a A. So every tile is turned the other way than its neighbors, except next to a tile_b.
- In the hall, x = 88 - plan x and y = plan z + 58. The tile_b at (16.5, 5) then covers plan x 66 to 77, z -58 to -48, and the one at (-16.5, -15) plan x 99 to 110, z -78 to -68. That second one overlaps the corner of the plant area by 1 x 2 studs, but has only plain slab there.
- The borders have their wall at +Y. They may be turned by 180 degrees, and border_corner in every way.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
