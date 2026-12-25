# burst

**Result:** all automatic checks passed

**Request:** `Blender/requests/003-weapons.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.39 × 1.82 × 1.09 | 0.36 × 1.9 × 1.05, give or take 10% |
| Triangles | 1,344 | at most 3,500 |
| Kind | weapon | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `burst_body` | 984 | 0, 0, 0 |  |
| `burst_magazine` | 252 | 0, -0.425, 0.265 | slides (0, 0, -0.35) |
| `burst_bolt` | 108 | 0, -0.32, 0.3575 | slides (0, 0.24, 0) |

## Points for the game

In Blender coordinates, seen from the grip. Measured on the finished model.

| What | Where | Size |
|---|---|---|
| Grip, at the origin | (0, 0, 0) | 0.18 wide |
| Center of the muzzle opening | (0, -1.1, 0.335) |  |
| Flat strip on top, center | (0, -0.11, 0.5) | 0.2 wide, 0.88 long. Nothing on the weapon is higher |
| Left hand, middle of the front part | (0, -0.7, 0.335) | 0.25 wide and 0.25 high there |

## Movements

In Blender coordinates. A turn is counterclockwise when the axis points at you, around the origin of the part. Movements with a number happen in that order, and the origin moves along.

| Part | Origin | Movement | Takes along |
|---|---|---|---|
| `burst_magazine` | 0, -0.425, 0.265 | slides (0, 0, -0.35), which is 0.350 studs (magazine slides straight down and out) |  |
| `burst_bolt` | 0, -0.32, 0.3575 | slides (0, 0.24, 0), which is 0.240 studs (bolt slides back) |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Ink | `#262B40` | 50% |
| Graphite | `#3B4152` | 40% |
| Gunmetal | `#555B6A` | 8% |
| Gunmetal Light | `#6B7180` | 2% |

## Files

- `burst.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_moving.png`
- `preview_6_held.png`

## Warnings

- burst_body near (0.00, -0.11, 0.29): only 0.029 studs thick, which may look spindly
- burst_body near (0.14, 0.10, 0.21): only 0.031 studs thick, which may look spindly
- burst_body near (-0.14, -0.25, 0.19): only 0.050 studs thick, which may look spindly
- burst_body near (0.00, 0.68, 0.27): only 0.040 studs thick, which may look spindly
- burst_body near (0.00, -1.03, 0.34): only 0.043 studs thick, which may look spindly
- burst_body near (0.00, -0.52, 0.36): only 0.023 studs thick, which may look spindly
- burst_magazine near (0.00, -0.43, -0.16): only 0.042 studs thick, which may look spindly
- burst_magazine near (0.05, -0.43, 0.23): only 0.050 studs thick, which may look spindly
- burst_magazine near (-0.05, -0.43, 0.23): only 0.050 studs thick, which may look spindly
- burst_bolt near (0.12, -0.19, 0.36): only 0.036 studs thick, which may look spindly
- 1,344 triangles, the target for a weapon is 2,500 to 5,000
- Could not read the colors from the request. Compare them by hand

## Notes

- The magazine is out of the well after 0.21. The full slide also brings its top below the trigger guard, so it can move away in any direction. How far it slides follows from the part inside the body, not from its whole length.
- The front part keeps the full size of the hold point from y = -0.59 to y = -1.00.
- The number of triangles is under the 2,500 of the target. The request allows fewer when the shapes don't need more.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
