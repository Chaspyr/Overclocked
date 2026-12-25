# bakery_cover

**Result:** all automatic checks passed

**Request:** `Blender/requests/007-bakery.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 12,896 | see Pieces |
| Kind | medium prop | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `bakery_cover_bread_van` | 4,210 | 6, 0, 0 |  |
| `bakery_cover_flour_silo` | 2,322 | 20, 0, 0 |  |
| `bakery_cover_bread_racks` | 3,972 | 31, 0, 0 |  |
| `bakery_cover_flour_sacks` | 1,480 | 41, 0, 0 |  |
| `bakery_cover_crate_half` | 912 | 49, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `bakery_cover_bread_van` | 4,210 | 5,000 | -6.22, -3.23, 0 | 6.22, 3.19, 8.23 | 0.23 | 0.40 | -0.00 to +0.23 |
| `bakery_cover_flour_silo` | 2,322 | 4,000 | -4.18, -4.22, 0 | 4.24, 4.18, 14.23 | 0.24 | 0.50 | -0.00 to +0.23 |
| `bakery_cover_bread_racks` | 3,972 | 4,000 | -3.19, -5, 0 | 3.19, 5.23, 8.08 | 0.23 | 0.46 | -0.00 to +0.08 |
| `bakery_cover_flour_sacks` | 1,480 | 1,500 | -3.14, -2.19, 0 | 3.14, 2.19, 4.07 | 0.19 | 0.29 | -0.06 to +0.07 |
| `bakery_cover_crate_half` | 912 | 1,000 | -1.11, -2.04, 0 | 1, 2.04, 4 | 0.11 | 0.22 | -0.09 to +0.00 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 27% |
| Cream | `#E9DDC6` | 21% |
| Clay | `#C9AE9C` | 17% |
| Cream Dark | `#CFC0A3` | 6% |
| Teal | `#A3BDBA` | 5% |
| Stone | `#A3A6AB` | 5% |
| Sand Light | `#EADBBE` | 4% |
| Clay Light | `#DBC4B4` | 3% |
| Sand Dark | `#BDA682` | 2% |
| Hair Blonde | `#D0A552` | 2% |
| Teal Light | `#BCD1CE` | 1% |
| Sand | `#D9C4A0` | 1% |
| Mist | `#C3C9CF` | 1% |
| Stone Dark | `#8E9197` | 1% |
| Teal Dark | `#86A19E` | 1% |
| Skin Tan | `#B07A58` | 1% |
| Mist Dark | `#A6ADB5` | 1% |
| Stone Light | `#AEB1B6` | 1% |
| Hair Blonde Dark | `#AD853B` | 0% |
| Hair Blonde Light | `#E0BC72` | 0% |
| Clay Dark | `#AD9180` | 0% |
| Mist Light | `#DADFE3` | 0% |

## Files

- `bakery_cover.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Teal is not among the colors in the request: high cover mostly Cream Light, low cover mostly light Mist or Sand Light, as tested on the map. Bread in Hair Blonde and Skin Tan tones, never orange.
- Clay is not among the colors in the request: high cover mostly Cream Light, low cover mostly light Mist or Sand Light, as tested on the map. Bread in Hair Blonde and Skin Tan tones, never orange.
- Stone is not among the colors in the request: high cover mostly Cream Light, low cover mostly light Mist or Sand Light, as tested on the map. Bread in Hair Blonde and Skin Tan tones, never orange.

## Notes

- The ladder of the silo begins at 6.8 studs, so nobody expects to climb it from the street.
- The racks have bread below 3 and above 6 studs. Between them are closed, light drawers, because heads appear there.
- crate_half touches the existing crate with its +X side. Its body is up to 0.12 fuller than that of crate, so it fills its box.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
