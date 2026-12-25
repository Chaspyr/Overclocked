# harbor_ground_sand

**Result:** all automatic checks passed

**Request:** `Blender/requests/011-quay.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | see Pieces | see Pieces |
| Triangles | 684 | see Pieces |
| Kind | building piece | |
| Origin | custom | |
| Build rounds | 4 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `harbor_ground_sand_deck_a` | 124 | 5, 0, 0 |  |
| `harbor_ground_sand_deck_b` | 284 | 19, 0, 0 |  |
| `harbor_ground_sand_border_18` | 176 | 37.25, 0, 0 |  |
| `harbor_ground_sand_border_10` | 100 | 55.5, 0, 0 |  |

## Pieces

Measured on the exported file, opened again. All numbers are in Blender studs, seen from the origin of the piece.

| Piece | Triangles | At most | Lowest corner (x, y, z) | Highest corner | Sticks out of its box | Deepest dent | Top against the box |
|---|---|---|---|---|---|---|---|
| `harbor_ground_sand_deck_a` | 124 | 1,000 | -5, -4.62, -0.5 | 5, 4.62, 0 | 0.00 |  | -0.07 to +0.00 |
| `harbor_ground_sand_deck_b` | 284 | 1,500 | -5, -4.62, -0.5 | 5, 4.62, 0 | 0.00 |  | -0.07 to +0.00 |
| `harbor_ground_sand_border_18` | 176 | 1,000 | -9.25, -1, -0.5 | 9.25, 1, 0 | 0.00 |  | -0.07 to +0.00 |
| `harbor_ground_sand_border_10` | 100 | 1,000 | -5, -1, -0.5 | 5, 1, 0 | 0.00 |  | -0.07 to +0.00 |

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Clay Dark | `#AD9180` | 63% |
| Sand Dark | `#BDA682` | 36% |
| Stone | `#A3A6AB` | 1% |
| Stone Dark | `#8E9197` | 0% |

## Files

- `harbor_ground_sand.glb`: opened again in an empty scene, the same as the original
- `preview_1_pieces.png`
- `preview_2_examples.png`
- `preview_3_details.png`

## Warnings

- Size and triangles are checked per piece against the kit in the script. Compare the kit with the request by hand
- Could not read the colors from the request. Compare them by hand

## Notes

- Best order of the 8 decks, from north (A1) to south (a, b: as built, A, B: turned by 180 degrees): a B a A b A a B. Compared with four other orders. The three mooring plates then lie at plan (-107.4, -10.1), (-102.6, 17.6) and (-107.4, 45.4): clear of the fish stall, the crates and the place for an orb around (-102, 26).
- With plan x = -105 - x and plan z = y + 14, the decks have their middle at x = 0 and y = -33.375 + 9.25 per deck.
- border_18 has its wall at +Y and looks the same when turned. Each one lies along two decks, with its diamond where they meet.
- deck_a has two slabs of 4.1 to 5.2 deep instead of at most 4.5, because two slabs can't fill 9.25 otherwise. A third one adds a seam per deck, and the long view is calmer without it.

## Known problems

None.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
