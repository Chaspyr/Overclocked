# laundry_line

**Result:** all automatic checks passed

**Request:** `Blender/requests/013-laundry-alley.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 5,728 | see Pieces |
| Kind | landmark | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `laundry_line` | 5,728 | 0, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `laundry_line` | 5,728 | 6,000 | -12.6, -13.42, 0 | 12.59, 13.1, 14.17 | 0.00 |  |  |

## Rules for the line

- Top: 14.17, so 30.17 above the street
- Lowest point of everything that isn't a post: 3.46, so 19.46 above the street
- Edges above the yard, where x < 5 and y > -8.3: 0
- Washing on line A-B begins at x -7.98, so 3.42 from the middle of the foot of post A
- Post A, its foot and its whole pole, the only things below 2.2 there: x -12.60 to -10.20, y -13.20 to -10.80
- Post B, its foot and its whole pole, the only things below 2.2 there: x 8.80 to 11.20, y -13.20 to -10.80
- Post C, its foot and its whole pole, the only things below 2.2 there: x 10.10 to 12.50, y 10.70 to 13.10

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 17% |
| Teal | `#A3BDBA` | 15% |
| Clay Dark | `#AD9180` | 13% |
| Teal Dark | `#86A19E` | 8% |
| Clay | `#C9AE9C` | 8% |
| Sand | `#D9C4A0` | 7% |
| Sand Dark | `#BDA682` | 6% |
| Stone Dark | `#8E9197` | 6% |
| Stone | `#A3A6AB` | 5% |
| Gunmetal Light | `#6B7180` | 3% |
| Cream | `#E9DDC6` | 2% |
| Teal Light | `#BCD1CE` | 2% |
| Clay Light | `#DBC4B4` | 2% |
| Mist Light | `#DADFE3` | 2% |
| Stone Light | `#AEB1B6` | 2% |
| Cream Dark | `#CFC0A3` | 1% |

## Files

- `laundry_line.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Gunmetal is not among the colors in the request: the ribbon in stripes of Teal Dark, Cream Light, Clay and Stone Dark. The washing in Cream Light, Sand, Clay Light, Mist and Teal. **No pink, red, purple or blue** as in the block version, and no dark green, because red is the enemy, blue is an ally, and purple and dark green are Haze's clothes.

## Notes

- Mist Light is only on the socks. In the washing and at the posts nothing moves, and nothing glows.

## Known problems

- From the east end of the street (17, 0.7) players look up at 75 degrees. The washing looks low and wide there, so the ribbon, the socks and the pegs have to say what it is.
- From both places at the Ferry the roof hides most of line B-C, and what is left of it is seen along its length. Line A-B does the work there.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
