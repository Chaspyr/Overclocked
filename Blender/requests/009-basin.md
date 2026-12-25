# 009: Basin, the finished middle of Boardwalk

**Needed for:** the second finished area of the map. The project owner did a playtest on 2026-12-24, is happy with the layout, and approved requesting the finished Basin.

**Goal:** the middle of Boardwalk, finished in the same style as the Bakery, at exactly the sizes of the plan. It takes the place of the plain blocks in Overclocked DEV.

**The walls no longer move.** Still read sizes and positions from `boardwalk.json`, and never copy them by hand.

**Read first:**

- `Blender/requests/007-bakery.md` and `Blender/models/bakery_area/report.md`: this request works the same way, and only says what is different
- `Docs/maps/boardwalk.md`: "The idea" and "The place"
- `Docs/maps/boardwalk.json`: **the source for every size and position**. When a text and this file differ, the file wins.
- `Docs/map-design.md`: "Checklist for a finished area"
- `Docs/art-direction.md`: "Environment" and "Maps"

## What the Basin is

A drained cooling basin, 4 studs below the street, with a street around it and the fan windmill in the middle. The harbor used to cool its circuit board with seawater here. Now it is dry, and two empty drains lead away: the west one toward the warm Bakery, the east one toward the Cold Hall.

It should feel like an old town square around an empty swimming pool, built from parts of a cooling system.

**This is the most contested place on the map.** People fight here from above and below at the same time, so calm surfaces and clear edges matter more than decoration.

## What it covers

All areas in the plan with `"zone": "mid"`: the square, the basin, and on both sides the drain, the ramp, the turn and the door.

Together, the new pieces replace exactly these four meshes of `boardwalk_blocks`:

`basin`, `cover_pipe_valve_west`, `cover_pipe_valve_east` and `cover_ice_boxes`

- **The windmill stays as it is.** The main session places the existing `fan_windmill` at 0, −4, −4 in plan coordinates. Leave it out of `basin_area.json`, but show it in the pictures.
- **The clock arch above M1** belongs to Steps and stays plain for now.
- **Finished neighbor:** at A2, the area meets the finished Bakery. Its uprights and `bakery_rest` are already there. `bakery_rest` reaches to x −52, so check that nothing overlaps.
- **Plain neighbors:** everywhere else it meets plain blocks, without holes, steps or overlapping faces.
- **Collision doesn't change.** The game keeps the boxes from `boardwalk_blocks_collision.json`.

## Files that must not change

These are uploaded and in the game: `harbor_walls`, `harbor_ground`, `harbor_details`, `bakery_rest`, `crate` and `fan_windmill`. Use their pieces freely, but don't deliver a new version. New pieces and new colors go in new models with their own names. The names below are a proposal, so split it differently if that builds better.

## Models

### 1. harbor_walls_cream

- **What it is:** the pieces of `harbor_walls` that this area needs, in **Cream** with Cream Dark trim, made with the color setting in the script. The shapes stay the same.
- **Filler pieces** for widths that the existing pieces don't make are welcome.
- **Triangles:** at most 2,500 per piece

### 2. Roof edges

They tell players which side they are on, as the colored bands do in the block version.

| Part | Roof edge |
|---|---|
| Around the square | Cream, from `harbor_walls_cream` |
| West Drain, its ramp, turn and door | Clay. The existing `harbor_walls` pieces should fit |
| East Drain, its ramp, turn and door | Teal, as a new model `harbor_walls_teal`. Only the pieces that are needed. Cold Hall will use them too |

### 3. harbor_ground_cream

- **What it is:** street tiles and borders for the square and both turns, one step darker than the walls: Cream Dark, with Stone for small parts
- **Must have:** the top exactly at 0. Relief only goes down, at most 0.1.
- **Triangles:** at most 1,500 per piece

### 4. harbor_basin

Pieces for the part below the street.

| Piece | What it is |
|---|---|
| Floor | Tiles with the top exactly at −4, in a clearly different tone than the street: Sand Dark or Clay Dark. Seams may run like lines on a circuit board |
| Edge | The vertical side of the basin and the drains, from −4 to 0, with inner and outer corners |
| Edge under a wall | The same, where a building stands on the edge. That is along both drains (x −44 to −32 and 32 to 44) and along the ramps, where the lower end is sloped |
| Ramp | 8 long and 10 wide, from 0 to −4. A flat slope without steps. Ribs may go down at most 0.1 |
| Grating | A closed grating for in the floor of the drains. Nobody can look through it |

- **The rim must be seen at once,** from above and from below. End the street in a strip of Mist Light, about 1 wide and level with the floor.
- **The rim is exactly at 0, flat and without a railing.** It works as low cover: standing next to it you look over it, crouching you disappear. Nothing may stick up, not even a little.
- **Old waterline:** one or two calm lines on the edge show how high the water was.
- **Triangles:** at most 1,500 per piece

### 5. basin_cover

Separate meshes. Sizes are width × depth × height, with width along the plan's x.

| Item | Size | Triangles | What it is |
|---|---|---|---|
| `pipe_valve_west` | 4 × 6 × 8 | 4,000 | A chunky valve block with a large wheel, mostly Teal Light, with Clay trim. It stands against the wall |
| `pipe_valve_east` | 4 × 6 × 8 | 4,000 | Its brother, mostly Teal Light, with Teal trim and some frost |
| `ice_boxes` | 4 × 6 × 4 | 1,500 | Tightly stacked cool boxes with a flat top, mostly light Mist |

- The wheels and pipes stay inside the box, or the body fills the box behind them. Bullets stop at the box.
- Both valves have different outlines, so players also know the side without seeing color.

### 6. basin_details

- **Kind:** small props without collision, on walls or roofs. At most 500 triangles each.
- **East side:** frosted pipes, in Mist Light and Teal Light. **West side:** a little flour dust in clean, light shapes at the foot of the walls.
- **The joke of this area:** a swimming ring with Teal and Cream Light stripes on a hook, high on a wall next to the empty basin. It hangs at least 9 studs above the street, and far from the four openings.
- Use the cables, vents, pipes, signs and plant boxes of `harbor_details` as well. Around the square they hang **at least 8 studs above the street**, because players in the basin look up at heads on the rim.
- Cables hang at least 14 studs above the street, and stay out of the windmill's blades: x −9 to 9, z −12 to −6.
- Nothing stands on a floor.

### 7. basin_rest

The plain roofs, the plain walls that only other areas see, and what lies below, like `bakery_rest`.

### 8. basin_area

The assembled area. It has no export of its own.

- **Deliver `basin_area.json` and `basin_area_pieces.json`** in exactly the format of `bakery_area`, so the same script in Studio can build them.
- **Total:** at most 150,000 triangles with all copies counted, and at most 45 different meshes. Fewer different meshes is better: use one piece often.

## Must have

- Everything under "Must have" and "Must not have" of request 007 counts here too: fitting the boxes, flat tops of low cover, heavy cover, existing palette only, no reserved colors, no moving or glowing parts.
- **Openings** A2, B2, M1 and M2 keep their exact width and stay open at the top. Give each one light uprights on the side of this area, in Cream Light. At A2, the ones of the Bakery already stand there.
- **Calm walls between 3 and 6 studs** above the street, and a calm basin edge.
- **Agents stand out** in front of the walls, both floors and the edge, because players look down here as often as straight ahead.
- **No new places to stand or hide.** Nothing in the basin or the drains may look like cover, apart from the windmill.
- **Landmarks stay visible:** roofs with ridges up to 20 studs at most.

## Extra checks

1. **Compare with the plan,** as in request 007, for both floor levels and the ramps. Leave out the windmill's square. Report how many squares differ. It should be 0.
2. **Rim:** the height of the whole rim, measured along its edge. Everything between −0.1 and 0.
3. **Lines of sight:** at least 4,000 random pairs of points, with eyes at 4.5 and 3.2 **above the floor of each point**. At least half of the pairs have one point in the basin or a drain and one on the street. Count the windmill in both versions. Explain or fix every difference that isn't right at an edge.
4. **Seams:** no holes or overlapping faces between pieces, with the plain blocks, or with the finished Bakery at A2.
5. **Unchanged files:** proof that the uploaded models listed above are still the same files.
6. **Direction:** the place and size of every placed piece in plan coordinates.

## Previews

- The usual sheets for each model
- **For the area,** together with the windmill, the finished Bakery and the plain blocks around it:
  - Straight from above, with north up, next to the block version
  - From an angle, from the southwest and the northeast
  - At eye height, 4.5 studs above the floor: from M1, M2, A2 and B2 looking inward, from the basin floor toward M1 and M2, and from the bottom of each ramp looking up
  - The pictures from the four openings again in black and white. Every opening, the rim and every cover must still be easy to find.
  - **Surge and Haze:** on the rim seen from the basin, in the basin seen from the rim, in both drains, and in front of the walls behind M1 and M2
- Use sunlight from the southeast, as in the game.

If something can't be built as written, or two rules conflict, ask a `QUESTION` instead of changing the plan.

## Changes (2026-12-24)

Found in Studio after the approval. **Only the list `basin_area.json` changes.** No model changes, so nothing has to be uploaded again.

**Two ridges float above open street.** They stand partly or completely past their wall, above the floor of the next area:

| Piece | Center (x, y, z) | What is below it |
|---|---|---|
| `harbor_walls_teal_ridge` | 66.5, 17.75, −47 | Completely above the floor of the Cold Hall. The wall there is only 2 thick, from x 62 to 64 |
| `harbor_walls_teal_ridge` | 66.5, 17.75, −14 | For 70% above the floor of the Alley. The building there runs from x 62 to 66 |

- **Wanted:** every ridge stands completely on a building. Move, turn or remove them, together with their cables and the ridges on the other side where needed. Both ends of a cable must still end at something solid, and the cable stays at least 14 studs above the street.
- **Leave everything else as it is.**
- **New check in the tool:** every piece above 8 studs either hangs on a wall, or stands on a building box over its whole footprint. Compare with **all areas of the plan**, not only the area being built. The main session missed this too, because it only looked at the floor of the Basin. Run it on `bakery_area` as well. In Studio, nothing floats there.
- **Deliver:** the new `basin_area.json`, the updated report, which pieces moved, and a picture from the Cold Hall and one from the Alley, both looking up at that roof.
