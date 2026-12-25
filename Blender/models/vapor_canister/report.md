# vapor_canister

**Result:** all automatic checks passed

**Request:** `Blender/requests/015-vapor-canister.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.62 × 0.62 × 0.95 | 0.62 × 0.62 × 0.95 |
| Triangles | 896 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `vapor_canister` | 896 | 0, 0, 0 |  |

## The hand

The hold point of Haze's right hand lies at (-0.281, -0.063, 0.055), turned (-81, 12, -22.5) degrees around x, y and z, in Blender coordinates from the center of the canister. In the game that is `CFrame.new(0.281, 0.055, -0.063) * CFrame.Angles(0, math.rad(-22.5), 0) * CFrame.Angles(0, 0, math.rad(12)) * CFrame.Angles(math.rad(81), 0, 0)`.

Measured in studs on the exported file and the real mesh of the hand.

| Part of the hand | Deepest point inside the canister | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|
| palm | 0.002 | touches | 0% |
| index finger | 0.000 | 0.022 | 0% |
| middle finger | 0.019 | touches | 5% |
| ring finger | 0.026 | touches | 9% |
| little finger | 0.021 | touches | 8% |
| thumb | 0.020 | touches | 7% |

Straight out of the flat of the palm there is 0.048 of air in the middle, and 0.115 at most, because a flat palm lies against a round bottle.

| Forearm in the pictures | Deepest point inside the canister |
|---|---|
| in the hands of others | 0.017 |
| in first person | 0.027 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Gunmetal | `#555B6A` | 39% |
| Haze | `#7B5CF0` | 29% |
| Gunmetal Light | `#6B7180` | 20% |
| Ink | `#262B40` | 13% |

## Files

- `vapor_canister.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- vapor_canister near (0.00, -0.14, 0.35): only 0.020 studs thick, which may look spindly
- vapor_canister near (0.00, 0.10, 0.35): only 0.050 studs thick, which may look spindly
- vapor_canister near (0.00, 0.00, 0.39): only 0.050 studs thick, which may look spindly
- vapor_canister near (0.00, 0.00, 0.46): only 0.030 studs thick, which may look spindly

## Notes

- **Hold:** the hold point of the right hand (`RightGripAttachment`) lies at (-0.281, -0.063, 0.055) from the center of the canister, turned (-81, 12, -22.5) degrees around x, y and z (Blender). In the game, seen from the canister: `CFrame.new(0.281, 0.055, -0.063) * CFrame.Angles(0, math.rad(-22.5), 0) * CFrame.Angles(0, 0, math.rad(12)) * CFrame.Angles(math.rad(81), 0, 0)`.
- **In first person** the pictures have the center of the canister at `CFrame.new(0.74, -0.8, -1.8) * CFrame.Angles(0, math.rad(8), 0)` from the camera, with the shoulder and elbow of `ViewModel.luau`.
- **Others see it** upright in front of the right hip, with the elbow out to the side. The further the elbow is out, the freer the sleeve is from the canister. The table under The hand has both poses.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
