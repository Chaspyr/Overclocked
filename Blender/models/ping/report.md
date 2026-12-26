# ping

**Result:** all automatic checks passed

**Request:** `Blender/requests/018-ping-patch.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 2.00 × 1.16 × 5.15 | 2 × 1.2 × 5.15 |
| Triangles | 9,120 | at most 10,000 |
| Kind | agent | |
| Origin | custom | |
| Build rounds | 8 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `Head_Geo` | 3,560 | 0, 0, 0 |  |
| `UpperTorso_Geo` | 1,320 | 0, 0, 0 |  |
| `LowerTorso_Geo` | 408 | 0, 0, 0 |  |
| `LeftUpperArm_Geo` | 140 | 0, 0, 0 |  |
| `LeftLowerArm_Geo` | 756 | 0, 0, 0 |  |
| `LeftHand_Geo` | 344 | 0, 0, 0 |  |
| `RightUpperArm_Geo` | 140 | 0, 0, 0 |  |
| `RightLowerArm_Geo` | 228 | 0, 0, 0 |  |
| `RightHand_Geo` | 344 | 0, 0, 0 |  |
| `LeftUpperLeg_Geo` | 248 | 0, 0, 0 |  |
| `LeftLowerLeg_Geo` | 336 | 0, 0, 0 |  |
| `LeftFoot_Geo` | 356 | 0, 0, 0 |  |
| `RightUpperLeg_Geo` | 248 | 0, 0, 0 |  |
| `RightLowerLeg_Geo` | 336 | 0, 0, 0 |  |
| `RightFoot_Geo` | 356 | 0, 0, 0 |  |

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
| Head | 3,560 | 4,000 |
| Torso | 1,728 | 1,750 |
| Left arm | 1,240 | 1,248 |
| Left leg | 940 | 1,248 |
| Right arm | 712 | 1,248 |
| Right leg | 940 | 1,248 |

## Largest sizes

| Part | | Result | At most |
|---|---|---|---|
| Head with everything on it | wide | 1.143 | 1.2 |
| Head with everything on it | deep | 1.048 | 1.25 |
| Head with everything on it | high | 5.146 | 5.15 |
| Torso without arms, radio, scarf and straps | wide | 1.350 | 1.5 |
| Torso without arms, radio, scarf and straps | deep | 0.888 | 1.05 |
| Torso with scarf and straps, without radio | wide | 1.350 | 1.5 |
| Torso with scarf and straps, without radio | deep | 0.888 | 1.15 |
| Radio | wide | 0.884 | 0.9 |
| Radio | to the back (y) | 0.553 | 0.555 |
| Hips and both legs | wide | 1.223 | 1.35 |
| Hips and both legs | deep | 1.007 | 1.05 |
| Whole body | wide | 1.996 | 2 |

## Turning the head

Turned by 40°. How deep the head and the upper torso sink into each other, without the neck.

| Head | Studs |
|---|---|
| straight | 0.000 |
| up | 0.000 |
| down | 0.000 |
| to its left | 0.000 |
| to its right | 0.000 |

## Hold points

| Hand | Middle of the bar (Blender) | Room around it | Closed |
|---|---|---|---|
| Left | 0.705, -0.03, 2.165 | 0.051 | 28% |
| Right | -0.705, -0.03, 2.165 | 0.051 | 28% |

## Same skeleton

Every bone in the FBX was compared with `surge.fbx`: name, position, rotation and scale are the same.

## Colors

Measured on the visible surface.

| | Share | Target |
|---|---|---|
| Accent | 10% | 10% to 15% |
| Skin | 13% | 10% to 20% |

| Color | Hex | Share of the surface |
|---|---|---|
| Petrol | `#2F5568` | 19% |
| Rust | `#87432A` | 13% |
| Leather | `#54403A` | 12% |
| Skin Deep | `#5C3A2C` | 10% |
| Ink | `#262B40` | 8% |
| Ping | `#5FE3C0` | 8% |
| Hair Black | `#2B2422` | 6% |
| Rust Light | `#A05A3E` | 5% |
| Petrol Dark | `#234352` | 3% |
| Ping Dark | `#3DB797` | 3% |
| Gunmetal | `#555B6A` | 2% |
| Gunmetal Light | `#6B7180` | 2% |
| Graphite | `#3B4152` | 2% |
| Skin Deep Dark | `#482C21` | 2% |
| Hair Black Light | `#40363A` | 2% |
| Rust Dark | `#6B3320` | 1% |
| Petrol Light | `#416B80` | 1% |
| Cream Light | `#F5EDDC` | 0% |
| Skin Deep Light | `#704839` | 0% |

## Files

- `ping.glb`: opened again in an empty scene, the same as the original
- `ping.fbx`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_face.png`
- `preview_6_bent.png`
- `preview_7_head.png`
- `preview_8_held.png`
- `preview_9_walls.png`

## Warnings

- Head_Geo near (0.00, -0.06, 4.39): only 0.032 studs thick, which may look spindly
- Head_Geo near (-0.23, 0.07, 4.53): only 0.024 studs thick, which may look spindly
- Head_Geo near (0.00, 0.05, 4.51): only 0.044 studs thick, which may look spindly
- Head_Geo near (0.22, -0.37, 4.46): only 0.033 studs thick, which may look spindly
- Head_Geo near (-0.16, -0.37, 4.46): only 0.033 studs thick, which may look spindly
- Head_Geo near (0.00, -0.41, 4.19): only 0.026 studs thick, which may look spindly
- Head_Geo near (0.20, -0.37, 4.67): only 0.028 studs thick, which may look spindly
- Head_Geo near (-0.20, -0.38, 4.67): only 0.027 studs thick, which may look spindly
- Head_Geo near (0.44, 0.09, 4.42): only 0.036 studs thick, which may look spindly
- Head_Geo near (-0.44, 0.09, 4.42): only 0.036 studs thick, which may look spindly
- Head_Geo near (0.23, 0.07, 4.53): only 0.024 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.01, 3.21): only 0.030 studs thick, which may look spindly
- UpperTorso_Geo near (-0.34, -0.40, 3.24): only 0.038 studs thick, which may look spindly
- UpperTorso_Geo near (-0.29, -0.40, 3.27): only 0.038 studs thick, which may look spindly
- UpperTorso_Geo near (-0.24, -0.41, 3.29): only 0.038 studs thick, which may look spindly
- UpperTorso_Geo near (-0.00, -0.01, 3.56): only 0.043 studs thick, which may look spindly
- LowerTorso_Geo near (0.00, -0.35, 2.36): only 0.050 studs thick, which may look spindly
- LeftHand_Geo near (0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- RightHand_Geo near (-0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- RightHand_Geo near (-0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly

## Notes

- Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.
- Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.
- Radio: the tops of the three bars lie at x 0.366, 0 and -0.366, and z 3.290, 3.580 and 3.870.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
