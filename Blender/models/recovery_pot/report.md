# recovery_pot

**Result:** all automatic checks passed

**Request:** `Blender/requests/024-byte-branch-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.50 × 0.49 × 0.80 | 0.5 × 0.5 × 0.8 |
| Triangles | 724 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `recovery_pot` | 724 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0.047, -0.262, -0.071) * CFrame.Angles(0, math.rad(6.2), 0) * CFrame.Angles(0, 0, math.rad(-41.6)) * CFrame.Angles(math.rad(98.7), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.88, -0.72, -1.75)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95)`
- The same hold in Blender: at (-0.047, -0.071, -0.262), turned (-98.7, -41.6, 6.2) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Branch | palm | 0.027 | touches | 4% |
| Branch | index finger | 0.000 | 0.026 | 0% |
| Branch | middle finger | 0.016 | touches | 3% |
| Branch | ring finger | 0.020 | touches | 4% |
| Branch | little finger | 0.015 | touches | 4% |
| Branch | thumb | 0.020 | touches | 9% |

- Branch: 45% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 30° |
| in first person | 0.000 | 8° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 32% of the height of the screen away, and that of the arm 47%. The object covers 64% to 78% of the width from the left and 63% to 99% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Hair Ginger | `#B9582B` | 22% |
| Branch | `#62B811` | 20% |
| Hair Ginger Dark | `#96431F` | 18% |
| Leather | `#54403A` | 14% |
| Branch Light | `#7CCB34` | 11% |
| Branch Dark | `#4A8F0C` | 7% |
| Hair Ginger Light | `#CF7142` | 4% |
| Hair Blonde | `#D0A552` | 2% |
| Hair Blonde Light | `#E0BC72` | 1% |

## Files

- `recovery_pot.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- recovery_pot near (0.11, -0.05, -0.01): only 0.040 studs thick, which may look spindly
- recovery_pot near (0.00, 0.00, -0.19): only 0.050 studs thick, which may look spindly
- recovery_pot near (0.07, -0.12, 0.07): only 0.025 studs thick, which may look spindly
- recovery_pot near (0.13, 0.01, 0.04): only 0.030 studs thick, which may look spindly
- recovery_pot near (0.03, 0.13, 0.10): only 0.025 studs thick, which may look spindly
- recovery_pot near (-0.12, 0.07, 0.04): only 0.026 studs thick, which may look spindly
- recovery_pot near (-0.12, -0.06, 0.09): only 0.025 studs thick, which may look spindly
- recovery_pot near (-0.02, -0.05, 0.14): only 0.025 studs thick, which may look spindly
- recovery_pot near (0.00, 0.01, 0.18): only 0.024 studs thick, which may look spindly
- recovery_pot near (-0.04, 0.12, -0.01): only 0.043 studs thick, which may look spindly
- recovery_pot near (-0.08, 0.08, -0.01): only 0.036 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **Hold:** the hand carries the pot from below and from her right, tilted by about 42 degrees. Four fingers lie around the front of the pot, the thumb behind it, and everything stays below the rim.
- **For recovery_plant:** `clay_pot(k)` makes the pot with its soil, standing on z = 0, and `leaf(...)` makes one folded leaf.
- The wooden stake is in Hair Blonde, the same color as the handle of the tool in the pocket of her apron.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
