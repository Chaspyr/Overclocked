# start_cover

**Result:** all automatic checks passed

**Request:** `Blender/requests/014-ferry-post-office.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 10,478 | see Pieces |
| Kind | medium prop | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `start_cover_ticket_booth` | 3,870 | 7, 0, 0 |  |
| `start_cover_sorting_kiosk` | 6,608 | 30, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `start_cover_ticket_booth` | 3,870 | 5,000 | -7, -7, 0 | 7, 7, 10.2 | 0.20 | 0.20 | -0.00 to +0.20 |
| `start_cover_sorting_kiosk` | 6,608 | 7,000 | -12, -11.5, 0 | 12, 11.5, 12.1 | 0.10 | 0.20 | -0.00 to +0.10 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 48% |
| Cream | `#E9DDC6` | 15% |
| Mist | `#C3C9CF` | 13% |
| Mist Light | `#DADFE3` | 12% |
| Cream Dark | `#CFC0A3` | 4% |
| Teal | `#A3BDBA` | 2% |
| Stone | `#A3A6AB` | 2% |
| Clay | `#C9AE9C` | 1% |
| Graphite | `#3B4152` | 1% |
| Stone Light | `#AEB1B6` | 1% |
| Teal Light | `#BCD1CE` | 1% |
| Teal Dark | `#86A19E` | 1% |
| Clay Light | `#DBC4B4` | 0% |
| Clay Dark | `#AD9180` | 0% |
| Stone Dark | `#8E9197` | 0% |

## Files

- `start_cover.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Stone is not among the colors in the request: mostly Cream Light, so both stand out from the Mist walls, with Teal, Clay and Mist for trim
- Graphite is not among the colors in the request: mostly Cream Light, so both stand out from the Mist walls, with Teal, Clay and Mist for trim

## Notes

- The booth: its front (-Y) has the ticket and the bell, +X three portholes, +Y the anchor, and -X the life ring.
- The kiosk: its front (-Y) has the parcel doors and the open envelope, +X the parcel, +Y the closed envelope, and -X the stamp.
- The pictures use plain walls, a floor and rough parcels that are not part of the model, the sun of the game, and the finished agents Surge and Haze.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
