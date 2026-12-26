# banner

**Result:** all automatic checks passed

**Request:** `Blender/requests/019-loop-banner.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 1.98 × 1.22 × 5.13 | 2 × 1.2 × 5.15 |
| Triangles | 8,768 | at most 10,000 |
| Kind | agent | |
| Origin | custom | |
| Build rounds | 10 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `Head_Geo` | 3,700 | 0, 0, 0 |  |
| `UpperTorso_Geo` | 1,220 | 0, 0, 0 |  |
| `LowerTorso_Geo` | 460 | 0, 0, 0 |  |
| `LeftUpperArm_Geo` | 156 | 0, 0, 0 |  |
| `LeftLowerArm_Geo` | 368 | 0, 0, 0 |  |
| `LeftHand_Geo` | 344 | 0, 0, 0 |  |
| `RightUpperArm_Geo` | 156 | 0, 0, 0 |  |
| `RightLowerArm_Geo` | 244 | 0, 0, 0 |  |
| `RightHand_Geo` | 344 | 0, 0, 0 |  |
| `LeftUpperLeg_Geo` | 264 | 0, 0, 0 |  |
| `LeftLowerLeg_Geo` | 296 | 0, 0, 0 |  |
| `LeftFoot_Geo` | 344 | 0, 0, 0 |  |
| `RightUpperLeg_Geo` | 216 | 0, 0, 0 |  |
| `RightLowerLeg_Geo` | 312 | 0, 0, 0 |  |
| `RightFoot_Geo` | 344 | 0, 0, 0 |  |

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
| Head | 3,700 | 4,000 |
| Torso | 1,680 | 1,750 |
| Left arm | 868 | 1,248 |
| Left leg | 904 | 1,248 |
| Right arm | 744 | 1,248 |
| Right leg | 872 | 1,248 |

## Largest sizes

| Part | | Result | At most |
|---|---|---|---|
| Head with everything on it | wide | 1.180 | 1.2 |
| Head with everything on it | deep | 1.164 | 1.25 |
| Head with everything on it | high | 5.132 | 5.15 |
| Torso without arms, sign, collar and straps | wide | 1.350 | 1.5 |
| Torso without arms, sign, collar and straps | deep | 0.866 | 1.05 |
| Torso with collar and straps, without sign | wide | 1.350 | 1.5 |
| Torso with collar and straps, without sign | deep | 0.908 | 1.15 |
| Sign on the back | wide | 0.948 | 0.95 |
| Sign on the back | to the back (y) | 0.528 | 0.555 |
| Hips and both legs | wide | 1.226 | 1.35 |
| Hips and both legs | deep | 1.010 | 1.05 |
| Whole body | wide | 1.984 | 2 |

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
| Accent | 3% | 10% to 15% |
| Skin | 13% | 10% to 20% |

| Color | Hex | Share of the surface |
|---|---|---|
| Wine | `#5E2438` | 23% |
| Mustard | `#765516` | 13% |
| Skin Brown | `#8A5640` | 11% |
| Ink | `#262B40` | 10% |
| Leather | `#54403A` | 10% |
| Hair Brown | `#4E3529` | 9% |
| Wine Light | `#76344B` | 8% |
| Hair Brown Light | `#674838` | 4% |
| Banner | `#CC70F2` | 3% |
| Mustard Light | `#927031` | 2% |
| Skin Brown Dark | `#704433` | 2% |
| Mustard Dark | `#5B4010` | 1% |
| Wine Dark | `#481A2A` | 1% |
| Gunmetal | `#555B6A` | 1% |
| Gunmetal Light | `#6B7180` | 1% |
| Banner Dark | `#A24FC8` | 1% |
| Graphite | `#3B4152` | 0% |
| Cream Light | `#F5EDDC` | 0% |
| Skin Brown Light | `#A06A52` | 0% |
| Hair Blonde | `#D0A552` | 0% |
| Cream | `#E9DDC6` | 0% |
| Hair Blonde Dark | `#AD853B` | 0% |

## Files

- `banner.glb`: opened again in an empty scene, the same as the original
- `banner.fbx`: opened again in an empty scene, the same as the original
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

- Head_Geo near (-0.23, 0.06, 4.56): only 0.024 studs thick, which may look spindly
- Head_Geo near (0.41, 0.33, 4.62): only 0.025 studs thick, which may look spindly
- Head_Geo near (0.36, 0.36, 4.51): only 0.035 studs thick, which may look spindly
- Head_Geo near (0.26, 0.45, 4.57): only 0.028 studs thick, which may look spindly
- Head_Geo near (0.21, 0.47, 4.47): only 0.036 studs thick, which may look spindly
- Head_Geo near (0.10, 0.51, 4.55): only 0.027 studs thick, which may look spindly
- Head_Geo near (0.03, 0.52, 4.46): only 0.029 studs thick, which may look spindly
- Head_Geo near (-0.09, 0.52, 4.55): only 0.025 studs thick, which may look spindly
- Head_Geo near (-0.17, 0.50, 4.47): only 0.031 studs thick, which may look spindly
- Head_Geo near (-0.25, 0.46, 4.58): only 0.032 studs thick, which may look spindly
- Head_Geo near (-0.35, 0.40, 4.51): only 0.029 studs thick, which may look spindly
- Head_Geo near (-0.37, 0.32, 4.63): only 0.031 studs thick, which may look spindly
- Head_Geo near (-0.46, 0.25, 4.57): only 0.030 studs thick, which may look spindly
- Head_Geo near (-0.44, 0.18, 4.71): only 0.028 studs thick, which may look spindly
- Head_Geo near (-0.48, 0.07, 4.68): only 0.029 studs thick, which may look spindly
- Head_Geo near (0.00, -0.07, 4.40): only 0.036 studs thick, which may look spindly
- Head_Geo near (0.21, -0.37, 4.46): only 0.032 studs thick, which may look spindly
- Head_Geo near (-0.17, -0.37, 4.46): only 0.032 studs thick, which may look spindly
- Head_Geo near (0.19, -0.38, 4.66): only 0.025 studs thick, which may look spindly
- Head_Geo near (-0.19, -0.38, 4.65): only 0.025 studs thick, which may look spindly
- Head_Geo near (0.32, -0.31, 4.51): only 0.020 studs thick, which may look spindly
- Head_Geo near (-0.32, -0.31, 4.51): only 0.020 studs thick, which may look spindly
- Head_Geo near (0.45, 0.09, 4.42): only 0.036 studs thick, which may look spindly
- Head_Geo near (-0.45, 0.09, 4.42): only 0.036 studs thick, which may look spindly
- Head_Geo near (0.00, 0.04, 4.71): only 0.044 studs thick, which may look spindly
- Head_Geo near (0.23, 0.06, 4.56): only 0.024 studs thick, which may look spindly
- Head_Geo near (-0.44, 0.05, 4.83): only 0.022 studs thick, which may look spindly
- Head_Geo near (-0.39, -0.08, 4.82): only 0.028 studs thick, which may look spindly
- Head_Geo near (-0.28, -0.04, 4.95): only 0.027 studs thick, which may look spindly
- Head_Geo near (0.10, -0.08, 5.03): only 0.033 studs thick, which may look spindly
- Head_Geo near (-0.24, -0.16, 4.95): only 0.042 studs thick, which may look spindly
- Head_Geo near (0.19, -0.16, 5.00): only 0.035 studs thick, which may look spindly
- Head_Geo near (-0.10, -0.08, 5.02): only 0.031 studs thick, which may look spindly
- Head_Geo near (0.27, -0.03, 4.95): only 0.030 studs thick, which may look spindly
- Head_Geo near (-0.03, -0.18, 5.01): only 0.037 studs thick, which may look spindly
- Head_Geo near (0.37, -0.09, 4.88): only 0.034 studs thick, which may look spindly
- Head_Geo near (0.30, -0.02, 4.98): only 0.041 studs thick, which may look spindly
- Head_Geo near (0.39, 0.05, 4.82): only 0.035 studs thick, which may look spindly
- Head_Geo near (0.49, 0.03, 4.73): only 0.037 studs thick, which may look spindly
- Head_Geo near (0.44, 0.18, 4.71): only 0.030 studs thick, which may look spindly
- Head_Geo near (0.46, 0.19, 4.58): only 0.042 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.03, 3.67): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.50, 3.10): only 0.036 studs thick, which may look spindly
- UpperTorso_Geo near (-0.18, 0.50, 3.12): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (-0.09, 0.50, 3.05): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.50, 3.03): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (0.09, 0.50, 3.05): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (0.18, 0.50, 3.12): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (-0.09, -0.36, 3.09): only 0.023 studs thick, which may look spindly
- UpperTorso_Geo near (0.01, -0.37, 3.09): only 0.023 studs thick, which may look spindly
- UpperTorso_Geo near (0.09, -0.36, 3.09): only 0.023 studs thick, which may look spindly
- LowerTorso_Geo near (0.00, -0.32, 2.36): only 0.042 studs thick, which may look spindly
- LowerTorso_Geo near (0.31, -0.41, 2.32): only 0.044 studs thick, which may look spindly
- LowerTorso_Geo near (-0.30, -0.43, 2.29): only 0.050 studs thick, which may look spindly
- LowerTorso_Geo near (-0.30, -0.44, 2.29): only 0.040 studs thick, which may look spindly
- LowerTorso_Geo near (-0.25, -0.47, 2.37): only 0.021 studs thick, which may look spindly
- LowerTorso_Geo near (-0.25, -0.47, 2.37): only 0.021 studs thick, which may look spindly
- LowerTorso_Geo near (-0.31, -0.37, 2.32): only 0.046 studs thick, which may look spindly
- LowerTorso_Geo near (-0.32, -0.32, 2.34): only 0.046 studs thick, which may look spindly
- LeftLowerArm_Geo near (0.83, -0.01, 2.60): only 0.033 studs thick, which may look spindly
- LeftHand_Geo near (0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- LeftHand_Geo near (0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- RightHand_Geo near (-0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- LeftFoot_Geo near (0.37, -0.28, 0.38): only 0.044 studs thick, which may look spindly
- LeftFoot_Geo near (0.36, -0.20, 0.43): only 0.044 studs thick, which may look spindly
- LeftFoot_Geo near (0.36, -0.13, 0.48): only 0.044 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.20, 0.23, 1.53): only 0.022 studs thick, which may look spindly
- RightFoot_Geo near (-0.37, -0.28, 0.38): only 0.044 studs thick, which may look spindly
- RightFoot_Geo near (-0.36, -0.20, 0.43): only 0.044 studs thick, which may look spindly
- RightFoot_Geo near (-0.36, -0.13, 0.48): only 0.044 studs thick, which may look spindly
- Accent: 3% of the visible surface, the target is 10% to 15%

## Notes

- Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.
- Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.

## Known problems

- The accent stays far below 10%. That is on purpose: the paint is a few flat splashes again, as in the sketch.
- In the outline from behind the sign hardly shows: her body has a normal width, so only the tips of the two side corners stick out. The top corner stays below the collar, because the braid would cut into it when the head looks up or turns.
- Hair Brown has two tones that lie close together. They take turns in the braid, but from 16 studs it still reads by its shape and its shadows more than by its colors.
- Seen from her right the paint brush in her hair points almost at the viewer, so only its two ends show there.
- When she aims a rifle, her right forearm sinks into the bib and covers the brushes in the pocket. The hold and the skeleton decide where that arm goes.
- Her age reads as thirties. There are no wrinkles: as thin shapes they looked like scratches.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
