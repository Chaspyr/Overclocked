# bakery_rest

**Result:** all automatic checks passed

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 60.00 × 108.00 × 24.00 | 60 × 108 × 24 |
| Triangles | 204 | at most 300 |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 1 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `bakery_rest` | 204 | 0, 0, 0 |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Clay | `#C9AE9C` | 97% |
| Stone | `#A3A6AB` | 2% |
| Mist Dark | `#A6ADB5` | 0% |
| Cream | `#E9DDC6` | 0% |

## Files

- `bakery_rest.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`

## Warnings

- 204 triangles, the target for a building piece is 300 to 2,500
- The origin lies outside the model
- No request file given, so size, triangles and colors are only checked against the script

## Notes

- Plain on purpose. The roofs lie behind the finished roof edges, and the few walls in it are only seen from other areas.
- Its origin is the middle of the map at street height, so its place is 0, 0, 0 without rotation, like the meshes of `boardwalk_blocks`.
- It is made from `Docs/maps/boardwalk.json`: the buildings of `boardwalk_blocks_bakery` minus the row of 1 stud where the finished walls stand. Below those walls it is solid ground up to street height. When the plan changes, run the script again.
- The small block between the two crates closes the slit between their rounded edges, so nobody can look through cover that stops bullets.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
