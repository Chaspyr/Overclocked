# 004: Boardwalk in plain blocks

**Needed for:** playing the first map before anything is detailed. The project owner approved the harbor theme, the layout and this request on 2026-12-24.

**Goal:** a playable map that is exactly the plan. Correct sizes matter most. Looks only have to make areas and cover easy to tell apart. Walls will still move after playtests, so no time goes into detail.

**Read first:**

- `Docs/maps/boardwalk.md`: the idea, the areas and the picture of the layout
- `Docs/maps/boardwalk.json`: **the source for every size and position**. When a text and this file differ, the file wins.
- `Docs/map-design.md`: why the sizes are what they are

## Coordinates

The plan uses Roblox directions: x to the east, z to the south, y up, with the street at height 0. In Blender that becomes:

| Plan | Blender |
|---|---|
| x (east) | −X |
| z (south) | Y |
| height | Z |

So Bakery (plan x −116 to −64) is on the **+X** side in Blender, and Ferry (plan z 88 to 112) is on the **+Y** side. Please check this first: a mirrored map would look right and play wrong. The scene origin is the plan's 0, 0 at street height, and every mesh stays at its place in the map.

## boardwalk_blocks

- **Kind:** whole map, rough version
- **Size (studs):** playable part 228 × 212, plus the buildings and water around it
- **Triangles:** at most 10,000 for everything
- **Colors:** palette only, flat, no reserved colors. No orange for the plant areas: that is the bomb's color.
- **Export:** `Blender/models/boardwalk_blocks/boardwalk_blocks.glb`, one file with separate meshes as listed below

### What to build

1. **Floor.** Every area in `areas`, at its `height`. Later areas lie on top of earlier ones. Give the floor a checker of 8 × 8 studs in two close tones, lined up with the plan's 0, 0, so testers can judge distance. One step darker than the walls of that area.
2. **Basin and drains,** 4 studs lower with straight, vertical edges. The two ramps are 8 long and flat, without steps. The drains cut through the rim, so the rim has a northern and a southern half.
3. **Buildings.** Everything outside the areas is solid building, up to 16 studs beyond the playable part, except where there is water. All roofs are flat and **16 high**. That is out of reach: a player can stand on something 8 high and jump 4.5.
4. **Water** along the west and south, following `water`: a flat surface at height −6, with a vertical quay wall down to it. Where a floor touches the water, add a railing 3 high and 0.5 thick, just outside the floor.
5. **Cover.** Every item in `cover`, as a plain block with its exact footprint and `height`, measured from the floor it stands on. Leave out the **Windmill tower**: the main session places the existing `fan_windmill` there.
6. **Letters:** a large A and B, 6 high, flat on a wall inside each site, with the bottom at least 7 studs above the floor. At most 0.25 thick, and visible from both attacker entrances if possible.
7. **Landmarks as simple shapes,** three to ten blocks each, standing on the roofs or on their cover block, so testers can use them as a compass. Tops between 25 and 35 studs above the street. Nothing hangs lower than 14 studs above a floor:
   - Ferry: a USB plug
   - Nets: a crane with a cable spool
   - Quay: a lighthouse
   - Bakery: a heat sink chimney, on the Oven
   - Steps: an arch with a clock
   - Laundry: a line with washing between two roofs
   - Alley: a stack of three round doors
   - Cold Hall: an ice cream cone, on the Ice machine
   - Post Office: a tower of parcels, on the Sorting kiosk

### Colors

| Area | Walls | Remark |
|---|---|---|
| Ferry, Post Office | Mist | |
| Nets, Quay | Sand | |
| Bakery | Clay | |
| Steps, square and Basin | Cream | |
| Laundry, Alley | Sage | |
| Cold Hall | Teal | |
| West Drain and the corridor behind it | Cream | A band of Clay along the top of the walls |
| East Drain and the corridor behind it | Cream | A band of Teal along the top of the walls |
| Water | Darker Teal | Never blue |

- A wall between two areas has the color of the area you see it from.
- **Cover** contrasts with its area: Stone for full cover, lighter Mist for low cover (4 high). Players must see the difference at once.
- **Every opening** in `openings` has a lighter Cream frame of 1 stud wide on the wall ends beside it, flat on the wall, so it doesn't make the opening narrower.

### Separate meshes

- One mesh per area group: `ferry`, `nets`, `quay`, `bakery`, `steps`, `basin` (with the square and both drains), `laundry`, `alley`, `cold_hall`, `post_office`. Each contains its floor, its walls and its half of the buildings beside it. How the buildings are divided is up to you.
- `water`
- **One mesh per cover item,** named after it, such as `cover_bread_van`, and `cover_pipe_valve_west` and `cover_pipe_valve_east`. After a playtest we want to move cover without a new delivery.
- One mesh per landmark, such as `landmark_ferry`.
- All names start with `boardwalk_blocks_`.

### Collision

Also deliver `boardwalk_blocks_collision.json`: a list of plain boxes that together are the map's collision. The main session makes them from this list, so no collision mesh is needed.

```json
{"name": "cover_bread_van", "center": [-100, 4, -39], "size": [12, 8, 6], "rotation": [0, 0, 0]}
```

- In **plan coordinates**: center as x, height, z. Rotation in degrees around x, y and z, used only by the two ramps. Write in the report how a ramp's rotation is meant.
- Floors are at least 2 thick. Boxes of one floor level meet exactly, without gaps or steps.
- As few boxes as reasonable. Boxes may overlap each other inside buildings, but never stick out into the playable part.
- Include the railings and cover, without the windmill. Landmarks and letters need no collision.

### Must have

- **Openings, corridors, cover and heights exactly as in the plan,** within 0.05 studs.
- Closed meshes without faces that lie on top of each other, because those flicker in Roblox.
- Nothing on the walls sticks out more than 0.1 studs into the playable part, apart from the letters.

### Must not have

- Doors, windows, props, bevels or decoration
- A roof or beam above the playable part, apart from the arch and the washing line
- Anything a player could mistake for cover that isn't in the plan

## Extra checks

1. **Compare with the plan:** for the middle of every square stud inside the areas, measure the height of the exported model from above and compare it with the plan, both for the visible model and for the collision list. Leave out squares under a landmark. Report how many differ by more than 0.05. It should be 0.
2. **Direction:** the report lists the center and size of every mesh in plan coordinates, so mirroring shows up at once.

## Previews

- Straight from above, in the same direction as `Docs/maps/boardwalk.png` (north up, Bakery on the left), so they can be compared side by side
- From an angle, from the south and from the north
- At eye height, 4.5 studs above the floor: from each of the eight `openings` looking inward, from both starts, and from the bottom of the basin. Put a 5.15-stud player dummy about 30 studs away in each.
- No outline view and no close-ups needed

If anything in the plan can't be built as written, ask a `QUESTION` instead of changing the plan.

## Changes, 2026-12-24: lighter cover

**Why:** in the playtest, dark agents were hard to see in front of the Stone cover. The project owner approved asking for lighter cover. The colors below were tried on the map in Studio, and dark agents stand out clearly in front of them.

| Cover | Was | Becomes |
|---|---|---|
| Full cover, everything higher than 4 | Stone | **Cream Light** `#F5EDDC` |
| `cover_pipe_valve_west` and `cover_pipe_valve_east` | Stone | **Teal Light** `#BCD1CE`, because the walls around them are Cream |
| Low cover, 4 high | Mist | Stays Mist |

- **Only colors change.** Shapes, sizes, positions, origins, names, landmarks, letters and the collision list stay exactly the same.
- **Export:** update `boardwalk_blocks.glb`, and also deliver `boardwalk_blocks_cover.glb` with only the 17 changed meshes, each at the same place in the map. Then only those have to be uploaded.
- The plan has one new value, the attackers' start in `boardwalk.json`. It is not visible in the model.
- **Checks:** the comparison with the plan again, and proof that nothing but the colors of these 17 meshes differs from the delivered version.
- **Previews:** only the eye height pictures, with a dark player dummy (Ink) in front of cover in both sites and next to a pipe valve.
