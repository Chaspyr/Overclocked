# knife

**Result:** all automatic checks passed

**Request:** `Blender/requests/003-weapons.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.20 × 1.35 × 0.35 | 0.2 × 1.35 × 0.35, give or take 10% |
| Triangles | 516 | at most 1,500 |
| Kind | weapon | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `knife_body` | 516 | 0, 0, 0 |  |

## Points for the game

In Blender coordinates, seen from the grip. Measured on the finished model.

| What | Where | Size |
|---|---|---|
| Grip, at the origin | (0, 0, 0) | 0.17 wide |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Gunmetal | `#555B6A` | 40% |
| Ink | `#262B40` | 28% |
| Gunmetal Light | `#6B7180` | 21% |
| Graphite | `#3B4152` | 12% |

## Files

- `knife.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_held.png`

## Warnings

- 516 triangles, the target for a weapon is 2,500 to 5,000

## Notes

- The hand has room from y = -0.215 (guard) to y = 0.14, where the handle starts to widen toward its end: 0.355 long.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
