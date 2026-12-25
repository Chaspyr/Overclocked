# quay_details

**Result:** all automatic checks passed

**Request:** `Blender/requests/011-quay.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 1,668 | see Pieces |
| Kind | small prop | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `quay_details_gull` | 498 | 1.2, 0, 0 |  |
| `quay_details_mooring_poles` | 338 | 7.8, 0, 0 |  |
| `quay_details_life_ring` | 340 | 14.2, 0, 0 |  |
| `quay_details_net` | 492 | 21.8, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `quay_details_gull` | 498 | 500 | -0.8, -1.2, -0.2 | 0.66, 1.26, 1.89 | 0.00 |  |  |
| `quay_details_mooring_poles` | 338 | 500 | -1.06, -1.25, -7.46 | 1.21, 0.95, -0.44 | 0.00 |  |  |
| `quay_details_life_ring` | 340 | 500 | -0.84, -0.48, -0.96 | 0.84, 0, 0.92 | 0.00 |  |  |
| `quay_details_net` | 492 | 500 | -2.48, -0.44, 0.1 | 2.48, 0, 2.72 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Clay Dark | `#AD9180` | 46% |
| Teal Dark | `#86A19E` | 14% |
| Cream Dark | `#CFC0A3` | 10% |
| Cream Light | `#F5EDDC` | 9% |
| Stone | `#A3A6AB` | 7% |
| Ink | `#262B40` | 3% |
| Cream | `#E9DDC6` | 3% |
| Mist Dark | `#A6ADB5` | 3% |
| Clay | `#C9AE9C` | 2% |
| Gunmetal | `#555B6A` | 1% |
| Hair Blonde | `#D0A552` | 1% |
| Stone Dark | `#8E9197` | 1% |
| Hair Blonde Dark | `#AD853B` | 0% |
| Stone Light | `#AEB1B6` | 0% |

## Files

- `quay_details.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- gull: the saddle goes around the bent pipe of harbor_details_lamp_post, from -0.2 to 0.08 high and from -0.23 to 0.23 along Y. The origin lies on top of that pipe.
- gull: the head hangs 6 degrees crooked and is turned 24 degrees toward +X, so its beak shows in the outline for players at -X and at the side.
- mooring_poles: the tops are at -0.46, -0.72 and -0.95. Everything below the water at -6 is only there to go into it.
- life_ring and net touch the wall at y = 0 only with their plates. The net hangs up to 0.44 in front of the wall.
- The lamp post, the wall, the railing and the water in the pictures are not part of the model.

## Known problems

- gull: as a black outline alone it is not a seagull from between straight in front and about 40 degrees toward +X, such as from the fish stall, and not from behind: the beak lies in front of the head there, or behind it. In color it reads from there too.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
