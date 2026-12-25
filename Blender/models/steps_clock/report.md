# steps_clock

**Result:** all automatic checks passed

**Request:** `Blender/requests/012-nets-steps.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 2,316 | see Pieces |
| Kind | landmark | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `steps_clock` | 2,316 | 0, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `steps_clock` | 2,316 | 6,000 | -10.45, -3, 0 | 10.45, 3, 17.3 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Clay | `#C9AE9C` | 27% |
| Stone | `#A3A6AB` | 27% |
| Mist | `#C3C9CF` | 13% |
| Stone Dark | `#8E9197` | 8% |
| Clay Dark | `#AD9180` | 7% |
| Cream Light | `#F5EDDC` | 5% |
| Stone Light | `#AEB1B6` | 5% |
| Ink | `#262B40` | 3% |
| Cream Dark | `#CFC0A3` | 2% |
| Cream | `#E9DDC6` | 2% |
| Mist Light | `#DADFE3` | 2% |
| Clay Light | `#DBC4B4` | 1% |

## Files

- `steps_clock.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand

## Known problems

- From straight below in the bend (0, 20) the outline is at its weakest: players look up at 40 to 50 degrees, so the can looks low and wide, its bells touch it, and the hammer is hidden. The pins, the handle and the slant still show.
- From the west of the bend (8, 20) the building hides the left part of the clock, and from the long part of Steps (22, 30) it hides the pins and most of the arch.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
