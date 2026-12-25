# quay_cover

**Result:** all automatic checks passed

**Request:** `Blender/requests/011-quay.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 5,380 | see Pieces |
| Kind | medium prop | |
| Origin | custom | |
| Build rounds | 6 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `quay_cover_fish_stall` | 3,968 | 3, 0, 0 |  |
| `quay_cover_bollard_crates` | 1,412 | 12, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `quay_cover_fish_stall` | 3,968 | 5,000 | -3.04, -4.1, 0 | 3.15, 4.01, 8.17 | 0.17 | 0.48 | -0.00 to +0.17 |
| `quay_cover_bollard_crates` | 1,412 | 1,500 | -2, -2, 0 | 2, 2, 4 | 0.00 | 0.48 | -0.09 to +0.00 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream | `#E9DDC6` | 24% |
| Cream Light | `#F5EDDC` | 24% |
| Mist Light | `#DADFE3` | 18% |
| Mist Dark | `#A6ADB5` | 8% |
| Sage | `#B4BFA6` | 6% |
| Mist | `#C3C9CF` | 6% |
| Sage Dark | `#98A389` | 5% |
| Teal | `#A3BDBA` | 3% |
| Stone | `#A3A6AB` | 2% |
| Teal Dark | `#86A19E` | 2% |
| Sage Light | `#C8D1BC` | 1% |
| Teal Light | `#BCD1CE` | 0% |
| Gunmetal | `#555B6A` | 0% |
| Stone Light | `#AEB1B6` | 0% |
| Stone Dark | `#8E9197` | 0% |
| Gunmetal Light | `#6B7180` | 0% |

## Files

- `quay_cover.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Teal is not among the colors in the request: the stall mostly Cream Light, with an awning in Sage and Cream Light. The crates mostly light Mist, so they stand out from the Sand wall in the shade.
- Stone is not among the colors in the request: the stall mostly Cream Light, with an awning in Sage and Cream Light. The crates mostly light Mist, so they stand out from the Sand wall in the shade.
- Gunmetal is not among the colors in the request: the stall mostly Cream Light, with an awning in Sage and Cream Light. The crates mostly light Mist, so they stand out from the Sand wall in the shade.

## Notes

- The pictures use a plain wall, floor and railing that are not part of the model, and the sun of the game.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
