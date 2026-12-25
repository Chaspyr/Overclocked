# bomb_blast

**Result:** all automatic checks passed

**Request:** `Blender/requests/005-effects.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 8.20 × 2.00 × 2.00 | 8.2 × 2 × 2 |
| Triangles | 636 | at most 840 |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 3 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `bomb_blast_burst` | 196 | -3.1, 0, 0 |  |
| `bomb_blast_puff` | 200 | -0.5, 0, 0 |  |
| `bomb_blast_spark` | 24 | 1.3, 0, 0 |  |
| `bomb_blast_ring` | 216 | 3.1, 0, 0 |  |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Bomb | `#FF7A1A` | 44% |
| Graphite | `#3B4152` | 43% |
| Cream Light | `#F5EDDC` | 12% |

## Files

- `bomb_blast.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`

## Warnings

- Could not read size from the request. Compare it by hand
- Could not read max_triangles from the request. Compare it by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- Every origin is the center of the bounding box of its own mesh.
- The thickest place of the spark is at Y = +0.33. Its long point is at Y = -1.
- The ring is flat at the bottom, at Z = -0.1, and its sharp outer edge lies there too. So with its origin half its height above the ground it lies on it.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
