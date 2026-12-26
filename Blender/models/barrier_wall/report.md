# barrier_wall

**Result:** all automatic checks passed

**Request:** `Blender/requests/022-barrier-wall.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 6.00 × 0.80 × 10.00 | 6 × 0.8 × 10 |
| Triangles | 2,326 | at most 2,400 per step |
| Kind | effect | |
| Origin | custom | |
| Build rounds | 9 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `barrier_wall_whole_1` | 328 | 0, 0, 0 |  |
| `barrier_wall_whole_2` | 352 | 0, 0, 0 |  |
| `barrier_wall_whole_3` | 400 | 0, 0, 0 |  |
| `barrier_wall_whole_4` | 322 | 0, 0, 0 |  |
| `barrier_wall_damaged_1` | 468 | 0, 0, 0 |  |
| `barrier_wall_damaged_2` | 496 | 0, 0, 0 |  |
| `barrier_wall_damaged_3` | 552 | 0, 0, 0 |  |
| `barrier_wall_damaged_4` | 446 | 0, 0, 0 |  |
| `barrier_wall_broken_1` | 560 | 0, 0, 0 |  |
| `barrier_wall_broken_2` | 596 | 0, 0, 0 |  |
| `barrier_wall_broken_3` | 580 | 0, 0, 0 |  |
| `barrier_wall_broken_4` | 590 | 0, 0, 0 |  |

## The wall

Measured on the exported file, opened again. The box is 6 × 0.8 × 10 studs, from z = -2 to 8.

**The lines the panels turn around,** straight up at this x and y in Blender. In Roblox that is −x and z = y:

| Between panels | x | y | Folds |
|---|---|---|---|
| 1 and 2 | -1.5 | 0.28 | to the back: the backs come together |
| 2 and 3 | 0 | -0.28 | to the front: the fronts come together |
| 3 and 4 | 1.5 | 0.28 | to the back: the backs come together |

The pictures fold it like this: panels 1 to 4 are turned by −a, +a, −a, +a around the upright axis, counterclockwise seen from above. Flat is a = 0.

| Mesh | Triangles | Reaches past its own width |
|---|---|---|
| `barrier_wall_whole_1` | 328 | 0.11 |
| `barrier_wall_whole_2` | 352 | 0.11 |
| `barrier_wall_whole_3` | 400 | 0.11 |
| `barrier_wall_whole_4` | 322 | 0.11 |
| `barrier_wall_damaged_1` | 468 | 0.11 |
| `barrier_wall_damaged_2` | 496 | 0.11 |
| `barrier_wall_damaged_3` | 552 | 0.11 |
| `barrier_wall_damaged_4` | 446 | 0.11 |
| `barrier_wall_broken_1` | 560 | 0.11 |
| `barrier_wall_broken_2` | 596 | 0.11 |
| `barrier_wall_broken_3` | 580 | 0.23 |
| `barrier_wall_broken_4` | 590 | 0.37 |

| Step | Side | Lines through | Usual depth inside the box | Deepest groove | Widest groove | Grooves together | Accent |
|---|---|---|---|---|---|---|---|
| whole | front | 0 | 0.07 | 0.12 | 0.00 | 0.0% | 5.3% |
| whole | back | 0 | 0.07 | 0.12 | 0.00 | 0.0% | 5.3% |
| damaged | front | 0 | 0.07 | 0.25 | 0.15 | 1.9% | 5.6% |
| damaged | back | 0 | 0.07 | 0.25 | 0.15 | 1.9% | 5.6% |
| broken | front | 0 | 0.07 | 0.25 | 0.25 | 5.8% | 5.8% |
| broken | back | 0 | 0.07 | 0.25 | 0.25 | 5.8% | 5.8% |

For each step 40,000 lines of sight were tried, up to 85 degrees sideways and up or down, half of them close to a seam or an edge. Seen at an angle, the outline lies at most 0.00 further in than in the first step.

- From whole to damaged, the shape or brightness changes on 5% of the front and 5% of the back.
- From damaged to broken, the shape or brightness changes on 11% of the front and 11% of the back.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Gunmetal Light | `#6B7180` | 42% |
| Gunmetal | `#555B6A` | 34% |
| Ink | `#262B40` | 16% |
| Patch | `#E0568F` | 6% |
| Cream | `#E9DDC6` | 1% |
| Leather | `#54403A` | 1% |

## Files

- `barrier_wall.glb`: opened again in an empty scene, the same as the original
- The colors come from the agent palette, `Blender/tools/agent_palette.png`, which is also inside the exports
- `preview_1_views_whole.png`
- `preview_2_outline_whole.png`
- `preview_3_views_damaged.png`
- `preview_4_outline_damaged.png`
- `preview_5_views_broken.png`
- `preview_6_outline_broken.png`
- `preview_7_scale.png`
- `preview_8_details.png`
- `preview_9_steps.png`
- `preview_10_game.png`
- `preview_11_folding.png`

## Notes

- **Hinges:** seam 1 belongs to panel 1 and seam 2 to panel 2. The upper hinge of seam 3 belongs to panel 4 and the lower one to panel 3. There are knuckles on both sides of every seam, so both sides look the same. The ones on the side that opens swing along with their panel.
- **The outer edges stay whole** in all three steps: cracks end in a point about 0.2 before x = -3 and x = 3. At the inner seams they run on into the next panel.
- **Smaller cracks** that branch off have no lighter edge, to stay below 600 triangles per mesh.

## Known problems

- The palette has no metal tone lighter than Gunmetal Light. So on panels 1 and 3 the lighter edge of a crack has the color of the panel itself, and only stands out by its slope and the light on it. On panels 2 and 4 it really is lighter.
- The dents are visible from 50 studs, but soft. The cracks carry the difference between the steps, because Ink is the only much darker tone.
- Folded together completely, what stands out near a fold line (band, stitches, raised part: up to 0.11 past the line) cuts into the neighbor: by calculation up to about 0.6 studs from the fold for band and stitches, 0.2 when a quarter is unfolded, and less than 0.1 from half on.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
