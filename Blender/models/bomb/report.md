# bomb

**Result:** all automatic checks passed

**Request:** `Blender/requests/017-bomb.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 1.82 × 1.24 × 1.10 | 1.8 × 1.2 × 1.1 |
| Triangles | 1,680 | at most 1,800 |
| Kind | effect | |
| Origin | bottom center | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `bomb_body` | 1,428 | 0, 0, 0 |  |
| `bomb_glow` | 252 | 0, 0, 0 |  |

## Measured per mesh

On the exported file, opened again.

| Mesh | Size (studs) | Height | Triangles | At most | Origin | Colors |
|---|---|---|---|---|---|---|
| `bomb_body` | 1.80 × 1.20 × 0.91 | 0.00 to 0.91 | 1428 | 1500 | 0, 0, 0 | Bomb, Graphite, Gunmetal, Gunmetal Light, Ink |
| `bomb_glow` | 1.53 × 1.24 × 1.00 | 0.10 to 1.10 | 252 | 300 | 0, 0, 0 | Cream Light |

The body is one connected whole, and every light part is attached to it. Its bottom is flat at height 0, over 1.27 square studs.

## Colors in sight

The share of each color in the picture of the bomb. "Light" is `bomb_glow`.

| | Bomb | Ink | Graphite | Gunmetal | Gunmetal Light | Light |
|---|---|---|---|---|---|---|
| Straight from above | 41% | 22% | 10% | 11% | 8% | 8% |
| From the eyes of a player on top of it | 37% | 19% | 11% | 14% | 9% | 11% |
| Beside it, looking down | 35% | 19% | 11% | 16% | 8% | 11% |

## The light from all around

Every 10 degrees around the bomb. 0 is the front, and 90 the side with the handle.

| From | Directions with light in sight | Least share of the picture of the bomb | On average |
|---|---|---|---|
| eye height, 3 studs | 100% | 9.2%, at 10 degrees | 9.7% |
| eye height, 20 studs | 100% | 7.4%, at 10 degrees | 8.5% |
| 0.5 high, 3 studs | 100% | 6.1%, at 350 degrees | 7.2% |
| 0.5 high, 20 studs | 100% | 7.0%, at 190 degrees | 8.4% |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Ink | `#262B40` | 33% |
| Bomb | `#FF7A1A` | 28% |
| Graphite | `#3B4152` | 24% |
| Gunmetal | `#555B6A` | 9% |
| Cream Light | `#F5EDDC` | 5% |
| Gunmetal Light | `#6B7180` | 2% |

## Files

- `bomb.glb`: opened again in an empty scene, the same as the original
- `preview_1_views.png`
- `preview_2_outline.png`
- `preview_3_scale.png`
- `preview_4_details.png`
- `preview_5_game.png`

## Warnings

- bomb_body near (0.14, -0.15, 0.27): only 0.021 studs thick, which may look spindly
- bomb_body near (-0.45, 0.15, 0.27): only 0.021 studs thick, which may look spindly
- bomb_body near (-0.40, -0.34, 0.72): only 0.050 studs thick, which may look spindly
- bomb_body near (0.18, -0.31, 0.70): only 0.050 studs thick, which may look spindly
- bomb_body near (0.23, 0.23, 0.72): only 0.050 studs thick, which may look spindly
- bomb_body near (-0.57, 0.26, 0.68): only 0.050 studs thick, which may look spindly
- Could not read size from the request. Compare it by hand
- Could not read max_triangles from the request. Compare it by hand

## Notes

- **Color:** `bomb_glow` has the palette color Cream Light in the file. On the sheets it is white and glowing when on, and Graphite when off.
- **The light** has its middle at (-0.155, 0) in Blender, so above the middle of the case and not above the origin: the handle takes up the rest of the width.
- **The handle** is on the +X side. The middle of its bar is at (0.813, 0, 0.385), it is 0.17 thick, and there are about 0.17 studs for fingers between bar and case.

## Known problems

- On a floor as dark as Graphite, with the light off and without color, the capacitors, the light and the handle fade into the floor from 60 studs. The case with its stripes stays clear.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
