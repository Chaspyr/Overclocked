# longshot

**Result:** all automatic checks passed

**Request:** `Blender/requests/003-weapons.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.45 × 4.32 × 1.10 | 0.42 × 4.3 × 1.05, give or take 10% |
| Triangles | 2,860 | at most 5,000 |
| Kind | weapon | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `longshot_body` | 2,324 | 0, 0, 0 |  |
| `longshot_magazine` | 264 | 0, -0.5, 0.22 | slides (0, 0, -0.3) |
| `longshot_bolt` | 272 | 0, 0.162, 0.325 | turns 50° around Y, slides (0, 0.36, 0) |

## Points for the game

In Blender coordinates, seen from the grip. Measured on the finished model.

| What | Where | Size |
|---|---|---|
| Grip, at the origin | (0, 0, 0) | 0.18 wide |
| Center of the muzzle opening | (0, -3.3, 0.325) |  |
| Left hand, middle of the front part | (0, -0.975, 0.29) | 0.25 wide and 0.25 high there |

## Movements

In Blender coordinates. A turn is counterclockwise when the axis points at you, around the origin of the part. Movements with a number happen in that order, and the origin moves along.

| Part | Origin | Movement | Takes along |
|---|---|---|---|
| `longshot_magazine` | 0, -0.5, 0.22 | slides (0, 0, -0.3), which is 0.300 studs (magazine slides out) |  |
| `longshot_bolt` | 0, 0.162, 0.325 | 1. turns 50° around Y (handle turns up) |  |
| `longshot_bolt` | 0, 0.162, 0.325 | 2. slides (0, 0.36, 0), which is 0.360 studs (bolt slides back) |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Ink | `#262B40` | 40% |
| Graphite | `#3B4152` | 31% |
| Gunmetal | `#555B6A` | 26% |
| Gunmetal Light | `#6B7180` | 3% |

## Files

- `longshot.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_moving.png`
- `preview_6_held.png`

## Warnings

- longshot_body near (0.00, -0.30, 0.67): only 0.023 studs thick, which may look spindly
- longshot_body near (0.00, -0.23, 0.25): only 0.025 studs thick, which may look spindly
- longshot_body near (0.13, 0.10, 0.19): only 0.031 studs thick, which may look spindly
- longshot_body near (-0.13, -0.25, 0.19): only 0.050 studs thick, which may look spindly
- longshot_body near (0.00, 0.99, 0.12): only 0.040 studs thick, which may look spindly
- longshot_body near (0.00, -3.10, 0.32): only 0.024 studs thick, which may look spindly
- longshot_body near (0.00, -0.66, 0.32): only 0.030 studs thick, which may look spindly
- longshot_magazine near (0.05, -0.50, 0.18): only 0.050 studs thick, which may look spindly
- longshot_magazine near (-0.05, -0.50, 0.18): only 0.050 studs thick, which may look spindly
- Could not read the colors from the request. Compare them by hand

## Notes

- The scope is fixed to `longshot_body` and is the highest part. The middle of its rear end is at (0, 0.36, 0.665) and it looks straight along -Y.
- To close the bolt, play the two movements backward: slide forward first, then turn down.
- When the bolt is open, the right hand holds the knob: at rest its center is at (-0.227, 0.162, 0.264), turned up at (-0.193, 0.162, 0.46), and fully back at (-0.193, 0.522, 0.46).
- During a reload the left hand holds the magazine at (0, -0.5, -0.03).

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
