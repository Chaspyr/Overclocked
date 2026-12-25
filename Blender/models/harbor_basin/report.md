# harbor_basin

**Result:** all automatic checks passed

**Request:** `Blender/requests/009-basin.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 1,432 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_basin_floor` | 404 | 5, 0, 0 |  |
| `harbor_basin_grate` | 452 | 20, 0, 0 |  |
| `harbor_basin_ramp` | 272 | 34, 0, 0 |  |
| `harbor_basin_edge_8` | 104 | 46, 0, 0 |  |
| `harbor_basin_edge_4` | 84 | 56, 0, 0 |  |
| `harbor_basin_edge_post` | 116 | 62.5, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_basin_floor` | 404 | 1,000 | -5, -6, -0.5 | 5, 6, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_basin_grate` | 452 | 1,500 | -6, -5, -0.5 | 6, 5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_basin_ramp` | 272 | 1,000 | -4, -5, -4.5 | 4, 5, -0.06 | 0.00 |  |  |
| `harbor_basin_edge_8` | 104 | 600 | -4, -0.5, -4.5 | 4, 0.5, 0 | 0.00 | 0.06 | -0.04 to +0.00 |
| `harbor_basin_edge_4` | 84 | 350 | -2, -0.5, -4.5 | 2, 0.5, 0 | 0.00 | 0.06 | -0.04 to +0.00 |
| `harbor_basin_edge_post` | 116 | 150 | -0.5, -0.5, -4.5 | 0.5, 0.5, 0 | 0.00 | 0.06 | +0.00 to +0.00 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Stone Dark | `#8E9197` | 47% |
| Clay Dark | `#AD9180` | 32% |
| Mist Dark | `#A6ADB5` | 7% |
| Stone | `#A3A6AB` | 7% |
| Sand Dark | `#BDA682` | 3% |
| Mist | `#C3C9CF` | 2% |
| Gunmetal Light | `#6B7180` | 2% |
| Mist Light | `#DADFE3` | 1% |

## Files

- `harbor_basin.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- All numbers of the edge are heights below the rim: Mist Light down to -0.4, a shadow line at -0.48, a narrow waterline at -1.9 and a wider one at -2.4 (Stone, 0.06 deep), and Mist Dark below the lower one.
- The two lines on `floor` cross the middle of its -Y edge, so they run on into a neighbor that is turned by 180 degrees.
- `grate` looks the same when it is turned by 180 degrees.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
