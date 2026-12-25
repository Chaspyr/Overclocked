# Pieces of the Quay

Made by the Blender session for request 011. It says how the request becomes pieces that fit together. The request itself is `Blender/requests/011-quay.md`: where this file is silent, the request counts. Every number is in Blender studs, seen from the origin of the piece, with the front to −Y and up +Z.

Copy the boxes into the `Kit` of your script exactly. They were worked out from `Docs/maps/boardwalk.json` and from where the finished Bakery and the plain blocks begin.

**"Rules for all pieces" in `Blender/models/bakery_area/pieces.md` count here too**: boxes, joints, feet, hidden sides, calm from 3 to 6 studs, trims, straight.

A piece without rotation has its front (−Y) to the **north** of the map. Its +X is then **west**, its −X **east**, its +Y **south**. In `Item`, "left" is +X and "right" is −X.

**Around it:** a promenade 14 wide and 76 long. The sea lies west, behind a closed Clay railing 3 high. A Sand wall 16 high lies east. The sun comes from the southeast, so in the morning the walls lie in the shade.

**This is the one long line of the map, 126 studs, and the home of the Sniper.** A player at the other end is a few pixels. So everything between 0 and 8 studs is large, light and quiet, with few edges and small steps in color. When you doubt between more and less detail, take less.

## harbor_walls_sand

The shapes of `harbor_walls` in Sand with Sand Dark and Cream trim: `recolored("harbor_walls", WALL="Sand")`, as in `Blender/models/harbor_walls_cool/harbor_walls_cool.py`. Keep these pieces: `wall_16`, `wall_8`, `wall_4`, `corner_out`, `corner_in`, `end`, `upright`. The Quay doesn't need `wall_16` and `corner_in`, but Nets will, and this file can't change any more after the upload.

One new piece, built in the same script:

| Piece | Box (x0, y0, z0, x1, y1, z1) | At most | Settings |
|---|---|---|---|
| `shop_8` | −4, −0.5, 0, 4, 0.5, 12 | 2,500 | the settings of `wall_8`: `out=0.15`, dents front, exact left, right, top, back |

- **A closed shop front:** a lowered shutter in a wall, nothing more. It stands between a `wall_8` and an `end`, so `WALL_PROFILE` of `harbor_walls` runs through at both ends, and the bands line up. The roof edge on top is a Clay `harbor_walls_roof_8`.
- **It may not look like a way through:** no light frame, no gap, no dark hole, no handle at the height of a door. The shutter goes down into a solid sill, and a wide flat bar with two bolts lies across it below 2.5 studs.
- **Calm from 3 to 6 studs:** the shutter is one large plane there, in a tone very close to the wall. Slats only as wide, shallow steps, at most 0.06 deep and at least 0.9 high, all in one color.
- **Detail above 8:** the housing that the shutter rolls into, and a blank shop board with a simple painted fish in flat shapes, no text.
- Colors: Sand Light, Sand, Sand Dark and Cream. For the fish Teal or Mist.

## harbor_ground_sand

The origin of floor pieces lies in the middle of their **top**, so they are placed at height 0. The top is exactly at 0 and relief only goes down, at most 0.1. For all of them: `out=0`, `top=0.1`, exact left, right, front, back, top.

| Piece | Box | At most | Where |
|---|---|---|---|
| `deck_a` | −5, −4.625, −0.5, 5, 4.625, 0 | 1,000 | 5 or 6 of the 8 decks behind each other, also turned by 180° |
| `deck_b` | the same | 1,500 | 2 or 3 of them |
| `border_18` | −9.25, −1, −0.5, 9.25, 1, 0 | 1,000 | along the wall and the railing. +Y lies along the wall. Players walk over it through the passage to Nets |
| `border_10` | −5, −1, −0.5, 5, 1, 0 | 1,000 | along the south wall |

- **Players walk along Y.** Wide slabs lie across the path, along X, like the planks of a boardwalk, but clearly **stone**: thick, with cut corners, no grain, no nails. Two or three slabs per deck, of different depth, 2.5 to 5.2 each. One slab here and there may be made of two, with the joint off the middle.
- **Soft seams.** Seen along 126 studs from 4.5 high, many thin or dark lines turn into flickering noise. So few seams, shallow (at most 0.07), and in a tone just darker than the slab: try Clay Dark under Sand Dark. No Stone Dark lines, no gratings, no bolts.
- All edges end in half a seam with the measurements of `harbor_ground` (`HALF = 0.08`), so every two pieces make one whole seam, and also fit against `harbor_ground_border_corner` and the border of the Bakery. Load the helpers with `recolored("harbor_ground")` and use its `paver`, `rect`, `line` and `pad`.
- **Colors:** slabs in Sand Dark, a few small parts in Stone. The border in Clay Dark, the same as in the Bakery, so the two borders become one at A1. The corners of the border are the existing `harbor_ground_border_corner`.
- `deck_b` differs from `deck_a` by another division, and one small quiet thing in Stone, such as a flush round mooring plate.
- **Judge it as a whole:** make a `Show` with 8 decks and their borders behind each other, seen from 4.5 high at one end (`eye=((0, -36, 4.5), (0, 40, 3))`), with a player far away.

## quay_lighthouse

One mesh, a kit with one item named `""`: box −5.5, −5.5, 0, 5.5, 5.5, 18.9, at most 8,000, `out=0`. Its underside is flat and stands on a roof at height 16. **Its top ends between 18.4 and 18.85**, so 34.4 to 34.85 above the street: the highest thing on the map.

- **A lighthouse made of a giant plug.** The tower is the ribbed sleeve of the cable, the body of the plug is the lantern room, the prongs point at the sky.
- **Read by its outline alone,** in black, both as a lighthouse and as a plug. Players stand far below and look up, from these points, seen from the origin of the piece:
  - the Quay: (19.5, 40, −11.5), (19.5, 10, −11.5) and (19.5, −32, −11.5), the part below 9 hidden by the wall
  - the Bakery: (23, −84, −11.5) and (15, −72, −11.5), hidden below 9
  - the square: (−109, −30, −11.5) and (−119, −35, −11.5), hidden below 6
  Make black pictures from those points in your very first round, before any detail. On flat views it always looks better than from below: round and overhanging parts turn into balls from there.
- **Lighthouse:** a tapering tower, clearly the longest part, then a gallery that sticks out, then the lantern room with windows all around.
- **Plug:** the body is wider than the top of the tower and has square shoulders with cut corners. **Two thick prongs,** clearly apart, 3 to 4 high, with nothing between them, no roof and no ball. They stand on a line turned −22°, 2.15 from the middle on each side: seen from none of the points above does one hide the other. Round or nearly round, so they are as thick from every side.
- **The sleeve:** a few thick ribs (5 to 7), not many thin ones. At its foot the cable comes out sideways, lies on the roof and ends in a chunky wall socket or cable gland, all inside the box.
- **Colors:** tower Cream Light with ribs or bands in Teal Dark, prongs and metal in Stone and Gunmetal, windows in Hair Blonde, flat. **No red, no orange, no glow.** It must stand out from a light blue sky and from Clay roofs.
- Everything is finished on all sides, also the underside of what sticks out.

## quay_cover

| Piece | Box | At most | Settings |
|---|---|---|---|
| `fish_stall` | −3, −4, 0, 3, 4, 8 | 5,000 | dents front, back, left, right; `top=0.25` |
| `bollard_crates` | −2, −2, 0, 2, 2, 4 | 1,500 | dents front, back, left; `top=0.1`, `out={"top": 0.1, "front": 0.25, "back": 0.25, "left": 0.25, "right": 0}`, exact right |

- **Players hide behind both,** and look around one edge of each. **That edge is straight and vertical from the street to the top, and closed:** the −X side of the stall (its two corners at −Y and +Y) and the +X side of the crates. Nothing sticks out there more than 0.1, and corners are cut at most 0.25.
- `fish_stall`: closed and solid, shut for the morning. −X is the side of the customers, +X stands against the railing, −Y and +Y are what players see from both ends of the Quay. All four are finished and differ enough to know which side you are on.
  - **From 3 to 6 studs** calm, light and flat, on all four sides: large closed panels in Cream Light. Agents are dark, and their heads appear there.
  - Boxes of fish below 3 or above 6, in shallow recesses of at most 0.5. Fish in Mist and Teal, small and simple, three or four large shapes per box. No joke with them.
  - **The awning stays inside the box:** folded down flat against the stall between about 6.3 and 8, with wide stripes in Sage and Cream Light. Nobody can see through or under the stall, and its top is flat enough that nothing sticks up.
- `bollard_crates`: fish crates packed around a chunky mooring bollard, against the east wall (−X, plain and flat). The bollard shows at the outside of the packing, below the flat top at 4, as an iron shape between the crates. Look at `Blender/models/crate/` first: a family of it, but clearly not the same: flat fish crates in layers, with rounded handholds that are closed. Mostly Mist Light, bollard in Gunmetal and Stone, and a little Teal. No slit deeper than 0.5 anywhere.

## quay_details

Without collision, at most 500 triangles each, `out=0`.

| Piece | Box | What and how |
|---|---|---|
| `gull` | −1.2, −1.3, −0.3, 1.2, 1.3, 1.9 | **the joke:** a seagull with headphones, on top of the lamp of a `harbor_details_lamp_post`. Its front is −Y |
| `mooring_poles` | −1.4, −1.4, −7.5, 1.4, 1.4, −0.4 | three thick mooring poles in the water that lean together, with a rope around them. The water is at −6. Its origin is at street height |
| `life_ring` | −1, −0.5, −1, 1, 0, 1 | a life ring on a hook, on the outside of the quay wall. The wall is y = 0, the origin its middle |
| `net` | −2.6, −0.5, 0, 2.6, 0, 2.8 | a fishing net with cork floats that hangs to dry on a wall at y = 0, 8.4 or more above the street. Flat and chunky: few thick ropes, no fine mesh |

- `gull`: seen from 12 to 40 studs away and 8 studs below, so one clear shape: a big round-cornered body, a big head, a thick beak, a short tail. Chunky headphones in Ink with a band **over** its head and two large cups, so they show from the front and from the side. Body in Cream Light, wings in Mist Dark, beak and feet in **Hair Blonde**, not orange, Ink eyes. The lamp hangs on a bent pipe that runs along Y at x = 0, 0.34 thick, with its top at z 0 (−0.05 at y −0.2, +0.05 at y +0.2). The gull stands on that with a small saddle in Teal Dark around the pipe, that reaches down to −0.2, so it never floats. Under 1.9 high in total.
- `life_ring`: Cream Light with Teal Dark bands. No red and no orange.
- Mooring poles in Clay Dark with Stone bands, as the pile below `lamp_post` in `Blender/models/harbor_details/harbor_details.py`. A rope in Cream Dark.
- `net` in Teal Dark or Stone, floats in Cream.

## quay_rest

The plain blocks behind and below the finished walls, straight from the plan. Made by the Blender session itself.
