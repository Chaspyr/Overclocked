# packet_loss_antenna

**Result:** all automatic checks passed

**Request:** `Blender/requests/021-ability-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.50 × 0.24 × 0.55 | 0.5 × 0.24 × 0.55 |
| Triangles | 656 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `packet_loss_antenna` | 656 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0.118, -0.154, -0.074) * CFrame.Angles(0, math.rad(20.6), 0) * CFrame.Angles(0, 0, math.rad(-88)) * CFrame.Angles(math.rad(105.5), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.92, -0.6, -1.6) * CFrame.Angles(0, math.rad(-20), 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95)`
- The same hold in Blender: at (-0.118, -0.074, -0.154), turned (-105.5, -88.0, 20.6) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Ping | palm | 0.023 | touches | 15% |
| Ping | index finger | 0.000 | 0.002 | 0% |
| Ping | middle finger | 0.001 | touches | 0% |
| Ping | ring finger | 0.000 | 0.002 | 0% |
| Ping | little finger | 0.017 | touches | 5% |
| Ping | thumb | 0.026 | touches | 5% |
| Patch | palm | 0.023 | touches | 15% |
| Patch | index finger | 0.000 | 0.002 | 0% |
| Patch | middle finger | 0.001 | touches | 0% |
| Patch | ring finger | 0.000 | 0.002 | 0% |
| Patch | little finger | 0.017 | touches | 5% |
| Patch | thumb | 0.026 | touches | 5% |

- Ping: 99% of the flat of the palm lies against the object.
- Patch: 99% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 13° |
| in first person | 0.000 | 29° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 39% of the height of the screen away, and that of the arm 49%. The object covers 66% to 81% of the width from the left and 64% to 93% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Gunmetal Light | `#6B7180` | 34% |
| Gunmetal | `#555B6A` | 25% |
| Ink | `#262B40` | 24% |
| Ping | `#5FE3C0` | 12% |
| Ping Dark | `#3DB797` | 4% |

## Files

- `packet_loss_antenna.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- packet_loss_antenna near (0.15, 0.08, -0.21): only 0.050 studs thick, which may look spindly
- packet_loss_antenna near (0.14, 0.09, -0.20): only 0.022 studs thick, which may look spindly
- packet_loss_antenna near (-0.08, 0.06, -0.21): only 0.022 studs thick, which may look spindly
- packet_loss_antenna near (-0.04, 0.06, -0.21): only 0.022 studs thick, which may look spindly
- packet_loss_antenna near (0.00, 0.06, -0.21): only 0.022 studs thick, which may look spindly
- packet_loss_antenna near (0.04, 0.06, -0.21): only 0.022 studs thick, which may look spindly
- packet_loss_antenna near (0.00, -0.01, -0.20): only 0.048 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **The hand of Patch** fits the same hold: the numbers are equal, because both agents have the same hand.
- **The bars** rise from her left (+X) to her right (-X), the same order as on her back. The back has the knob and the speaker, because the player looks there.
- **The thin places in the warnings** are the four ribs of the speaker and the pointer of the knob: relief that is sunk into the base, so nothing thin sticks out.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
