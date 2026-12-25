# cold_hall_machine

**Result:** all automatic checks passed

**Request:** `Blender/requests/010-cold-hall.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 11,314 | see Pieces |
| Kind | landmark | |
| Origin | custom | |
| Build rounds | 9 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `cold_hall_machine_machine` | 7,478 | 0, 0, 0 |  |
| `cold_hall_machine_cone` | 3,836 | 0, 0, 14 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `cold_hall_machine_machine` | 7,478 | 7,500 | -5.24, -6.22, 0 | 5.2, 6.25, 14.2 | 0.25 | 0.42 | -0.00 to +0.20 |
| `cold_hall_machine_cone` | 3,836 | 4,500 | -4.95, -4.95, 0 | 4.95, 4.95, 19.63 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 19% |
| Mist Light | `#DADFE3` | 16% |
| Stone | `#A3A6AB` | 11% |
| Teal Dark | `#86A19E` | 10% |
| Mist | `#C3C9CF` | 9% |
| Hair Blonde | `#D0A552` | 8% |
| Stone Dark | `#8E9197` | 6% |
| Hair Blonde Dark | `#AD853B` | 6% |
| Gunmetal | `#555B6A` | 3% |
| Stone Light | `#AEB1B6` | 3% |
| Teal | `#A3BDBA` | 2% |
| Clay | `#C9AE9C` | 2% |
| Cream | `#E9DDC6` | 2% |
| Skin Tan Dark | `#946347` | 1% |
| Cream Dark | `#CFC0A3` | 1% |
| Mist Dark | `#A6ADB5` | 1% |
| Teal Light | `#BCD1CE` | 0% |
| Hair Blonde Light | `#E0BC72` | 0% |
| Clay Light | `#DBC4B4` | 0% |
| Gunmetal Light | `#6B7180` | 0% |

## Files

- `cold_hall_machine.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_pieces.png`
- `preview_5_examples.png`
- `preview_6_details.png`

## Warnings

- 18% of the surface has a player color. Scenery may use those only on small parts
- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- The cone and its collar have eight sides on purpose, turned so that corners stand at the left and right edge as seen from B1, B2 and B3. A round rim turned into a ball in the outline from below. The last sheet of examples shows those outlines.
- The two meshes stand on each other: `cold_hall_machine_cone` has its origin in the middle of its underside, 14 studs above that of `cold_hall_machine_machine`.
- The sides, without rotation: -Y (north) the ice hatch, +X (west) the compressor, +Y (south) the cooling coil, -X (east) the two fans, which stand still.
- The scoops are Cream Light, Cream Dark and Skin Tan Dark. Clay Light, named in the request, looked pink next to the waffle, and plain Skin Tan looked orange. Each color is one word in `scoops` in the script.

## Known problems

- From the openings B1, B2 and B3 players look up at the rim at more than 30 degrees. The black outline has the V, two corners at the rim and separate balls, but the near side of the rim hides the foot of the scoops, and the ribs make small dents in the sides of the V. B1 is the weakest of the three: there the blade wafer partly runs into the highest scoop.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
