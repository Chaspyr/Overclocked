# 011: Quay, the finished waterfront of Boardwalk

**Needed for:** the fourth finished area of the map. The project owner approved requesting the finished Quay on 2026-12-24.

**Goal:** the long waterfront route to site A, finished in the same style as the Bakery, the Basin and the Cold Hall, at exactly the sizes of the plan. It takes the place of the plain blocks in Overclocked DEV.

**Read first:**

- `Blender/requests/007-bakery.md`, `009-basin.md` and `010-cold-hall.md`, with the reports of `bakery_area` and `cold_hall_area`: this request works the same way, and only says what is different
- `Docs/maps/boardwalk.md`: "The idea" and "The place"
- `Docs/maps/boardwalk.json`: **the source for every size and position**. When a text and this file differ, the file wins.
- `Docs/map-design.md`: "Checklist for a finished area"
- `Docs/art-direction.md`: "Color" and "Maps"

## What the Quay is

The promenade that gives Boardwalk its name: a sunny street along the harbor, with the sea on one side and tall Sand houses on the other. A fish stall, crates around a bollard, and a lighthouse that turns out to be a giant plug.

It should feel open and quiet, like the walk along the water on a morning before the shops open.

**This is the one long line of the map: 126 studs,** from the south wall of the Quay to the north wall of the Bakery. It is the home of the Sniper. A player at the other end is small, so everything behind and around them has to be calm. That is more important here than detail.

## What it replaces

The plan area `quay`: x −112 to −98, z −24 to 52.

Together, the new pieces replace exactly these four meshes of `boardwalk_blocks`:

`quay`, `landmark_quay`, `cover_fish_stall` and `cover_bollard_crates`

- **Finished neighbor:** at A1 the area meets the finished Bakery. Its upright at x −97.5, its floor border, the end of its railing and the corner of its quay wall are already there.
- **Shared building:** the building east of the Quay also borders the Bakery and the Basin. `bakery_rest` and `basin_rest` already cover parts of its roof, and three ridges and some cables stand on it. Take over only what the `quay` mesh covers, and check that nothing overlaps.
- **Plain neighbor:** the passage to Nets, at x −98 from z 42 to 52, stays plain blocks on its east side. The south wall runs on into Nets at x −98. No holes, steps or overlapping faces.
- **The water** is a separate mesh and stays as it is.
- **Collision doesn't change.** The game keeps the boxes from `boardwalk_blocks_collision.json`.

## Files that must not change

Everything that is uploaded and in the game:

- `harbor_walls`, `harbor_walls_cream`, `harbor_walls_teal`, `harbor_walls_cool`
- `harbor_ground`, `harbor_ground_cream`, `harbor_ground_cool`, `harbor_basin`
- `harbor_details`, `basin_cover`, `basin_details`, `basin_rest`
- `bakery_oven`, `bakery_shop`, `bakery_cover`, `bakery_rest`
- `cold_hall_machine`, `cold_hall_cover`, `cold_hall_store`, `cold_hall_details`, `cold_hall_rest`
- `crate` and `fan_windmill`

Use their pieces freely, but don't deliver a new version. New pieces and new colors go in new models with their own names. The names below are a proposal, so split it differently if that builds better.

## Models

### 1. harbor_walls_sand

- **What it is:** the pieces of `harbor_walls` that this area needs, with **Sand** walls and Sand Dark and Cream trim, made with the color setting in the script. The shapes stay the same. Nets will use them later too.
- **One new piece: a closed shop front,** 8 wide and 12 high, to break up the long east wall. A lowered shutter in a wall, nothing more. It may not look like a way through, so no light frame around it, and it stays calm between 3 and 6 studs. Use it two or three times at most.
- **Roof edges and ridges:** the existing Clay ones of `harbor_walls`, as in the Bakery and on the west side of the Basin.
- **Uprights:** Cream Light, on both sides of the passage to Nets, and at A1 on the side of the Quay if the wall end is visible there.
- **Triangles:** at most 2,500 per piece

### 2. harbor_ground_sand

- **What it is:** floor for the promenade, one step darker than the walls: mostly Sand Dark, with Stone for small parts and a border along the wall and the railing.
- **Idea:** wide slabs laid across the path, like the planks of a boardwalk. **They are stone and not wood,** because steps sound like stone here.
- **Must have:** the top exactly at 0. Relief only goes down, at most 0.1. Large slabs with soft seams: seen over 126 studs, many thin or dark lines turn into noise.
- **At A1** the floor meets the border of the Bakery neatly, so players notice that they enter the site.
- **Triangles:** at most 1,500 per piece

### 3. Quay wall and railing

Use the existing `harbor_ground_quay` and `harbor_ground_railing` pieces, on the line of `railing_quay_1`: x −112.5 to −112, z −24 to 52. They connect to those of the Bakery with one rhythm of posts, and end against the building at z 52. Make a filler piece only if the length needs it.

### 4. quay_lighthouse

- **Kind:** landmark, on a roof
- **What it is:** a lighthouse made of a giant plug. A proposal: the tower is the ribbed sleeve of the cable, the body of the plug is the lantern room, and the prongs point at the sky.
- **Place:** around x −91, z 10, where the block version stands. It stands on the roof at 16 over its whole footprint.
- **Size (studs):** at most 11 × 11 wide, and it ends between 33 and 35 studs above the street. It stays the highest thing on the map.
- **Triangles:** at most 8,000
- **Colors:** Cream Light with bands of Teal Dark or Clay Dark, and metal in Stone and Gunmetal. Windows of the lantern room in Hair Blonde. **No red bands** as in the block version, because red belongs to the enemy. Nothing glows or turns.
- **Must have:** recognizable by its outline alone, both as a lighthouse and as a plug, from the Quay, from the Bakery and from the square in the middle

### 5. quay_cover

Separate meshes, one per item. Sizes are width × depth × height, with width along the plan's x.

| Item | Size | Triangles | What it is |
|---|---|---|---|
| `fish_stall` | 6 × 8 × 8 | 5,000 | A closed, solid stall with an awning and boxes of fish, against the railing. All four sides look finished, because its west side is visible from the Bakery |
| `bollard_crates` | 4 × 4 × 4 | 1,500 | Fish crates packed around a chunky mooring bollard, against the east wall. Flat top. A family of `crate`, but clearly not the same |

- **Colors:** the stall mostly Cream Light, with an awning in Sage and Cream Light. The crates mostly light Mist, so they stand out from the Sand wall in the shade.
- **Both edges that players look around** are straight and vertical: the east side of the stall and the west side of the crates. The awning stays inside the box, and nobody can see through or under the stall.
- **Fish** in Mist and Teal, small and simple. No joke with them: this area already has one.

### 6. quay_details

- **Kind:** small props without collision. At most 500 triangles each. Use `harbor_details` where it fits: signs, vents, pipes and lamp posts.
- **The joke of this area:** a seagull with headphones, on top of a lamp post. At most 2 studs high, in Cream Light and Mist Dark, with headphones in Ink and a beak in Hair Blonde, not orange.
- **Lamp posts:** two, outside the railing at x −114.5 or further west, and at z 24 or more. Further north they would stand in lines of sight between the Bakery and the Quay, over the corner of the water.
- **Outside the railing** there may be a few low things in or on the water, such as mooring poles or a life ring on the outside of the quay wall. All of it stays below street height, so it never ends up behind a player's head.
- Nothing hangs lower than 8 studs above the floor, and nothing stands on it. Keep the floor around x −102, z 26 calm too: an orb may come there later.
- **No cables** across the Quay. The sky stays open for Strobes and for the view of the lighthouse.

### 7. quay_rest

The plain roofs, the plain walls that only other areas see, and what lies below, like `cold_hall_rest`.

### 8. quay_area

The assembled area. It has no export of its own.

- **Deliver `quay_area.json` and `quay_area_pieces.json`** in exactly the format of `cold_hall_area`, so the same script in Studio can build them.
- **Total:** at most **80,000 triangles** with all copies counted, and at most 35 different meshes. That is less than for the other areas, because from here you look over the Quay and the whole Bakery at once.

## Must have

- Everything under "Must have" and "Must not have" of request 007 counts here too: fitting the boxes, flat tops of low cover, heavy cover, existing palette only, no reserved colors, no moving or glowing parts.
- **Openings** keep their exact width and stay open at the top: A1 is 14 wide, and the passage to Nets is 10.
- **Calm backgrounds for the long line.** The south wall (z 52) and the east wall between 0 and 8 studs stay the calmest walls of the map. Details go above 8.
- **Both walls lie in the shade** in the morning sun of the game. Surge and Haze have to stand out there too. If not, make the walls lighter and leave the agents alone.
- **No new places to stand or hide,** also not between the cover and the wall or the railing.
- **Roofs** with ridges up to 20 studs at most. Everything on a roof stands on a building over its whole footprint, see check 4.

## Extra checks

1. **Compare with the plan,** as in request 007. Report how many squares differ. It should be 0.
2. **Lines of sight,** for both eye heights, 4.5 and 3.2. Explain or fix every difference that isn't right at an edge:
   - at least 4,000 random pairs of points inside the Quay
   - at least 4,000 pairs with one point in the Quay and one in the Bakery, with the finished Bakery and the lamp posts in place
3. **Seams:** no holes or overlapping faces between pieces, with the plain blocks, or with the finished Bakery at A1 and on the shared roof.
4. **Nothing floats:** as in request 010, compared with all areas of the plan. The lighthouse counts too.
5. **Unchanged files:** proof that the uploaded models listed above are still the same files.
6. **Direction:** the place and size of every placed piece in plan coordinates.

## Previews

- The usual sheets for each model
- **For the area,** together with the finished Bakery and Basin and the plain blocks around it:
  - Straight from above, with north up, next to the block version
  - From an angle, from the southwest over the water, and from the northeast
  - At eye height, 4.5 studs: from the passage to Nets, from A1 to the south, from behind the stall and from behind the crates
  - The pictures from both openings again in black and white. Every opening and every cover must still be easy to find.
  - **The long line in both directions,** with Surge and Haze at the far end, standing and crouching, in the normal view and through the scope of the Sniper (20 degrees field of view, vertical)
  - **Surge and Haze** in front of both walls and the fish stall, in the sun and in the shade
  - The lighthouse as an outline only, from the Quay, the Bakery and the square
- Use sunlight from the southeast, as in the game.

If something can't be built as written, or two rules conflict, ask a `QUESTION` instead of changing the plan.
