# kernel

**Result:** all automatic checks passed

**Request:** `Blender/requests/003-weapons.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.43 × 1.42 × 0.86 | 0.42 × 1.4 × 0.8, give or take 10% |
| Triangles | 1,918 | at most 3,500 |
| Kind | weapon | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `kernel_body` | 958 | 0, 0, 0 |  |
| `kernel_cylinder` | 660 | 0, -0.51, 0.28 | turns 60° around Y |
| `kernel_crane` | 196 | 0.075, -0.7195, 0.03 | turns 100° around Y |
| `kernel_hammer` | 104 | 0, -0.06, 0.27 | turns -35° around X |

## Points for the game

In Blender coordinates, seen from the grip. Measured on the finished model.

| What | Where | Size |
|---|---|---|
| Grip, at the origin | (0, 0, 0) | 0.18 wide |
| Center of the muzzle opening | (0, -1.24, 0.41) |  |
| Flat strip on top, center | (0, -0.495, 0.58) | 0.1 wide, 0.54 long. Nothing on the weapon is higher |
| Left hand, against the right one | (0.06, -0.08, -0.06) |  |

## Movements

In Blender coordinates. A turn is counterclockwise when the axis points at you, around the origin of the part. Movements with a number happen in that order, and the origin moves along.

| Part | Origin | Movement | Takes along |
|---|---|---|---|
| `kernel_crane` | 0.075, -0.7195, 0.03 | turns 100° around Y (cylinder swings out to the left) | `kernel_cylinder` |
| `kernel_cylinder` | 0, -0.51, 0.28 | turns 60° around Y (one shot further) |  |
| `kernel_hammer` | 0, -0.06, 0.27 | turns -35° around X (hammer turns back) |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Graphite | `#3B4152` | 48% |
| Gunmetal | `#555B6A` | 27% |
| Ink | `#262B40` | 21% |
| Gunmetal Light | `#6B7180` | 4% |

## Files

- `kernel.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_moving.png`
- `preview_6_held.png`

## Warnings

- kernel_body near (0.00, -1.17, 0.41): only 0.040 studs thick, which may look spindly
- kernel_body near (0.00, -0.34, 0.28): only 0.027 studs thick, which may look spindly
- kernel_body near (0.10, -0.12, 0.37): only 0.039 studs thick, which may look spindly
- kernel_body near (0.00, -0.96, 0.37): only 0.021 studs thick, which may look spindly
- kernel_cylinder near (0.00, -0.51, 0.28): only 0.025 studs thick, which may look spindly
- kernel_cylinder near (0.00, -0.35, 0.28): only 0.040 studs thick, which may look spindly
- kernel_crane near (0.08, -0.73, 0.03): only 0.033 studs thick, which may look spindly
- kernel_crane near (-0.00, -0.85, 0.28): only 0.039 studs thick, which may look spindly
- 1,918 triangles, the target for a weapon is 2,500 to 5,000
- Could not read the colors from the request. Compare them by hand

## Notes

- Reload: with the crane open, the axis of the cylinder lies at x 0.334, z 0.06, and the cylinder reaches from x 0.11 to 0.56 and from y -0.682 to -0.338. The left palm holds it from the outside and below, around (0.56, -0.50, 0.0), with the palm facing -X. To fill the chambers the fingers come from behind, around (0.34, -0.25, 0.06), where the space is free.
- To push out empty rounds, the left hand can press on the end of the rod, at (0.334, -0.97, 0.06) with the crane open.
- The hammer stays below the flat strip at rest and while it turns back.
- The six positions of the cylinder look the same, so it may go back to 0 degrees after each shot. The top chamber lies in line with the barrel.
- The flat strip lies on the frame only. The barrel in front of it is 0.03 lower.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
