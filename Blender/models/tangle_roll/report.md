# tangle_roll

**Result:** all automatic checks passed

**Request:** `Blender/requests/024-byte-branch-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.65 × 0.28 × 0.64 | 0.6 × 0.24 × 0.6 |
| Triangles | 892 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `tangle_roll` | 892 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0.18, -0.042, -0.045) * CFrame.Angles(0, math.rad(12.6), 0) * CFrame.Angles(0, 0, math.rad(-7.9)) * CFrame.Angles(math.rad(98.5), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.72, -1.75) * CFrame.Angles(0, math.rad(-15), 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95)`
- The same hold in Blender: at (-0.18, -0.045, -0.042), turned (-98.5, -7.9, 12.6) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Branch | palm | 0.028 | touches | 9% |
| Branch | index finger | 0.002 | 0.000 | 0% |
| Branch | middle finger | 0.014 | touches | 2% |
| Branch | ring finger | 0.017 | touches | 2% |
| Branch | little finger | 0.003 | touches | 0% |
| Branch | thumb | 0.021 | touches | 10% |

- Branch: 83% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 11° |
| in first person | 0.000 | 1° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 30% of the height of the screen away, and that of the arm 49%. The object covers 64% to 82% of the width from the left and 66% to 94% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Branch | `#62B811` | 38% |
| Branch Dark | `#4A8F0C` | 36% |
| Leather | `#54403A` | 18% |
| Gunmetal | `#555B6A` | 4% |
| Gunmetal Light | `#6B7180` | 4% |

## Files

- `tangle_roll.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- tangle_roll near (-0.05, 0.00, -0.02): only 0.044 studs thick, which may look spindly
- tangle_roll near (0.21, -0.01, 0.27): only 0.039 studs thick, which may look spindly
- tangle_roll near (-0.08, 0.05, 0.27): only 0.040 studs thick, which may look spindly
- tangle_roll near (0.06, 0.03, -0.11): only 0.049 studs thick, which may look spindly
- tangle_roll near (0.24, 0.00, 0.16): only 0.033 studs thick, which may look spindly
- tangle_roll near (0.28, 0.01, 0.27): only 0.039 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **Hold:** at the side on her right, around the bundle and through the hole. The plug, both strips and more than half of the hole stay free.
- **Six windings:** three outside, two inside, and the loose end, which crosses the outer ones and ends in the plug.

## Known problems

- Straight from the front, the black outline shows the ring, the hole and the plug, but not the grooves between the windings. Those show in the outline from above.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
