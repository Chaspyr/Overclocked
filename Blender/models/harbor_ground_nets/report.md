# harbor_ground_nets

**Result:** all automatic checks passed

**Request:** `Blender/models/nets_area/pieces.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 2,384 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_ground_nets_yard_a` | 168 | 5, 0, 0 |  |
| `harbor_ground_nets_yard_b` | 532 | 19, 0, 0 |  |
| `harbor_ground_nets_border_19` | 176 | 37.5, 0, 0 |  |
| `harbor_ground_nets_gate_4` | 124 | 56, 0, 0 |  |
| `harbor_ground_nets_steps_a` | 388 | 71, 0, 0 |  |
| `harbor_ground_nets_steps_turn` | 676 | 87, 0, 0 |  |
| `harbor_ground_nets_steps_6` | 320 | 103, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_ground_nets_yard_a` | 168 | 1,000 | -5, -4.75, -0.5 | 5, 4.75, 0 | 0.00 |  | -0.07 to +0.00 |
| `harbor_ground_nets_yard_b` | 532 | 1,500 | -5, -4.75, -0.5 | 5, 4.75, 0 | 0.00 |  | -0.07 to +0.00 |
| `harbor_ground_nets_border_19` | 176 | 1,000 | -9.5, -1, -0.5 | 9.5, 1, 0 | 0.00 |  | -0.07 to +0.00 |
| `harbor_ground_nets_gate_4` | 124 | 1,000 | -5, -2, -0.5 | 5, 2, 0 | 0.00 |  | -0.07 to +0.00 |
| `harbor_ground_nets_steps_a` | 388 | 1,000 | -6, -5, -0.5 | 6, 5, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_nets_steps_turn` | 676 | 1,000 | -6, -10, -0.5 | 6, 10, 0 | 0.00 |  | -0.09 to +0.00 |
| `harbor_ground_nets_steps_6` | 320 | 1,000 | -6, -3, -0.5 | 6, 3, 0 | 0.00 |  | -0.09 to +0.00 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Stone Dark | `#8E9197` | 31% |
| Cream Dark | `#CFC0A3` | 25% |
| Clay Dark | `#AD9180` | 23% |
| Sand Dark | `#BDA682` | 21% |
| Stone | `#A3A6AB` | 0% |

## Files

- `harbor_ground_nets.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- Best order of the yard, rows from north to south and from west to east (a, b: as built, A, B: turned by 180 degrees): abA, AaA, BAa, aAa, as in nets_area.py. Compared with three other orders. Both yard_b then lie clear of the openings and of the cable spools.
- Street from west to east: yard_a facing east, west, east, west, then gate_4 and border_10 facing west.
- Steps as in nets_area.py: steps_turn, steps_a, steps_a turned in the long part, steps_6 across, and steps_turn turned, steps_a, steps_6 to the square. In two places the joint of steps_6 would meet another: turned by 180 degrees behind the +Y side of steps_a, and right behind a second steps_6.
- The border of steps_turn at -X starts at y = 1 and not at 2: the stud before the outer corner of the wall connects it with the border of steps_6.
- All pieces may be turned by 180 degrees. border_19 looks the same when turned. gate_4 has its joint along the path, so it never looks like a sill.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
