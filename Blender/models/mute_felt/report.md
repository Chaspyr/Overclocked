# mute_felt

**Result:** all automatic checks passed

**Request:** `Blender/requests/023-loop-banner-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.75 × 0.16 × 0.75 | 0.75 × 0.16 × 0.75 |
| Triangles | 896 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `mute_felt` | 896 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(-0.065, -0.179, -0.031) * CFrame.Angles(0, math.rad(-110.3), 0) * CFrame.Angles(0, 0, math.rad(-113.9)) * CFrame.Angles(math.rad(-23.8), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.75, -1.75) * CFrame.Angles(0, math.rad(-4), 0) * CFrame.Angles(math.rad(-10), 0, 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95) * CFrame.Angles(0, math.rad(15), 0)`
- The same hold in Blender: at (0.065, -0.031, -0.179), turned (23.8, -113.9, -110.3) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Banner | palm | 0.030 | touches | 5% |
| Banner | index finger | 0.000 | 0.014 | 0% |
| Banner | middle finger | 0.000 | 0.008 | 0% |
| Banner | ring finger | 0.007 | touches | 1% |
| Banner | little finger | 0.011 | touches | 3% |
| Banner | thumb | 0.001 | touches | 0% |

- Banner: 46% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 38° |
| in first person | 0.000 | 11° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 28% of the height of the screen away, and that of the arm 45%. The object covers 63% to 82% of the width from the left and 65% to 98% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Banner Dark | `#A24FC8` | 34% |
| Banner | `#CC70F2` | 33% |
| Ink | `#262B40` | 21% |
| Cream | `#E9DDC6` | 12% |

## Files

- `mute_felt.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- mute_felt near (0.25, -0.06, -0.05): only 0.023 studs thick, which may look spindly
- mute_felt near (0.24, -0.06, 0.08): only 0.023 studs thick, which may look spindly
- mute_felt near (0.07, 0.06, 0.25): only 0.023 studs thick, which may look spindly
- mute_felt near (0.08, -0.06, 0.25): only 0.023 studs thick, which may look spindly
- mute_felt near (-0.05, 0.06, 0.25): only 0.023 studs thick, which may look spindly
- mute_felt near (-0.05, -0.06, 0.26): only 0.023 studs thick, which may look spindly
- mute_felt near (-0.18, 0.06, 0.18): only 0.023 studs thick, which may look spindly
- mute_felt near (-0.19, -0.06, 0.18): only 0.023 studs thick, which may look spindly
- mute_felt near (-0.25, 0.06, 0.06): only 0.023 studs thick, which may look spindly
- mute_felt near (-0.24, -0.06, 0.07): only 0.023 studs thick, which may look spindly
- mute_felt near (-0.24, 0.06, -0.08): only 0.023 studs thick, which may look spindly
- mute_felt near (-0.24, -0.05, -0.07): only 0.023 studs thick, which may look spindly
- mute_felt near (0.26, 0.05, -0.05): only 0.023 studs thick, which may look spindly
- mute_felt near (0.24, 0.05, 0.08): only 0.023 studs thick, which may look spindly
- mute_felt near (-0.29, 0.00, -0.29): only 0.030 studs thick, which may look spindly
- mute_felt near (0.29, 0.00, 0.29): only 0.030 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- The front is the light tone of the accent and the back the darker one. Both have the same stitches, and the bar goes around both sides.
- The hand holds the plain lower rim: the thumb lies on the back, the fingertips on the front, and both ends of the bar stay free.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
