# firewall_roll

**Result:** all automatic checks passed

**Request:** `Blender/requests/021-ability-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.42 × 0.40 × 1.12 | 0.42 × 0.42 × 1.12 |
| Triangles | 884 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 6 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `firewall_roll` | 884 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0.137, -0.02, -0.067) * CFrame.Angles(0, math.rad(-3.5), 0) * CFrame.Angles(0, 0, math.rad(-24.3)) * CFrame.Angles(math.rad(110.4), 0, 0)`
- **View,** in front of the camera: `CFrame.new(1.02, -0.76, -2.05) * CFrame.Angles(math.rad(12), 0, 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95)`
- The same hold in Blender: at (-0.137, -0.067, -0.02), turned (-110.4, -24.3, -3.5) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Patch | palm | 0.020 | touches | 4% |
| Patch | index finger | 0.000 | 0.018 | 0% |
| Patch | middle finger | 0.012 | touches | 3% |
| Patch | ring finger | 0.020 | touches | 5% |
| Patch | little finger | 0.020 | touches | 5% |
| Patch | thumb | 0.020 | touches | 6% |
| Ping | palm | 0.020 | touches | 4% |
| Ping | index finger | 0.000 | 0.018 | 0% |
| Ping | middle finger | 0.012 | touches | 3% |
| Ping | ring finger | 0.020 | touches | 5% |
| Ping | little finger | 0.020 | touches | 5% |
| Ping | thumb | 0.020 | touches | 6% |

- Patch: 18% of the flat of the palm lies against the object.
- Ping: 18% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 32° |
| in first person | 0.000 | 28° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 30% of the height of the screen away, and that of the arm 42%. The object covers 65% to 76% of the width from the left and 56% to 98% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Gunmetal | `#555B6A` | 32% |
| Gunmetal Light | `#6B7180` | 24% |
| Patch | `#E0568F` | 19% |
| Leather | `#54403A` | 11% |
| Patch Dark | `#B93F72` | 7% |
| Ink | `#262B40` | 6% |

## Files

- `firewall_roll.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- firewall_roll near (-0.00, 0.00, 0.00): only 0.038 studs thick, which may look spindly
- firewall_roll near (0.04, 0.16, 0.25): only 0.022 studs thick, which may look spindly
- firewall_roll near (-0.04, 0.16, 0.25): only 0.044 studs thick, which may look spindly
- firewall_roll near (-0.01, 0.12, -0.28): only 0.026 studs thick, which may look spindly
- firewall_roll near (0.12, -0.04, -0.28): only 0.023 studs thick, which may look spindly
- firewall_roll near (-0.01, 0.12, -0.12): only 0.026 studs thick, which may look spindly
- firewall_roll near (0.12, -0.03, -0.12): only 0.023 studs thick, which may look spindly
- firewall_roll near (-0.01, 0.12, 0.05): only 0.026 studs thick, which may look spindly
- firewall_roll near (0.12, -0.04, 0.05): only 0.023 studs thick, which may look spindly
- firewall_roll near (0.03, 0.14, -0.12): only 0.042 studs thick, which may look spindly
- firewall_roll near (-0.10, 0.13, -0.12): only 0.024 studs thick, which may look spindly
- firewall_roll near (0.14, -0.06, -0.12): only 0.036 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **The hand of Ping** fits the same hold: the numbers are equal, because both agents have the same hand.
- **The loose edge** and the buckle are at the back on its own left (+X, +Y), because the player looks there. From straight in front the edge is hidden.
- **The grid** is left out where the palm and the fingers lie, so on its own right and most of the front.
- **Thin places** in the report are lines and buckle parts that lie sunk into the roll or the strap, and the lip of the cloth, which is 0.041 thick. None of them stands free.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
