# vector

**Result:** all automatic checks passed

**Request:** `Blender/requests/001-style-test.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.39 × 3.20 × 0.85 | 0.4 × 3.2 × 0.85 |
| Triangles | 1,772 | at most 5,000 |
| Kind | weapon | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `vector_body` | 1,400 | 0, 0, 0 |  |
| `vector_magazine` | 264 | 0, -0.485, 0.225 | slides (0, 0, -0.45) |
| `vector_bolt` | 108 | 0, -0.3015, 0.3075 | slides (0, 0.28, 0) |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Graphite | `#3B4152` | 45% |
| Ink | `#262B40` | 40% |
| Gunmetal | `#555B6A` | 13% |
| Gunmetal Light | `#6B7180` | 2% |

## Files

- `vector.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_moving.png`

## Warnings

- vector_body near (0.00, -1.14, 0.29): only 0.031 studs thick, which may look spindly
- vector_body near (0.13, 0.10, 0.19): only 0.031 studs thick, which may look spindly
- vector_body near (-0.13, -0.25, 0.19): only 0.050 studs thick, which may look spindly
- vector_body near (0.00, 0.92, 0.17): only 0.035 studs thick, which may look spindly
- vector_body near (0.00, -0.22, 0.24): only 0.027 studs thick, which may look spindly
- vector_body near (0.00, -2.12, 0.29): only 0.031 studs thick, which may look spindly
- vector_body near (0.00, -0.51, 0.31): only 0.024 studs thick, which may look spindly
- vector_magazine near (0.05, -0.49, 0.19): only 0.050 studs thick, which may look spindly
- vector_magazine near (-0.05, -0.49, 0.19): only 0.050 studs thick, which may look spindly
- vector_magazine near (0.00, -0.48, 0.21): only 0.049 studs thick, which may look spindly
- vector_bolt near (0.13, -0.16, 0.31): only 0.036 studs thick, which may look spindly
- 1,772 triangles, the target for a weapon is 2,500 to 5,000

## Notes

- The flat strip for the holographic sight has its center at (0, -0.22, 0.465) and is 0.20 wide and 0.71 long. Nothing on the weapon is higher.
- The magazine slides 0.45 straight down (-Z), from its origin at (0, -0.485, 0.225).
- The bolt slides 0.28 straight back (+Y), from its origin at (0, -0.3015, 0.3075).
- The left hand holds the handguard around (0, -0.95, 0.29), where it is 0.25 wide and 0.25 high. It has that full size from y = -0.79 to y = -1.28.
- 1,772 triangles is under the 2,500 of the target. The request allows fewer when the shapes don't need more.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
