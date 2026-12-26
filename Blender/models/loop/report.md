# loop

**Result:** all automatic checks passed

**Request:** `Blender/requests/019-loop-banner.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 1.97 × 1.20 × 5.14 | 2 × 1.2 × 5.15 |
| Triangles | 9,300 | at most 10,000 |
| Kind | agent | |
| Origin | custom | |
| Build rounds | 10 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `Head_Geo` | 3,998 | 0, 0, 0 |  |
| `UpperTorso_Geo` | 1,346 | 0, 0, 0 |  |
| `LowerTorso_Geo` | 400 | 0, 0, 0 |  |
| `LeftUpperArm_Geo` | 204 | 0, 0, 0 |  |
| `LeftLowerArm_Geo` | 272 | 0, 0, 0 |  |
| `LeftHand_Geo` | 344 | 0, 0, 0 |  |
| `LeftUpperLeg_Geo` | 176 | 0, 0, 0 |  |
| `LeftLowerLeg_Geo` | 260 | 0, 0, 0 |  |
| `LeftFoot_Geo` | 416 | 0, 0, 0 |  |
| `RightUpperArm_Geo` | 204 | 0, 0, 0 |  |
| `RightLowerArm_Geo` | 484 | 0, 0, 0 |  |
| `RightHand_Geo` | 344 | 0, 0, 0 |  |
| `RightUpperLeg_Geo` | 176 | 0, 0, 0 |  |
| `RightLowerLeg_Geo` | 260 | 0, 0, 0 |  |
| `RightFoot_Geo` | 416 | 0, 0, 0 |  |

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
| Head | 3,998 | 4,000 |
| Torso | 1,746 | 1,750 |
| Left arm | 820 | 1,248 |
| Left leg | 852 | 1,248 |
| Right arm | 1,032 | 1,248 |
| Right leg | 852 | 1,248 |

## Largest sizes

| Part | | Result | At most |
|---|---|---|---|
| Head with curls and beard | wide | 1.171 | 1.2 |
| Head with curls and beard | deep | 1.178 | 1.25 |
| Head with curls and beard | high | 5.144 | 5.15 |
| Torso without arms, player, collar and straps | wide | 1.350 | 1.5 |
| Torso without arms, player, collar and straps | deep | 0.908 | 1.05 |
| Torso with collar and straps, without player | wide | 1.350 | 1.5 |
| Torso with collar and straps, without player | deep | 0.922 | 1.15 |
| Tape player | wide | 0.884 | 0.9 |
| Tape player | to the back (y) | 0.552 | 0.555 |
| Hips and both legs with belt gear and shoes | wide | 1.222 | 1.35 |
| Hips and both legs with belt gear and shoes | deep | 1.018 | 1.05 |
| Whole body with arms and hands | wide | 1.971 | 2 |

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
| Accent | 11% | 10% to 15% |
| Skin | 11% | 10% to 20% |

| Color | Hex | Share of the surface |
|---|---|---|
| Graphite | `#3B4152` | 17% |
| Ink | `#262B40` | 16% |
| Leather | `#54403A` | 12% |
| Loop | `#3D8D9B` | 11% |
| Hair Ginger | `#B9582B` | 9% |
| Skin Pale | `#EBC3AB` | 9% |
| Hair Ginger Dark | `#96431F` | 9% |
| Moss | `#4E5A2E` | 4% |
| Hair Ginger Light | `#CF7142` | 4% |
| Gunmetal | `#555B6A` | 3% |
| Cream | `#E9DDC6` | 2% |
| Skin Pale Dark | `#D3A78F` | 2% |
| Gunmetal Light | `#6B7180` | 1% |
| Moss Light | `#63703F` | 1% |
| Moss Dark | `#3C4622` | 0% |
| Cream Light | `#F5EDDC` | 0% |
| Skin Pale Light | `#F4D6C4` | 0% |

## Files

- `loop.glb`: opened again in an empty scene, the same as the original
- `loop.fbx`: opened again in an empty scene, the same as the original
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

- Head_Geo near (0.00, -0.08, 4.41): only 0.036 studs thick, which may look spindly
- Head_Geo near (0.00, -0.22, 4.34): only 0.031 studs thick, which may look spindly
- Head_Geo near (0.21, -0.38, 4.46): only 0.030 studs thick, which may look spindly
- Head_Geo near (-0.16, -0.38, 4.46): only 0.030 studs thick, which may look spindly
- Head_Geo near (0.01, -0.41, 4.19): only 0.026 studs thick, which may look spindly
- Head_Geo near (0.18, -0.40, 4.67): only 0.023 studs thick, which may look spindly
- Head_Geo near (-0.19, -0.38, 4.60): only 0.026 studs thick, which may look spindly
- Head_Geo near (0.07, -0.43, 4.33): only 0.035 studs thick, which may look spindly
- Head_Geo near (0.11, -0.39, 4.36): only 0.040 studs thick, which may look spindly
- Head_Geo near (0.17, -0.40, 4.33): only 0.042 studs thick, which may look spindly
- Head_Geo near (0.23, -0.39, 4.35): only 0.038 studs thick, which may look spindly
- Head_Geo near (0.25, -0.37, 4.38): only 0.035 studs thick, which may look spindly
- Head_Geo near (-0.09, -0.41, 4.35): only 0.040 studs thick, which may look spindly
- Head_Geo near (-0.15, -0.40, 4.33): only 0.042 studs thick, which may look spindly
- Head_Geo near (-0.19, -0.39, 4.36): only 0.038 studs thick, which may look spindly
- Head_Geo near (-0.23, -0.39, 4.35): only 0.035 studs thick, which may look spindly
- Head_Geo near (0.45, 0.09, 4.40): only 0.037 studs thick, which may look spindly
- Head_Geo near (-0.45, 0.09, 4.40): only 0.037 studs thick, which may look spindly
- Head_Geo near (0.33, 0.35, 4.31): only 0.047 studs thick, which may look spindly
- Head_Geo near (0.13, 0.42, 4.24): only 0.047 studs thick, which may look spindly
- Head_Geo near (-0.13, 0.42, 4.24): only 0.047 studs thick, which may look spindly
- Head_Geo near (-0.34, 0.34, 4.32): only 0.047 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.03, 3.67): only 0.045 studs thick, which may look spindly
- UpperTorso_Geo near (0.09, -0.34, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.09, -0.34, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.26, -0.33, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.26, -0.33, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.45, -0.25, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.45, -0.25, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.50, -0.08, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.50, -0.08, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.50, 0.10, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.50, 0.10, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.44, 0.27, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.44, 0.27, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.26, 0.34, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.26, 0.34, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.08, 0.34, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.08, 0.34, 2.81): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.09, -0.35, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.09, -0.35, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.27, -0.33, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.27, -0.33, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.46, -0.26, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.46, -0.26, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.51, -0.09, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.51, -0.09, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.51, 0.09, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.51, 0.09, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.45, 0.26, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (-0.45, 0.26, 3.21): only 0.043 studs thick, which may look spindly
- UpperTorso_Geo near (0.12, -0.27, 3.51): only 0.031 studs thick, which may look spindly
- UpperTorso_Geo near (-0.12, -0.27, 3.51): only 0.033 studs thick, which may look spindly
- LowerTorso_Geo near (0.00, -0.35, 2.36): only 0.050 studs thick, which may look spindly
- LowerTorso_Geo near (-0.31, -0.37, 2.39): only 0.050 studs thick, which may look spindly
- LeftHand_Geo near (0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- LeftHand_Geo near (0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- LeftFoot_Geo near (0.36, -0.20, 0.39): only 0.050 studs thick, which may look spindly
- LeftFoot_Geo near (0.36, -0.12, 0.43): only 0.050 studs thick, which may look spindly
- LeftFoot_Geo near (0.37, -0.28, 0.36): only 0.050 studs thick, which may look spindly
- RightLowerArm_Geo near (-0.92, -0.01, 2.63): only 0.038 studs thick, which may look spindly
- RightLowerArm_Geo near (-0.83, 0.00, 2.68): only 0.046 studs thick, which may look spindly
- RightHand_Geo near (-0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- RightHand_Geo near (-0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- RightFoot_Geo near (-0.37, -0.28, 0.36): only 0.050 studs thick, which may look spindly
- RightFoot_Geo near (-0.36, -0.20, 0.39): only 0.050 studs thick, which may look spindly
- RightFoot_Geo near (-0.36, -0.12, 0.43): only 0.050 studs thick, which may look spindly

## Notes

- Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.
- Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.
- Undo: the cassette tape on the lower torso lies around (-0.312, -0.366, 2.325) in Blender.
- Kick: the piston on the right lower arm points down along the arm. Its end lies at about (-0.921, -0.012, 2.512) in Blender.
- Refresh: the reels on the upper torso turn around the Y axis, with their middles at (±0.224, 0.53, 3.606) in Blender. They are part of the mesh of the upper torso.

## Known problems

- Straight from behind the two reels lie in front of the shoulders and the collar. In color they read well, but as a black outline they only show as two bumps beside the neck. From an angle and from the side they do stand out.
- The piston on the right forearm is small, 0.25 studs long, to stay clear of the hand and the weapon. Farther away only its accent ring can be told apart.
- The diamonds blur into the bands from about 60 studs.
- From straight above, and from behind with the head tilted back, a tiny spot of skin at his right temple still shows between two curls. It is face below the hairline, not the skull under the hair.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
