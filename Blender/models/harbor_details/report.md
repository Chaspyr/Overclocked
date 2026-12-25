# harbor_details

**Result:** all automatic checks passed

**Request:** `Blender/requests/007-bakery.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 3,026 | see Pieces |
| Kind | small prop | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_details_lamp_post` | 828 | 1.2, 0, 0 |  |
| `harbor_details_cable` | 444 | 14.4, 0, 0 |  |
| `harbor_details_vent` | 406 | 27.9, 0, 0 |  |
| `harbor_details_pipe` | 240 | 35.4, 0, 0 |  |
| `harbor_details_pipe_corner` | 208 | 41.75, 0, 0 |  |
| `harbor_details_plant_box` | 452 | 48.25, 0, 0 |  |
| `harbor_details_sign` | 376 | 54.15, 0, 0 |  |
| `harbor_details_letter_a` | 72 | 60.95, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_details_lamp_post` | 828 | 1,000 | -0.67, -1.14, -6.47 | 0.91, 0.67, 11.69 | 0.00 |  |  |
| `harbor_details_cable` | 444 | 500 | -8, -0.5, -1.92 | 8, 0.5, 0.47 | 0.00 |  |  |
| `harbor_details_vent` | 406 | 500 | -1.5, -0.6, -1.1 | 1.5, 0, 1.1 | 0.00 |  |  |
| `harbor_details_pipe` | 240 | 500 | -2, -0.88, -0.35 | 2, 0, 0.35 | 0.00 |  |  |
| `harbor_details_pipe_corner` | 208 | 500 | -0.35, -0.8, -1 | 1, 0, 0.35 | 0.00 |  |  |
| `harbor_details_plant_box` | 452 | 500 | -1.5, -0.99, 0 | 1.5, 0, 2.16 | 0.00 |  |  |
| `harbor_details_sign` | 376 | 500 | -0.38, -2.48, -2.31 | 0.38, 0, 0.39 | 0.00 |  |  |
| `harbor_details_letter_a` | 72 | 500 | -2.4, -0.25, 0 | 2.4, 0, 6 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Ink | `#262B40` | 16% |
| Stone Dark | `#8E9197` | 13% |
| Clay Dark | `#AD9180` | 12% |
| Teal | `#A3BDBA` | 12% |
| Mist | `#C3C9CF` | 11% |
| Teal Dark | `#86A19E` | 8% |
| Stone | `#A3A6AB` | 7% |
| Cream | `#E9DDC6` | 7% |
| Cream Light | `#F5EDDC` | 3% |
| Sage | `#B4BFA6` | 2% |
| Mist Dark | `#A6ADB5` | 2% |
| Gunmetal | `#555B6A` | 2% |
| Sage Light | `#C8D1BC` | 2% |
| Stone Light | `#AEB1B6` | 1% |
| Sage Dark | `#98A389` | 1% |
| Cream Dark | `#CFC0A3` | 1% |
| Mist Light | `#DADFE3` | 1% |
| Teal Light | `#BCD1CE` | 0% |
| Clay | `#C9AE9C` | 0% |
| Clay Light | `#DBC4B4` | 0% |

## Files

- `harbor_details.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- 17% of the surface has a player color. Scenery may use those only on small parts
- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- lamp_post: the lamp hangs at its front (-Y), and the pole leans 2.5 degrees toward +X. Turn its front to the street.
- cable: the ends are plates that stand against a wall or against the next cable. It hangs down to 1.92 below its origin, so over the playable part the origin lies at 16 or higher.
- pipe and pipe_corner fit each other in every quarter turn around Y. The bend looks from +X to -Z, so the four turns make all four bends. A pipe next to a bend has its origin 3 studs away.
- pipe: the coupling is on the +X half, 1.2 from the middle. Turn the pipe by 180 degrees around Y to have it on the other side.
- sign: the board looks to +X and -X. Seen straight from the front it is only an edge. Its outer end hangs lower.
- letter_a: the outline of the block version. Its back is flat at the front of the wall box, like the block version without the 0.03 that was sunk in.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
