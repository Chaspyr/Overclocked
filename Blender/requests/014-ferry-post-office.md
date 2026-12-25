# 014: Ferry and Post Office, the finished starts

**Needed for:** the last two areas of the map. The project owner approved requesting the finished Ferry and Post Office on 2026-12-25.

**Goal:** both starts with the streets that lead away from them, finished in the same style as the other areas, at exactly the sizes of the plan. After this, only the water is left of the plain blocks.

**Read first:**

- `Blender/requests/007-bakery.md`, `012-nets-steps.md` and `013-laundry-alley.md`, with the reports of `nets_area` and `laundry_area`: this request works the same way, and only says what is different
- `Docs/maps/boardwalk.md`: "The idea" and "The place"
- `Docs/maps/boardwalk.json`: **the source for every size and position**. When a text and this file differ, the file wins.
- `Docs/map-design.md`: "Checklist for a finished area"
- `Docs/art-direction.md`: "Color" and "Maps"

## What the starts are

**Ferry** is where attackers arrive: a quay with a closed ticket booth and a view over the water. The ferry is a giant USB plug, docked in its port on the roof.

**Post Office** is where defenders start: a yard around a sorting kiosk, with a crooked tower of parcels and an antenna on it.

Both have Mist walls. Players spend the whole buy phase here, so they see these walls from close by and for a long time. In the round itself they are mostly the end of long lines of sight.

**The floor is flat at 0 everywhere.** Nothing may look like a stair, a ledge or a curb.

**Two areas, `ferry_area` and `post_area`.** They lie at opposite ends of the map and don't touch, so each gets its own lists. They share their models. Deliver both together.

## What they replace

### Ferry

| Part | x | z |
|---|---|---|
| Ferry (`ferry`) | −28 to 28 | 88 to 112 |
| Street to Nets (`nets_road`) | −72 to −28 | 92 to 104 |
| Its corner (`nets_road_n`) | −72 to −60 | 84 to 104 |
| Street to Laundry (`laundry_road`) | 28 to 68 | 92 to 104 |
| Its corner (`laundry_road_n`) | 56 to 68 | 84 to 104 |

It replaces exactly these three meshes of `boardwalk_blocks`: `ferry`, `landmark_ferry` and `cover_ticket_booth`

**Finished neighbors:** Nets at z 84 (x −72 to −60), Steps at z 88 (x −16 to −4) and Laundry at z 84 (x 56 to 68). Their floors and their Cream Light uprights are already there. All three openings have a barrier of the attackers.

### Post Office

| Part | x | z |
|---|---|---|
| Post Office (`post`) | −28 to 28 | −100 to −60 |
| Street to the square (`post_mid`) | −14 to −2 | −60 to −32 |
| Street to the Bakery (`post_a`) | −64 to −28 | −76 to −66 |
| Street to the Cold Hall (`post_b`) | 28 to 64 | −82 to −70 |

It replaces exactly these three meshes of `boardwalk_blocks`: `post_office`, `landmark_post_office` and `cover_sorting_kiosk`

**Finished neighbors:** the Bakery at A3 (x −64), the Cold Hall at B3 (x 64) and the square at M2 (z −32). Their floors and uprights are already there.

**At B3** the street is 12 wide and the opening 10. The piece of wall that is left, x 64, z −82 to −80, belongs to the Post Office.

### For both

- **Shared roofs:** `nets_rest`, `laundry_rest`, `bakery_rest`, `basin_rest` and `cold_hall_rest` already cover parts of the roofs, and ridges stand on them. Take over only what the six meshes cover, and check that nothing overlaps.
- **Plain neighbor:** only the `water`. It is a separate mesh and stays as it is.
- **Collision doesn't change.** The game keeps the boxes from `boardwalk_blocks_collision.json`.

### A small change to Nets and Steps

One thin piece of `nets_area` lies on the plain wall of Ferry: `harbor_walls_nets_face_corner`, at x −17 to −15.99, z 86 to 88.24. It goes now that this wall gets finished.

**Deliver a new `nets_area.json` without this one piece, and change nothing else in it.** It then has 193 pieces. `harbor_walls_nets_face_3` stays. The wall at x −16, z 86 to 88 belongs to `ferry_area` from now on. On the side of Steps it is Cream, like the wall next to it. The opening is then exactly 12 wide again.

## Files that must not change

Every model that is uploaded and in the game: the 36 files in the table of the `laundry_area` report, and the seven of request 013: `harbor_walls_sage`, `harbor_ground_laundry`, `laundry_line`, `alley_doors`, `laundry_cover`, `laundry_details` and `laundry_rest`.

Use their pieces freely, but don't deliver a new version. New pieces go in new models with their own names. The names below are a proposal, so split it differently if that builds better.

## Models

### 1. harbor_walls_mist

- **What it is:** the pieces of `harbor_walls` that these areas need, with **Mist** walls and Mist Dark and Cream trim, made with the color setting in the script. The shapes stay the same.
- **Roof edges show the way.** They use the existing models:

| Where | Roof edges | Why |
|---|---|---|
| The streets to Nets and to the Bakery | `harbor_walls`, Clay | West side, the way to A |
| The streets to Laundry and to the Cold Hall | `harbor_walls_teal`, Teal | East side, the way to B |
| Ferry, the Post Office and the street to the square | `harbor_walls_cream`, Cream | The middle |

- **Ridges** on the roofs follow the same colors: Clay in the west, Teal in the east.
- **Uprights** in Cream Light at all six openings, on the side of these areas, and where the streets leave Ferry and the Post Office.
- **Where one color meets another,** the change lies in a corner or behind an upright, never halfway along a flat wall.
- **Mist turns quite blue in the shade.** That is fine for a wall, but a teammate's blue outline has to stay easy to see in front of it. If it isn't, use more Cream trim or Mist Light.
- **Triangles:** at most 2,500 per piece

### 2. harbor_ground_mist

- **What it is:** floor tiles and borders, a step darker than the walls: mostly Stone, with Mist Dark for the border. Use the tiles of `harbor_ground_cool` where they fit, and make new pieces only where a color or a width needs them.
- **Must have:** the top exactly at 0. Relief only goes down, at most 0.1. No checker pattern as in the block version.
- **Must not have:** anything that looks like ice, water or puddles, because of Haze's Coolant.
- **The quay of Ferry:** the existing `harbor_ground_quay` and `harbor_ground_railing` pieces, on the line of `railing_ferry_1`: x −28 to 28, z 112 to 112.5. It ends against the building on both sides.
- **Triangles:** at most 1,500 per piece

### 3. ferry_plug

- **Kind:** landmark, on a roof
- **What it is:** a small ferry in the shape of a USB plug, docked in a square port. It should read as a plug first and as a boat second: the metal end with its two square holes is the bow, and round windows and a railing on the thick part make it a ship.
- **Place:** where the block version stands: x 17.7 to 38.3, z 68.6 to 82.5, on the roof between Ferry, Steps and Laundry. The cable may hang over the roof, but not over a street.
- **Height:** it ends between 29 and 32 studs above the street
- **Triangles:** at most 7,000
- **Colors:** the metal end in Mist Light and Mist, the thick part in Graphite or Gunmetal, with Cream Light and Teal for trim. No red life rings or red waterline. The windows are Ink and don't glow.
- **Must have:** recognizable by its outline alone from the start of the attackers, from Steps and from the yard of Laundry. It lies still.

### 4. post_parcels

- **Kind:** landmark, on the sorting kiosk
- **What it is:** three large parcels, stacked a little crooked, with tape, string and stamps, and a simple antenna on top
- **Place:** where the block version stands: x −12.3 to 4.3, z −84 to −69, standing on the roof of the kiosk at 12
- **Height:** it ends between 32 and 34.5 studs above the street
- **Triangles:** at most 5,000
- **Colors:** parcels in Sand Dark, Clay Dark and Clay, with Cream Light tape and Teal stamps. The strong brown of the block version is too heavy for something this large. The antenna in Gunmetal. No light on its tip, and nothing red.
- **Must have:** recognizable by its outline alone from the square, the Bakery and the Cold Hall, so it needs four finished sides.

### 5. start_cover

Separate meshes. Sizes are width × depth × height, with width along the plan's x.

| Item | Size | Triangles | What it is |
|---|---|---|---|
| `ticket_booth` | 14 × 14 × 10 | 5,000 | A closed ticket booth of heavy metal, with shutters down on all sides |
| `sorting_kiosk` | 24 × 23 × 12 | 7,000 | A closed sorting office, with rows of letter slots and parcel doors |

- **Both stand free,** the booth at x −6 to 8, z 90 to 104 and the kiosk at x −16 to 8, z −88 to −65. Players look around all four vertical edges, so these are straight and vertical over the full height. All four sides look finished.
- **Behind the booth** is a gap of 2 between it and the wall at z 88. It stays exactly that wide, with nothing sticking into it.
- **Nobody may mistake a shutter, slot or door for a way in** or for something to shoot through. No light frame around a door, and no awning, counter or shelf that sticks out more than 0.25.
- **Colors:** mostly Cream Light, so both stand out from the Mist walls, with Teal, Clay and Mist for trim
- **The kiosk ends the three longest lines here,** so its south, east and west sides are calm between 0 and 8 studs. The letter slots go above 8, or are so shallow and light that they read as one calm surface.

### 6. start_details

- **Kind:** small props without collision. At most 500 triangles each. Use `harbor_details`, `quay_details` and the other details where they fit.
- **The joke of Ferry:** a departure board with a loading bar that is almost full and never finishes. On the north wall (z 88), east of the booth and at least 9 studs above the street. At most 6 wide. The bar in Teal, not glowing, without readable words.
- **The joke of the Post Office:** a paper airplane stuck in the wall with its nose, because someone sent a letter by air. On the wall at z −100, at least 9 studs above the street. At most 3 wide.
- **Lamp posts:** at most two, outside the railing of Ferry. Other things outside the railing stay below street height, such as mooring poles.
- **Cables** may hang across the streets, at least 14 studs above the floor: at most one per street, and never in front of a landmark as seen from the start.
- Nothing hangs lower than 8 studs above the floor, and nothing stands on it. **Keep both start places clear and calm:** x 17, z 98 for attackers and x −4, z −94 for defenders, with five players in a slanted line around it.

### 7. ferry_rest and post_rest

The plain roofs, the plain walls that nobody sees from close by, and what lies below, like `laundry_rest`.

### 8. ferry_area and post_area

The assembled areas. They have no export of their own.

- **Deliver `ferry_area.json`, `ferry_area_pieces.json`, `post_area.json` and `post_area_pieces.json`** in exactly the format of `laundry_area`, so the same script in Studio can build them.
- **Total:** at most **60,000 triangles per area** with all copies counted, and at most 45 different meshes per area. Fewer is better.
- **Why this limit:** Roblox usually leaves out what is hidden behind walls, but not always. Without that, one view from Ferry toward the north draws 367,000 triangles, which is nearly the whole map. Both starts lie at the edge, so from there players look at everything else.

## Must have

- Everything under "Must have" and "Must not have" of request 007 counts here too: fitting the boxes, heavy cover, existing palette only, no reserved colors, no moving or glowing parts.
- **Openings** keep their exact width and stay open at the top:

| Opening | Width |
|---|---|
| Ferry to Nets (z 84) and to Laundry (z 84) | 12 |
| Ferry to Steps (z 88) | 12 |
| Ferry into both streets (x −28 and x 28) | 12 |
| A3, to the Bakery (x −64) | 10 |
| B3, to the Cold Hall (x 64) | 10 |
| M2, to the square (z −32), and the Post Office into that street (z −60) | 12 |
| The Post Office into the street to the Bakery (x −28) | 10 |
| The Post Office into the street to the Cold Hall (x 28) | 12 |

- **Calm backgrounds between 0 and 8 studs** where long lines end. Details go above 8. Measured in the game:

| Where the line ends | Length | Seen from |
|---|---|---|
| South side of the kiosk (z −65, x −16 to −2) | 126 | Steps, through M1, the square and M2 |
| West wall of the Post Office (x −28) near z −100, and the wall z −100 next to it | 126 | The Cold Hall, through B3 |
| West wall of the street to the square (x −14, z −60 to −36) | 112 | Steps |
| East side of the kiosk (x 8) | 103 | The Cold Hall |
| West side of the kiosk (x −16) | 100 | The Bakery |
| Wall z −60, x 0 to 20 | 92 | The Bakery |
| West end of the street to Nets (x −72) | 100 | Ferry |
| East end of the street to Laundry (x 68) | 96 | Ferry |
| South wall of the street to Nets (z 104, x −64 to −52) | 96 | The Quay, through Nets |

- **Surge and Haze** have to stand out in front of all walls and cover, measured as in request 013. If they don't, make the walls lighter and leave the agents alone.
- **Sun and shade,** measured in the game:

| | In the sun | In the shade |
|---|---|---|
| Ferry and its streets | West walls (x −28, 56 and most of −72), north walls (z 92, and about two thirds of z 88) | East walls (x −60, 28 and 68), south walls (z 104) |
| Post Office and its streets | North walls (z −100, −82 and −76), west walls (x −28 and −14) | South walls (z −60, −66 and −70), east walls (x −2, 28 and 64) |
| Ticket booth and kiosk | East and south sides (the south side of the kiosk about 60%) | West and north sides |

- **No new places to stand or hide,** also not around the booth and the kiosk.
- **Roofs** with ridges up to 20 studs at most. Everything on a roof stands on a building over its whole footprint.

## Extra checks

For each of the two areas:

1. **Compare with the plan,** as in request 007. Report how many squares differ. It should be 0.
2. **Lines of sight,** for both eye heights, 4.5 and 3.2. Explain or fix every difference that isn't right at an edge:
   - at least 4,000 random pairs of points inside the area
   - at least 4,000 pairs with one point in Ferry and one in Nets, Steps or Laundry
   - at least 4,000 pairs with one point in the Post Office and one in the Bakery, the square or the Cold Hall
   - at least 2,000 pairs with one point in Steps and one in the Post Office, for the line of 126
3. **Seams:** no holes or overlapping faces between pieces, with the finished neighbors, or on the shared roofs. Look extra closely at x −16, z 86 to 88, where the thin piece goes, and at x 64, z −82 to −80.
4. **Nothing floats,** as in request 013, compared with all areas of the plan.
5. **Unchanged files:** proof that the 43 uploaded models are still the same files, and that `nets_area.json` only misses the one piece.
6. **Direction:** the place and size of every placed piece in plan coordinates.
7. **The self-test** of the tools, if you change them.

**Because these are the last areas, also once for the whole map:** all eight area lists together with the `fan_windmill` and only the `water` of the block version. No hole anywhere that a player can see, no square of the plan without a floor or with two, and the total number of pieces and triangles.

## Previews

- The usual sheets for each model
- **For each area,** together with the finished areas around it:
  - Straight from above, with north up, next to the block version
  - From an angle, from two opposite sides. For Ferry, one of them from the water.
  - At eye height, 4.5 studs: from the start place toward each exit, from each opening looking in, and both streets of Ferry in both directions. For the Post Office also from Steps, from the Cold Hall and from the Bakery, where the long lines begin.
  - The pictures from the openings again in black and white. Every opening and every cover must still be easy to find.
  - **Surge and Haze** in front of every wall that ends a long line and on all sides of the booth and the kiosk, in the sun and in the shade. The three lines of more than 110 studs also through the scope of the Sniper (20 degrees field of view, vertical).
  - One picture of an agent with the blue outline of a teammate in front of a Mist wall in the shade
  - The plug and the parcels as an outline only, from the places named above
- **The whole finished map** once, from above and from an angle
- Use sunlight from the southeast, as in the game.

If something can't be built as written, or two rules conflict, ask a `QUESTION` instead of changing the plan.
