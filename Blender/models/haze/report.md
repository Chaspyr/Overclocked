# haze

**Result:** all automatic checks passed

**Request:** `Blender/requests/002-haze.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 2.00 × 1.22 × 5.15 | 2 × 1.2 × 5.15 |
| Triangles | 9,026 | at most 10,000 |
| Kind | agent | |
| Origin | custom | |
| Build rounds | 12 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `Head_Geo` | 3,642 | 0, 0, 0 |  |
| `UpperTorso_Geo` | 1,204 | 0, 0, 0 |  |
| `LowerTorso_Geo` | 540 | 0, 0, 0 |  |
| `LeftUpperArm_Geo` | 316 | 0, 0, 0 |  |
| `LeftLowerArm_Geo` | 372 | 0, 0, 0 |  |
| `LeftHand_Geo` | 344 | 0, 0, 0 |  |
| `RightUpperArm_Geo` | 172 | 0, 0, 0 |  |
| `RightLowerArm_Geo` | 212 | 0, 0, 0 |  |
| `RightHand_Geo` | 344 | 0, 0, 0 |  |
| `LeftUpperLeg_Geo` | 196 | 0, 0, 0 |  |
| `LeftLowerLeg_Geo` | 368 | 0, 0, 0 |  |
| `LeftFoot_Geo` | 376 | 0, 0, 0 |  |
| `RightUpperLeg_Geo` | 196 | 0, 0, 0 |  |
| `RightLowerLeg_Geo` | 368 | 0, 0, 0 |  |
| `RightFoot_Geo` | 376 | 0, 0, 0 |  |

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
| Head | 3,642 | 4,000 |
| Torso | 1,744 | 1,750 |
| Left arm | 1,032 | 1,248 |
| Left leg | 940 | 1,248 |
| Right arm | 728 | 1,248 |
| Right leg | 940 | 1,248 |

## Largest sizes

| Part | | Result | At most |
|---|---|---|---|
| Head with hair and headphones | wide | 1.190 | 1.2 |
| Head with hair and headphones | deep | 1.165 | 1.25 |
| Head with hair and headphones | high | 5.149 | 5.15 |
| Torso without arms, tank and hood | wide | 1.383 | 1.5 |
| Torso without arms, tank and hood | deep | 1.000 | 1.05 |
| Torso with hood, without tank | wide | 1.383 | 1.5 |
| Torso with hood, without tank | deep | 1.060 | 1.15 |
| Tank | wide | 0.890 | 0.9 |
| Tank | to the back (y) | 0.556 | 0.555 |
| Hips and both legs with boots | wide | 1.288 | 1.35 |
| Hips and both legs with boots | deep | 1.014 | 1.05 |
| Whole body with arms and hands | wide | 1.999 | 2 |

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
| Accent | 7% | 10% to 15% |
| Skin | 12% | 10% to 20% |

| Color | Hex | Share of the surface |
|---|---|---|
| Plum | `#5B3A5E` | 20% |
| Pine | `#2B5A4E` | 13% |
| Skin Pale | `#EBC3AB` | 10% |
| Leather | `#54403A` | 9% |
| Ink | `#262B40` | 8% |
| Haze | `#7B5CF0` | 7% |
| Graphite | `#3B4152` | 6% |
| Gunmetal Light | `#6B7180` | 5% |
| Hair Blonde | `#D0A552` | 4% |
| Gunmetal | `#555B6A` | 4% |
| Pine Light | `#3A7464` | 3% |
| Hair Blonde Light | `#E0BC72` | 3% |
| Skin Pale Dark | `#D3A78F` | 2% |
| Hair Blonde Dark | `#AD853B` | 1% |
| Pine Dark | `#1F453B` | 1% |
| Plum Dark | `#4A2E4D` | 1% |
| Mist Dark | `#A6ADB5` | 1% |
| Mist | `#C3C9CF` | 1% |
| Plum Light | `#6E4A71` | 1% |
| Mist Light | `#DADFE3` | 0% |
| Skin Pale Light | `#F4D6C4` | 0% |
| Cream | `#E9DDC6` | 0% |
| Cream Light | `#F5EDDC` | 0% |

## Files

- `haze.glb`: opened again in an empty scene, the same as the original
- `haze.fbx`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_face.png`
- `preview_6_bent.png`
- `preview_7_head.png`
- `preview_8_walls.png`

## Warnings

- Head_Geo near (0.21, -0.37, 4.45): only 0.030 studs thick, which may look spindly
- Head_Geo near (-0.16, -0.37, 4.45): only 0.030 studs thick, which may look spindly
- Head_Geo near (0.21, -0.38, 4.62): only 0.024 studs thick, which may look spindly
- Head_Geo near (-0.20, 0.00, 4.79): only 0.040 studs thick, which may look spindly
- Head_Geo near (-0.21, -0.38, 4.62): only 0.024 studs thick, which may look spindly
- Head_Geo near (-0.24, 0.05, 4.74): only 0.029 studs thick, which may look spindly
- Head_Geo near (0.33, -0.24, 4.48): only 0.025 studs thick, which may look spindly
- Head_Geo near (0.35, -0.22, 4.43): only 0.021 studs thick, which may look spindly
- Head_Geo near (-0.33, -0.24, 4.48): only 0.025 studs thick, which may look spindly
- Head_Geo near (-0.27, 0.10, 4.69): only 0.035 studs thick, which may look spindly
- Head_Geo near (-0.35, -0.22, 4.43): only 0.021 studs thick, which may look spindly
- Head_Geo near (0.45, 0.09, 4.41): only 0.036 studs thick, which may look spindly
- Head_Geo near (0.41, -0.21, 4.45): only 0.026 studs thick, which may look spindly
- Head_Geo near (-0.40, -0.23, 4.44): only 0.026 studs thick, which may look spindly
- Head_Geo near (-0.02, 0.17, 4.73): only 0.046 studs thick, which may look spindly
- Head_Geo near (-0.50, 0.06, 4.42): only 0.047 studs thick, which may look spindly
- Head_Geo near (0.43, 0.34, 4.40): only 0.047 studs thick, which may look spindly
- Head_Geo near (-0.06, 0.41, 4.50): only 0.046 studs thick, which may look spindly
- Head_Geo near (0.11, -0.03, 4.82): only 0.035 studs thick, which may look spindly
- Head_Geo near (0.04, -0.04, 4.82): only 0.037 studs thick, which may look spindly
- Head_Geo near (0.18, -0.01, 4.80): only 0.036 studs thick, which may look spindly
- Head_Geo near (-0.07, -0.03, 4.82): only 0.043 studs thick, which may look spindly
- Head_Geo near (0.23, 0.03, 4.78): only 0.043 studs thick, which may look spindly
- Head_Geo near (-0.15, -0.02, 4.81): only 0.027 studs thick, which may look spindly
- Head_Geo near (0.00, -0.06, 4.41): only 0.027 studs thick, which may look spindly
- Head_Geo near (0.27, 0.08, 4.70): only 0.047 studs thick, which may look spindly
- Head_Geo near (0.25, 0.13, 4.65): only 0.049 studs thick, which may look spindly
- Head_Geo near (-0.25, 0.13, 4.65): only 0.047 studs thick, which may look spindly
- Head_Geo near (-0.22, 0.31, 4.60): only 0.050 studs thick, which may look spindly
- UpperTorso_Geo near (-0.33, -0.34, 3.40): only 0.042 studs thick, which may look spindly
- UpperTorso_Geo near (0.00, 0.51, 2.76): only 0.022 studs thick, which may look spindly
- UpperTorso_Geo near (0.01, 0.53, 2.77): only 0.026 studs thick, which may look spindly
- UpperTorso_Geo near (0.09, -0.35, 3.32): only 0.037 studs thick, which may look spindly
- UpperTorso_Geo near (-0.09, -0.35, 3.30): only 0.037 studs thick, which may look spindly
- LowerTorso_Geo near (0.35, -0.31, 2.25): only 0.044 studs thick, which may look spindly
- LowerTorso_Geo near (0.39, -0.28, 2.16): only 0.046 studs thick, which may look spindly
- LowerTorso_Geo near (0.43, -0.25, 2.15): only 0.046 studs thick, which may look spindly
- LowerTorso_Geo near (0.46, -0.22, 2.17): only 0.046 studs thick, which may look spindly
- LowerTorso_Geo near (0.00, -0.35, 2.36): only 0.050 studs thick, which may look spindly
- LowerTorso_Geo near (0.14, -0.36, 2.25): only 0.044 studs thick, which may look spindly
- LowerTorso_Geo near (0.16, -0.36, 2.15): only 0.032 studs thick, which may look spindly
- LowerTorso_Geo near (0.19, -0.35, 2.14): only 0.032 studs thick, which may look spindly
- LowerTorso_Geo near (0.23, -0.35, 2.14): only 0.032 studs thick, which may look spindly
- LowerTorso_Geo near (0.27, -0.35, 2.15): only 0.032 studs thick, which may look spindly
- LeftHand_Geo near (0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- LeftHand_Geo near (0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- LeftHand_Geo near (0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.77, 0.01, 2.10): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.77, -0.07, 2.09): only 0.050 studs thick, which may look spindly
- RightHand_Geo near (-0.78, 0.09, 2.11): only 0.049 studs thick, which may look spindly
- RightHand_Geo near (-0.79, -0.15, 2.09): only 0.049 studs thick, which may look spindly
- LeftFoot_Geo near (0.37, -0.24, 0.37): only 0.036 studs thick, which may look spindly
- LeftFoot_Geo near (0.36, -0.17, 0.41): only 0.036 studs thick, which may look spindly
- RightFoot_Geo near (-0.37, -0.24, 0.37): only 0.036 studs thick, which may look spindly
- RightFoot_Geo near (-0.36, -0.17, 0.41): only 0.036 studs thick, which may look spindly
- Accent: 7% of the visible surface, the target is 10% to 15%

## Notes

- Left hand: with the arm hanging, the middle of a bar 0.2 thick lies at (0.705, -0.03, 2.165) in Blender. The bar runs from front to back, along Y.
- Right hand: the same at (-0.705, -0.03, 2.165). Both are the hold points of Surge.
- Tip of the Coolant nozzle, on the left lower arm: about (0.912, -0.14, 2.435) in Blender, on the front and outside of the wrist, pointing down along the arm.
- Opening of the kettle spout, on the upper torso, for a puff of steam: about (-0.392, 0.415, 3.39) in Blender, pointing up and to her right.

## Known problems

- Haze covers about 7% of the visible surface, below the target of 10% to 15%. Socks, canisters and tank are Gunmetal with one narrow band, and a wider hose or band would spoil the shapes.
- Close up, under about 3 studs, the side of the cheek and the jaw still show a few facets that lie almost in one plane. From 6 studs they are barely visible.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
