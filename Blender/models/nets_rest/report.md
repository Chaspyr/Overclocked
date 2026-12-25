# nets_rest

**Result:** all automatic checks passed

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 136.00 × 93.00 × 24.00 | 136 × 93 × 24 |
| Triangles | 502 | at most 1,500 |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 1 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `nets_rest` | 502 | 0, 0, 0 |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Sand | `#D9C4A0` | 40% |
| Clay | `#C9AE9C` | 31% |
| Cream | `#E9DDC6` | 26% |
| Stone | `#A3A6AB` | 2% |
| Mist | `#C3C9CF` | 0% |

## Files

- `nets_rest.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`

## Warnings

- The origin lies outside the model
- No request file given, so size, triangles and colors are only checked against the script

## Notes

- Plain on purpose. The roofs lie behind the finished roof edges, and the few walls in it are only seen from other areas or over the water.
- Its origin is the middle of the map at street height, so its place is 0, 0, 0 without rotation, like the meshes of `boardwalk_blocks`.
- It is made from `Docs/maps/boardwalk.json`: the buildings of `boardwalk_blocks_nets` and `boardwalk_blocks_steps` in one shape, minus the row of 1 stud where the finished walls stand. When the plan changes, run the script again.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
