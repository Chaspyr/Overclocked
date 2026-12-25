# nets_cover

**Result:** all automatic checks passed

**Request:** `Blender/requests/012-nets-steps.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 4,994 | see Pieces |
| Kind | medium prop | |
| Origin | custom | |
| Build rounds | 7 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `nets_cover` | 4,994 | 4, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `nets_cover` | 4,994 | 5,000 | -4, -4, 0 | 4, 4, 8.14 | 0.14 | 0.48 | -0.00 to +0.14 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Mist Light | `#DADFE3` | 29% |
| Cream Light | `#F5EDDC` | 12% |
| Mist Dark | `#A6ADB5` | 10% |
| Stone | `#A3A6AB` | 10% |
| Teal Dark | `#86A19E` | 10% |
| Sage Dark | `#98A389` | 5% |
| Mist | `#C3C9CF` | 5% |
| Teal Light | `#BCD1CE` | 5% |
| Cream Dark | `#CFC0A3` | 4% |
| Cream | `#E9DDC6` | 3% |
| Teal | `#A3BDBA` | 3% |
| Sage Light | `#C8D1BC` | 3% |
| Sage | `#B4BFA6` | 2% |
| Stone Light | `#AEB1B6` | 0% |

## Files

- `nets_cover.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Stone is not among the colors in the request: mostly Cream Light and light Mist, with cable in Teal and Sage, so it stands out from the Sand walls and floor. Flanges and frame are metal, not wood, because heavy cover stops bullets.

## Notes

- The pictures use a plain wall and floor that are not part of the model, the sun of the game, and the finished agents Surge and Haze.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
