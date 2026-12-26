# mute_field

**Result:** all automatic checks passed

**Request:** `Blender/requests/023-loop-banner-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 9.55 × 2.40 × 0.20 | 9.55195 × 2.4 × 0.2 |
| Triangles | 256 | at most 260 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `mute_field_plate_a` | 80 | -3.2, 0, 0.075 |  |
| `mute_field_plate_b` | 80 | 0, 0, 0.075 |  |
| `mute_field_edge` | 96 | 3.4, 0, 0.1 |  |

## Pieces of the field

Measured on the exported file, opened again. Sizes are X × Y × Z.

| | Measured | Request |
|---|---|---|
| `plate_a`, size | 2.7713 × 2.4000 × 0.1500 | 2.7713 × 2.4000 × 0.1500 |
| `plate_a`, triangles | 80 | at most 80 |
| `plate_b`, size | 2.7713 × 2.4000 × 0.1500 | 2.7713 × 2.4000 × 0.1500 |
| `plate_b`, triangles | 80 | at most 80 |
| `edge`, size | 3.1326 × 0.5984 × 0.2000 | 3.1326 × 0.5984 × 0.2000 |
| `edge`, triangles | 96 | at most 100 |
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
| Graphite | `#3B4152` | 81% |
| Banner | `#CC70F2` | 14% |
| Gunmetal | `#555B6A` | 2% |
| Banner Dark | `#A24FC8` | 2% |
| Ink | `#262B40` | 1% |

## Files

- `mute_field.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- Could not read size from the request. Compare it by hand
- Could not read max_triangles from the request. Compare it by hand
- Ink is not among the colors in the request: unlike the ice, these come from the palette. The plates are Graphite, with stitches in a tone that is only a little different. The edge is in the accent with darker stitches. The game makes some plates a little lighter or darker itself.
- Gunmetal is not among the colors in the request: unlike the ice, these come from the palette. The plates are Graphite, with stitches in a tone that is only a little different. The edge is in the accent with darker stitches. The game makes some plates a little lighter or darker itself.

## Notes

- The plates of felt are 0.104 high, the patch on plate B 0.130, and only the stitches reach 0.15.
- The stitches of the border lie 3.75 degrees from the middle of each piece, so all 48 are 7.5 degrees apart around the whole circle.

## Known problems

- The rounded edge of the plates shows only as a slight difference in shade, because Graphite has no lighter tone and the plates are only 0.15 high. From further away the stitches say that it is cloth, not the edge.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
