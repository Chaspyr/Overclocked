# jolt_charge

**Result:** all automatic checks passed

**Request:** `Blender/requests/021-ability-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.54 × 0.54 × 0.62 | 0.54 × 0.54 × 0.62 |
| Triangles | 868 | at most 900 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `jolt_charge` | 868 | 0, 0, 0 |  |

## The hand

- **RightHold,** seen from the center of the model: `CFrame.new(0.131, -0.007, -0.218) * CFrame.Angles(0, math.rad(22.2), 0) * CFrame.Angles(0, 0, math.rad(4.5)) * CFrame.Angles(math.rad(99.1), 0, 0)`
- **View,** in front of the camera: `CFrame.new(0.95, -0.75, -1.75) * CFrame.Angles(0, math.rad(-24), 0) * CFrame.Angles(math.rad(12), 0, 0)`
- **Carry** in the pictures of others: `CFrame.new(0.65, -0.35, -0.95) * CFrame.Angles(0, math.rad(-24), 0)`
- The same hold in Blender: at (-0.131, -0.218, -0.007), turned (-99.1, 4.5, 22.2) degrees around x, y and z

Measured in studs on the exported file and the real mesh of the hand.

| Hand | Part | Deepest point inside | Air, if it does not touch | Share of its surface inside |
|---|---|---|---|---|
| Ping | palm | 0.012 | touches | 2% |
| Ping | index finger | 0.000 | 0.005 | 0% |
| Ping | middle finger | 0.019 | touches | 4% |
| Ping | ring finger | 0.020 | touches | 5% |
| Ping | little finger | 0.010 | touches | 2% |
| Ping | thumb | 0.015 | touches | 5% |
| Patch | palm | 0.012 | touches | 2% |
| Patch | index finger | 0.000 | 0.005 | 0% |
| Patch | middle finger | 0.019 | touches | 4% |
| Patch | ring finger | 0.020 | touches | 5% |
| Patch | little finger | 0.010 | touches | 2% |
| Patch | thumb | 0.015 | touches | 5% |

- Ping: 56% of the flat of the palm lies against the object.
- Patch: 56% of the flat of the palm lies against the object.

| Arm in the pictures | Forearm inside the object | Bend of the wrist |
|---|---|---|
| in the hands of others | 0.000 | 6° |
| in first person | 0.000 | 12° |

In first person on a 16:9 screen, 100% of the object is on the screen. Its nearest point to the crosshair is 33% of the height of the screen away, and that of the arm 44%. The object covers 65% to 81% of the width from the left and 65% to 100% of the height from the top.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Gunmetal | `#555B6A` | 44% |
| Ink | `#262B40` | 22% |
| Gunmetal Light | `#6B7180` | 18% |
| Ping | `#5FE3C0` | 14% |
| Ping Dark | `#3DB797` | 1% |

## Files

- `jolt_charge.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- jolt_charge near (0.00, -0.07, -0.26): only 0.040 studs thick, which may look spindly
- jolt_charge near (0.00, 0.00, -0.26): only 0.040 studs thick, which may look spindly
- jolt_charge near (0.00, 0.07, -0.26): only 0.040 studs thick, which may look spindly
- jolt_charge near (0.21, 0.21, 0.00): only 0.050 studs thick, which may look spindly
- jolt_charge near (-0.07, 0.00, 0.26): only 0.040 studs thick, which may look spindly
- jolt_charge near (0.00, 0.00, 0.26): only 0.040 studs thick, which may look spindly
- jolt_charge near (0.07, 0.00, 0.26): only 0.040 studs thick, which may look spindly
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- **Turned a little to the right:** `View` and `Carry` both turn the block 24 degrees, because without it the rolled-up sleeve cuts into the back corner of the block. Use the turn in both.
- **The thumb** lies on the band, in the gap below the upper end, between two bumpers.
- Both ends are the same, with the fins of the lower one turned a quarter. The small hinge on the band is at the back on its own left (+X, +Y in Blender).

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
