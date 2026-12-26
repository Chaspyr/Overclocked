# tripwire_spool

**Result:** all automatic checks passed

**Request:** `Blender/requests/021-ability-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.54 × 0.54 × 0.62 | 0.54 × 0.54 × 0.62 |
| Triangles | 876 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `tripwire_spool` | 876 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0.143, 0.076, -0.082) * CFrame.Angles(0, math.rad(-4), 0) * CFrame.Angles(0, 0, math.rad(-26.4)) * CFrame.Angles(math.rad(107.4), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.75, -1.75) * CFrame.Angles(math.rad(12), 0, 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95)`
- The same hold in Blender: at (-0.143, -0.082, 0.076), turned (-107.4, -26.4, -4.0) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Patch | palm | 0.026 | touches | 6% |
| Patch | index finger | 0.010 | touches | 2% |
| Patch | middle finger | 0.013 | touches | 2% |
| Patch | ring finger | 0.020 | touches | 3% |
| Patch | little finger | 0.024 | touches | 6% |
| Patch | thumb | 0.026 | touches | 15% |
| Ping | palm | 0.026 | touches | 6% |
| Ping | index finger | 0.010 | touches | 2% |
| Ping | middle finger | 0.013 | touches | 2% |
| Ping | ring finger | 0.020 | touches | 3% |
| Ping | little finger | 0.024 | touches | 6% |
| Ping | thumb | 0.026 | touches | 15% |

- Patch: 21% of the flat of the palm lies against the object.
- Ping: 21% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 28° |
| in first person | 0.000 | 22° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 33% of the height of the screen away, and that of the arm 44%. The object covers 65% to 81% of the width from the left and 65% to 100% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Ink | `#262B40` | 54% |
| Patch | `#E0568F` | 23% |
| Patch Dark | `#B93F72` | 23% |

## Files

- `tripwire_spool.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- tripwire_spool near (0.00, 0.00, 0.00): only 0.034 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **The hand of Ping** fits the same hold: the numbers are equal, because both agents have the same hand.
- **The notch** with the loose end is at the back on its own left (+X, +Y), because the player looks there.
- **Thinnest place:** 0.034 studs, the floor of the upper end beside the notch. It lies on the wound wire and behind the loose end, so it does not look thin.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
