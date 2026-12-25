# laundry_cover

**Result:** all automatic checks passed

**Request:** `Blender/requests/013-laundry-alley.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 6,148 | see Pieces |
| Kind | medium prop | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `laundry_cover_washing_machines` | 4,968 | 5, 0, 0 |  |
| `laundry_cover_laundry_cart` | 1,180 | 16, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `laundry_cover_washing_machines` | 4,968 | 5,000 | -5.1, -3.13, 0 | 5.12, 3.13, 7.99 | 0.13 | 0.15 | -0.09 to -0.00 |
| `laundry_cover_laundry_cart` | 1,180 | 1,500 | -2.24, -3.16, 0 | 2, 3.16, 4 | 0.24 | 0.31 | -0.05 to +0.00 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 28% |
| Mist Light | `#DADFE3` | 25% |
| Mist Dark | `#A6ADB5` | 22% |
| Stone | `#A3A6AB` | 7% |
| Mist | `#C3C9CF` | 5% |
| Teal Dark | `#86A19E` | 2% |
| Stone Dark | `#8E9197` | 2% |
| Cream Dark | `#CFC0A3` | 2% |
| Teal Light | `#BCD1CE` | 2% |
| Teal | `#A3BDBA` | 1% |
| Clay | `#C9AE9C` | 1% |
| Ink | `#262B40` | 1% |
| Cream | `#E9DDC6` | 0% |
| Clay Dark | `#AD9180` | 0% |
| Clay Light | `#DBC4B4` | 0% |
| Stone Light | `#AEB1B6` | 0% |
| Graphite | `#3B4152` | 0% |

## Files

- `laundry_cover.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Ink is not among the colors in the request: the machines mostly Cream Light, the cart mostly light Mist, so both stand out from the Sage walls. Teal, Clay and Stone for trim.
- Graphite is not among the colors in the request: the machines mostly Cream Light, the cart mostly light Mist, so both stand out from the Sage walls. Teal, Clay and Stone for trim.

## Notes

- The glass of the lower layer ends at 2.66 studs and that of the upper layer starts at 6.10. Between them lie only light panels, light rings and light knobs.
- The pictures use plain walls and a floor that are not part of the model, the sun of the game, and the finished agents Surge and Haze.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
