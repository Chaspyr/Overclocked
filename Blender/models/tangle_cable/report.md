# tangle_cable

**Result:** all automatic checks passed

**Request:** `Blender/requests/024-byte-branch-objects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 1.74 × 1.40 × 0.26 | 1.74 × 1.4 × 0.26 |
| Triangles | 340 | at most 370 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `tangle_cable_piece_a` | 60 | -0.7, 0, 0.08 |  |
| `tangle_cable_piece_b` | 92 | 0, 0, 0.12 |  |
| `tangle_cable_plug` | 188 | 0.7, 0, 0.13 |  |

## The cable

Measured on the exported file, opened again. Sizes are X × Y × Z.

| | Measured | Request |
|---|---|---|
| `piece_a`, size | 0.260 × 1.400 × 0.160 | 0.260 × 1.400 × 0.160 |
| `piece_a`, triangles | 60 | at most 60 |
| `piece_b`, size | 0.284 × 1.400 × 0.240 | at most 0.300 × 1.400 × 0.240 |
| `piece_b`, triangles | 92 | at most 110 |
| `plug`, size | 0.420 × 0.800 × 0.260 | 0.420 × 0.800 × 0.260 |
| `plug`, triangles | 188 | at most 200 |
| `piece_a`, difference of its cross-section at the ends with the middle of piece_a | 0.0000 | 0 |
| `piece_b`, difference of its cross-section at the ends with the middle of piece_a | 0.0000 | 0 |

Two pieces that turn around the middle of their round ends, 0.13 from the end. All four pairs of the pieces, to both sides, at four heights:

| Bend | Outside lies inside the full round | Sticks out | The same with pieces 7% longer or shorter | Sticks out |
|---|---|---|---|---|
| 20° | 0.0069 | 0.0000 | 0.0097 | 0.0005 |
| 50° | 0.0097 | 0.0000 | 0.0117 | 0.0030 |
| 90° | 0.0098 | 0.0000 | 0.0111 | 0.0030 |

- A piece reaches the middle of both its joints when its length is the distance between the two points plus **0.26**, the full width. The 52 pieces are then 0.931 to 1.063 times as long as the mesh.
- Height of the origin above the ground: `piece_a` 0.080, `piece_b` 0.120, `plug` 0.130.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Branch Dark | `#4A8F0C` | 40% |
| Branch | `#62B811` | 25% |
| Gunmetal | `#555B6A` | 17% |
| Gunmetal Light | `#6B7180` | 15% |
| Branch Light | `#7CCB34` | 3% |

## Files

- `tangle_cable.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- Could not read size from the request. Compare it by hand
- Could not read max_triangles from the request. Compare it by hand

## Notes

- The round end of the cable goes 0.14 into the plug: then the middle of the plug lies 0.39 past the last point of the cable. With less than 0.13 the round end starts to show.
- The back of the plug is closed. Seen without a cable it has no hole.

## Known problems

- Without color, the top of the cable is about as bright as the terracotta floor. There the dark band low on its sides shows the shape.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
