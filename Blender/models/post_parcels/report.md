# post_parcels

**Result:** all automatic checks passed

**Request:** `Blender/requests/014-ferry-post-office.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 2,952 | see Pieces |
| Kind | landmark | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `post_parcels` | 2,952 | 0, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `post_parcels` | 2,952 | 5,000 | -7.52, -6.81, 0 | 8.23, 6.52, 22.2 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Clay Dark | `#AD9180` | 28% |
| Cream Light | `#F5EDDC` | 21% |
| Sand Dark | `#BDA682` | 16% |
| Clay | `#C9AE9C` | 11% |
| Cream Dark | `#CFC0A3` | 8% |
| Sand | `#D9C4A0` | 8% |
| Teal | `#A3BDBA` | 3% |
| Gunmetal | `#555B6A` | 2% |
| Teal Dark | `#86A19E` | 1% |
| Stone Dark | `#8E9197` | 1% |
| Cream | `#E9DDC6` | 1% |
| Clay Light | `#DBC4B4` | 1% |
| Gunmetal Light | `#6B7180` | 0% |

## Files

- `post_parcels.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Stone is not among the colors in the request: parcels in Sand Dark, Clay Dark and Clay, with Cream Light tape and Teal stamps. The strong brown of the block version is too heavy for something this large. The antenna in Gunmetal. No light on its tip, and nothing red.

## Notes

- Middle of each parcel's underside: the lowest at (0, 0, 0), the middle one at (0.51, -0.32, 6.22), the top one at (-1.24, 0.31, 10.42). The top of the highest parcel lies at 14.2 in its middle.
- The top of every parcel slopes 3 to 6 degrees, so the next one lies flat on it and leans. Only the tape and the string, 0.14 and 0.26 thick, sink into the parcel above or below.
- The black pictures use the buildings and the cover of Docs/maps/boardwalk.json. The windmill tower counts there as a full block of 8 x 8 studs and 30 high, so the picture from Steps may hide more than the finished windmill does. That was not compared.

## Known problems

- From the southeast of the yard (-24, 14) the top parcel and the bow hide most of the antenna: only its highest crossbar shows above the bow. Parcels and bow are clear there.
- From the start of the defenders (0, -18) players look up at about 50 degrees, so the three crossbars lie close together and slant.
- Through B3 (-92, 0) only the upper part of the antenna shows, and from Steps (-12, 116) only the bow with a corner of the top parcel: buildings hide the rest.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
