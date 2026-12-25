# basin_details

**Result:** all automatic checks passed

**Request:** `Blender/requests/009-basin.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 1,160 | see Pieces |
| Kind | small prop | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `basin_details_swim_ring` | 452 | 1.7, 0, 0 |  |
| `basin_details_frost_pipe` | 500 | 11.4, 0, 0 |  |
| `basin_details_flour` | 208 | 22.4, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `basin_details_swim_ring` | 452 | 500 | -1.66, -1.07, -3.49 | 1.39, 0, 0.46 | 0.00 |  |  |
| `basin_details_frost_pipe` | 500 | 500 | -3.96, -0.9, -1.43 | 3.96, 0, 0.54 | 0.00 |  |  |
| `basin_details_flour` | 208 | 500 | -2.95, -0.25, 0 | 2.95, 0, 0.52 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 22% |
| Teal Light | `#BCD1CE` | 20% |
| Sand Light | `#EADBBE` | 17% |
| Mist Light | `#DADFE3` | 15% |
| Teal | `#A3BDBA` | 12% |
| Stone | `#A3A6AB` | 6% |
| Stone Dark | `#8E9197` | 6% |
| Gunmetal | `#555B6A` | 1% |
| Teal Dark | `#86A19E` | 1% |
| Stone Light | `#AEB1B6` | 0% |

## Files

- `basin_details.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- basin_details_flour near (20.92, -0.12, 0.14): only 0.041 studs thick, which may look spindly
- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- swim_ring: hangs 4 degrees crooked: it swings toward -X, and its +X side hangs lower.
- frost_pipe: both ends go into the wall, so two in a row are two separate pipes with their flanges 0.07 apart.
- flour: everything stays below height 0.6, so it lies on the flat front of the plinth. Its front is 0.135 out at the rim and 0.25 at most.
- The pictures have no wall, because a kit can place only its own pieces.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
