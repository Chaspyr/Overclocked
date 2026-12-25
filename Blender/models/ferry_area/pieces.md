# Pieces of Ferry and the Post Office

Made by the Blender session for request 014, for both `ferry_area` and `post_area`. It says how the request becomes pieces that fit together. The request itself is `Blender/requests/014-ferry-post-office.md`: where this file is silent, the request counts. Every number is in Blender studs, seen from the origin of the piece, with the front to −Y and up +Z.

Copy the boxes into the `Kit` of your script exactly. They were worked out from `Docs/maps/boardwalk.json` and tried out with rough blocks in both areas.

**"Rules for all pieces" in `Blender/models/bakery_area/pieces.md` count here too**: boxes, joints, feet, hidden sides, calm from 3 to 6 studs, trims, straight.

A piece without rotation has its front (−Y) to the **north** of the map. Its +X is then **west**, its −X **east**, its +Y **south**. In `Item`, "left" is +X and "right" is −X.

**Around it:** the two places where a round starts, at opposite ends of the map. Ferry is a quay of 56 × 24 with the water in the south, the Post Office a yard of 56 × 40. Both have Mist walls 16 high with Cream roof edges, and streets with Clay roof edges (west) or Teal ones (east). Everything is flat at height 0. The sun comes from the southeast. Players stand here through the whole buy phase, so they see everything from close by and for a long time. Later in the round, these walls and covers end the longest lines of sight. Two agents fight here: Surge in navy and yellow, Haze in dark green and dark purple.

## harbor_walls_mist

The shapes of `harbor_walls` with Mist walls, Mist Dark and Cream trim, made from its script by the Blender session itself: `wall_16`, `wall_8`, `wall_4`, `corner_out`, `corner_in`, `end` and `upright`. Two thin pieces are new, `face_4` and `face_end`. They lie on the bits of plain wall in the finished `nets_rest` and `laundry_rest`, beside the openings to Nets and Laundry.

## harbor_ground_mist

The origin lies in the middle of the **top**. The top is exactly at 0 and relief only goes down, at most 0.1. For all: `out=0`, `top=0.1`, exact left, right, front, back, top. All edges end in half a seam with the measurements of the neighbors (`HALF = 0.08`), so two pieces make one whole seam, also when one of them is turned.

| Piece | Box (x0, y0, z0, x1, y1, z1) | At most | Where |
|---|---|---|---|
| `yard_a` | −6.5, −4.5, −0.5, 6.5, 4.5, 0 | 1,000 | the Post Office, 4 wide (x) and 4 deep (y), also turned by 180° |
| `yard_b` | the same | 1,500 | 2 of those 16: the one with a few quiet lines of a circuit |
| `quay_a` | −6.5, −5, −0.5, 6.5, 5, 0 | 1,000 | Ferry, 4 wide (x) and 2 deep (y), also turned by 180° |
| `quay_b` | the same | 1,500 | 1 of those 8: with a few quiet lines of a circuit |
| `border_26` | −13, −1, −0.5, 13, 1, 0 | 1,000 | along the north and south side of both, two behind each other, +Y at the wall (or at the railing of the quay). Players walk over it through openings |
| `border_20` | −10, −1, −0.5, 10, 1, 0 | 1,000 | the west and east side of Ferry, +Y at the wall |
| `border_18` | −9, −1, −0.5, 9, 1, 0 | 1,000 | the west and east side of the Post Office, two behind each other, +Y at the wall |
| `border_corner` | −1, −1, −0.5, 1, 1, 0 | 500 | the four corners of both, the same from all sides |
| `street_10` | −6, −5, −0.5, 6, 5, 0 | 1,000 | streets of 12 wide, walls at −X and +X. Players walk along Y. Also turned by 180° |
| `street_8` | −6, −4, −0.5, 6, 4, 0 | 1,000 | the same, 8 long. Up to four behind each other |
| `street_turn` | −6, −6, −0.5, 6, 6, 0 | 1,000 | both corners. As built: walls at +X (west) and +Y (south). The street goes on at −Y (north) and at −X (east). Turned by 90° it is the other corner |
| `lane_9` | −5, −4.5, −0.5, 5, 4.5, 0 | 1,000 | the street to the Bakery, 10 wide, four behind each other |

- **It belongs to `harbor_ground_cool`** and `harbor_ground_laundry`: the same Stone slabs, seams and helpers. `recolored("harbor_ground_cool", BORDER="Mist Dark")` gives `paver`, `bed`, `rect`, `line`, `pad` and `HALF`, and `border_corner` can come straight from it.
- **Color:** mostly Stone, with Mist Dark for the border. A step darker than the Mist walls, in the sun and in the shade. It has to look like warm, dry, heavy stone beside blue-gray walls: check that the Stone doesn't turn blue next to them. If it does, mix in some Stone Dark or a few Sand Dark joints, not anything lighter.
- **Border:** 2 wide in both starts, 1 wide in the streets, along both walls.
- **No border runs across the path in the streets,** because it would look like a curb. In `street_turn` the border runs along +X and +Y, and one square of 1 × 1 in the corner (−X, −Y) goes around the outer corner of the wall. `alley_turn` in `Blender/models/harbor_ground_laundry/harbor_ground_laundry.py` does the same.
- **Nothing that looks like a stair, a ledge or a curb:** no row of equal strips across the path. Slabs differ clearly in size, with joints along the path as well as across it. A joint across the path stops halfway.
- **Nothing that looks like water, a puddle or ice.** Haze's Coolant is a field of light blue six-sided plates with a white border. So no light blue, no Mist or Mist Light on the slabs, no Cream Light, no round patches larger than a small pad, nothing with six sides, no drains and no gratings.
- **No checker pattern,** and `yard_a` (fourteen times) may not become a clear repeating pattern: no T-joint in the same place on both sides, and no line that runs on through all of them.
- `Show`s, with plain Mist walls 12 or 16 high: the whole of Ferry and the whole Post Office, from above and at eye height, with borders and corners; the street with its corner (`street_8`, `street_turn`, four `street_8`); a street of `lane_9`; and beside `harbor_ground_cool` and `harbor_ground_laundry` pieces. The order of the tiles is in `ferry_area.py` and `post_area.py`.

## ferry_plug

One mesh, a kit with one item named `""`: box −10.3, −6.95, 0, 10.3, 6.95, 16, at most 7,000, `out=0`. The origin lies at roof height, 16 above the street. **Its top ends between 13.2 and 15.8**, so 29.2 to 31.8 above the street.

- **A small ferry in the shape of a USB plug, docked in a square port.** A plug first, a boat second.
  - **The bow is the metal end:** a wide flat rectangular box in Mist Light and Mist, clearly narrower than the thick part, with the **two square holes** in its top side (and also in its bottom or sides where that helps), dark inside.
  - **The thick part is the ship:** Graphite or Gunmetal with cut corners, a row of round windows in Ink on both long sides, a railing around its deck, and one small wheelhouse or funnel. Keep those low and few, so they don't hide the plug.
  - **The cable** comes out of the stern with a chunky ribbed sleeve and lies in a curve. Everything stays inside the box.
  - **The port** is a square dock of heavy blocks in Cream Light and Teal, in which the ship lies. It carries the ship high enough to be seen.
- **It lies high.** A roof edge hides the lower part from almost everywhere, so what stands below about 7 is wasted: keep it simple. The ship itself fills the space from about 7.5 to the top.
- **It stands.** The feet of the port are wide, flat at 0 and wholly inside the box, and nothing hovers.
- **The best place for the ship:** the attackers look from the south (+Y) and see only what stands near the south edge of the box: from their start everything lower than `6.3 + 1.15 × (6.95 − y)` is hidden. So the long side of the ship lies along the south edge, with the bow at the west end (+X, toward +Y) and the stern at the east (−X). Turn it a little, so its side also shows from Laundry in the east and from Steps in the northwest. Try three angles, for example 10, 20 and 30 degrees, and compare the black pictures.
- **Read by its outline alone,** in black: a flat metal end, a thicker body, a cable, and small things of a ship on top:

| From | Eye, seen from the origin | Hidden below about |
|---|---|---|
| Start of the attackers | (11, 22, −11.5) | 7 at the corner (+X, +Y), 11 at (−X, +Y), 15 in the middle, everything at the north edge |
| Ferry, near the water | (18, 30, −11.5) | 4 at (+X, +Y), 7 at (−X, +Y), 8 in the middle, 13 at the north edge |
| Ferry, southeast | (3, 34, −11.5) | 3 at (+X, +Y), 6 at (−X, +Y), 6.5 in the middle |
| Ferry, southwest | (48, 32, −11.5) | 3.5 at (+X, +Y), 7.5 in the middle, 11.5 at the rest |
| Laundry, southeast of the yard | (−66, 4, −11.5) | 7 at the east end, 11 in the middle, 15 at the west end |
| Laundry, east of the yard | (−66, −14, −11.5) | 6 at the east end, 10 in the middle, 13 at the west end |
| Laundry, middle of the yard | (−56, −6, −11.5) | 8 at the east end, 12 in the middle |
| Steps, near the square | (20, −49, −11.5) | 4 at (+X, −Y), 8 at (+X, +Y), the middle and the east end are behind another building |
| The southern part of the square | (20, −58, −11.5) | the same |

  From Laundry the ship points partly away: there the thick stern, the sleeve and the cable have to say "plug". Make black pictures from those points in your very first round, before any detail.
- **Not** a pistol, a tank, a robot face (two square holes are two eyes: put them on the **top** side or across the width of the plug, never above a mouth-like line) or a house.
- **Colors:** as above, with Cream Light and Teal for trim. No red anywhere: no red life rings and no red waterline. Nothing glows. It has to stand out from a light blue sky, Cream roof edges and Clay roofs. It lies still.

## post_parcels

One mesh, a kit with one item named `""`: box −8.3, −7.5, 0, 8.3, 7.5, 23, at most 5,000, `out=0`. The origin lies on top of the sorting kiosk, 12 above the street. **Its top (the antenna) ends between 20.3 and 22.3**, so 32.3 to 34.3 above the street.

- **Three large parcels, stacked a little crooked,** each turned and shifted differently, with a simple antenna on top. The largest is at the bottom and fills most of the box. The parcels end at about 15 to 17, the antenna above.
- **It must read as parcels,** not as plain blocks, a robot, a house or a cake: a wide band of tape over the middle that runs down over the edges, string around another one with a chunky knot or bow, large square stamps with a cut (perforated) edge, a flap that stands open a little, a dented corner. Those few things also have to show in the outline: the bow, the flap and the overhanging corners.
- **The antenna:** simple and chunky, a mast with three or four crossbars of different length, like an old television antenna. At least 0.5 thick. No light on its tip.
- **It stands.** The lowest parcel is flat at 0 and wholly inside the box. The upper ones rest on the one below: their middle lies above it, and nothing hovers or cuts through visibly.
- **Four finished sides.** Players see it from the south (square, Steps), the west (Bakery), the east (Cold Hall) and from close by in the yard all around.
- **Read by its outline alone,** in black:

| From | Eye, seen from the origin | Hidden below about |
|---|---|---|
| Start of the defenders, close by | (0, −18, −7.5) | 5 at the north edge, 14 in the middle |
| The yard, west | (18, −20, −7.5) | 4 at the north edge, 11 in the middle |
| The yard, southeast | (−24, 14, −7.5) | 3 at the east edge, 8 in the middle |
| The square, in line with the street | (4, 64, −7.5) | 1 in the west half, the east end is behind a building |
| The square, further south | (6, 96, −7.5) | 1 in the west half, the east end is behind a building |
| Steps | (−12, 116, −7.5) | 14 in the middle, only a narrow part shows |
| The Bakery, through A3 | (96, 2, −7.5) | 6 |
| The Bakery, far | (108, 16, −7.5) | 2 to 10 |
| The Cold Hall, through B3 | (−92, 0, −7.5) | 18 |
| The Cold Hall, far | (−114, 10, −7.5) | 1 to 6 in the north half |
| The street to the Cold Hall | (−59, 0, −7.5) | 1 to 3 |

  Make black pictures from those points in your very first round, before any detail.
- **Colors:** parcels in Sand Dark, Clay Dark and Clay, each its own color. Tape in Cream Light, stamps in Teal with Cream Light, string in Cream or Stone Dark. The antenna in Gunmetal. No strong brown, nothing red, no light. It has to stand out from a light blue sky and from Cream and Clay roofs.

## start_cover

| Piece | Box | At most | Settings |
|---|---|---|---|
| `ticket_booth` | −7, −7, 0, 7, 7, 10 | 5,000 | dents front, back, left, right; `top=0.25` |
| `sorting_kiosk` | −12, −11.5, 0, 12, 11.5, 12 | 7,000 | dents front, back, left, right; `top=0.25`, but flat at exactly 12 where x is between −8.3 and 8.3 and y between −7.5 and 7.5, because the parcels stand there |

**For both**

- They stand free, and players look around **all four** vertical edges. These are straight and vertical from the street to the top, and closed. Corners cut at most 0.25, nothing sticks out past the box.
- **Nothing sticks out of the walls more than 0.25,** measured from the face around it: no awning, counter, shelf, roof edge or lamp. No slit deeper than 0.5. Nothing to stand higher on.
- **Nobody may mistake a shutter, slot or door for a way in** or for something to shoot through. So no light frame around a door, no dark opening the size of a person, no door handle at hand height beside a tall door. Shutters are the same light color as the wall, or only a little darker, with heavy bolts or a lock bar across.
- **From 0 to 8 studs it is calm and light,** because agents are dark and appear in front of it. What is busy or dark goes above 8.
- **All four sides look finished,** and you know which side you are on.
- **Colors:** mostly Cream Light, so both stand out from Mist walls and a Stone floor. Trim in Teal, Clay and Mist. Nothing glows, no red, no orange, no readable words.

**ticket_booth**

- In the map its front (−Y) looks **south**, at the water. Then +X is east, −X west and +Y north. Sun on −Y and +X, shade on −X and +Y. Behind it (+Y) is a gap of only 2 wide where people walk.
- A closed ticket booth of heavy metal, with a wide shutter down on every side. The slats are shallow, at most 0.12 deep. Above the shutters a band from about 8 to 10, with something of a ferry office: a blank sign panel, the shape of a ticket with its two round notches, a ship's bell or porthole. The front has the most.
- Not a safe, not a container and not a garage.

**sorting_kiosk**

- In the map its front (−Y) looks **north**, at the start of the defenders. Then +X is west, −X east and +Y south. Sun on +Y and −X, shade on −Y and +X.
- A closed sorting office with rows of letter slots and small parcel doors. **The busy side is the front.** There, small square parcel doors of different sizes may go lower than 8 too, light on light, flat, each at most 3 high.
- **The south, east and west side end the three longest lines of the whole map** (126, 103 and 100 studs): between 0 and 8 studs these three are one calm light surface, with nothing but a few large, shallow joints. Rows of letter slots go above 8, between about 8.4 and 11.4, as a band around the whole kiosk that says "letters" at once.
- Not a server rack, not a safe and not a chest of drawers.

`Show`s: an agent (`player=`) in front of every side, in the sun and in the shade; past an edge; from 40 and 100 studs; the booth beside a plain Mist wall 2 behind it; the kiosk with rough parcels on it.

## start_details

| Piece | Box | At most | What and how |
|---|---|---|---|
| `loading_board` | −3, −0.6, 0, 3, 0, 3 | 500 | **the joke of Ferry:** a departure board with a loading bar that is almost full and never finishes |
| `paper_plane` | −1.5, −2.6, 0, 1.5, 0, 2 | 500 | **the joke of the Post Office:** a paper airplane stuck in the wall with its nose, because someone sent a letter by air |

- Without collision, `out=0`. The wall is y = 0, plain Mist, in the sun. They hang with their underside 9.2 and 9.6 above the street, and players see them from 10 to 40 studs away, from below, straight and from the side.
- **loading_board:** heavy, with a thick frame in Cream Light or Stone, hanging on two brackets. Its face is Graphite. On top two or three rows of flat split-flap plates without words, in Mist and Cream Light, and a small simple boat shape. Below, clearly the largest thing, a **loading bar**: a wide empty frame with a Teal bar that is almost full. The small empty bit at its right end must be clear from 40 studs. Not glowing.
- **paper_plane:** the classic folded one, large and chunky, in Cream Light with folds in Cream or Mist Dark so its shape stays clear. Its nose is in the wall, with a few short cracks or a small dent around it in Mist Dark, and it hangs a little crooked with its tail lower or higher. One Teal stamp and a few plain stripes for an address say "letter". Seen from below the two wings and the keel must show. Not a dart, an arrow, a bird or a knife. No red.

## ferry_rest and post_rest

The plain blocks behind and below the finished walls, straight from the plan. Made by the Blender session itself.
