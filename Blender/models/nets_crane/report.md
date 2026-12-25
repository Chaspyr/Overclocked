# nets_crane

**Result:** all automatic checks passed

**Request:** `Blender/requests/012-nets-steps.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 3,592 | see Pieces |
| Kind | landmark | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `nets_crane` | 3,592 | 0, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `nets_crane` | 3,592 | 6,000 | -7.53, -9.5, 0 | 7.93, 9.37, 16.8 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Sage Dark | `#98A389` | 37% |
| Stone | `#A3A6AB` | 17% |
| Clay Dark | `#AD9180` | 14% |
| Cream Light | `#F5EDDC` | 12% |
| Sage | `#B4BFA6` | 8% |
| Gunmetal | `#555B6A` | 7% |
| Stone Light | `#AEB1B6` | 4% |
| Clay | `#C9AE9C` | 2% |
| Cream | `#E9DDC6` | 1% |

## Files

- `nets_crane.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand

## Notes

- The boom points to (0.6, -0.8) and the axis of the spool runs along it, so Nets sees the core between the flanges and the Quay sees a flange with the net on it.
- In the black pictures the roof edge from the middle of the Quay hides everything below 12 at the mast. That height is an estimate: pieces.md only gives the 9 at the tip.

## Known problems

- From the middle of the Quay (4, -47) the roof edge hides the house, and the spool overlaps the boom. What is left is a slanting boom with its stay, the hook and the upper half of the spool. It is the weakest of the six outlines.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
