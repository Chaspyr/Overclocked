# alley_doors

**Result:** all automatic checks passed

**Request:** `Blender/requests/013-laundry-alley.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 4,860 | see Pieces |
| Kind | landmark | |
| Origin | custom | |
| Build rounds | 6 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `alley_doors` | 4,860 | 0, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `alley_doors` | 4,860 | 6,000 | -4.06, -3.48, 0 | 4.07, 4.12, 17.01 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Stone | `#A3A6AB` | 20% |
| Teal | `#A3BDBA` | 17% |
| Ink | `#262B40` | 16% |
| Stone Dark | `#8E9197` | 10% |
| Mist Dark | `#A6ADB5` | 8% |
| Mist | `#C3C9CF` | 6% |
| Cream | `#E9DDC6` | 6% |
| Mist Light | `#DADFE3` | 5% |
| Cream Light | `#F5EDDC` | 5% |
| Teal Light | `#BCD1CE` | 3% |
| Stone Light | `#AEB1B6` | 3% |
| Graphite | `#3B4152` | 1% |

## Files

- `alley_doors.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- 17% of the surface has a player color. Scenery may use those only on small parts
- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Stone is not among the colors in the request: rings in Cream Light and Mist, cases in Mist Dark or Teal, glass in Ink. No dark green. The glass is not see-through and doesn't glow.
- Graphite is not among the colors in the request: rings in Cream Light and Mist, cases in Mist Dark or Teal, glass in Ink. No dark green. The glass is not see-through and doesn't glow.

## Notes

- The black pictures use the buildings of Docs/maps/boardwalk.json, 16 high. They hide more than the table in pieces.md says at two places in the yard: at the middle of the piece about 13.4 instead of 1 from (16, 64), and 11.5 instead of 2 from (-12, 40). The other four places match the table.

## Known problems

- From the southern Alley (-16, 26) the outline is at its weakest: the door that stands ajar lies in front of the open drum, so in black there is no sky between those two. The handles, the hinge and the notch below still show, and in color it is clear.
- From the southwest of the yard (16, 64) the roof in between hides everything below about 13.4, so only the top door with its handle shows.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
