# barrier_panels

**Result:** all automatic checks passed

**Request:** `Blender/requests/021-ability-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.42 × 0.48 × 0.92 | 0.42 × 0.46 × 0.92 |
| Triangles | 900 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 6 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `barrier_panels` | 900 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0.054, -0.133, -0.159) * CFrame.Angles(0, math.rad(22.3), 0) * CFrame.Angles(0, 0, math.rad(-2.1)) * CFrame.Angles(math.rad(99.2), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.7, -1.75) * CFrame.Angles(0, math.rad(-16), 0) * CFrame.Angles(math.rad(22), 0, 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95)`
- The same hold in Blender: at (-0.054, -0.159, -0.133), turned (-99.2, -2.1, 22.3) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Patch | palm | 0.031 | touches | 9% |
| Patch | index finger | 0.006 | touches | 1% |
| Patch | middle finger | 0.011 | touches | 3% |
| Patch | ring finger | 0.014 | touches | 4% |
| Patch | little finger | 0.013 | touches | 4% |
| Patch | thumb | 0.034 | touches | 24% |
| Ping | palm | 0.031 | touches | 9% |
| Ping | index finger | 0.006 | touches | 1% |
| Ping | middle finger | 0.011 | touches | 3% |
| Ping | ring finger | 0.014 | touches | 4% |
| Ping | little finger | 0.013 | touches | 4% |
| Ping | thumb | 0.034 | touches | 24% |

- Patch: 54% of the flat of the palm lies against the object.
- Ping: 54% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 31° |
| in first person | 0.000 | 25° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 33% of the height of the screen away, and that of the arm 42%. The object covers 66% to 78% of the width from the left and 60% to 100% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Gunmetal Light | `#6B7180` | 52% |
| Gunmetal | `#555B6A` | 31% |
| Patch | `#E0568F` | 11% |
| Ink | `#262B40` | 3% |
| Cream | `#E9DDC6` | 2% |
| Leather | `#54403A` | 1% |

## Files

- `barrier_panels.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- barrier_panels near (-0.00, 0.21, 0.14): only 0.030 studs thick, which may look spindly
- barrier_panels near (0.02, 0.23, 0.14): only 0.023 studs thick, which may look spindly
- barrier_panels near (0.02, 0.22, 0.14): only 0.022 studs thick, which may look spindly
- barrier_panels near (-0.14, -0.01, 0.00): only 0.035 studs thick, which may look spindly
- barrier_panels near (-0.04, -0.01, -0.03): only 0.035 studs thick, which may look spindly
- barrier_panels near (0.04, -0.01, 0.00): only 0.035 studs thick, which may look spindly
- barrier_panels near (0.13, -0.01, -0.03): only 0.024 studs thick, which may look spindly
- barrier_panels near (-0.08, 0.19, 0.26): only 0.029 studs thick, which may look spindly
- barrier_panels near (-0.08, 0.19, -0.38): only 0.029 studs thick, which may look spindly
- barrier_panels near (-0.00, -0.20, 0.26): only 0.029 studs thick, which may look spindly
- barrier_panels near (-0.00, -0.20, -0.38): only 0.029 studs thick, which may look spindly
- barrier_panels near (0.07, 0.19, 0.26): only 0.029 studs thick, which may look spindly
- barrier_panels near (0.07, 0.19, -0.38): only 0.029 studs thick, which may look spindly
- barrier_panels near (-0.00, -0.01, 0.14): only 0.032 studs thick, which may look spindly
- barrier_panels near (0.19, -0.14, 0.10): only 0.024 studs thick, which may look spindly
- barrier_panels near (0.19, -0.14, 0.18): only 0.024 studs thick, which may look spindly
- barrier_panels near (0.17, -0.05, 0.10): only 0.024 studs thick, which may look spindly
- barrier_panels near (0.17, -0.05, 0.18): only 0.024 studs thick, which may look spindly
- barrier_panels near (0.16, 0.03, 0.10): only 0.024 studs thick, which may look spindly
- barrier_panels near (0.16, 0.03, 0.18): only 0.024 studs thick, which may look spindly
- barrier_panels near (0.14, 0.12, 0.10): only 0.024 studs thick, which may look spindly
- barrier_panels near (0.14, 0.12, 0.18): only 0.024 studs thick, which may look spindly
- barrier_panels near (-0.09, -0.22, 0.10): only 0.024 studs thick, which may look spindly
- barrier_panels near (-0.09, -0.22, 0.18): only 0.024 studs thick, which may look spindly
- barrier_panels near (0.08, -0.22, 0.10): only 0.024 studs thick, which may look spindly
- barrier_panels near (0.08, -0.22, 0.18): only 0.024 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **Hold:** the palm lies on the outer panel on Patch's right, below the band. The fingers go around the front, over the loose end and the first fold, and the thumb points up. The hands of Ping and Patch are the same, so the hold fits both.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
