# Pieces of the Bakery

Made by the Blender session for request 007. It says how the request becomes pieces that fit together. The request itself is `Blender/requests/007-bakery.md`: where this file is silent, the request counts. Every number is in Blender studs, seen from the origin of the piece, with the front to −Y and up +Z.

Copy the boxes into the `Kit` of your script exactly. They were worked out from `Docs/maps/boardwalk.json` and from where the neighboring plain blocks begin.

## Rules for all pieces

- **Boxes:** the bullets of the game stop at the box, not at the mesh. So below 8 studs nothing lies deeper than 0.5, and nothing sticks out more than 0.25. The run measures this.
- **Joints:** where a piece joins another (`exact`), it ends there exactly, with a flat, closed end. A profile that runs along the piece keeps the same shape up to that end, so the next piece carries on. No bevel, bolt or gap on the joint itself.
- **Feet:** at the front, the lowest 0.3 studs of a wall or cover reach the front of the box or further. Otherwise you look under it.
- **Hidden sides** (the back of a wall, a side against a wall, the underside) are plain and closed.
- **Calm from 3 to 6 studs** on everything 8 or higher: large, light, flat planes. Agents are dark, and their heads appear there.
- **Trims** on walls and roof edges use one language: horizontal bands with a small 45° cut, in the lighter or darker tone of the wall. Bolts as in `SUBAGENT.md`.
- **Straight:** walls, floors, cover and openings stand straight. Only signs, lamps and small props may hang 2 to 5° crooked.

## harbor_walls

Walls are **1 stud deep**, because the neighboring meshes of the map begin 1 stud behind the front. The wall color is one name at the top of the script (`WALL = "Clay"`), and the tones follow from it.

| Piece | Box (x0, y0, z0, x1, y1, z1) | At most | Settings |
|---|---|---|---|
| `wall_16` | −8, −0.5, 0, 8, 0.5, 12 | 2,500 | `out=0.15`, dents front, exact left, right, top, back |
| `wall_8` | −4, −0.5, 0, 4, 0.5, 12 | 2,500 | the same |
| `wall_4` | −2, −0.5, 0, 2, 0.5, 12 | 2,500 | the same |
| `corner_out` | −1.5, −1.5, 0, 1.5, 1.5, 12 | 2,500 | an L. Outsides to −Y and +X. Its legs are 1 deep and 3 long, measured on the outside: x −1.5 to 1.5 at y −1.5 to −0.5, and y −1.5 to 1.5 at x 0.5 to 1.5. `out=0.15`, dents front and left, exact right, back, top |
| `corner_in` | −1, −1, 0, 1, 1, 12 | 2,500 | an L around the empty quarter x −1 to 0, y −1 to 0. Visible faces: y = 0 (looking to −Y, x −1 to 0) and x = 0 (looking to −X, y −1 to 0). The rest of the 2 × 2 is solid. Exact on all sides and the top. The profile of the walls runs into the corner from both sides |
| `end` | −0.5, −0.5, 0, 0.5, 0.5, 16 | 2,500 | a finished end in the wall color, 16 high, so it needs no roof edge. The same to −X and +X. `out={"front": 0.25, "left": 0, "right": 0, "back": 0, "top": 0}`, dents front, left, right |
| `upright` | −0.5, −0.5, 0, 0.5, 0.5, 16 | 2,500 | beside an opening, in Cream Light, 16 high. Settings as `end`. It must read as a light, straight post from 60 studs, and it never makes the opening narrower: nothing past x ±0.5 |
| `roof_16`, `roof_8`, `roof_4` | −w/2, −0.5, 0, w/2, 0.5, 4 | 2,500 | the roof edge, on top of a wall at height 12, so its box starts at 0. `out={"front": 0.25, "back": 0, "top": 0}`, exact left, right, back, top |
| `roof_out`, `roof_in` | the boxes of `corner_out` and `corner_in`, but 0 to 4 high | 2,500 | the roof edge around both corners |
| `ridge` | −4, −1.5, 0, 4, 1.5, 3.5 | 2,500 | a heat sink ridge that lies loose on a flat roof: upright fins on a base, 8 long. `out=0`. Finished on all sides |

- **Room for the letter A.** It hangs on a `wall_8` and the `roof_8` above it, 4.8 wide, from height 9.5 to 15.5, and its front is only 0.25 in front of the box. So **`wall_8` has nothing above height 6 except trim that sticks out at most 0.1**, and **on every roof edge nothing sticks out more than 0.1 below height 3.6** (of the 4). Above that, the coping may stick out 0.25.
- **Where detail goes:** at the foot (a plinth, an intake vent), along the edges, and above 6. `wall_16` gets one or two large things above 6.5, such as a vent panel, a round-cornered service hatch or a port with its cover. `wall_4` stays simple. Two copies stand next to each other often, so nothing that looks silly when repeated.
- **Colors:** Clay, Cream. The heat sink ridge is Clay Dark and Clay.
- **Examples for the pictures (`show`):** a wall of `wall_16` + `wall_8` + `wall_4` with roof edges and an `upright`; an outer corner between two walls; an inner corner; a wall with an `end`. Also one at eye height with a player in front of it.

## harbor_ground

The origin of floor pieces lies in the middle of their **top**, so they are placed at height 0. The top is exactly at 0, and relief only goes down, at most 0.1.

| Piece | Box | At most | Settings |
|---|---|---|---|
| `tile_a`, `tile_b` | −8, −8, −0.5, 8, 8, 0 | 1,500 | `out=0`, `top=0.1`, exact left, right, front, back, top |
| `border_16` | −8, −1, −0.5, 8, 1, 0 | 1,500 | the flat border along walls and the quay. The same settings |
| `border_corner` | −1, −1, −0.5, 1, 1, 0 | 1,500 | the same |
| `quay_16`, `quay_4` | −w/2, −0.25, −6.5, w/2, 0.25, 0 | 1,500 | the quay wall below the street. Its front looks at the water. `out={"front": 0.1, "back": 0, "top": 0}`, exact left, right, back, top |
| `quay_corner` | −0.25, −0.25, −6.5, 0.25, 0.25, 3 | 1,500 | the post at an outer corner: quay wall and railing in one piece. The same on all four sides. `out=0` |
| `railing_16`, `railing_4` | −w/2, −0.25, 0, w/2, 0.25, 3 | 1,500 | stands on top of the quay wall. `out=0`, exact left, right, top, dents front and back with `dent=0.15` |
| `railing_end` | −1.75, −0.25, 0, 1.75, 0.25, 3 | 1,500 | 3.5 long. Its last 0.5 at −X is a **Cream Light post**, the mark of the opening beside it. Settings of the railing |

- **Tiles** are turned by quarter turns and laid next to each other in any order. So all four edges look the same: half of a shallow seam along each edge, so two tiles make one whole seam. `tile_a` is the calm one. `tile_b` has a few seams that run like lines on a circuit board, with 45° bends and small round pads, narrow and quiet.
- Divide a tile into a few large slabs of different sizes, in Sand Dark, with a few in Clay Dark and small parts in Stone. **No checker pattern.** Neighbors differ little, because players and the lines of the bomb site must stand out on it.
- **The railing is closed:** a solid panel between posts, because the collision is a solid wall 3 high. A see-through railing would stop bullets in thin air. It looks chunky, like a row of cooling plates between posts, with a handrail on top.
- **Colors:** Sand Dark, Clay Dark, Stone, and Clay for the railing as in the block version.
- **Examples:** a floor of 2 × 2 tiles, turned differently, with border and corner; the quay with railing, corner and end, seen from the water and from a player's eyes.

## bakery_oven

`Kit(together=True)` with two pieces, so the pictures show them on top of each other.

| Piece | Box | At most | Settings |
|---|---|---|---|
| `oven` | −6, −6, 0, 6, 6, 14 | 8,500 | dents front, back, left, right; `top=0.25` |
| `chimney` | −5.4, −5.4, 0, 5.4, 5.4, 18 | 6,000 | `at=(0, 0, 14)`, `out=0`. Its top lies between 16 and 18, so 30 to 32 above the street. Its underside is flat and lies on the oven |

- Together at most 12,000. The middle of the oven's top, where the chimney stands, is flat at exactly 14.
- Players walk around it and hide behind it, so all four sides are finished, and different enough to know which side you are on: for example doors at the front (north), a control panel, pipes, stacked bread trays behind glass. Above 6 studs there is room for more.
- Colors: Cream Light, Clay, Mist, Gunmetal, Stone. No glow, nothing orange or red.

## bakery_shop

One mesh, a kit with one item named `""`: box −9, −4, 0, 9, 4, 14, at most 6,000, dents front and left, `top=0.25`, exact back and right.

- **Front (−Y, north) and its own left (+X, west) are visible.** The back and its right side stand against walls: plain and flat.
- Everything stays within 0.25 of the box, also the awning and the sign. Above 8 studs the front may lie deeper, so **the awning hangs in a recess** between about 8 and 12, below a roof edge that fills the box again. The top is flat at 14.
- **The door** is closed and has no light frame. Shop window with bread above 6.5 studs, and in it the bread shaped like a computer mouse: large enough to recognize from 25 studs, lying tilted toward the street, with two buttons, a scroll wheel and a short tail.
- The sign has no readable text: a painted croissant, bread or whisk in flat shapes.
- Colors: Cream Light, Cream, Clay, Teal, Hair Blonde and Skin Tan for bread, Stone for small metal.

## bakery_cover

| Piece | Box | At most | Settings |
|---|---|---|---|
| `bread_van` | −6, −3, 0, 6, 3, 8 | 5,000 | dents front, back, left, right; `top=0.25`. Its nose is at +X |
| `flour_silo` | −4, −4, 0, 4, 4, 14 | 4,000 | the same. Cut corners of at most 0.5 |
| `bread_racks` | −3, −5, 0, 3, 5, 8 | 4,000 | the same, exact front. The front (−Y) stands against a wall and is plain. Bread at +X and −X, and a finished end at +Y |
| `flour_sacks` | −3, −2, 0, 3, 2, 4 | 1,500 | dents front, back, left, right; `top=0.1`, `out={"top": 0.1, "front": 0.25, "back": 0.25, "left": 0.25, "right": 0.25}` |
| `crate_half` | −1, −2, 0, 1, 2, 4 | 1,000 | the same as the sacks. **Exact** at the left (+X): there it touches the existing `crate`, which is 4 × 4 × 4 |

- The van fills its box: a van without a separate hood, with a flat front, wheels behind skirts that reach the ground, and shallow windows.
- Look at `Blender/models/crate/` first: `crate_half` is its narrow brother, with the same planks, bolts and colors.
- Colors: high cover mostly Cream Light, low cover mostly Mist Light or Sand Light. Bread in Hair Blonde and Skin Tan. Accents in Teal, Clay and Stone.

## harbor_details

Things without collision, so none of them stands where players walk. Origins lie where the piece is fixed.

| Piece | Box | At most | What and how |
|---|---|---|---|
| `lamp_post` | −1.2, −1.2, −6.5, 1.2, 1.2, 12 | 1,000 | stands in the water just outside the railing, like a mooring pile. Its origin is at street height in the middle of the pole. The pole is about 0.45 thick, the lamp hangs at 9.5 or higher. It leans 2 to 3° |
| `cable` | −8, −0.6, −2, 8, 0.6, 0.5 | 500 | a bundle of three or four chunky cables, 16 long, that hangs from a bracket at each end (x = ±8, z = 0) and sags 1.5 to 1.8 |
| `vent` | −1.5, −0.6, −1.1, 1.5, 0, 1.1 | 500 | on a wall: the wall is y = 0, the origin its middle |
| `pipe` | −2, −0.9, −0.35, 2, 0, 0.35 | 500 | a straight pipe along X on a wall, 4 long, its axis at y = −0.45, z = 0, radius 0.3, with a clamp. Exact left and right |
| `pipe_corner` | −0.35, −0.9, −1, 1, 0, 0.35 | 500 | a bend: one open end at x = 1, one at z = −1, both with the same section as `pipe`. The section must fit when the pipe is turned by quarter turns around Y |
| `plant_box` | −1.5, −1, 0, 1.5, 0, 2.2 | 500 | on a wall, below plants in Sage |
| `sign` | −0.4, −2.6, −2.6, 0.4, 0, 0.4 | 500 | a blank board that hangs crooked from an arm that sticks out of the wall. The arm is at z = 0 |
| `letter_a` | −2.4, −0.25, 0, 2.4, 0, 6 | 500 | flat, in Ink. Copy the outline from `letter()` in `Blender/tools/oc/plan.py`. Exact back, front, top |

- `out=0` for all of them. Colors: Stone, Mist, Clay, Cream, Teal, Sage, Gunmetal, and Ink for the letter.
- Chunky, but quiet: they are seen from far below.
