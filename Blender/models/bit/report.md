# bit

**Result:** all automatic checks passed

**Request:** `Blender/requests/003-weapons.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.26 × 0.97 × 0.73 | 0.25 × 0.95 × 0.7, give or take 10% |
| Triangles | 1,176 | at most 2,500 |
| Kind | weapon | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `bit_body` | 696 | 0, 0, 0 |  |
| `bit_bolt` | 260 | 0, -0.2875, 0.347 | slides (0, 0.19, 0) |
| `bit_magazine` | 220 | 0, -0.06345, 0.235 | slides (0, 0.14040000000000002, -0.52) |

## Points for the game

In Blender coordinates, seen from the grip. Measured on the finished model.

| What | Where | Size |
|---|---|---|
| Grip, at the origin | (0, 0, 0) | 0.18 wide |
| Center of the muzzle opening | (0, -0.765, 0.345) |  |
| Flat strip on top, center | (0, -0.287, 0.44) | 0.135 wide, 0.88 long. Nothing on the weapon is higher |
| Left hand, against the right one | (0.06, -0.08, -0.06) |  |

## Movements

In Blender coordinates. A turn is counterclockwise when the axis points at you, around the origin of the part. Movements with a number happen in that order, and the origin moves along.

| Part | Origin | Movement | Takes along |
|---|---|---|---|
| `bit_magazine` | 0, -0.06345, 0.235 | slides (0, 0.1404, -0.52), which is 0.539 studs (magazine slides out along the grip) |  |
| `bit_bolt` | 0, -0.2875, 0.347 | slides (0, 0.19, 0), which is 0.190 studs (slide goes back) |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Ink | `#262B40` | 68% |
| Graphite | `#3B4152` | 21% |
| Gunmetal | `#555B6A` | 9% |
| Gunmetal Light | `#6B7180` | 2% |

## Files

- `bit.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_moving.png`
- `preview_6_held.png`

## Warnings

- bit_body near (0.10, -0.06, 0.20): only 0.029 studs thick, which may look spindly
- bit_body near (-0.10, -0.22, 0.20): only 0.045 studs thick, which may look spindly
- bit_body near (0.00, -0.27, 0.01): only 0.032 studs thick, which may look spindly
- bit_body near (0.00, -0.56, 0.35): only 0.020 studs thick, which may look spindly
- bit_body near (0.00, -0.25, 0.34): only 0.029 studs thick, which may look spindly
- bit_bolt near (0.00, -0.29, 0.35): only 0.036 studs thick, which may look spindly
- bit_magazine near (-0.03, -0.07, 0.24): only 0.028 studs thick, which may look spindly
- bit_magazine near (0.00, -0.08, 0.26): only 0.040 studs thick, which may look spindly
- bit_magazine near (0.03, -0.07, 0.24): only 0.028 studs thick, which may look spindly
- 1,176 triangles, the target for a weapon is 2,500 to 5,000
- Could not read the colors from the request. Compare them by hand

## Notes

- The flat strip is the top of the slide itself, so it belongs to `bit_bolt` and moves back with it on every shot. A holographic sight on it has to move along with `bit_bolt`.
- The barrel belongs to `bit_body` and stays in place when the slide goes back.
- With the slide fully back, its underside stays 0.007 above the highest point of the right hand of Surge and Haze (0.247), when the hold point of the hand is at the origin. Raising the hand or a longer slide movement would make them touch.
- During a reload the left hand goes down to the base of the magazine, and moves back up along the angle of the grip.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
