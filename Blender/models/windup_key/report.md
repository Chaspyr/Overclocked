# windup_key

**Result:** all automatic checks passed

**Request:** `Blender/requests/024-byte-branch-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.66 × 0.20 × 0.84 | 0.66 × 0.16 × 0.8 |
| Triangles | 772 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `windup_key` | 772 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(-0.063, -0.155, -0.038) * CFrame.Angles(0, math.rad(29.6), 0) * CFrame.Angles(0, 0, math.rad(-0.1)) * CFrame.Angles(math.rad(94.3), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.72, -1.75) * CFrame.Angles(0, math.rad(-20), 0) * CFrame.Angles(math.rad(10), 0, 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95)`
- The same hold in Blender: at (0.063, -0.038, -0.155), turned (-94.3, -0.1, 29.6) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Byte | palm | 0.025 | touches | 11% |
| Byte | index finger | 0.000 | touches | 0% |
| Byte | middle finger | 0.000 | 0.001 | 0% |
| Byte | ring finger | 0.000 | 0.003 | 0% |
| Byte | little finger | 0.000 | 0.004 | 0% |
| Byte | thumb | 0.019 | touches | 8% |

- Byte: 79% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 20° |
| in first person | 0.000 | 11° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 30% of the height of the screen away, and that of the arm 41%. The object covers 64% to 82% of the width from the left and 62% to 98% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Byte Dark | `#D99CD4` | 27% |
| Gunmetal | `#555B6A` | 26% |
| Byte | `#FDCBF8` | 23% |
| Gunmetal Light | `#6B7180` | 19% |
| Ink | `#262B40` | 5% |

## Files

- `windup_key.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- windup_key near (0.18, 0.00, 0.25): only 0.047 studs thick, which may look spindly
- windup_key near (-0.18, 0.00, 0.25): only 0.047 studs thick, which may look spindly
- windup_key near (0.00, -0.06, 0.17): only 0.041 studs thick, which may look spindly
- windup_key near (0.00, 0.06, 0.17): only 0.041 studs thick, which may look spindly
- windup_key near (0.00, -0.06, 0.24): only 0.041 studs thick, which may look spindly
- windup_key near (0.00, 0.06, 0.24): only 0.041 studs thick, which may look spindly
- windup_key near (0.00, 0.00, 0.05): only 0.032 studs thick, which may look spindly
- windup_key near (0.00, 0.00, -0.20): only 0.038 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **Hold:** the hand closes around the shaft with the thumb up, just below the collar. Both wings with their holes stay free above it, and the square end sticks out below the little finger.
- **Size:** 0.84 high and 0.20 deep, within the 0.05 of the request. The shaft is 0.18 thick, because the palm would not touch a thinner one, and the extra height keeps the square end visible below the hand.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
