# branch

**Result:** all automatic checks passed

**Request:** `Blender/requests/020-byte-branch.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 1.97 × 1.21 × 5.07 | 2 × 1.2 × 5.15 |
| Triangles | 8,206 | at most 10,000 |
| Kind | agent | |
| Origin | custom | |
| Build rounds | 15 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `Head_Geo` | 3,330 | 0, 0, 0 |  |
| `UpperTorso_Geo` | 1,264 | 0, 0, 0 |  |
| `LowerTorso_Geo` | 484 | 0, 0, 0 |  |
| `LeftUpperArm_Geo` | 188 | 0, 0, 0 |  |
| `LeftLowerArm_Geo` | 244 | 0, 0, 0 |  |
| `LeftHand_Geo` | 344 | 0, 0, 0 |  |
| `RightUpperArm_Geo` | 188 | 0, 0, 0 |  |
| `RightLowerArm_Geo` | 244 | 0, 0, 0 |  |
| `RightHand_Geo` | 344 | 0, 0, 0 |  |
| `LeftUpperLeg_Geo` | 248 | 0, 0, 0 |  |
| `LeftLowerLeg_Geo` | 232 | 0, 0, 0 |  |
| `LeftFoot_Geo` | 308 | 0, 0, 0 |  |
| `RightUpperLeg_Geo` | 248 | 0, 0, 0 |  |
| `RightLowerLeg_Geo` | 232 | 0, 0, 0 |  |
| `RightFoot_Geo` | 308 | 0, 0, 0 |  |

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
| Head | 3,330 | 4,000 |
| Torso | 1,748 | 1,750 |
| Left arm | 776 | 1,248 |
| Left leg | 788 | 1,248 |
| Right arm | 776 | 1,248 |
| Right leg | 788 | 1,248 |

## Largest sizes

| Part | | Result | At most |
|---|---|---|---|
| Head with everything on it | wide | 1.088 | 1.2 |
| Head with everything on it | deep | 1.166 | 1.25 |
| Head with everything on it | high | 5.074 | 5.15 |
| Torso without arms, greenhouse, scarf and straps | wide | 1.350 | 1.5 |
| Torso without arms, greenhouse, scarf and straps | deep | 0.920 | 1.05 |
| Torso with scarf and straps, without greenhouse | wide | 1.350 | 1.5 |
| Torso with scarf and straps, without greenhouse | deep | 0.931 | 1.15 |
| Greenhouse on the back | wide | 0.892 | 0.9 |
| Greenhouse on the back | to the back (y) | 0.553 | 0.555 |
| Hips and both legs | wide | 1.228 | 1.35 |
| Hips and both legs | deep | 1.017 | 1.05 |
| Whole body | wide | 1.972 | 2 |

## Turning the head

Turned by 40°. How deep the head and the upper torso sink into each other, without the neck.

| Head | Studs |
|---|---|
| straight | 0.000 |
| up | 0.018 |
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
| Accent | 6% | 10% to 15% |
| Skin | 7% | 10% to 20% |

| Color | Hex | Share of the surface |
|---|---|---|
| Mulberry | `#7A3157` | 37% |
| Graphite | `#3B4152` | 12% |
| Cocoa | `#5E4334` | 7% |
| Skin Olive | `#C2966C` | 7% |
| Ink | `#262B40` | 6% |
| Leather | `#54403A` | 6% |
| Mulberry Light | `#924870` | 5% |
| Branch | `#62B811` | 4% |
| Gunmetal Light | `#6B7180` | 4% |
| Moss | `#4E5A2E` | 3% |
| Mulberry Dark | `#5E2342` | 3% |
| Pine Dark | `#1F453B` | 1% |
| Moss Light | `#63703F` | 1% |
| Branch Dark | `#4A8F0C` | 1% |
| Cocoa Light | `#735545` | 1% |
| Branch Light | `#7CCB34` | 1% |
| Hair Ginger Dark | `#96431F` | 1% |
| Skin Olive Dark | `#A47C56` | 0% |
| Gunmetal | `#555B6A` | 0% |
| Moss Dark | `#3C4622` | 0% |
| Hair Ginger | `#B9582B` | 0% |
| Hair Black | `#2B2422` | 0% |
| Skin Olive Light | `#D3AA82` | 0% |
| Cream Light | `#F5EDDC` | 0% |
| Hair Blonde | `#D0A552` | 0% |
| Hair Brown | `#4E3529` | 0% |
| Cream | `#E9DDC6` | 0% |
| Hair Brown Light | `#674838` | 0% |

## Files

- `branch.glb`: opened again in an empty scene, the same as the original
- `branch.fbx`: opened again in an empty scene, the same as the original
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

- Head_Geo near (0.00, -0.07, 4.44): only 0.040 studs thick, which may look spindly
- Head_Geo near (0.19, -0.19, 4.06): only 0.035 studs thick, which may look spindly
- Head_Geo near (-0.03, -0.20, 4.00): only 0.048 studs thick, which may look spindly
- Head_Geo near (0.21, -0.37, 4.47): only 0.030 studs thick, which may look spindly
- Head_Geo near (-0.16, -0.37, 4.47): only 0.030 studs thick, which may look spindly
- Head_Geo near (0.19, -0.37, 4.64): only 0.022 studs thick, which may look spindly
- Head_Geo near (-0.19, -0.37, 4.63): only 0.022 studs thick, which may look spindly
- Head_Geo near (0.30, -0.33, 4.50): only 0.023 studs thick, which may look spindly
- Head_Geo near (0.32, -0.21, 4.47): only 0.025 studs thick, which may look spindly
- Head_Geo near (-0.30, -0.33, 4.50): only 0.023 studs thick, which may look spindly
- Head_Geo near (-0.32, -0.21, 4.46): only 0.023 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.42, 3.47): only 0.040 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.51, 3.47): only 0.042 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.51, 3.44): only 0.042 studs thick, which may look spindly
- UpperTorso_Geo near (-0.20, 0.51, 3.38): only 0.030 studs thick, which may look spindly
- UpperTorso_Geo near (-0.14, 0.52, 3.33): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (-0.27, 0.52, 3.31): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (0.20, 0.51, 3.38): only 0.030 studs thick, which may look spindly
- UpperTorso_Geo near (0.27, 0.52, 3.33): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (0.14, 0.52, 3.31): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (-0.00, -0.01, 3.65): only 0.048 studs thick, which may look spindly
- UpperTorso_Geo near (-0.14, 0.52, 3.52): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (-0.26, 0.52, 3.51): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (-0.20, 0.52, 3.60): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (0.21, 0.52, 3.53): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (0.17, 0.50, 3.60): only 0.027 studs thick, which may look spindly
- UpperTorso_Geo near (0.24, 0.50, 3.60): only 0.027 studs thick, which may look spindly
- UpperTorso_Geo near (-0.13, -0.36, 2.98): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (-0.02, -0.37, 2.98): only 0.023 studs thick, which may look spindly
- UpperTorso_Geo near (0.10, -0.36, 3.00): only 0.033 studs thick, which may look spindly
- UpperTorso_Geo near (0.14, -0.36, 2.96): only 0.027 studs thick, which may look spindly
- UpperTorso_Geo near (0.06, -0.36, 2.97): only 0.027 studs thick, which may look spindly
- UpperTorso_Geo near (0.14, -0.37, 3.05): only 0.027 studs thick, which may look spindly
- UpperTorso_Geo near (0.06, -0.37, 3.06): only 0.027 studs thick, which may look spindly
- UpperTorso_Geo near (0.12, -0.37, 3.13): only 0.028 studs thick, which may look spindly
- UpperTorso_Geo near (0.06, -0.37, 3.14): only 0.028 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.40, 3.14): only 0.050 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.53, 3.01): only 0.040 studs thick, which may look spindly
- LowerTorso_Geo near (0.34, -0.32, 2.30): only 0.026 studs thick, which may look spindly
- LowerTorso_Geo near (0.00, -0.35, 2.38): only 0.032 studs thick, which may look spindly
- LowerTorso_Geo near (-0.32, -0.48, 2.45): only 0.025 studs thick, which may look spindly
- LowerTorso_Geo near (-0.26, -0.45, 2.45): only 0.023 studs thick, which may look spindly
- LowerTorso_Geo near (-0.28, -0.37, 2.47): only 0.025 studs thick, which may look spindly
- LowerTorso_Geo near (-0.37, -0.37, 2.47): only 0.023 studs thick, which may look spindly
- LowerTorso_Geo near (-0.39, -0.45, 2.45): only 0.024 studs thick, which may look spindly
- LowerTorso_Geo near (-0.29, -0.41, 2.49): only 0.025 studs thick, which may look spindly
- LeftHand_Geo near (0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- LeftHand_Geo near (0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- LeftUpperLeg_Geo near (0.25, -0.01, 1.79): only 0.034 studs thick, which may look spindly
- RightUpperLeg_Geo near (-0.25, 0.01, 1.79): only 0.034 studs thick, which may look spindly
- Accent: 6% of the visible surface, the target is 10% to 15%
- Skin: 7% of the visible surface, the target is 10% to 20%

## Notes

- Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.
- Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.

## Known problems

- Skin is 7.17% of the visible surface, below the target of 10%: only the face and the hands are bare, as the request describes.
- Accent is 5.87%, below the target of 10%. The edge of the headscarf is thin and ends at the cheeks, and the hem of the coat is half as high as before. The Blender session chose this for the look; the main session still has to agree.
- The headscarf has an accent edge only along the face. The sketch also shows one at the back of the neck, which would lie behind the greenhouse.
- The chin is round, so the opening of the headscarf ends in a wide curve below it. The point comes from the two layers that cross under the chin, not from the opening itself.
- Below the bun of hair the headscarf goes in towards the nape, because the greenhouse needs that room when she looks up. From the side there is a step there, not one flowing line.
- Some light folds at the sides of the headscarf start with a blunt top.
- Looking up 40 degrees, the headscarf rests against the greenhouse roof and sinks 0.018 studs into the back or greenhouse, within the limit of 0.02.
- The coat below the hips is two solid halves on the upper legs. While running and crouching they come apart at the split, and the apron with them.
- While crouching, the coat on the raised leg covers part of the belt.
- The greenhouse roof stays below the head, because the headscarf has to clear it when she looks up. Straight from behind the round roof lies within the outline of the body, and from the side the outline shows a block, not a curve.
- The greenhouse has a dark glass band over its roof and sides, besides the four windows at the back.
- While aiming, the right hand and forearm cover the tools and the thyme in the pocket.
- Her age shows only in the lines beside the eyes and the mouth. From a distance she can look younger than fifty.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
