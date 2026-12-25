# Pieces of the Cold Hall

Made by the Blender session for request 010. It says how the request becomes pieces that fit together. The request itself is `Blender/requests/010-cold-hall.md`: where this file is silent, the request counts. Every number is in Blender studs, seen from the origin of the piece, with the front to −Y and up +Z.

Copy the boxes into the `Kit` of your script exactly. They were worked out from `Docs/maps/boardwalk.json` and from where the neighboring blocks and the finished Basin begin.

**"Rules for all pieces" in `Blender/models/bakery_area/pieces.md` count here too**: boxes, joints, feet, hidden sides, calm from 3 to 6 studs, trims, straight.

A piece without rotation has its front (−Y) to the **north** of the map. Its +X is then **west**, its −X **east**, its +Y **south**. In `Item`, "left" is +X and "right" is −X.

**Around it:** walls in Teal with Teal Dark and Cream trim, 16 high. A floor in Stone and Stone Dark. The sun comes from the southeast, so much of the hall lies in the shade. Agents wear dark colors, and one of them, Haze, dark green.

## harbor_walls_cool

The shapes of `harbor_walls` with other colors, made from its script by the Blender session itself: `wall_16`, `wall_8`, `wall_4`, `corner_in`, `end`, `upright`. The roof edges and ridges are those of `harbor_walls_teal`.

## harbor_ground_cool

The origin of floor pieces lies in the middle of their **top**, so they are placed at height 0. The top is exactly at 0 and relief only goes down, at most 0.1. For all of them: `out=0`, `top=0.1`, exact left, right, front, back, top.

| Piece | Box | At most | Where |
|---|---|---|---|
| `tile_a` | −5.5, −5, −0.5, 5.5, 5, 0 | 1,000 | 14 of the 16 tiles of the hall, 4 × 4, also turned by 180° |
| `tile_b` | the same | 1,500 | 2 tiles, outside the plant area: a few lines of a circuit, quiet |
| `border_11` | −5.5, −1, −0.5, 5.5, 1, 0 | 1,000 | along the walls north and south. +Y lies along the wall |
| `border_10` | −5, −1, −0.5, 5, 1, 0 | 1,000 | along the walls west and east, and through the openings there. +Y lies along the wall |
| `border_corner` | −1, −1, −0.5, 1, 1, 0 | 500 | the same from all four sides |

- All edges end in half a shallow seam, with the same measurements as `harbor_ground_cream` (use its `paver`, `bed`, `line`, `pad` and `gutter`), so every two pieces make one whole seam.
- **Large calm slabs, as in a market hall:** three or four rectangular slabs per tile, of different sizes. No checker pattern, no small tiles, nothing with six sides.
- **Colors:** slabs mostly Stone, with here and there a Stone Dark one. Border Teal Dark. The seams a little darker than the slabs, but quiet: try Stone Dark, Mist Dark and Gunmetal Light. The floor as a whole must be a step darker than the Teal walls, and neutral gray: never light blue.
- **Nothing that looks like ice, frost, water or a puddle.** Haze's Coolant is a field of light blue six-sided ice plates with a white border (`Blender/models/coolant_field/`). Nothing may resemble it, so also no Mist Light or Cream Light on the floor.
- `border_11` may hold one closed gutter grating in Stone, flush, because the hall gets hosed down. `border_10` lies in two openings, so it stays plain.

## cold_hall_machine

`Kit(together=True)` with two pieces, so the pictures show them on top of each other, as in `bakery_oven`.

| Piece | Box | At most | Settings |
|---|---|---|---|
| `machine` | −5, −6, 0, 5, 6, 14 | 7,500 | dents front, back, left, right; `top=0.25` |
| `cone` | −5, −5, 0, 5, 5, 20 | 4,500 | `at=(0, 0, 14)`, `out=0`. Its top lies between 16.5 and 19.8, so 30.5 to 33.8 above the street. Its underside is flat and lies on the machine |

- Together at most 12,000. The middle of the machine's top, where the cone stands, is flat at exactly 14.
- **Players walk around it and hide behind it,** so all four sides are finished, and different enough to know which side you are on: for example a big closed ice hatch at one side, a compressor with cooling fins at another, pipes with frosted caps, a round fan grille that stands still. Its sides without rotation: −Y north, +X west, +Y south, −X east.
- **From 3 to 6 studs** it is calm, light and flat. The heavy parts go below 3 and above 6. No see-through openings.
- The machine: mostly Cream Light and Mist Light, Teal trim, Stone and Gunmetal for small metal. It must stand out from Teal walls.
- **The cone** stands upright with its tip down in a sturdy holder, such as a chunky ring on four legs that is part of the piece. It should look as if it can't fall. It is seen from far below and from the whole map, so a few large shapes: a waffle pattern of raised crossed ribs, two or three clearly round scoops with thick drips, and a waffle in the shape of a fan blade or a small fan on top. Scoops in Cream Light, Clay Light and Skin Tan; the waffle in Hair Blonde with Skin Tan. No pink, no orange.
- **It is read by its outline:** in black, from every side, it must be an ice cream cone. So the scoops are wider than the cone's mouth, with a clear notch between them, and what stands on top does not turn it into something else.

## cold_hall_cover

| Piece | Box | At most | Settings |
|---|---|---|---|
| `freezer_row` | −3, −4, 0, 3, 4, 8 | 4,000 | dents front, back, left, right; `top=0.25` |
| `stacked_freezers` | −3, −5, 0, 3, 5, 8 | 4,000 | dents back, left, right; `top=0.25`, exact front. **−Y stands against the wall** and is plain |
| `shelf` | −3, −3, 0, 3, 3, 8 | 4,000 | dents front, back, left, right; `top=0.25` |
| `cool_boxes` | −3, −2, 0, 3, 2, 4 | 1,500 | dents front, back, left, right; `top=0.1`, `out={"top": 0.1, "front": 0.25, "back": 0.25, "left": 0.25, "right": 0.25}` |
| `counter` | −2, −5, 0, 2, 5, 4 | 2,000 | the same as `cool_boxes` |

- **Players hide behind all of these,** and most stand free: every side that isn't against a wall is finished.
- **From 3 to 6 studs** the high ones are calm, light and flat: large doors, closed drawers. Agents are dark, and their heads appear there.
- `freezer_row`: tall freezers back to back, with their closed doors to +X and −X: two of 4 wide on each side, with long, flat handles. The ends (±Y) are closed side walls with something of their own, such as a vent or a small control panel, above 6 or below 3.
- `stacked_freezers`: chest freezers in two layers, 4 high each, with thick lids, tightly packed without a slit deeper than 0.5. No ledge anywhere: the two layers lie level.
- `shelf`: a heavy rack around a solid core: tubs of ice cream and boxes above 6 and below 3, and closed fronts in between, as in `bread_racks` of `bakery_cover`. Everything stays within 0.5 of the box.
- `cool_boxes`: the same family as `ice_boxes` in `Blender/models/basin_cover/`: read that script and use its shapes. Free on all four sides, and not an exact copy.
- `counter`: the ice seller's counter, solid to the floor, with a thick, flat top at exactly 4 and nothing on it. Closed tubs may show as flat lids in the top, flush. Its two long sides differ: the customers stand at −X (east), the seller at +X (west).
- **Outlines differ** in black and white from 40 studs: the shelf is not another freezer.
- **Colors:** high cover mostly Cream Light, low cover mostly Mist Light. Trim in Teal, Clay and Sage. No glass that you seem to look through.

## cold_hall_store

The cold store of the request, as a model of its own, because it is a small building. One mesh, a kit with one item named `""`: box −8, −4, 0, 8, 4, 14, at most 6,000, dents front and left, `top=0.25`, exact back and right.

- **Front (−Y, north) and its own left (+X, west) are visible.** The back and its right side stand against walls: plain and flat.
- Thick insulated walls: large padded panels with cut corners in Cream Light, with thick seams, on a Stone plinth. The roof edge is a thick insulated lid.
- **The door** at the front is a closed cold room door: thick, with a big latch and heavy hinges. It must not look like a way through, so no light frame around it, no gap, no light behind it. It lies in the same plane as the wall, in Mist or Teal Light, and a wide bar lies across it.
- Above 8: a cooling unit with a round fan grille that stands still, frosted pipes, a painted sign with a snowflake and no text.
- **The top is flat at exactly 14 where x lies between 0 and 7.5 and y between −3.7 and 0.** A small snowman will stand there, near the front edge. No parapet in front of it.
- Colors: Cream Light and Mist Light for the large parts, Teal and Clay trim, Stone for metal.

## cold_hall_details

Without collision, at most 500 triangles each, `out=0`.

| Piece | Box | What and how |
|---|---|---|
| `letter_b` | −2.4, −0.25, 0, 2.4, 0, 6 | flat, in Ink, made exactly as `letter_a` in `harbor_details`: `letter("B", 6, 0.25, "Ink")` from `oc/plan.py` with the same bevel. Exact back, front, top. The letter may be narrower than its box |
| `beam` | −25, −0.5, 0, 25, 0.5, 2.5 | a roof beam, 50 long, that lies on two buildings. A foot at each end, only where x lies between 24.05 and 25 from the middle, flat at 0. Everywhere else the underside is at 1.1 or higher |
| `beam_high` | −25, −0.5, 0, 25, 0.5, 4 | the same beam on taller feet: its underside is at 2.6 or higher everywhere between the feet. It crosses over a `beam` |
| `snowman` | −1.4, −0.9, 0, 1.4, 0.9, 2.5 | the joke: a small, happy, chunky snowman with a table fan next to it that points at the snowman and keeps it cool. Its front is −Y |

- **Beams:** slender and light, like the girders of an old market hall: Mist Light and Mist with Teal feet, Stone bolts at the feet only. A closed girder of about 1.1 to 1.3 high with a few cut corners in its underside, so it doesn't look like a plank. Finished on all sides, also from below.
- **Snowman:** seen from 10 to 40 studs away and from about 10 studs below, so it needs a large head, a clear face and a fan of its own size. Cream Light and Mist Light, with Ink eyes. **No orange nose,** because orange is the color of the bomb: use Hair Blonde. A hat or earmuffs in Teal. The feet of both stand flat at 0, joined by a small plate or cable so that it is one piece.

## cold_hall_rest

The plain blocks behind and below the finished walls, straight from the plan. Made by the Blender session itself.
