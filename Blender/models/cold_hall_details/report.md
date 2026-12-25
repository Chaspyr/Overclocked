# cold_hall_details

**Result:** all automatic checks passed

**Request:** `Blender/models/cold_hall_area/pieces.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 1,616 | see Pieces |
| Kind | small prop | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `cold_hall_details_letter_b` | 130 | 2.4, 0, 0 |  |
| `cold_hall_details_beam` | 496 | 33.8, 0, 0 |  |
| `cold_hall_details_beam_high` | 496 | 87.8, 0, 0 |  |
| `cold_hall_details_snowman` | 494 | 118.2, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `cold_hall_details_letter_b` | 130 | 500 | -2, -0.25, 0 | 2.1, 0, 6 | 0.00 |  |  |
| `cold_hall_details_beam` | 496 | 500 | -25, -0.5, 0 | 25, 0.5, 2.46 | 0.00 |  |  |
| `cold_hall_details_beam_high` | 496 | 500 | -25, -0.5, 0 | 25, 0.5, 3.99 | 0.00 |  |  |
| `cold_hall_details_snowman` | 494 | 500 | -1.37, -0.89, 0 | 1.37, 0.68, 2.44 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Mist Light | `#DADFE3` | 50% |
| Mist | `#C3C9CF` | 32% |
| Teal | `#A3BDBA` | 6% |
| Ink | `#262B40` | 6% |
| Teal Dark | `#86A19E` | 2% |
| Mist Dark | `#A6ADB5` | 1% |
| Cream Light | `#F5EDDC` | 1% |
| Teal Light | `#BCD1CE` | 1% |
| Stone | `#A3A6AB` | 0% |
| Gunmetal | `#555B6A` | 0% |
| Stone Light | `#AEB1B6` | 0% |
| Leather | `#54403A` | 0% |
| Hair Blonde | `#D0A552` | 0% |

## Files

- `cold_hall_details.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- letter_b: the outline of the block version, made as harbor_details_letter_a. Its back is flat at the front of the wall.
- beam and beam_high: only the two base plates touch the ground, for x from 24.05 to 25 on both sides. beam ends at 2.46 and at 2.40 between its feet. The underside of beam_high is at 2.63 or higher between its feet, so a crossing leaves 0.23 free.
- snowman: the fan stands at -X and shows its front to -Y and +X, so without rotation it is made for players north and west of it. Place it as close to the edge of the roof as the flat top allows, because the edge hides its foot from below.
- The Teal walls and the Cream Light block in the pictures are not part of the model.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
