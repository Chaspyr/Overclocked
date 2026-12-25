# 010: Cold Hall, the finished site B of Boardwalk

**Needed for:** the third finished area of the map. The project owner approved requesting the finished Cold Hall on 2026-12-24.

**Goal:** site B, finished in the same style as the Bakery and the Basin, at exactly the sizes of the plan. It takes the place of the plain blocks in Overclocked DEV.

**First do the `CHANGES` of request 009** (at the bottom of `009-basin.md`), and deliver those separately. They are small, and they touch the wall that this area shares with the Basin.

**Read first:**

- `Blender/requests/007-bakery.md` and `Blender/requests/009-basin.md`, with the reports of `bakery_area` and `basin_area`: this request works the same way, and only says what is different
- `Docs/maps/boardwalk.md`: "The idea" and "The place"
- `Docs/maps/boardwalk.json`: **the source for every size and position**. When a text and this file differ, the file wins.
- `Docs/map-design.md`: "Checklist for a finished area"
- `Docs/art-direction.md`: "Color", "Environment" and "Maps"

## What the Cold Hall is

Site B: cool and tight. Everyone in this harbor town deals with the heat in their own way, and the ice seller fights it. This is their hall: a big ice machine with a giant ice cream cone on top, surrounded by freezers, a cold store, a shelf and a counter.

It should feel like an old market hall that was turned into an ice cream factory, built from the parts of a cooling system. The Bakery is a warm morning, and this is the cool shade next to it.

**People fight here at short range,** around corners and between high cover. So the edges of cover and the openings have to be clear at once.

## What it replaces

The plan area `cold_hall`: x 64 to 112, z −80 to −36.

Together, the new pieces replace exactly these nine meshes of `boardwalk_blocks`:

`cold_hall`, `landmark_cold_hall`, `cover_ice_machine`, `cover_freezer_row`, `cover_stacked_freezers`, `cover_shelf`, `cover_cold_store`, `cover_cool_boxes` and `cover_counter`

- **Finished neighbor:** at B2 the area meets the finished Basin. Its uprights and `harbor_ground_cream_sill` are already there, up to x 64.
- **A thin wall:** south of B2, from z −52 to −36, only 2 studs lie between the Basin (x 62) and this area (x 64). The Basin's pieces fill it up to x 63, and `basin_rest` reaches to x 64. Check that nothing overlaps and that no hole is left.
- **Plain neighbors:** the Alley at B1 and the Post Office at B3 stay plain blocks, without holes, steps or overlapping faces.
- **Collision doesn't change.** The game keeps the boxes from `boardwalk_blocks_collision.json`.

## Files that must not change

These are uploaded and in the game: `harbor_walls`, `harbor_walls_cream`, `harbor_walls_teal`, `harbor_ground`, `harbor_ground_cream`, `harbor_basin`, `harbor_details`, `basin_cover`, `basin_details`, `basin_rest`, `bakery_rest`, `crate` and `fan_windmill`. Use their pieces freely, but don't deliver a new version. New pieces and new colors go in new models with their own names. The names below are a proposal, so split it differently if that builds better.

## Models

### 1. harbor_walls_cool

- **What it is:** the pieces of `harbor_walls` that this area needs, with **Teal** walls and Teal Dark and Cream trim, made with the color setting in the script. The shapes stay the same.
- **Roof edges and ridges:** use the existing `harbor_walls_teal`, including its `roof_16`, which nothing uses yet.
- **Uprights** at B1, B2 and B3 are Cream Light, on the side of this area.
- **Triangles:** at most 2,500 per piece

### 2. harbor_ground_cool

- **What it is:** floor tiles and borders, one step darker than the walls: mostly Stone and Stone Dark, with Teal Dark for the border. Large, calm tiles, as in a market hall.
- **Must have:** the top exactly at 0. Relief only goes down, at most 0.1. Calm inside the plant area (x 78 to 100, z −70 to −44), because the game lays its lines there.
- **Must not have:** ice, frost, puddles, six-sided tiles or a light blue floor. **Haze's Coolant is a field of blue ice plates that slows players,** so nothing on a floor may look like it.
- **Triangles:** at most 1,500 per piece

### 3. cold_hall_machine

- **Kind:** landmark, on cover
- **What it is:** a large ice machine with a giant ice cream cone on top
- **Size (studs):** the machine is 10 × 12 × 14 (width × depth × height, with width along the plan's x). The cone stands on it, stays inside 10 × 10, and ends between 30 and 34 studs above the street.
- **Triangles:** at most 12,000 together
- **Separate meshes:** machine and cone
- **The machine:** mostly Cream Light and Mist Light, with Teal trim. Chunky compressor parts, vents and pipes. All four sides look finished, because players walk around it.
- **The cone:** a waffle pattern in shapes, and two or three round scoops with drips, in Hair Blonde, Skin Tan, Cream Light and Clay Light. Something on top, such as a waffle shaped like a fan blade. The pink cherry of the block version comes too close to enemy red, so leave that color out.
- **Must have:** recognizable by its outline alone, from B1, B2 and B3 and from the whole map

### 4. cold_hall_cover

Separate meshes, one per item. Sizes are width × depth × height, with width along the plan's x.

| Item | Size | Triangles | What it is |
|---|---|---|---|
| `freezer_row` | 6 × 8 × 8 | 4,000 | Tall freezers, back to back, with closed doors. Stands free, so all sides are visible |
| `stacked_freezers` | 6 × 10 × 8 | 4,000 | Chest freezers stacked in two layers, tightly packed. Stands against the north wall |
| `shelf` | 6 × 6 × 8 | 4,000 | A heavy rack full of tubs and boxes against a solid core, so nobody can see through. Stands free |
| `cold_store` | 16 × 8 × 14 | 6,000 | A small building in the southeast corner. Its north and west sides are visible. Thick insulated walls, and a closed cold room door |
| `cool_boxes` | 6 × 4 × 4 | 1,500 | Tightly stacked cool boxes, a family of the Basin's `ice_boxes` |
| `counter` | 4 × 10 × 4 | 2,000 | The ice seller's counter. Solid down to the floor, with a flat top and nothing on it |

- **Colors:** high cover mostly Cream Light, low cover mostly light Mist, so they stand out from the Teal walls. Teal, Clay and Sage for trim.
- **The door of the cold store** may not look like a way through, so no light frame around it.
- **Glass:** no see-through doors or windows. Bullets stop at all of it.

### 5. cold_hall_details

- **Kind:** small props without collision, on walls or roofs. At most 500 triangles each.
- **Letter B:** 6 high, at most 0.25 thick, in Ink, in the same style as `harbor_details_letter_a` and at the same place as in the block version
- **Cooling:** frosted pipes and vents high on the walls. Use those of `harbor_details` and `basin_details` where they fit.
- **Roof beams:** three or four at most, across the hall, at most 1 wide, with their underside at least 17 studs above the floor. They tell you that this is a hall, while the sky stays open.
  - They have no collision, and a thrown Strobe flies as high as 31 studs. So keep them few and slender, near the walls rather than above the plant area.
  - They never cross the ice cream cone as seen from B1, B2 or B3.
  - The sun comes in from the southeast, and the hall already lies partly in the shade. The beams may not make it clearly darker.
- **The joke of this area:** a small snowman with a fan pointed at itself, on the front edge of the cold store's roof. At most 2.5 studs high with everything, so nobody takes it for a player.
- Nothing hangs lower than 8 studs above the floor, and nothing stands on it.

### 6. cold_hall_rest

The plain roofs, the plain walls that only other areas see, and what lies below, like `basin_rest`.

### 7. cold_hall_area

The assembled area. It has no export of its own.

- **Deliver `cold_hall_area.json` and `cold_hall_area_pieces.json`** in exactly the format of `basin_area`, so the same script in Studio can build them.
- **Total:** at most 150,000 triangles with all copies counted, and at most 45 different meshes. Fewer different meshes is better: use one piece often.

## Must have

- Everything under "Must have" and "Must not have" of request 007 counts here too: fitting the boxes, flat tops of low cover, heavy cover, existing palette only, no reserved colors, no moving or glowing parts.
- **Openings** B1 (12 wide), B2 and B3 (10 wide) keep their exact width and stay open at the top.
- **Calm walls between 3 and 6 studs.**
- **Haze in front of Teal walls:** Haze wears dark green, and the hall has a lot of shade. Haze has to stand out as clearly as Surge does. If not, make the walls lighter and leave Haze alone.
- **No new places to stand or hide,** also not between the cover and the walls.
- **Landmarks stay visible:** roofs with ridges up to 20 studs at most.
- **Everything on a roof stands on a building** over its whole footprint, see check 4.

## Extra checks

1. **Compare with the plan,** as in request 007. Report how many squares differ. It should be 0.
2. **Lines of sight:** at least 4,000 random pairs of points for each eye height, 4.5 and 3.2. Explain or fix every difference that isn't right at an edge.
3. **Seams:** no holes or overlapping faces between pieces, with the plain blocks, or with the finished Basin at B2 and along the thin wall.
4. **Nothing floats:** every piece above 8 studs either hangs on a wall, or stands on a building box over its whole footprint. **Compare with all areas of the plan,** not only this one. Cables, beams, wall props and the 0.25 studs that a roof edge may stick out are the exceptions, and they are listed by name.
5. **Unchanged files:** proof that the uploaded models listed above are still the same files.
6. **Direction:** the place and size of every placed piece in plan coordinates.

## Previews

- The usual sheets for each model
- **For the area,** together with the finished Basin and the plain blocks around it:
  - Straight from above, with north up, next to the block version
  - From an angle, from the southwest and the northeast
  - At eye height, 4.5 studs: from B1, B2 and B3 looking inward, and from the ice machine toward each of them
  - The three pictures from the openings again in black and white. Every opening and every cover must still be easy to find.
  - **Surge and Haze** in front of every wall and high cover that ends a line of sight, in the sun and in the shade
  - `coolant_field` on the floor next to the ice machine, with one agent on it, to show that nobody mistakes the floor for it
- Use sunlight from the southeast, as in the game.

If something can't be built as written, or two rules conflict, ask a `QUESTION` instead of changing the plan.
