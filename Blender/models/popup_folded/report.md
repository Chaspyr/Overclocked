# popup_folded

**Result:** all automatic checks passed

**Request:** `Blender/requests/023-loop-banner-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.70 × 0.23 × 0.56 | 0.7 × 0.2 × 0.55 |
| Triangles | 840 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `popup_folded` | 840 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0.186, -0.161, -0.057) * CFrame.Angles(0, math.rad(-178.8), 0) * CFrame.Angles(0, 0, math.rad(-145.6)) * CFrame.Angles(math.rad(-118.8), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.72, -1.75) * CFrame.Angles(0, math.rad(-20), 0) * CFrame.Angles(0, 0, math.rad(9)) * CFrame.Angles(math.rad(10), 0, 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95)`
- The same hold in Blender: at (-0.186, -0.057, -0.161), turned (118.8, -145.6, -178.8) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Banner | palm | 0.026 | touches | 2% |
| Banner | index finger | 0.002 | touches | 0% |
| Banner | middle finger | 0.000 | 0.011 | 0% |
| Banner | ring finger | 0.014 | touches | 2% |
| Banner | little finger | 0.000 | 0.004 | 0% |
| Banner | thumb | 0.016 | touches | 5% |

- Banner: 29% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 28° |
| in first person | 0.000 | 28° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 33% of the height of the screen away, and that of the arm 52%. The object covers 63% to 82% of the width from the left and 66% to 93% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Graphite | `#3B4152` | 33% |
| Ink | `#262B40` | 26% |
| Banner | `#CC70F2` | 12% |
| Gunmetal Light | `#6B7180` | 7% |
| Cream Dark | `#CFC0A3` | 7% |
| Banner Dark | `#A24FC8` | 6% |
| Mustard | `#765516` | 6% |
| Mustard Light | `#927031` | 2% |
| Cream Light | `#F5EDDC` | 1% |

## Files

- `popup_folded.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- popup_folded near (-0.14, -0.08, 0.11): only 0.022 studs thick, which may look spindly
- popup_folded near (-0.02, 0.01, 0.00): only 0.042 studs thick, which may look spindly
- popup_folded near (-0.02, 0.08, 0.00): only 0.028 studs thick, which may look spindly
- popup_folded near (0.19, 0.09, 0.05): only 0.026 studs thick, which may look spindly
- popup_folded near (0.16, 0.09, 0.18): only 0.020 studs thick, which may look spindly
- popup_folded near (0.08, 0.09, 0.11): only 0.020 studs thick, which may look spindly
- popup_folded near (0.05, 0.08, 0.02): only 0.020 studs thick, which may look spindly
- popup_folded near (0.13, 0.09, -0.06): only 0.020 studs thick, which may look spindly
- popup_folded near (0.21, 0.09, -0.10): only 0.020 studs thick, which may look spindly
- popup_folded near (-0.18, 0.08, 0.05): only 0.022 studs thick, which may look spindly
- popup_folded near (0.30, -0.02, 0.05): only 0.024 studs thick, which may look spindly
- popup_folded near (0.30, -0.02, 0.05): only 0.040 studs thick, which may look spindly
- popup_folded near (0.30, -0.02, -0.04): only 0.030 studs thick, which may look spindly
- popup_folded near (0.30, -0.02, 0.14): only 0.030 studs thick, which may look spindly
- popup_folded near (-0.31, 0.03, -0.06): only 0.033 studs thick, which may look spindly
- popup_folded near (-0.02, -0.06, 0.00): only 0.028 studs thick, which may look spindly
- popup_folded near (0.19, -0.06, -0.05): only 0.026 studs thick, which may look spindly
- popup_folded near (0.21, -0.06, 0.10): only 0.020 studs thick, which may look spindly
- popup_folded near (0.13, -0.06, 0.06): only 0.020 studs thick, which may look spindly
- popup_folded near (0.05, -0.06, -0.02): only 0.020 studs thick, which may look spindly
- popup_folded near (0.08, -0.06, -0.11): only 0.020 studs thick, which may look spindly
- popup_folded near (0.16, -0.06, -0.18): only 0.020 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **Hold:** the hand carries the sign at the lower corner on Banner's right, with the palm below it, the thumb against the edge and the fingers over the lower border. The cross stays free on both sides.
- **The cross** is in the corner at -X, high up, on the front and on the back: from behind that is the top right corner, as on `popup_sign`. The folds lie at +X (with the spring) and at -X.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
