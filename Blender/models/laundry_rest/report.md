# laundry_rest

**Result:** all automatic checks passed

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 114.00 × 148.00 × 24.00 | 114 × 148 × 24 |
| Triangles | 448 | at most 1,500 |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 1 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `laundry_rest` | 448 | 0, 0, 0 |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Sage | `#B4BFA6` | 58% |
| Clay | `#C9AE9C` | 41% |
| Stone | `#A3A6AB` | 1% |
| Mist | `#C3C9CF` | 0% |

## Files

- `laundry_rest.glb`: opened again in an empty scene, the same as the original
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
- It is made from `Docs/maps/boardwalk.json`: the buildings of `boardwalk_blocks_laundry` and `boardwalk_blocks_alley` in one shape, minus the row of 1 stud where the finished walls stand. When the plan changes, run the script again.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
