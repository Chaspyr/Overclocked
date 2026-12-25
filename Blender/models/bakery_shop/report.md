# bakery_shop

**Result:** all automatic checks passed

**Request:** `Blender/requests/007-bakery.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 5,176 | see Pieces |
| Kind | landmark | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `bakery_shop` | 5,176 | 9, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `bakery_shop` | 5,176 | 6,000 | -9, -4.24, 0 | 9.24, 4, 14.15 | 0.24 | 0.43 | -0.20 to +0.15 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 40% |
| Clay | `#C9AE9C` | 20% |
| Clay Dark | `#AD9180` | 12% |
| Cream | `#E9DDC6` | 10% |
| Teal | `#A3BDBA` | 4% |
| Cream Dark | `#CFC0A3` | 3% |
| Clay Light | `#DBC4B4` | 2% |
| Teal Light | `#BCD1CE` | 2% |
| Teal Dark | `#86A19E` | 2% |
| Stone | `#A3A6AB` | 1% |
| Skin Tan | `#B07A58` | 1% |
| Hair Blonde | `#D0A552` | 1% |
| Stone Light | `#AEB1B6` | 1% |
| Hair Blonde Light | `#E0BC72` | 0% |
| Stone Dark | `#8E9197` | 0% |
| Skin Tan Light | `#C58F6D` | 0% |
| Skin Tan Dark | `#946347` | 0% |

## Files

- `bakery_shop.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Hair Blonde is not among the colors in the request: Cream Light and Cream, with a striped awning in Clay and Cream Light, and Teal shutters
- Skin Tan is not among the colors in the request: Cream Light and Cream, with a striped awning in Clay and Cream Light, and Teal shutters
- Stone is not among the colors in the request: Cream Light and Cream, with a striped awning in Clay and Cream Light, and Teal shutters

## Notes

- The front (−Y) belongs to the north and its own left (+X) to the west. The back and its own right side are plain and stand against the walls.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
