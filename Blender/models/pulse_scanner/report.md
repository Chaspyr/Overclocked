# pulse_scanner

**Result:** all automatic checks passed

**Request:** `Blender/requests/021-ability-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.64 × 0.26 × 0.60 | 0.6 × 0.26 × 0.6 |
| Triangles | 864 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `pulse_scanner` | 864 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0.022, -0.228, -0.044) * CFrame.Angles(0, math.rad(-113.4), 0) * CFrame.Angles(0, 0, math.rad(-61.1)) * CFrame.Angles(math.rad(7.6), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.75, -1.75) * CFrame.Angles(0, math.rad(76.5), 0) * CFrame.Angles(0, 0, math.rad(19.9)) * CFrame.Angles(math.rad(59.2), 0, 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95) * CFrame.Angles(0, math.rad(15), 0) * CFrame.Angles(math.rad(20), 0, 0)`
- The same hold in Blender: at (-0.022, -0.044, -0.228), turned (-7.6, -61.1, -113.4) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Ping | palm | 0.024 | touches | 4% |
| Ping | index finger | 0.000 | 0.005 | 0% |
| Ping | middle finger | 0.013 | touches | 2% |
| Ping | ring finger | 0.008 | touches | 1% |
| Ping | little finger | 0.000 | 0.006 | 0% |
| Ping | thumb | 0.013 | touches | 4% |
| Patch | palm | 0.024 | touches | 4% |
| Patch | index finger | 0.000 | 0.005 | 0% |
| Patch | middle finger | 0.013 | touches | 2% |
| Patch | ring finger | 0.008 | touches | 1% |
| Patch | little finger | 0.000 | 0.006 | 0% |
| Patch | thumb | 0.013 | touches | 4% |

- Ping: 46% of the flat of the palm lies against the object.
- Patch: 46% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 45° |
| in first person | 0.000 | 44° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 38% of the height of the screen away, and that of the arm 35%. The object covers 65% to 81% of the width from the left and 70% to 95% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Gunmetal | `#555B6A` | 33% |
| Ink | `#262B40` | 32% |
| Ping | `#5FE3C0` | 13% |
| Gunmetal Light | `#6B7180` | 12% |
| Ping Dark | `#3DB797` | 4% |
| Petrol Dark | `#234352` | 2% |
| Graphite | `#3B4152` | 2% |
| Cream Light | `#F5EDDC` | 2% |

## Files

- `pulse_scanner.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- pulse_scanner near (0.05, -0.09, -0.05): only 0.029 studs thick, which may look spindly
- pulse_scanner near (0.00, -0.03, 0.28): only 0.040 studs thick, which may look spindly
- pulse_scanner near (0.00, 0.09, 0.18): only 0.034 studs thick, which may look spindly
- pulse_scanner near (-0.16, 0.09, -0.09): only 0.034 studs thick, which may look spindly
- pulse_scanner near (0.16, 0.09, -0.09): only 0.034 studs thick, which may look spindly
- pulse_scanner near (0.00, 0.09, -0.00): only 0.048 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- The lens looks to −Y, and the back is flat: the suction pads end at y = 0.13, exactly the full depth, so that side can lie against a wall.
- The green mark on top of the front half and the dark seam in the rim are only shape: nothing moves separately.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
