# ferry_plug

**Result:** all automatic checks passed

**Request:** `Blender/requests/014-ferry-post-office.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 4,080 | see Pieces |
| Kind | landmark | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `ferry_plug` | 4,080 | 0, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `ferry_plug` | 4,080 | 7,000 | -9.52, -2.32, 0 | 10.22, 6.92, 15.74 | 0.00 |  |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream Light | `#F5EDDC` | 39% |
| Graphite | `#3B4152` | 13% |
| Gunmetal | `#555B6A` | 11% |
| Teal | `#A3BDBA` | 7% |
| Teal Dark | `#86A19E` | 7% |
| Ink | `#262B40` | 6% |
| Mist | `#C3C9CF` | 5% |
| Mist Dark | `#A6ADB5` | 4% |
| Cream | `#E9DDC6` | 4% |
| Cream Dark | `#CFC0A3` | 2% |
| Gunmetal Light | `#6B7180` | 1% |
| Teal Light | `#BCD1CE` | 1% |
| Mist Light | `#DADFE3` | 0% |

## Files

- `ferry_plug.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_examples.png`
- `preview_5_details.png`

## Warnings

- 32% of the surface has a player color. Scenery may use those only on small parts
- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand

## Notes

- The bow points to (0.99, 0.14), so 8 degrees toward the start of the attackers. The two square holes are in the top and in the underside of the metal end, because players look up at it.
- The pictures use the buildings of Docs/maps/boardwalk.json, 16 high, without the ridges that stand on them.

## Known problems

- From Steps near the square (20, -49) and the southern square (20, -58) the building in between leaves only the last part of the metal end. In color the two square holes in its underside show from Steps, in black it is only a square block. A few studs further west in the same street (24, -50) the metal end and the thick part both show, and it is clearly a plug.
- From Laundry the ship points away. In black there is a wide body with a funnel and a cable that arches out of it, but no metal end. Turned by 24 to 30 degrees a corner of it shows there, but then the attackers lose most of the thick part and the cable, so the start won.
- From the start of the attackers one of the two square holes in the underside shows, the other lies behind the roof edge.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
