# byte

**Result:** all automatic checks passed

**Request:** `Blender/requests/020-byte-branch.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 2.00 × 1.15 × 5.15 | 2 × 1.2 × 5.15 |
| Triangles | 8,250 | at most 10,000 |
| Kind | agent | |
| Origin | custom | |
| Build rounds | 10 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `Head_Geo` | 2,888 | 0, 0, 0 |  |
| `UpperTorso_Geo` | 1,198 | 0, 0, 0 |  |
| `LowerTorso_Geo` | 496 | 0, 0, 0 |  |
| `LeftUpperArm_Geo` | 188 | 0, 0, 0 |  |
| `LeftLowerArm_Geo` | 468 | 0, 0, 0 |  |
| `LeftHand_Geo` | 344 | 0, 0, 0 |  |
| `LeftUpperLeg_Geo` | 212 | 0, 0, 0 |  |
| `LeftLowerLeg_Geo` | 244 | 0, 0, 0 |  |
| `LeftFoot_Geo` | 476 | 0, 0, 0 |  |
| `RightUpperArm_Geo` | 188 | 0, 0, 0 |  |
| `RightLowerArm_Geo` | 272 | 0, 0, 0 |  |
| `RightHand_Geo` | 344 | 0, 0, 0 |  |
| `RightUpperLeg_Geo` | 212 | 0, 0, 0 |  |
| `RightLowerLeg_Geo` | 244 | 0, 0, 0 |  |
| `RightFoot_Geo` | 476 | 0, 0, 0 |  |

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
| Head | 2,888 | 4,000 |
| Torso | 1,694 | 1,750 |
| Left arm | 1,000 | 1,248 |
| Left leg | 932 | 1,248 |
| Right arm | 804 | 1,248 |
| Right leg | 932 | 1,248 |

## Largest sizes

| Part | | Result | At most |
|---|---|---|---|
| Head with hair, knot and glasses | wide | 1.033 | 1.2 |
| Head with hair, knot and glasses | deep | 1.060 | 1.25 |
| Head with hair, knot and glasses | high | 5.147 | 5.15 |
| Torso without arms, pack, collar and straps | wide | 1.350 | 1.5 |
| Torso without arms, pack, collar and straps | deep | 0.889 | 1.05 |
| Torso with collar and straps, without pack | wide | 1.350 | 1.5 |
| Torso with collar and straps, without pack | deep | 0.910 | 1.15 |
| Pack with key | wide | 0.890 | 0.9 |
| Pack with key | to the back (y) | 0.551 | 0.555 |
| Hips and both legs with belt gear and shoes | wide | 1.226 | 1.35 |
| Hips and both legs with belt gear and shoes | deep | 1.031 | 1.05 |
| Whole body with arms and hands | wide | 2.000 | 2 |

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
| Canvas | `#5F5230` | 18% |
| Midnight | `#2E3566` | 14% |
| Leather | `#54403A` | 11% |
| Skin Fair | `#D9A587` | 11% |
| Ink | `#262B40` | 8% |
| Hair Black | `#2B2422` | 6% |
| Byte | `#FDCBF8` | 6% |
| Byte Dark | `#D99CD4` | 4% |
| Midnight Light | `#434B82` | 4% |
| Midnight Dark | `#22284E` | 4% |
| Canvas Light | `#77683F` | 4% |
| Graphite | `#3B4152` | 3% |
| Hair Black Light | `#40363A` | 2% |
| Skin Fair Dark | `#BF8A6C` | 2% |
| Canvas Dark | `#494024` | 2% |
| Gunmetal | `#555B6A` | 1% |
| Gunmetal Light | `#6B7180` | 1% |
| Skin Fair Light | `#E8BCA1` | 0% |
| Hair Blonde | `#D0A552` | 0% |
| Cream Light | `#F5EDDC` | 0% |

## Files

- `byte.glb`: opened again in an empty scene, the same as the original
- `byte.fbx`: opened again in an empty scene, the same as the original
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

- Head_Geo near (0.00, -0.06, 4.40): only 0.025 studs thick, which may look spindly
- Head_Geo near (0.22, -0.38, 4.45): only 0.029 studs thick, which may look spindly
- Head_Geo near (-0.17, -0.38, 4.45): only 0.029 studs thick, which may look spindly
- Head_Geo near (-0.10, -0.42, 4.18): only 0.025 studs thick, which may look spindly
- Head_Geo near (0.21, -0.37, 4.65): only 0.027 studs thick, which may look spindly
- Head_Geo near (-0.21, -0.37, 4.66): only 0.028 studs thick, which may look spindly
- Head_Geo near (0.45, 0.09, 4.40): only 0.036 studs thick, which may look spindly
- Head_Geo near (-0.45, 0.09, 4.40): only 0.036 studs thick, which may look spindly
- Head_Geo near (0.17, -0.18, 4.79): only 0.041 studs thick, which may look spindly
- Head_Geo near (-0.08, -0.24, 4.78): only 0.035 studs thick, which may look spindly
- Head_Geo near (-0.21, -0.24, 4.81): only 0.046 studs thick, which may look spindly
- Head_Geo near (0.32, 0.11, 4.52): only 0.044 studs thick, which may look spindly
- Head_Geo near (-0.23, 0.34, 4.47): only 0.044 studs thick, which may look spindly
- Head_Geo near (-0.04, 0.36, 4.43): only 0.024 studs thick, which may look spindly
- Head_Geo near (0.20, -0.48, 4.42): only 0.034 studs thick, which may look spindly
- Head_Geo near (0.43, -0.21, 4.52): only 0.028 studs thick, which may look spindly
- Head_Geo near (-0.20, -0.48, 4.42): only 0.034 studs thick, which may look spindly
- Head_Geo near (-0.43, -0.21, 4.52): only 0.028 studs thick, which may look spindly
- Head_Geo near (0.00, -0.49, 4.47): only 0.025 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.40, 3.57): only 0.034 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.42, 2.94): only 0.048 studs thick, which may look spindly
- UpperTorso_Geo near (0.17, -0.37, 3.18): only 0.042 studs thick, which may look spindly
- UpperTorso_Geo near (0.23, -0.36, 3.21): only 0.050 studs thick, which may look spindly
- UpperTorso_Geo near (0.29, -0.36, 3.19): only 0.040 studs thick, which may look spindly
- LowerTorso_Geo near (0.00, -0.35, 2.36): only 0.050 studs thick, which may look spindly
- LowerTorso_Geo near (-0.27, -0.49, 2.34): only 0.035 studs thick, which may look spindly
- LowerTorso_Geo near (-0.18, -0.47, 2.30): only 0.036 studs thick, which may look spindly
- LowerTorso_Geo near (0.35, -0.44, 2.30): only 0.027 studs thick, which may look spindly
- LeftLowerArm_Geo near (0.93, -0.09, 2.55): only 0.027 studs thick, which may look spindly
- LeftHand_Geo near (0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- RightHand_Geo near (-0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- RightHand_Geo near (-0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly

## Notes

- Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.
- Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.
- Mouse: the tin mouse on the lower torso stands on (-0.318, -0.4, 2.235) in Blender.
- Playback: the speaker on the lower torso lies around (0.322, -0.385, 2.3) in Blender.
- Multitask: the wind-up key on the upper torso lies around (0, 0.48, 3.272) in Blender. It is part of the mesh of the upper torso.

## Known problems

- The accent is 9.95% of the visible surface, just below the 10% to 15%, because the key became thinner. The Blender session chose this for the look; the main session still has to agree. The laces also go once around the shoe, like the band in the sketch.
- From 100 studs the key is a clear pink shape with two wings, but each hole is only one or two pixels: a darker spot. From 60 studs the holes are clear.
- From above at about 35 degrees or steeper, the top of the frames covers part of the eyes. From about 35 degrees aside, the frame covers a narrow strip of the far iris on the side of the nose. The pupil stays visible.
- While aiming, the right forearm lies on the chest: the wrist covers most of the second button, and the hand hides the tools in the left pocket. This comes from the hold.
- The frames and their arms lie directly against skin, the one exception for the accent. The rings rest against the sides of the nose.
- The tooth is on purpose only a sliver behind the lips at his right corner. From 16 studs it is at most one lighter pixel, and from farther away it does not show.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
