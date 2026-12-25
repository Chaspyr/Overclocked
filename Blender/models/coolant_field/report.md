# coolant_field

**Result:** all automatic checks passed

**Request:** `Blender/requests/006-coolant-strobe.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 9.55 × 2.40 × 0.20 | 9.55195 × 2.4 × 0.2 |
| Triangles | 176 | at most 200 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `coolant_field_plate_a` | 60 | -3.2, 0, 0.075 |  |
| `coolant_field_plate_b` | 60 | 0, 0, 0.075 |  |
| `coolant_field_edge` | 56 | 3.4, 0, 0.1 |  |

## Pieces of the field

Measured on the exported file, opened again. Sizes are X × Y × Z.

| | Measured | Request |
|---|---|---|
| `plate_a`, size | 2.7713 × 2.4000 × 0.1500 | 2.7713 × 2.4000 × 0.1500 |
| `plate_a`, triangles | 60 | at most 60 |
| `plate_b`, size | 2.7713 × 2.4000 × 0.1500 | 2.7713 × 2.4000 × 0.1500 |
| `plate_b`, triangles | 60 | at most 60 |
| `edge`, size | 3.1326 × 0.5984 × 0.2000 | 3.1326 × 0.5984 × 0.2000 |
| `edge`, triangles | 56 | at most 80 |
| Outer corners of the border, smallest and largest radius | 12.0000 and 12.0000 | 12 |
| Inner corners of the border, smallest radius | 11.5000 | 11.5 |
| From the middle of the circle to the origin of an edge piece | 11.7008 |  |
| Largest gap between corners that meet, 24 pieces in a circle | 0.00001 | at most 0.001 |
| Largest overlap of two neighbors | 0.00000 | at most 0.001 |
| Plates that fit inside the border whole | 61 |  |
| Plates with their center inside the border | 85, which reach to 12.77 studs from the middle |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Slowing Field | `#35C4FF` | 83% |
| Cream Light | `#F5EDDC` | 17% |

## Files

- `coolant_field.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- Could not read size from the request. Compare it by hand
- Could not read max_triangles from the request. Compare it by hand

## Known problems

- The facets show as slight differences in shade, because the plates are only 0.15 high. How clear they are in the game depends on the light in Studio.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
