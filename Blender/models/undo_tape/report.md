# undo_tape

**Result:** all automatic checks passed

**Request:** `Blender/requests/023-loop-banner-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.75 × 0.22 × 0.50 | 0.75 × 0.22 × 0.5 |
| Triangles | 894 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `undo_tape` | 894 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0.157, -0.133, -0.06) * CFrame.Angles(0, math.rad(-78.7), 0) * CFrame.Angles(0, 0, math.rad(-87.9)) * CFrame.Angles(math.rad(-4.5), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.72, -1.75) * CFrame.Angles(0, math.rad(-15), 0) * CFrame.Angles(math.rad(15), 0, 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95)`
- The same hold in Blender: at (-0.157, -0.06, -0.133), turned (4.5, -87.9, -78.7) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Loop | palm | 0.027 | touches | 8% |
| Loop | index finger | 0.000 | 0.010 | 0% |
| Loop | middle finger | 0.000 | 0.004 | 0% |
| Loop | ring finger | 0.000 | 0.004 | 0% |
| Loop | little finger | 0.000 | 0.003 | 0% |
| Loop | thumb | 0.023 | touches | 11% |

- Loop: 73% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 4° |
| in first person | 0.000 | 3° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 31% of the height of the screen away, and that of the arm 48%. The object covers 63% to 84% of the width from the left and 69% to 93% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Cream | `#E9DDC6` | 29% |
| Gunmetal | `#555B6A` | 24% |
| Ink | `#262B40` | 22% |
| Loop | `#3D8D9B` | 16% |
| Gunmetal Light | `#6B7180` | 7% |
| Cream Light | `#F5EDDC` | 2% |

## Files

- `undo_tape.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- undo_tape near (0.31, -0.02, 0.20): only 0.038 studs thick, which may look spindly
- undo_tape near (-0.32, -0.02, -0.15): only 0.038 studs thick, which may look spindly
- undo_tape near (0.32, -0.02, -0.15): only 0.038 studs thick, which may look spindly
- undo_tape near (0.00, 0.03, 0.18): only 0.038 studs thick, which may look spindly
- undo_tape near (0.00, 0.03, 0.05): only 0.021 studs thick, which may look spindly
- undo_tape near (-0.17, -0.04, 0.05): only 0.036 studs thick, which may look spindly
- undo_tape near (-0.17, -0.03, 0.13): only 0.037 studs thick, which may look spindly
- undo_tape near (-0.10, -0.03, 0.09): only 0.037 studs thick, which may look spindly
- undo_tape near (-0.10, -0.03, 0.00): only 0.037 studs thick, which may look spindly
- undo_tape near (-0.17, -0.03, -0.04): only 0.037 studs thick, which may look spindly
- undo_tape near (-0.25, -0.03, 0.00): only 0.037 studs thick, which may look spindly
- undo_tape near (-0.25, -0.03, 0.09): only 0.037 studs thick, which may look spindly
- undo_tape near (-0.17, 0.08, 0.12): only 0.037 studs thick, which may look spindly
- undo_tape near (-0.11, 0.08, 0.01): only 0.037 studs thick, which may look spindly
- undo_tape near (-0.23, 0.08, 0.01): only 0.037 studs thick, which may look spindly
- undo_tape near (0.17, -0.04, 0.05): only 0.036 studs thick, which may look spindly
- undo_tape near (0.17, -0.03, 0.13): only 0.037 studs thick, which may look spindly
- undo_tape near (0.25, -0.03, 0.09): only 0.037 studs thick, which may look spindly
- undo_tape near (0.25, -0.03, 0.00): only 0.037 studs thick, which may look spindly
- undo_tape near (0.17, -0.03, -0.04): only 0.037 studs thick, which may look spindly
- undo_tape near (0.10, -0.03, 0.00): only 0.037 studs thick, which may look spindly
- undo_tape near (0.10, -0.03, 0.09): only 0.037 studs thick, which may look spindly
- undo_tape near (0.17, 0.08, 0.12): only 0.037 studs thick, which may look spindly
- undo_tape near (0.23, 0.08, 0.01): only 0.037 studs thick, which may look spindly
- undo_tape near (0.11, 0.08, 0.01): only 0.037 studs thick, which may look spindly
- undo_tape near (0.00, 0.01, -0.20): only 0.050 studs thick, which may look spindly
- undo_tape near (-0.31, -0.02, 0.20): only 0.038 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **Hold:** from below, at the corner on Loop's right. The palm lies under the thicker edge, the fingers go up in front of it and end at the rim of the hole, and the thumb lies against the short side. Both holes stay free.
- **On its back** it rests on the stripe and on the bottom edge, which end in one plane at y = 0.11, so it doesn't wobble.

## Known problems

- Lying on the ground 30 studs away, a standing player looks at it from only 9 degrees. Then the two rims show as light bumps, with the Ink in them only 1 to 2 pixels high on a 1080p screen.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
