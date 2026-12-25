# bayonet

**Result:** all automatic checks passed

**Request:** `Blender/requests/008-bayonet.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 0.34 × 1.86 × 0.54 | 0.32 × 1.75 × 0.5, give or take 10% |
| Triangles | 3,628 | at most 4,500 |
| Kind | weapon | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `bayonet_body` | 3,628 | 0, 0, 0 |  |

## Points for the game

In Blender coordinates, seen from the grip. Measured on the finished model.

| What | Where | Size |
|---|---|---|
| Grip, at the origin | (0, 0, 0) | 0.23 wide |

## Room for the hands

The bare handle is 0.420 long. The hand holds at (0.01, 0, -0.015), turned (-11, 20, 7) degrees around x, y and z, in Blender coordinates from the grip. In the game that is `CFrame.new(-0.01, -0.015, 0) * CFrame.Angles(0, math.rad(7), 0) * CFrame.Angles(0, 0, math.rad(20)) * CFrame.Angles(math.rad(11), 0, 0)`.

Air between handle and hand in studs, in the middle and at the tightest point. Below zero, the handle sinks into the skin.

| Agent | palm | fingers, below | fingertips | web of the thumb | Other parts in the hand |
|---|---|---|---|---|---|
| surge | 0.003 (-0.020) | 0.007 (-0.017) | -0.011 (-0.027) | 0.009 (-0.028) | none |
| haze | 0.009 (-0.016) | 0.001 (-0.024) | -0.017 (-0.034) | 0.012 (-0.024) | none |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Steel | `#282A2E` | 18% |
| Steel Edge | `#404246` | 12% |
| Metal | `#1C1D20` | 11% |
| Poly | `#151618` | 7% |
| Poly Up | `#1C1D1F` | 5% |
| Poly Down | `#101113` | 5% |
| Hole | `#060607` | 5% |
| Steel Edge Up | `#4E5054` | 5% |
| Bolt Down | `#51565E` | 5% |
| Steel Up | `#2F3135` | 4% |
| Steel Down | `#232529` | 4% |
| Steel Edge Down | `#2F3135` | 4% |
| Poly Edge | `#2D2E30` | 2% |
| Metal Up | `#232427` | 2% |
| Metal Down | `#17181B` | 2% |
| Poly Edge Up | `#3B3C3E` | 2% |
| Poly Edge Down | `#1C1D1F` | 2% |
| Bolt Up | `#5D626A` | 1% |
| Metal Edge | `#343538` | 1% |
| Metal Edge Up | `#424346` | 1% |
| Bolt Edge Down | `#5D626A` | 1% |
| Metal Edge Down | `#232427` | 1% |
| Bolt Edge Up | `#7C8189` | 0% |
| Bolt | `#565B63` | 0% |
| Bolt Edge | `#6E737B` | 0% |

## Files

- `bayonet.glb`: opened again in an empty scene, the same as the original
- `bayonet_colors.png`: its own colors, also inside the export
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_held.png`
- `preview_6_beside.png`

## Warnings

- bayonet_body near (0.00, -0.24, 0.00): only 0.033 studs thick, which may look spindly
- bayonet_body near (0.00, 0.22, 0.00): only 0.033 studs thick, which may look spindly
- bayonet_body near (0.11, -0.33, -0.00): only 0.036 studs thick, which may look spindly
- bayonet_body near (-0.11, -0.33, -0.00): only 0.036 studs thick, which may look spindly
- bayonet_body near (0.00, -0.30, 0.26): only 0.048 studs thick, which may look spindly
- bayonet_body near (0.00, -0.86, -0.01): only 0.032 studs thick, which may look spindly
- bayonet_body near (0.00, -0.30, 0.15): only 0.032 studs thick, which may look spindly
- bayonet_body near (0.00, 0.33, -0.01): only 0.042 studs thick, which may look spindly
- bayonet_body near (0.00, 0.42, -0.05): only 0.022 studs thick, which may look spindly
- bayonet_body near (0.11, 0.35, -0.04): only 0.040 studs thick, which may look spindly
- bayonet_body near (0.12, 0.33, -0.01): only 0.022 studs thick, which may look spindly
- bayonet_body near (0.00, -0.01, 0.09): only 0.039 studs thick, which may look spindly
- bayonet_body near (0.14, 0.30, 0.03): only 0.023 studs thick, which may look spindly
- bayonet_body near (-0.14, 0.35, -0.04): only 0.023 studs thick, which may look spindly
- bayonet_body near (-0.12, 0.33, -0.01): only 0.050 studs thick, which may look spindly
- bayonet_body near (-0.14, 0.30, 0.03): only 0.023 studs thick, which may look spindly
- bayonet_body near (0.14, -0.31, -0.00): only 0.046 studs thick, which may look spindly
- bayonet_body near (-0.14, -0.31, -0.00): only 0.046 studs thick, which may look spindly
- bayonet_body near (0.00, -0.01, -0.09): only 0.039 studs thick, which may look spindly
- bayonet_body near (0.09, -0.19, 0.00): only 0.034 studs thick, which may look spindly
- bayonet_body near (-0.09, -0.19, 0.00): only 0.034 studs thick, which may look spindly
- bayonet_body near (0.09, 0.18, 0.00): only 0.034 studs thick, which may look spindly
- bayonet_body near (-0.09, 0.18, 0.00): only 0.034 studs thick, which may look spindly
- Could not read the colors from the request. Compare them by hand

## Notes

- Tip of the blade: (0, -1.42, -0.029).
- Ring: center (0, -0.3025, 0.256), axis along Y, 0.264 across outside, the hole is 0.143 to 0.146 across, 0.105 long.
- Handle over the ribs: 0.215 wide and 0.195 high at the ends, 0.235 wide and 0.212 high in the middle. With the smooth back and belly it is 0.213 and 0.230 high. The grooves are 0.013 deep. Free length 0.42, from y -0.22 to 0.2.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
