# tin_mouse

**Result:** all automatic checks passed

**Request:** `Blender/requests/024-byte-branch-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.36 × 0.64 × 0.44 | 0.36 × 0.64 × 0.44 |
| Triangles | 888 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `tin_mouse` | 704 | 0, 0, 0 |  |
| `tin_mouse_key` | 184 | 0, 0.075, 0.1525 | turns 90° around Z |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(-0.109, -0.109, 0.055) * CFrame.Angles(0, math.rad(-155), 0) * CFrame.Angles(0, 0, math.rad(-52.5)) * CFrame.Angles(math.rad(-128.1), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.72, -1.75) * CFrame.Angles(0, math.rad(-88), 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95)`
- The same hold in Blender: at (0.109, 0.055, -0.109), turned (128.1, -52.5, -155.0) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Byte | palm | 0.029 | touches | 2% |
| Byte | index finger | 0.024 | touches | 5% |
| Byte | middle finger | 0.017 | touches | 3% |
| Byte | ring finger | 0.003 | touches | 1% |
| Byte | little finger | 0.000 | 0.028 | 0% |
| Byte | thumb | 0.026 | touches | 10% |

- Byte: 36% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 39° |
| in first person | 0.000 | 44° |

**The key** was turned all the way around in steps of 15 degrees. Outside its shaft (radius 0.045) it stays at least 0.013 away from everything else: 0° 0.015, 15° 0.014, 30° 0.013, 45° 0.014, 60° 0.015, 75° 0.014, 90° 0.013, 105° 0.014, 120° 0.015, 135° 0.014, 150° 0.013, 165° 0.014, 180° 0.015, 195° 0.014, 210° 0.013, 225° 0.014, 240° 0.015, 255° 0.014, 270° 0.013, 285° 0.014, 300° 0.015, 315° 0.014, 330° 0.013, 345° 0.014.

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 38% of the height of the screen away, and that of the arm 39%. The object covers 65% to 79% of the width from the left and 69% to 92% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Ink | `#262B40` | 44% |
| Gunmetal Light | `#6B7180` | 31% |
| Gunmetal | `#555B6A` | 14% |
| Byte Dark | `#D99CD4` | 6% |
| Byte | `#FDCBF8` | 5% |

## Files

- `tin_mouse.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_moving.png`
- `preview_6_game.png`

## Warnings

- tin_mouse near (-0.13, 0.01, -0.08): only 0.032 studs thick, which may look spindly
- tin_mouse near (-0.09, 0.18, -0.08): only 0.032 studs thick, which may look spindly
- tin_mouse near (0.13, 0.01, -0.08): only 0.032 studs thick, which may look spindly
- tin_mouse near (0.09, 0.18, -0.08): only 0.032 studs thick, which may look spindly
- tin_mouse near (0.00, 0.00, -0.01): only 0.040 studs thick, which may look spindly
- tin_mouse near (0.10, -0.11, 0.08): only 0.024 studs thick, which may look spindly
- tin_mouse near (-0.10, -0.11, 0.08): only 0.024 studs thick, which may look spindly
- tin_mouse near (0.00, -0.29, -0.12): only 0.046 studs thick, which may look spindly
- tin_mouse near (-0.06, -0.20, -0.06): only 0.038 studs thick, which may look spindly
- tin_mouse near (0.06, -0.20, -0.06): only 0.038 studs thick, which may look spindly
- tin_mouse_key near (0.00, 0.08, 0.09): only 0.045 studs thick, which may look spindly
- tin_mouse_key near (0.08, 0.08, 0.15): only 0.027 studs thick, which may look spindly
- tin_mouse_key near (-0.08, 0.08, 0.15): only 0.027 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **Hold:** from below. The palm lies under the base, the fingers go up along the mouse's own left side, and the thumb lies under the base on the other side. Ears, eyes, nose and key stay free.
- **In first person** the mouse is turned 88 degrees, so its nose points to the right of the player. Straight ahead, the key covers the ears and nobody can tell what it is.
- **The wings of the key are dark,** with an accent shaft. In the accent they ran together with the ears from 30 studs.
- **The wheels don't touch the ground.** They end 0.02 above the flat bottom, and don't turn.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
