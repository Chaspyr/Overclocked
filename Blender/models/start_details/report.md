# start_details

**Result:** all automatic checks passed

**Request:** `Blender/requests/014-ferry-post-office.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 732 | see Pieces |
| Kind | small prop | |
| Origin | custom | |
| Build rounds | 8 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `start_details_loading_board` | 476 | 3, 0, 0 |  |
| `start_details_paper_plane` | 256 | 11.5, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `start_details_loading_board` | 476 | 500 | -2.9, -0.6, 0 | 2.9, 0, 3 | 0.00 |  |  |
| `start_details_paper_plane` | 256 | 500 | -1.47, -2.26, 0.03 | 1.47, 0, 1.83 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 37% |
| Graphite | `#3B4152` | 14% |
| Ink | `#262B40` | 12% |
| Stone Dark | `#8E9197` | 11% |
| Teal | `#A3BDBA` | 8% |
| Cream | `#E9DDC6` | 5% |
| Teal Dark | `#86A19E` | 4% |
| Mist | `#C3C9CF` | 4% |
| Cream Dark | `#CFC0A3` | 2% |
| Mist Dark | `#A6ADB5` | 2% |
| Stone | `#A3A6AB` | 0% |
| Stone Light | `#AEB1B6` | 0% |
| Mist Light | `#DADFE3` | 0% |

## Files

- `start_details.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- start_details_loading_board near (3.64, -0.41, 1.75): only 0.050 studs thick, which may look spindly
- start_details_loading_board near (3.64, -0.41, 2.29): only 0.050 studs thick, which may look spindly
- start_details_paper_plane near (10.60, -0.04, 0.42): only 0.049 studs thick, which may look spindly
- start_details_paper_plane near (11.75, -1.14, 0.93): only 0.027 studs thick, which may look spindly
- start_details_paper_plane near (10.33, -0.04, 1.07): only 0.050 studs thick, which may look spindly
- start_details_paper_plane near (10.18, -0.04, 0.87): only 0.049 studs thick, which may look spindly
- start_details_paper_plane near (10.36, -0.04, 0.69): only 0.050 studs thick, which may look spindly
- 27% of the surface has a player color. Scenery may use those only on small parts
- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- The wall in the pictures is not part of the model.
- loading_board: only the backs of its two rails touch the wall at y = 0. The bar fills from -X to +X, so for a reader the empty bit is at the right.
- paper_plane: the nose goes in at (-0.86, 0, 0.93). The dent and the cracks lie on the wall between x -1.5 and 0 and z 0 and 1.26. They stick out 0.08 to 0.12, so they show on the raised panel of `wall_8` (0.04) when it hangs in the middle of that wall at height 9.6, as in `post_area`. They need a flat piece of wall behind them, so do not hang it higher.

## Known problems

- As a black outline alone the board is a rectangle with two brackets: the bar, the flaps and the boat lie in front of it, so its colors tell what it is.
- paper_plane: from the right of a reader (+X), at 45 degrees or more, you look almost along the wings and see the tail and the keel. Its place in post_area is 5 studs from a corner on that side, so only someone right next to it sees that.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
