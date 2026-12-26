# patch

**Result:** all automatic checks passed

**Request:** `Blender/requests/018-ping-patch.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 1.96 × 1.20 × 5.15 | 2 × 1.2 × 5.15 |
| Triangles | 8,692 | at most 10,000 |
| Kind | agent | |
| Origin | custom | |
| Build rounds | 7 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `Head_Geo` | 3,312 | 0, 0, 0 |  |
| `UpperTorso_Geo` | 1,300 | 0, 0, 0 |  |
| `LowerTorso_Geo` | 448 | 0, 0, 0 |  |
| `LeftUpperArm_Geo` | 328 | 0, 0, 0 |  |
| `LeftLowerArm_Geo` | 272 | 0, 0, 0 |  |
| `LeftHand_Geo` | 344 | 0, 0, 0 |  |
| `LeftUpperLeg_Geo` | 140 | 0, 0, 0 |  |
| `LeftLowerLeg_Geo` | 304 | 0, 0, 0 |  |
| `LeftFoot_Geo` | 388 | 0, 0, 0 |  |
| `RightUpperArm_Geo` | 236 | 0, 0, 0 |  |
| `RightLowerArm_Geo` | 272 | 0, 0, 0 |  |
| `RightHand_Geo` | 344 | 0, 0, 0 |  |
| `RightUpperLeg_Geo` | 312 | 0, 0, 0 |  |
| `RightLowerLeg_Geo` | 304 | 0, 0, 0 |  |
| `RightFoot_Geo` | 388 | 0, 0, 0 |  |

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
| Head | 3,312 | 4,000 |
| Torso | 1,748 | 1,750 |
| Left arm | 944 | 1,248 |
| Left leg | 832 | 1,248 |
| Right arm | 852 | 1,248 |
| Right leg | 1,004 | 1,248 |

## Largest sizes

| Part | | Result | At most |
|---|---|---|---|
| Head with beard, cap and pencil | wide | 1.088 | 1.2 |
| Head with beard, cap and pencil | deep | 1.196 | 1.25 |
| Head with beard, cap and pencil | high | 5.146 | 5.15 |
| Torso without arms, roll, collar and straps | wide | 1.350 | 1.5 |
| Torso without arms, roll, collar and straps | deep | 0.996 | 1.05 |
| Torso with collar and straps, without roll | wide | 1.350 | 1.5 |
| Torso with collar and straps, without roll | deep | 0.996 | 1.15 |
| Roll across the back | wide | 1.192 | 1.2 |
| Roll across the back | to the back (y) | 0.546 | 0.555 |
| Hips and both legs with belt gear and boots | wide | 1.222 | 1.35 |
| Hips and both legs with belt gear and boots | deep | 1.015 | 1.05 |
| Whole body with arms and hands | wide | 1.964 | 2 |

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
| Skin | 12% | 10% to 20% |

| Color | Hex | Share of the surface |
|---|---|---|
| Cocoa | `#5E4334` | 17% |
| Denim | `#36547C` | 13% |
| Leather | `#54403A` | 12% |
| Ink | `#262B40` | 10% |
| Patch | `#E0568F` | 9% |
| Skin Tan | `#B07A58` | 9% |
| Graphite | `#3B4152` | 7% |
| Denim Light | `#4A6A94` | 6% |
| Hair Gray | `#8A888E` | 3% |
| Cocoa Light | `#735545` | 3% |
| Skin Tan Dark | `#946347` | 2% |
| Denim Dark | `#294263` | 2% |
| Hair Gray Light | `#A3A1A7` | 1% |
| Cream Light | `#F5EDDC` | 1% |
| Gunmetal Light | `#6B7180` | 1% |
| Gunmetal | `#555B6A` | 1% |
| Cocoa Dark | `#483226` | 1% |
| Hair Gray Dark | `#6E6C73` | 1% |
| Patch Dark | `#B93F72` | 1% |
| Skin Tan Light | `#C58F6D` | 0% |
| Hair Blonde | `#D0A552` | 0% |
| Hair Blonde Light | `#E0BC72` | 0% |
| Cream | `#E9DDC6` | 0% |

## Files

- `patch.glb`: opened again in an empty scene, the same as the original
- `patch.fbx`: opened again in an empty scene, the same as the original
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

- Head_Geo near (0.14, -0.42, 4.25): only 0.025 studs thick, which may look spindly
- Head_Geo near (-0.14, -0.42, 4.25): only 0.026 studs thick, which may look spindly
- Head_Geo near (0.00, -0.06, 4.45): only 0.046 studs thick, which may look spindly
- Head_Geo near (0.22, -0.37, 4.45): only 0.028 studs thick, which may look spindly
- Head_Geo near (-0.17, -0.37, 4.45): only 0.028 studs thick, which may look spindly
- Head_Geo near (0.22, -0.41, 4.61): only 0.020 studs thick, which may look spindly
- Head_Geo near (-0.22, -0.41, 4.60): only 0.020 studs thick, which may look spindly
- Head_Geo near (0.35, -0.24, 4.49): only 0.021 studs thick, which may look spindly
- Head_Geo near (0.35, -0.22, 4.46): only 0.033 studs thick, which may look spindly
- Head_Geo near (-0.35, -0.24, 4.49): only 0.021 studs thick, which may look spindly
- Head_Geo near (0.27, 0.17, 4.99): only 0.028 studs thick, which may look spindly
- Head_Geo near (-0.35, -0.22, 4.46): only 0.033 studs thick, which may look spindly
- Head_Geo near (0.13, 0.32, 5.00): only 0.029 studs thick, which may look spindly
- Head_Geo near (-0.13, 0.32, 5.00): only 0.029 studs thick, which may look spindly
- Head_Geo near (0.47, 0.10, 4.39): only 0.038 studs thick, which may look spindly
- Head_Geo near (-0.28, 0.17, 4.99): only 0.029 studs thick, which may look spindly
- Head_Geo near (-0.27, -0.09, 4.98): only 0.029 studs thick, which may look spindly
- Head_Geo near (-0.47, 0.10, 4.39): only 0.038 studs thick, which may look spindly
- Head_Geo near (-0.13, -0.24, 4.97): only 0.030 studs thick, which may look spindly
- Head_Geo near (0.13, -0.24, 4.97): only 0.028 studs thick, which may look spindly
- Head_Geo near (0.28, -0.09, 4.98): only 0.028 studs thick, which may look spindly
- Head_Geo near (0.00, -0.49, 4.69): only 0.035 studs thick, which may look spindly
- Head_Geo near (0.48, 0.02, 4.54): only 0.021 studs thick, which may look spindly
- UpperTorso_Geo near (0.31, 0.02, 3.38): only 0.047 studs thick, which may look spindly
- UpperTorso_Geo near (-0.31, 0.02, 3.38): only 0.047 studs thick, which may look spindly
- UpperTorso_Geo near (-0.41, -0.37, 2.64): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.41, -0.37, 3.08): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.29, -0.37, 2.64): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.29, -0.37, 3.08): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.45, -0.32, 2.71): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.23, -0.38, 2.71): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.45, -0.34, 2.86): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.23, -0.40, 2.86): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.45, -0.33, 3.01): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.23, -0.39, 3.01): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.45, -0.29, 3.19): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.35, -0.32, 3.19): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.25, -0.33, 3.19): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.45, -0.28, 3.27): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.17, 0.37, 3.05): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.35, -0.32, 3.27): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.17, 0.31, 3.56): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.25, -0.32, 3.27): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.06, 0.37, 3.05): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.25, -0.34, 2.72): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.06, 0.31, 3.56): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.35, -0.34, 2.72): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.06, 0.37, 3.05): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.45, -0.30, 2.72): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.06, 0.31, 3.56): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.25, -0.35, 2.80): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.17, 0.37, 3.05): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.35, -0.35, 2.80): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.17, 0.31, 3.56): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.45, -0.32, 2.80): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.23, 0.36, 3.11): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.04, 3.69): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.23, 0.36, 3.11): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.23, 0.36, 3.24): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.23, 0.36, 3.24): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.23, 0.35, 3.37): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.23, 0.35, 3.37): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.23, 0.33, 3.50): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.23, 0.33, 3.50): only 0.025 studs thick, which may look spindly
- LowerTorso_Geo near (0.00, -0.33, 2.36): only 0.042 studs thick, which may look spindly
- LowerTorso_Geo near (-0.32, -0.43, 2.24): only 0.032 studs thick, which may look spindly
- LeftUpperArm_Geo near (0.93, -0.05, 3.22): only 0.025 studs thick, which may look spindly
- LeftUpperArm_Geo near (0.87, -0.05, 3.51): only 0.025 studs thick, which may look spindly
- LeftUpperArm_Geo near (0.94, 0.09, 3.22): only 0.025 studs thick, which may look spindly
- LeftUpperArm_Geo near (0.86, 0.09, 3.51): only 0.025 studs thick, which may look spindly
- LeftUpperArm_Geo near (0.91, -0.10, 3.27): only 0.025 studs thick, which may look spindly
- LeftUpperArm_Geo near (0.92, 0.14, 3.27): only 0.025 studs thick, which may look spindly
- LeftUpperArm_Geo near (0.89, -0.10, 3.37): only 0.025 studs thick, which may look spindly
- LeftUpperArm_Geo near (0.90, 0.14, 3.37): only 0.025 studs thick, which may look spindly
- LeftUpperArm_Geo near (0.87, -0.11, 3.47): only 0.025 studs thick, which may look spindly
- LeftUpperArm_Geo near (0.88, 0.14, 3.47): only 0.025 studs thick, which may look spindly
- LeftHand_Geo near (0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- LeftHand_Geo near (0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- LeftFoot_Geo near (0.37, -0.25, 0.38): only 0.036 studs thick, which may look spindly
- LeftFoot_Geo near (0.36, -0.18, 0.41): only 0.036 studs thick, which may look spindly
- LeftFoot_Geo near (0.35, -0.11, 0.46): only 0.036 studs thick, which may look spindly
- RightUpperArm_Geo near (-0.88, 0.16, 3.32): only 0.025 studs thick, which may look spindly
- RightUpperArm_Geo near (-0.89, 0.02, 3.32): only 0.025 studs thick, which may look spindly
- RightUpperArm_Geo near (-0.88, -0.11, 3.32): only 0.025 studs thick, which may look spindly
- RightUpperArm_Geo near (-0.86, 0.16, 3.40): only 0.025 studs thick, which may look spindly
- RightUpperArm_Geo near (-0.88, 0.02, 3.40): only 0.025 studs thick, which may look spindly
- RightUpperArm_Geo near (-0.87, -0.11, 3.40): only 0.025 studs thick, which may look spindly
- RightHand_Geo near (-0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- RightHand_Geo near (-0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.41, -0.24, 1.19): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.41, -0.30, 1.67): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.30, -0.24, 1.19): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.30, -0.30, 1.68): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.19, -0.24, 1.19): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.18, -0.30, 1.67): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.46, -0.20, 1.25): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.15, -0.21, 1.25): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.45, -0.21, 1.37): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.15, -0.22, 1.37): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.46, -0.22, 1.49): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.14, -0.23, 1.49): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.46, -0.24, 1.61): only 0.025 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.14, -0.25, 1.61): only 0.025 studs thick, which may look spindly
- RightFoot_Geo near (-0.37, -0.25, 0.38): only 0.036 studs thick, which may look spindly
- RightFoot_Geo near (-0.36, -0.18, 0.41): only 0.036 studs thick, which may look spindly
- RightFoot_Geo near (-0.35, -0.11, 0.46): only 0.036 studs thick, which may look spindly

## Notes

- Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.
- Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.
- Tripwire: the spool on the lower torso stands around (-0.325, -0.425, 2.236) in Blender, with its axis up. 0.35 wide and 0.43 high.
- Barrier: the three folded panels on the lower torso lie around (0.33, -0.365, 2.27) in Blender.
- Firewall: the roll on the upper torso lies along X around (0, 0.391, 2.86) in Blender. It is 1.192 long and 0.272 thick, and 0.302 at the accent ends.

## Known problems

- In a black outline straight from behind, the roll sticks out only about 0.06 studs on each side of the jacket: it may not be wider than 1.2.
- To reach 10% accent, the accent ends cover most of the roll. Only the middle 0.25 studs between the straps are Gunmetal.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
