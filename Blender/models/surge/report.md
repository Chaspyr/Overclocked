# surge

**Result:** all automatic checks passed

**Request:** `Blender/requests/001-style-test.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 1.98 × 1.24 × 5.14 | 2 × 1.2 × 5.15 |
| Triangles | 9,708 | at most 10,000 |
| Kind | agent | |
| Origin | custom | |
| Build rounds | 8 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `Head_Geo` | 3,460 | 0, 0, 0 |  |
| `UpperTorso_Geo` | 1,284 | 0, 0, 0 |  |
| `LowerTorso_Geo` | 464 | 0, 0, 0 |  |
| `LeftUpperArm_Geo` | 308 | 0, 0, 0 |  |
| `LeftLowerArm_Geo` | 376 | 0, 0, 0 |  |
| `LeftHand_Geo` | 516 | 0, 0, 0 |  |
| `RightUpperArm_Geo` | 308 | 0, 0, 0 |  |
| `RightLowerArm_Geo` | 184 | 0, 0, 0 |  |
| `RightHand_Geo` | 516 | 0, 0, 0 |  |
| `LeftUpperLeg_Geo` | 232 | 0, 0, 0 |  |
| `LeftLowerLeg_Geo` | 392 | 0, 0, 0 |  |
| `LeftFoot_Geo` | 550 | 0, 0, 0 |  |
| `RightUpperLeg_Geo` | 176 | 0, 0, 0 |  |
| `RightLowerLeg_Geo` | 392 | 0, 0, 0 |  |
| `RightFoot_Geo` | 550 | 0, 0, 0 |  |

## Skeleton

Roblox's standard R15. Every mesh belongs fully to the bone with its own name. All bones have rotation 0. `Root` lies on the ground at 0, 0, 0, and `HumanoidRootNode` and `LowerTorso` lie at the hips. The pivot of every mesh is 0, 0, 0.

| Bone | Parent | Position (Blender) |
|---|---|---|
| `Root` |  | 0, 0, 0 |
| `HumanoidRootNode` | Root | 0, 0, 2.15 |
| `LowerTorso` | HumanoidRootNode | 0, 0, 2.15 |
| `UpperTorso` | LowerTorso | 0, 0.02, 2.54 |
| `Head` | UpperTorso | 0, 0.02, 3.88 |
| `LeftUpperArm` | UpperTorso | 0.67, 0.01, 3.55 |
| `RightUpperArm` | UpperTorso | -0.67, 0.01, 3.55 |
| `LeftLowerArm` | LeftUpperArm | 0.805, 0.04, 2.95 |
| `RightLowerArm` | RightUpperArm | -0.805, 0.04, 2.95 |
| `LeftHand` | LeftLowerArm | 0.84, -0.03, 2.43 |
| `RightHand` | RightLowerArm | -0.84, -0.03, 2.43 |
| `LeftUpperLeg` | LowerTorso | 0.27, 0, 2.02 |
| `RightUpperLeg` | LowerTorso | -0.27, 0, 2.02 |
| `LeftLowerLeg` | LeftUpperLeg | 0.3, -0.02, 1.17 |
| `RightLowerLeg` | RightUpperLeg | -0.3, -0.02, 1.17 |
| `LeftFoot` | LeftLowerLeg | 0.335, 0.07, 0.5 |
| `RightFoot` | RightLowerLeg | -0.335, 0.07, 0.5 |

| Part | Triangles | Roblox allows |
|---|---|---|
| Head | 3,460 | 4,000 |
| Torso | 1,748 | 1,750 |
| Left arm | 1,200 | 1,248 |
| Left leg | 1,174 | 1,248 |
| Right arm | 1,008 | 1,248 |
| Right leg | 1,118 | 1,248 |

## Largest sizes

| Part | | Result | At most |
|---|---|---|---|

## Colors

Measured on the visible surface.

| | Share | Target |
|---|---|---|
| Accent | 11% | 10% to 15% |
| Skin | 12% | 10% to 20% |

| Color | Hex | Share of the surface |
|---|---|---|
| Ink | `#262B40` | 23% |
| Graphite | `#3B4152` | 21% |
| Leather | `#54403A` | 14% |
| Surge | `#FFC21F` | 11% |
| Skin Brown | `#8A5640` | 10% |
| Hair Black | `#2B2422` | 7% |
| Hair Black Light | `#40363A` | 6% |
| Gunmetal Light | `#6B7180` | 5% |
| Skin Brown Dark | `#704433` | 2% |
| Gunmetal | `#555B6A` | 1% |
| Skin Brown Light | `#A06A52` | 0% |
| Cream Light | `#F5EDDC` | 0% |
| Cream | `#E9DDC6` | 0% |

## Files

- `surge.glb`: opened again in an empty scene, the same as the original
- `surge.fbx`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_face.png`
- `preview_6_bent.png`
- `preview_7_walls.png`

## Warnings

- Head_Geo near (0.00, -0.05, 4.44): only 0.024 studs thick, which may look spindly
- Head_Geo near (0.39, 0.09, 4.83): only 0.040 studs thick, which may look spindly
- Head_Geo near (-0.39, 0.09, 4.78): only 0.040 studs thick, which may look spindly
- Head_Geo near (-0.14, 0.09, 4.98): only 0.031 studs thick, which may look spindly
- Head_Geo near (0.02, 0.40, 4.74): only 0.025 studs thick, which may look spindly
- Head_Geo near (-0.25, 0.36, 4.72): only 0.030 studs thick, which may look spindly
- Head_Geo near (0.28, 0.36, 4.69): only 0.029 studs thick, which may look spindly
- Head_Geo near (-0.42, 0.05, 4.71): only 0.026 studs thick, which may look spindly
- Head_Geo near (0.43, 0.12, 4.73): only 0.029 studs thick, which may look spindly
- Head_Geo near (0.15, -0.47, 4.82): only 0.029 studs thick, which may look spindly
- Head_Geo near (-0.15, -0.47, 4.82): only 0.029 studs thick, which may look spindly
- Head_Geo near (0.00, 0.14, 4.51): only 0.021 studs thick, which may look spindly
- Head_Geo near (0.21, -0.38, 4.48): only 0.028 studs thick, which may look spindly
- Head_Geo near (-0.17, -0.38, 4.48): only 0.028 studs thick, which may look spindly
- Head_Geo near (0.01, -0.41, 4.21): only 0.026 studs thick, which may look spindly
- Head_Geo near (0.21, -0.38, 4.65): only 0.026 studs thick, which may look spindly
- Head_Geo near (-0.21, -0.38, 4.60): only 0.025 studs thick, which may look spindly
- Head_Geo near (0.00, -0.46, 4.38): only 0.048 studs thick, which may look spindly
- Head_Geo near (0.05, 0.07, 4.97): only 0.035 studs thick, which may look spindly
- Head_Geo near (0.44, 0.10, 4.42): only 0.036 studs thick, which may look spindly
- Head_Geo near (-0.44, 0.10, 4.42): only 0.036 studs thick, which may look spindly
- Head_Geo near (0.28, 0.05, 4.92): only 0.033 studs thick, which may look spindly
- Head_Geo near (-0.29, 0.08, 4.89): only 0.030 studs thick, which may look spindly
- UpperTorso_Geo near (-0.44, -0.29, 2.93): only 0.044 studs thick, which may look spindly
- UpperTorso_Geo near (-0.36, -0.36, 2.92): only 0.044 studs thick, which may look spindly
- UpperTorso_Geo near (-0.43, -0.28, 2.78): only 0.021 studs thick, which may look spindly
- UpperTorso_Geo near (-0.37, -0.34, 2.78): only 0.021 studs thick, which may look spindly
- UpperTorso_Geo near (0.15, -0.25, 3.54): only 0.027 studs thick, which may look spindly
- UpperTorso_Geo near (-0.15, -0.25, 3.54): only 0.027 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.53, 3.10): only 0.050 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, -0.34, 2.96): only 0.038 studs thick, which may look spindly
- UpperTorso_Geo near (-0.24, -0.38, 2.87): only 0.044 studs thick, which may look spindly
- UpperTorso_Geo near (-0.14, -0.39, 2.87): only 0.044 studs thick, which may look spindly
- UpperTorso_Geo near (-0.23, -0.38, 2.72): only 0.021 studs thick, which may look spindly
- UpperTorso_Geo near (-0.15, -0.38, 2.72): only 0.021 studs thick, which may look spindly
- LowerTorso_Geo near (0.05, -0.34, 2.36): only 0.050 studs thick, which may look spindly
- LeftUpperArm_Geo near (0.78, 0.04, 3.13): only 0.046 studs thick, which may look spindly
- LeftLowerArm_Geo near (0.94, -0.02, 2.59): only 0.021 studs thick, which may look spindly
- LeftLowerArm_Geo near (0.95, 0.04, 2.60): only 0.035 studs thick, which may look spindly
- LeftLowerArm_Geo near (0.95, -0.09, 2.55): only 0.021 studs thick, which may look spindly
- LeftLowerArm_Geo near (0.95, -0.09, 2.62): only 0.021 studs thick, which may look spindly
- LeftLowerArm_Geo near (0.95, -0.04, 2.66): only 0.021 studs thick, which may look spindly
- LeftLowerArm_Geo near (0.96, -0.01, 2.61): only 0.025 studs thick, which may look spindly
- RightUpperArm_Geo near (-0.78, 0.04, 3.13): only 0.046 studs thick, which may look spindly
- LeftLowerLeg_Geo near (0.58, 0.05, 0.71): only 0.050 studs thick, which may look spindly
- LeftFoot_Geo near (0.36, -0.14, 0.41): only 0.029 studs thick, which may look spindly
- RightLowerLeg_Geo near (-0.58, 0.05, 0.71): only 0.050 studs thick, which may look spindly
- RightFoot_Geo near (-0.36, -0.14, 0.41): only 0.029 studs thick, which may look spindly
- Could not read size from the request. Compare it by hand

## Notes

- Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.
- Right hand: the same at (-0.705, -0.03, 2.165).

## Known problems

- At rest the body stands upright, as the skeleton needs. Leaning forward and restlessness have to come from the animation.
- At 100 studs the hair, goggles, cables, forearms and soles stay readable. The clamps, canisters and rev meter do not.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
