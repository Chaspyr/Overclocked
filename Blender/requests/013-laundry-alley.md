# 013: Laundry and Alley, the finished way to site B

**Needed for:** the sixth finished area of the map. The project owner approved requesting the finished Laundry and Alley on 2026-12-25.

**Goal:** the yard where attackers choose between the Alley and the middle, and the Alley itself up to the Cold Hall, finished in the same style as the other areas, at exactly the sizes of the plan. They take the place of the plain blocks in Overclocked DEV.

**Read first:**

- `Blender/requests/007-bakery.md`, `010-cold-hall.md` and `012-nets-steps.md`, with the reports of `cold_hall_area` and `nets_area`: this request works the same way, and only says what is different
- `Docs/maps/boardwalk.md`: "The idea" and "The place"
- `Docs/maps/boardwalk.json`: **the source for every size and position**. When a text and this file differ, the file wins.
- `Docs/map-design.md`: "Checklist for a finished area"
- `Docs/art-direction.md`: "Color" and "Maps"

## What Laundry and the Alley are

**Laundry** is the washing place of the harbor town. The washing dries on ribbon cables, high between the roofs. Washing machines stand in the middle of the yard.

**The Alley** is the narrow way behind it, with two corners. People fight here at short range. A stack of round washing machine doors on the roof tells players where they are.

Both have Sage walls. A street of 10 wide connects the yard with Steps.

**The floor is flat at 0 everywhere.** Nothing may look like a stair, a ledge or a curb.

## What it replaces

The plan areas `laundry`, `laundry_link`, `alley_s`, `alley_turn` and `alley_n`:

| Part | x | z |
|---|---|---|
| Laundry, the yard | 56 to 96 | 44 to 84 |
| Street between Steps and Laundry | 14 to 56 | 48 to 58 |
| Alley, southern part | 84 to 96 | 4 to 44 |
| Alley, the turn | 66 to 96 | −7 to 4 |
| Alley, northern part | 66 to 78 | −36 to 4 |

Together, the new pieces replace exactly these six meshes of `boardwalk_blocks`:

`laundry`, `landmark_laundry`, `cover_washing_machines`, `alley`, `landmark_alley` and `cover_laundry_cart`

`landmark_ferry` and `ferry` stay. The big plug of the Ferry stands on a roof at x 17.7 to 38.3, z 68.6 to 82.5, so the new roof has to be there too.

**Finished neighbors:**

- **Steps,** at x 14. Its floor is already there.
- **Cold Hall,** at B1 (z −36). Its uprights, its floor border and its walls are already there. `harbor_walls_cream_face_upright` at x 65 to 66 may stay, as your report says.
- **Basin,** behind the thin wall between x 62 and x 66. West of it lies the East Drain.
- **Shared roofs:** `cold_hall_rest`, `basin_rest` and `nets_rest` already cover parts of the roofs, and several Teal ridges stand on them. Take over only what the six meshes cover, and check that nothing overlaps.

**Plain neighbor,** without holes, steps or overlapping faces: the **Ferry,** at z 84 (x 56 to 68). This is a barrier of the attackers.

**Collision doesn't change.** The game keeps the boxes from `boardwalk_blocks_collision.json`.

### A small change to Nets and Steps

Four thin pieces of `nets_area` lie on the plain walls of Laundry, at x 13.76 to 14:

- two copies of `harbor_walls_nets_face_end`, at z 46 to 47 and z 59 to 60
- two copies of `harbor_walls_cream_face_upright`, at z 47 to 48 and z 58 to 59

They go now that this wall gets finished. **Deliver a new `nets_area.json` without these four, and change nothing else in it.** The new walls at x 14 belong to `laundry_area`. On the side of Steps they are Cream, like the walls next to them.

The thin pieces on the walls of the Ferry stay until the Ferry is finished.

## Files that must not change

Everything that is uploaded and in the game:

- `harbor_walls`, `harbor_walls_cream`, `harbor_walls_teal`, `harbor_walls_cool`, `harbor_walls_sand`, `harbor_walls_nets`
- `harbor_ground`, `harbor_ground_cream`, `harbor_ground_cool`, `harbor_ground_sand`, `harbor_ground_nets`, `harbor_basin`
- `harbor_details`, `basin_cover`, `basin_details`, `basin_rest`
- `bakery_oven`, `bakery_shop`, `bakery_cover`, `bakery_rest`
- `cold_hall_machine`, `cold_hall_cover`, `cold_hall_store`, `cold_hall_details`, `cold_hall_rest`
- `quay_lighthouse`, `quay_cover`, `quay_details`, `quay_rest`
- `nets_crane`, `steps_clock`, `nets_cover`, `nets_details`, `nets_rest`
- `crate` and `fan_windmill`

Use their pieces freely, but don't deliver a new version. New pieces go in new models with their own names. The names below are a proposal, so split it differently if that builds better.

## Models

### 1. harbor_walls_sage

- **What it is:** the pieces of `harbor_walls` that this area needs, with **Sage** walls and Sage Dark and Cream trim, made with the color setting in the script. The shapes stay the same.
- **Roof edges and ridges:** the existing `harbor_walls_teal`. Teal roofs tell players that they are on the east side.
- **Uprights** in Cream Light on both sides of the openings to the Ferry, to Steps and to B1, on the side of this area, and at the openings from the yard to the street and to the Alley.
- **Where Sage meets Cream or Teal,** the change lies in a corner or behind an upright, never halfway along a flat wall.
- **Triangles:** at most 2,500 per piece

### 2. harbor_ground_laundry

- **What it is:** floor tiles and borders, a step darker than the walls: mostly Stone, with Sage Dark for the border. Use the tiles of `harbor_ground_cool` where they fit, and make new pieces only where a color or a width needs them.
- **Must have:** the top exactly at 0. Relief only goes down, at most 0.1.
- **Must not have:** water, puddles, foam, soap bubbles or a light blue floor. **Haze's Coolant is a field of blue ice plates that slows players,** so nothing on a floor may look like it.
- **Triangles:** at most 1,500 per piece

### 3. laundry_line

- **Kind:** landmark, on two roofs
- **What it is:** wide, flat ribbon cables used as washing lines, with washing on them
- **Place:** where the block version hangs: x 48.2 to 73.8, z 38.8 to 65.8. The posts stand on the roof north of the yard and the street (z at most 44, x 32 to 84) and on the roof south of the street (z at least 58, x at most 56), each over its whole footprint. Seen from above, the line crosses the street and stays out of the open sky above the middle of the yard.
- **Above the street** the lowest point is at least 18 studs high.
- **Height:** it ends between 28 and 32 studs above the street
- **Triangles:** at most 6,000
- **Colors:** the ribbon in stripes of Teal Dark, Cream Light, Clay and Stone Dark. The washing in Cream Light, Sand, Clay Light, Mist and Teal. **No pink, red, purple or blue** as in the block version, and no dark green, because red is the enemy, blue is an ally, and purple and dark green are Haze's clothes.
- **Nothing may look like a person** hanging above the roof. No shirt right above trousers. Towels, sheets, socks and single shirts are fine.
- **Must have:** recognizable by its outline alone from the yard, the street and the Ferry side. The washing hangs still.

### 4. alley_doors

- **Kind:** landmark, on a roof
- **What it is:** a stack of round washing machine doors, a little crooked, with chunky hinges and thick round glass
- **Place:** where the block version stands: x 73.85 to 82.15, z 5.35 to 13.65, on the roof between the yard and the turn of the Alley
- **Height:** it ends between 31 and 34 studs above the street
- **Triangles:** at most 6,000
- **Colors:** rings in Cream Light and Mist, cases in Mist Dark or Teal, glass in Ink. No dark green. The glass is not see-through and doesn't glow.
- **Must have:** round doors on all four sides, because players see it from the yard, from the Alley and from the Cold Hall. Recognizable by its outline alone. Three round shapes above each other can look like a traffic light from far away, so avoid that.

### 5. laundry_cover

Separate meshes. Sizes are width × depth × height, with width along the plan's x.

| Item | Size | Triangles | What it is |
|---|---|---|---|
| `washing_machines` | 10 × 6 × 8 | 5,000 | Large washing machines, back to back and stacked in two layers, tightly packed |
| `laundry_cart` | 4 × 6 × 4 | 1,500 | A heavy metal laundry cart with a closed, flat lid |

- **The washing machines stand free,** at x 70 to 80, z 60 to 66. Players look around all four vertical edges, so these are straight and vertical over the full height. All four sides look finished. No gaps between the machines.
- **The cart stands against the west wall of the Alley,** at x 84 to 88, z 19 to 25. It is solid down to the floor, with its wheels in the outline and no gap below it. The top is flat, with nothing on it. It stops bullets, so it is metal and not cloth or a basket.
- **Colors:** the machines mostly Cream Light, the cart mostly light Mist, so both stand out from the Sage walls. Teal, Clay and Stone for trim.
- **The doors** are closed, with Ink glass that nobody can see through.

### 6. laundry_details

- **Kind:** small props without collision. At most 500 triangles each. Use `harbor_details` where it fits: signs, vents, pipes and plant boxes.
- **The joke of this area:** a floppy disk hung out to dry between two socks, on a short line with pegs, on the north wall of the yard (z 44) and at least 9 studs above the street. At most 4 wide.
- **The Alley needs no second joke.** The doors are enough.
- **Cables** may hang across the southern part of the Alley, at least 14 studs above the street, at most two. Not across the yard, and not where they cross the doors or the ice cream cone as seen from the Alley.
- Nothing hangs lower than 8 studs above the floor, and nothing stands on it. Keep the floor around x 90, z 8 clear and calm, because an orb will float there later.

### 7. laundry_rest

The plain roofs, the plain walls that only other areas see, and what lies below, like `nets_rest`.

### 8. laundry_area

The assembled area, with Laundry and the Alley in one. It has no export of its own.

- **Deliver `laundry_area.json` and `laundry_area_pieces.json`** in exactly the format of `nets_area`, so the same script in Studio can build them.
- **Total:** at most **80,000 triangles** with all copies counted, and at most 45 different meshes. This is less than before, because the game now draws up to 109,000 triangles in the heaviest view we measured, players not included. Nets and Steps needed 61,336.

## Must have

- Everything under "Must have" and "Must not have" of request 007 counts here too: fitting the boxes, flat tops of low cover, heavy cover, existing palette only, no reserved colors, no moving or glowing parts.
- **Openings** keep their exact width and stay open at the top:

| Opening | Width |
|---|---|
| Laundry to the Ferry (z 84) | 12 |
| Steps to the street (x 14), and the street into the yard (x 56) | 10 |
| Laundry to the Alley (z 44) | 12 |
| The turn of the Alley (z −7 to 4) | 11 |
| B1, Alley into the Cold Hall (z −36) | 12 |

- **Calm backgrounds between 0 and 8 studs** where long lines end. Details go above 8.
  - The east wall of the yard and the Alley (x 96), around z 42 to 62: the end of the longest line here, 111 studs, from Steps through the street
  - The north wall of the turn (z −7, x 84 to 96) and the south wall of the yard (z 84, x 76 to 96): both ends of the line through the Alley, 90 studs
  - The south wall of the turn (z 4, x 66 to 78): the end of the line from the Cold Hall through B1, 86 studs
- **Surge and Haze** have to stand out in front of all walls and cover. **Haze is the hard one here:** dark green clothes in front of green walls, partly in the shade. If Haze doesn't stand out as clearly as in front of the walls of the Cold Hall, make the walls lighter, for example with Sage Light, and leave the agents alone.
- **Sun and shade,** measured in the game:
  - In the shade: the whole east wall (x 96), the south walls of the yard, the street and the turn (z 84, 58 and 4), and the east wall of the northern Alley (x 78)
  - In the sun: the west walls (x 56, 66 and 84) and the north walls of the yard and the street (z 44 and 48)
  - Partly in the sun: the north wall of the turn (z −7)
- **No new places to stand or hide,** also not around the machines or between the cart and the wall.
- **Roofs** with ridges up to 20 studs at most. Everything on a roof stands on a building over its whole footprint.

## Extra checks

1. **Compare with the plan,** as in request 007. Report how many squares differ. It should be 0.
2. **Lines of sight,** for both eye heights, 4.5 and 3.2. Explain or fix every difference that isn't right at an edge:
   - at least 4,000 random pairs of points inside the whole area
   - at least 4,000 pairs with one point in this area and one in the finished Cold Hall
   - at least 4,000 pairs with one point in this area and one in the finished Steps
3. **Seams:** no holes or overlapping faces between pieces, with the plain blocks, with the finished Steps, Cold Hall and Basin, or on the shared roofs. Look extra closely at x 14, where the four thin pieces go, and at the thin wall at x 62 to 66.
4. **Nothing floats:** as in request 012, compared with all areas of the plan. For the washing line, each post counts by itself.
5. **Unchanged files:** proof that the uploaded models listed above are still the same files, and that `nets_area.json` only misses the four pieces.
6. **Direction:** the place and size of every placed piece in plan coordinates.
7. **The self-test** of the tools, if you change them.

## Previews

- The usual sheets for each model
- **For the area,** together with the finished areas and the plain blocks around it:
  - Straight from above, with north up, next to the block version
  - From an angle, from the southwest and from the northeast
  - At eye height, 4.5 studs: from the barrier of the attackers looking in, from Steps into the street, from the street in both directions, from the yard into the Alley, from both corners of the Alley in both directions, and from the Cold Hall through B1
  - The pictures from the openings again in black and white. Every opening and every cover must still be easy to find.
  - **Surge and Haze** in front of every wall that ends a long line, on all sides of the machines and at the cart, in the sun and in the shade. At the east wall also seen from Steps through the scope of the Sniper (20 degrees field of view, vertical).
  - The washing line and the doors as an outline only: the line from the yard and the street, the doors from the yard, the Alley and the Cold Hall
- Use sunlight from the southeast, as in the game.

If something can't be built as written, or two rules conflict, ask a `QUESTION` instead of changing the plan.
