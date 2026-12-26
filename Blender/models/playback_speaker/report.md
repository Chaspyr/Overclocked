# playback_speaker

**Result:** all automatic checks passed

**Request:** `Blender/requests/024-byte-branch-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.51 × 0.36 × 0.54 | 0.5 × 0.36 × 0.5 |
| Triangles | 888 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `playback_speaker` | 888 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0.088, -0.233, -0.037) * CFrame.Angles(0, math.rad(-38.9), 0) * CFrame.Angles(0, 0, math.rad(-53.9)) * CFrame.Angles(math.rad(45.7), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.72, -1.75) * CFrame.Angles(0, math.rad(-6), 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95)`
- The same hold in Blender: at (-0.088, -0.037, -0.233), turned (-45.7, -53.9, -38.9) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Byte | palm | 0.028 | touches | 2% |
| Byte | index finger | 0.007 | touches | 2% |
| Byte | middle finger | 0.022 | touches | 11% |
| Byte | ring finger | 0.025 | touches | 13% |
| Byte | little finger | 0.014 | touches | 4% |
| Byte | thumb | 0.025 | touches | 8% |

- Byte: 33% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 34° |
| in first person | 0.000 | 39° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 35% of the height of the screen away, and that of the arm 51%. The object covers 66% to 79% of the width from the left and 68% to 94% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Gunmetal Light | `#6B7180` | 39% |
| Gunmetal | `#555B6A` | 31% |
| Ink | `#262B40` | 13% |
| Byte | `#FDCBF8` | 9% |
| Leather | `#54403A` | 7% |

## Files

- `playback_speaker.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- playback_speaker near (0.00, 0.00, -0.08): only 0.036 studs thick, which may look spindly
- playback_speaker near (0.00, -0.14, -0.08): only 0.028 studs thick, which may look spindly
- playback_speaker near (0.00, 0.14, -0.07): only 0.028 studs thick, which may look spindly
- playback_speaker near (0.00, 0.00, 0.14): only 0.041 studs thick, which may look spindly
- playback_speaker near (-0.23, 0.00, 0.04): only 0.036 studs thick, which may look spindly
- playback_speaker near (0.23, 0.00, 0.04): only 0.036 studs thick, which may look spindly
- playback_speaker near (-0.19, -0.12, -0.22): only 0.038 studs thick, which may look spindly
- playback_speaker near (-0.19, -0.12, 0.06): only 0.038 studs thick, which may look spindly
- playback_speaker near (0.19, -0.12, -0.22): only 0.038 studs thick, which may look spindly
- playback_speaker near (0.19, -0.12, 0.06): only 0.038 studs thick, which may look spindly
- playback_speaker near (-0.19, 0.12, 0.06): only 0.038 studs thick, which may look spindly
- playback_speaker near (0.19, 0.12, 0.06): only 0.038 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **Hold:** from below, at the lower corner on Byte's right. The fingertips end at the lower edge of the front, so the large cone, both ports and the handle stay free, and the thumb lies against the side.
- **Height:** 0.54 instead of 0.5, for a real opening in the handle. Standing on the ground at 2.4 times, its center is 0.65 above the floor.

## Known problems

- About a third of the flat of the palm touches the speaker, because the hand holds it at a corner. With the palm flat below it, the fingers cover the lower half of the large cone.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
