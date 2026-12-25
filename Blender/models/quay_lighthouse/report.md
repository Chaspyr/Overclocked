# quay_lighthouse

**Result:** all automatic checks passed

**Request:** `Blender/requests/011-quay.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 2,444 | see Pieces |
| Kind | landmark | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `quay_lighthouse` | 2,444 | 0, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `quay_lighthouse` | 2,444 | 8,000 | -5.45, -5.4, 0 | 4.81, 3.65, 18.84 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 28% |
| Teal Dark | `#86A19E` | 28% |
| Stone | `#A3A6AB` | 20% |
| Teal | `#A3BDBA` | 12% |
| Gunmetal | `#555B6A` | 5% |
| Cream | `#E9DDC6` | 3% |
| Stone Light | `#AEB1B6` | 2% |
| Hair Blonde | `#D0A552` | 1% |
| Hair Blonde Dark | `#AD853B` | 0% |
| Gunmetal Light | `#6B7180` | 0% |

## Files

- `quay_lighthouse.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand

## Notes

- The two prongs stand on a line that is turned -22 degrees from the X axis, not the -30 of `pieces.md`: with the later list of eye points they are the furthest apart that way.

## Known problems

- From the middle of the Quay (19.5, 10) players look up at more than 45 degrees. The two prongs stay apart, but the body hides the lower half of both, and the gallery and the body run into one slanted shape. It is the weakest of the seven outlines.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
