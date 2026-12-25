# cipher

**Result:** all automatic checks passed

**Request:** `Blender/requests/003-weapons.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.41 × 2.80 × 0.95 | 0.42 × 2.8 × 0.95, give or take 10% |
| Triangles | 1,726 | at most 5,000 |
| Kind | weapon | |
| Origin | custom | |
| Build rounds | 6 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `cipher_body` | 1,274 | 0, 0, 0 |  |
| `cipher_magazine` | 344 | 0, -0.485, 0.225 | slides (0, 0, -0.3) |
| `cipher_bolt` | 108 | 0, -0.3015, 0.3075 | slides (0, 0.28, 0) |

## Points for the game

In Blender coordinates, seen from the grip. Measured on the finished model.

| What | Where | Size |
|---|---|---|
| Grip, at the origin | (0, 0, 0) | 0.18 wide |
| Center of the muzzle opening | (0, -1.94, 0.209) |  |
| Flat strip on top, center | (0, -0.12, 0.49) | 0.2 wide, 0.82 long. Nothing on the weapon is higher |
| Left hand, middle of the front part | (0, -0.92, 0.209) | 0.29 wide and 0.29 high there |

## Movements

In Blender coordinates. A turn is counterclockwise when the axis points at you, around the origin of the part. Movements with a number happen in that order, and the origin moves along.

| Part | Origin | Movement | Takes along |
|---|---|---|---|
| `cipher_magazine` | 0, -0.485, 0.225 | slides (0, 0, -0.3), which is 0.300 studs (magazine slides straight down and out) |  |
| `cipher_bolt` | 0, -0.3015, 0.3075 | slides (0, 0.28, 0), which is 0.280 studs (bolt slides back) |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Ink | `#262B40` | 52% |
| Graphite | `#3B4152` | 41% |
| Gunmetal | `#555B6A` | 6% |
| Gunmetal Light | `#6B7180` | 2% |

## Files

- `cipher.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_moving.png`
- `preview_6_held.png`

## Warnings

- cipher_body near (0.00, -0.51, 0.31): only 0.024 studs thick, which may look spindly
- cipher_body near (0.00, 0.83, 0.19): only 0.040 studs thick, which may look spindly
- cipher_body near (0.00, -0.23, 0.27): only 0.028 studs thick, which may look spindly
- cipher_body near (0.13, 0.10, 0.19): only 0.030 studs thick, which may look spindly
- cipher_body near (-0.13, -0.25, 0.18): only 0.050 studs thick, which may look spindly
- cipher_magazine near (0.05, -0.49, 0.19): only 0.050 studs thick, which may look spindly
- cipher_magazine near (-0.05, -0.49, 0.19): only 0.050 studs thick, which may look spindly
- cipher_magazine near (0.00, -0.48, 0.21): only 0.049 studs thick, which may look spindly
- cipher_bolt near (0.14, -0.16, 0.31): only 0.036 studs thick, which may look spindly
- 1,726 triangles, the target for a weapon is 2,500 to 5,000
- Could not read the colors from the request. Compare them by hand

## Notes

- The curved magazine comes out in a straight line: only its straight neck sits in the well, and the curve starts below it. No turn is needed.
- The barrel cover keeps the full size of the hold point from y = -0.80 to y = -1.60.
- The number of triangles is under the 2,500 of the target. The request allows fewer when the shapes don't need more.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
