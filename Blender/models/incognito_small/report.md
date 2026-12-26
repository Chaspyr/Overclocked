# incognito_small

**Result:** all automatic checks passed

**Request:** `Blender/requests/023-loop-banner-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.62 × 0.62 × 0.40 | 0.62 × 0.62 × 0.4 |
| Triangles | 898 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `incognito_small` | 898 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0, -0.47, 0.05) * CFrame.Angles(0, 0, math.rad(-80)) * CFrame.Angles(math.rad(90), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.55, -1.9)`
- **Carry** in the pictures of others: `CFrame.new(0.6, 0, -1)`
- The same hold in Blender: at (0, 0.05, -0.47), turned (-90, -80, 0) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Banner | palm | 0.000 | 0.337 | 0% |
| Banner | index finger | 0.000 | 0.222 | 0% |
| Banner | middle finger | 0.000 | 0.204 | 0% |
| Banner | ring finger | 0.000 | 0.218 | 0% |
| Banner | little finger | 0.000 | 0.257 | 0% |
| Banner | thumb | 0.000 | 0.156 | 0% |

- Banner: it floats 0.34 studs above the palm.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 33° |
| in first person | 0.000 | 13° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 31% of the height of the screen away, and that of the arm 47%. The object covers 63% to 78% of the width from the left and 63% to 83% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Gunmetal | `#555B6A` | 30% |
| Wine Light | `#76344B` | 15% |
| Wine | `#5E2438` | 15% |
| Wine Dark | `#481A2A` | 13% |
| Banner Dark | `#A24FC8` | 10% |
| Banner | `#CC70F2` | 7% |
| Gunmetal Light | `#6B7180` | 5% |
| Cream Dark | `#CFC0A3` | 3% |
| Cream Light | `#F5EDDC` | 1% |
| Cream | `#E9DDC6` | 0% |

## Files

- `incognito_small.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- incognito_small near (0.13, -0.13, 0.00): only 0.029 studs thick, which may look spindly
- incognito_small near (0.13, 0.13, 0.00): only 0.029 studs thick, which may look spindly
- incognito_small near (-0.13, 0.13, 0.00): only 0.029 studs thick, which may look spindly
- incognito_small near (-0.13, -0.13, 0.00): only 0.029 studs thick, which may look spindly
- incognito_small near (0.00, -0.24, -0.02): only 0.028 studs thick, which may look spindly
- incognito_small near (0.00, -0.15, -0.15): only 0.038 studs thick, which may look spindly
- incognito_small near (0.13, -0.07, -0.15): only 0.038 studs thick, which may look spindly
- incognito_small near (0.13, 0.07, -0.15): only 0.038 studs thick, which may look spindly
- incognito_small near (0.00, 0.15, -0.15): only 0.038 studs thick, which may look spindly
- incognito_small near (-0.13, 0.07, -0.15): only 0.038 studs thick, which may look spindly
- incognito_small near (-0.13, -0.07, -0.15): only 0.038 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- The hold is the one of ABOVE_HAND with the hand 0.05 lower. With ABOVE_HAND itself nothing touches either, but in first person the ring hides two fingertips, so the dome seems to stand on them. View and Carry are those of ABOVE_HAND.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
