# 012: Nets and Steps, the finished way in for the attackers

**Needed for:** the fifth finished area of the map. The project owner approved requesting the finished Nets and Steps on 2026-12-24.

**Goal:** the two places where attackers choose between the Quay and the middle, finished in the same style as the other areas, at exactly the sizes of the plan. They take the place of the plain blocks in Overclocked DEV.

**Read first:**

- `Blender/requests/007-bakery.md`, `009-basin.md`, `010-cold-hall.md` and `011-quay.md`, with the reports of `basin_area` and `quay_area`: this request works the same way, and only says what is different
- `Docs/maps/boardwalk.md`: "The idea" and "The place"
- `Docs/maps/boardwalk.json`: **the source for every size and position**. When a text and this file differ, the file wins.
- `Docs/map-design.md`: "Checklist for a finished area"
- `Docs/art-direction.md`: "Color" and "Maps"

## What Nets and Steps are

**Nets** is the yard where the harbor used to mend its fishing nets. Now it winds cable. A crane on the roof lifts a spool of cable as if it were a full net. The walls are Sand, like those of the Quay next to it.

**Steps** is the short bend from the harbor up to the old square, under an archway with a crooked clock. The walls are Cream, like those of the square.

A street of 10 wide connects the two. Players run through here in the first seconds of a round, so it should be quick to read: left to the Quay, right to the middle.

**Steps is only a name.** The floor is flat at 0 everywhere. Nothing may look like a stair, a ledge or a curb.

## What it replaces

The plan areas `nets`, `nets_gate`, `nets_link`, `steps`, `steps_turn` and `steps_n`:

| Part | x | z |
|---|---|---|
| Nets | −94 to −60 | 42 to 84 |
| Passage to the Quay | −98 to −94 | 42 to 52 |
| Street between Nets and Steps | −60 to −16 | 64 to 74 |
| Steps, long part | −16 to −4 | 48 to 88 |
| Steps, bend | −16 to 14 | 48 to 60 |
| Steps, up to the square | 2 to 14 | 24 to 60 |

Together, the new pieces replace exactly these five meshes of `boardwalk_blocks`:

`nets`, `landmark_nets`, `cover_cable_spools`, `steps` and `landmark_steps`

**Finished neighbors:**

- **Quay,** at x −98. Its floor border, both uprights of the passage and its walls are already there. In the north side of the passage, at z 42, `quay_rest` has a plain wall from about x −97 to −94. That file can't change, so the new wall comes in front of it, without flickering faces and at most 0.25 out of the box.
- **Basin,** at M1 (z 24). Its uprights and its floor are already there, on the side of the square.
- **Shared roofs:** `quay_rest` and `basin_rest` already cover parts of the roofs north of Nets and next to Steps. Several ridges, cables and the lighthouse stand on them. Take over only what the five meshes cover, and check that nothing overlaps.

**Plain neighbors,** without holes, steps or overlapping faces:

- **Ferry,** at z 84 (x −72 to −60) and at z 88 (x −16 to −4). These are the barriers of the attackers.
- **Laundry,** at x 14 (z 48 to 58).

**Collision doesn't change.** The game keeps the boxes from `boardwalk_blocks_collision.json`.

## Files that must not change

Everything that is uploaded and in the game:

- `harbor_walls`, `harbor_walls_cream`, `harbor_walls_teal`, `harbor_walls_cool`, `harbor_walls_sand`
- `harbor_ground`, `harbor_ground_cream`, `harbor_ground_cool`, `harbor_ground_sand`, `harbor_basin`
- `harbor_details`, `basin_cover`, `basin_details`, `basin_rest`
- `bakery_oven`, `bakery_shop`, `bakery_cover`, `bakery_rest`
- `cold_hall_machine`, `cold_hall_cover`, `cold_hall_store`, `cold_hall_details`, `cold_hall_rest`
- `quay_lighthouse`, `quay_cover`, `quay_details`, `quay_rest`
- `crate` and `fan_windmill`

Use their pieces freely, but don't deliver a new version. New pieces go in new models with their own names. The names below are a proposal, so split it differently if that builds better.

## Models

### 1. Walls and roof edges

Use the existing pieces as much as possible.

| Part | Walls | Roof edges |
|---|---|---|
| Nets, the passage to the Quay, and the street up to x −16 | `harbor_walls_sand` | Clay, from `harbor_walls` |
| Steps | `harbor_walls_cream` | Cream, from `harbor_walls_cream` |

- **Where the colors meet,** at x −16, the change lies in the corner of a wall or behind an upright, never halfway along a flat wall. It tells players that they are in the next place.
- **Uprights** in Cream Light on both sides of the openings to the plain neighbors, on the side of this area, and at x −16 where the street enters Steps.
- **New pieces** only where a width needs them, in a new model `harbor_walls_nets`. At most 2,500 triangles per piece.

### 2. Floor

- **Nets and the street:** the slabs and borders of `harbor_ground_sand`. **Steps:** the tiles and borders of `harbor_ground_cream`.
- **New pieces** in a new model `harbor_ground_nets`, such as a corner, a middle slab for the wide yard, or a fitting width. At most 1,500 triangles per piece.
- **Must have:** the top exactly at 0. Relief only goes down, at most 0.1. A step darker than the walls. The floor is stone and not wood, because steps sound like stone.
- **Two or three slabs in Nets** may have fine lines like the traces of a circuit board, away from the openings.

### 3. nets_crane

- **Kind:** landmark, on a roof
- **What it is:** a harbor crane that lifts a spool of cable, with the loose cable hanging around it like a fishing net
- **Place:** the roof west of Nets, where the block version stands: x −111.5 to −95, z 65 to 84.5. The whole crane stays above that building, with its boom and its spool too. The block version sticks out a little over the water. The new one doesn't.
- **Height:** it ends between 30 and 33 studs above the street, below the top of the lighthouse
- **Triangles:** at most 6,000
- **Colors:** frame in Sage Dark or Teal Dark, metal in Stone and Gunmetal, spool in Cream Light with cable in Clay Dark. Not yellow, because it would look like the yellow outline that players can choose for enemies.
- **Must have:** recognizable by its outline alone from Nets, the Quay and the Ferry side. The hook, the net and the spool don't move.

### 4. steps_clock

- **Kind:** landmark, on two roofs
- **What it is:** an archway with a crooked clock. A proposal: the clock of a circuit board is a quartz crystal, so the case is a chunky crystal can on two short pins, slightly tilted.
- **Place:** across the passage to the square, where the block version stands: x −2.5 to 18.5, z 31.7 to 40.3. One leg stands on the roof west of the passage (x at most 2) and one on the roof east of it (x at least 14), each over its whole footprint.
- **Above the passage** (x 2 to 14) the lowest point is at least 18 studs above the street. The passage keeps its open sky before and behind the arch.
- **Height:** it ends between 31 and 33.5 studs above the street
- **Triangles:** at most 6,000
- **Colors:** case in Mist and Stone, arch in Cream Dark or Clay, clock face in Cream Light, hands in Ink. **No purple** as in the block version, because it looks like Haze's clothes and smoke.
- **Must have:** a clock face on the south side and on the north side, so both teams see it. The hands stand still. Recognizable by its outline alone from Steps and from the square.
- **The windmill stays visible** through the arch for players in the bend.

### 5. nets_cover

| Item | Size | Triangles | What it is |
|---|---|---|---|
| `cable_spools` | 8 × 8 × 8 | 5,000 | Large cable spools, packed and strapped together into one solid block |

- **This is the only cover of the area and stands free,** so players look around all four vertical edges. They are straight and vertical over the full height. Round spools leave gaps in the corners, so wind the cable around square cores, or put the spools in a heavy metal frame that fills the corners.
- Nobody can see through, over or under it. All four sides look finished.
- **Colors:** mostly Cream Light and light Mist, with cable in Teal and Sage, so it stands out from the Sand walls and floor. Flanges and frame are metal, not wood, because heavy cover stops bullets.

### 6. nets_details

- **Kind:** small props without collision. At most 500 triangles each. Use `harbor_details` where it fits: signs, vents, pipes and plant boxes, and `quay_details_net` for the nets.
- **The joke of this area:** a network plug mounted on a board like a prize fish, on the north wall of Nets (z 42) and at least 9 studs above the street. At most 4 wide.
- **Steps needs no second joke.** The clock is enough.
- **Cables** may hang across the street between Nets and Steps, at least 14 studs above the street, at most three. Not across the yard of Nets, because the sky stays open there for the crane, and not across Steps.
- Nothing hangs lower than 8 studs above the floor, and nothing stands on it.

### 7. nets_rest

The plain roofs, the plain walls that only other areas see, and what lies below, like `quay_rest`.

### 8. nets_area

The assembled area, with Nets and Steps in one. It has no export of its own.

- **Deliver `nets_area.json` and `nets_area_pieces.json`** in exactly the format of `quay_area`, so the same script in Studio can build them.
- **Total:** at most **100,000 triangles** with all copies counted, and at most 45 different meshes. Less is better. The game now draws up to 102,000 triangles in the heaviest view we measured, players not included.

## Must have

- Everything under "Must have" and "Must not have" of request 007 counts here too: fitting the boxes, flat tops of low cover, heavy cover, existing palette only, no reserved colors, no moving or glowing parts.
- **Openings** keep their exact width and stay open at the top:

| Opening | Width |
|---|---|
| Nets to the Quay | 10 |
| Nets to the Ferry | 12 |
| Nets to the street, and the street into Steps | 10 |
| Steps to the Ferry | 12 |
| Steps to Laundry | 10 |
| M1, Steps into the square | 12 |

- **Calm backgrounds between 0 and 8 studs** where long lines end. Details go above 8.
  - The south wall of Steps (z 60, x 2 to 14): the end of the longest line here, about 127 studs, through M1 and M2
  - The west wall of Nets (x −94) and the east wall of Steps (x −4): both ends of the street between them
  - The south wall of the passage to the Quay (z 52)
- **Sun and shade,** measured in the game. Surge and Haze have to stand out in front of all of them. If not, make the walls lighter and leave the agents alone.
  - In the shade: the east wall of Nets (x −60), both south walls (z 74 and 84), the east and south wall of Steps (x −4 and z 60), and the east wall of the passage to the square (x 14)
  - In the sun: the west wall of Nets (x −94), the north wall of Nets and of the street (z 42 and 64), and the west walls of Steps (x −16 and x 2)
- **No new places to stand or hide,** also not around the spools.
- **Roofs** with ridges up to 20 studs at most. Everything on a roof stands on a building over its whole footprint.

## Extra checks

1. **Compare with the plan,** as in request 007. Report how many squares differ. It should be 0.
2. **Lines of sight,** for both eye heights, 4.5 and 3.2. Explain or fix every difference that isn't right at an edge:
   - at least 4,000 random pairs of points inside the whole area
   - at least 4,000 pairs with one point in this area and one in the finished Quay or the Bakery behind it
   - at least 4,000 pairs with one point in Steps and one in the square or the basin
3. **Seams:** no holes or overlapping faces between pieces, with the plain blocks, with the finished Quay and Basin, or on the shared roofs. Look extra closely at the plain wall of `quay_rest` in the passage.
4. **Nothing floats:** as in request 010, compared with all areas of the plan. For the clock, each leg counts by itself.
5. **Unchanged files:** proof that the uploaded models listed above are still the same files.
6. **Direction:** the place and size of every placed piece in plan coordinates.
7. **The whole self-test** of the tools once, because the last change to it was only tested in part.

## Previews

- The usual sheets for each model
- **For the area,** together with the finished Quay and Basin, the windmill and the plain blocks around it:
  - Straight from above, with north up, next to the block version
  - From an angle, from the southwest and from the northeast
  - At eye height, 4.5 studs: from both barriers of the attackers looking in, from the Quay into the passage, from the street in both directions, from the bend toward M1, and from the square through M1
  - The pictures from the openings again in black and white. Every opening and the cover must still be easy to find.
  - **Surge and Haze** in front of every wall that ends a long line, on both sides of the spools, and at the south wall of Steps seen from the north side of the square, also through the scope of the Sniper (20 degrees field of view, vertical)
  - The crane and the clock as an outline only: the crane from Nets and the Quay, the clock from the bend and the square
- Use sunlight from the southeast, as in the game.

If something can't be built as written, or two rules conflict, ask a `QUESTION` instead of changing the plan.
