# Pieces of the Basin

Made by the Blender session for request 009. It says how the request becomes pieces that fit together. The request itself is `Blender/requests/009-basin.md`: where this file is silent, the request counts. Every number is in Blender studs, seen from the origin of the piece, with the front to −Y and up +Z.

Copy the boxes into the `Kit` of your script exactly. They were worked out from `Docs/maps/boardwalk.json` and from where the neighboring plain blocks begin.

**"Rules for all pieces" in `Blender/models/bakery_area/pieces.md` count here too**: boxes, joints, feet, hidden sides, calm from 3 to 6 studs, trims, straight.

A piece without rotation has its front (−Y) to the **north** of the map. Its +X is then **west**, its −X **east**, its +Y **south**.

## harbor_walls_cream and harbor_walls_teal

The shapes of `harbor_walls` with other colors, made from its script. Cream: `wall_16`, `wall_8`, `wall_4`, `corner_out`, `corner_in`, `end`, `upright`, `roof_8`, `roof_out`, `roof_in`. Teal: `roof_16`, `roof_8`, `roof_4`, `roof_out`, `roof_in`, `ridge`.

Two new pieces in cream. The southern wall of the square, beside M1, belongs partly to the plain blocks of Steps, which stay. These lie flat against that wall, which is y = 0:

| Piece | Box | At most | Settings |
|---|---|---|---|
| `face_4` | −2, −0.25, 0, 2, 0, 16 | 2,500 | wall and roof edge in one, with the same bands at the same heights. `out=0`, dents front (`dent=0.24`, over the whole height), exact left, right, back, top |
| `face_upright` | −0.5, −0.25, 0, 0.5, 0, 16 | 2,500 | the front of an `upright`. The same settings |

## harbor_ground_cream

The origin of floor pieces lies in the middle of their **top**, so they are placed at height 0. The top is exactly at 0 and relief only goes down, at most 0.1. For all of them: `out=0`, `top=0.1`, exact left, right, front, back, top.

| Piece | Box | At most | Where |
|---|---|---|---|
| `street_16` | −8, −4.5, −0.5, 8, 4.5, 0 | 1,000 | 8 times, in the strips north and south in the square. +Y lies along the wall, −Y along the rim of the basin. Four lie next to each other along X |
| `side_11` | −5.5, −6.5, −0.5, 5.5, 6.5, 0 | 1,000 | 4 times, west and east of the basin. +X lies along the wall, −X along the rim. Its ±Y sides join `street_16` or the rim of a drain |
| `turn_a`, `turn_b` | −5, −4.5, −0.5, 5, 4.5, 0 | 1,000 | 12 times in the turns: 10 wide between two walls (±X), laid one after the other along Y, also turned by 180°. `turn_a` is calm, `turn_b` has a few lines of a circuit |
| `sill` | −1, −5, −0.5, 1, 5, 0 | 500 | 2 times, in A2 and B2. ±X are the way through |

- All edges end in half a shallow seam, exactly like the tiles of `harbor_ground` (read that script and use the same measurements), so every two pieces make one whole seam.
- A flat border about 1 wide along every wall, as `border_16` does in the Bakery: at +Y of `street_16`, at +X of `side_11`, at both ±X of `turn_*`. In one of the pieces it may hold a small closed gutter grating in Stone, flush with the street.
- **Colors:** mostly **Cream Dark**. Seams Stone Dark, small parts Stone. The border may be Sand Dark, close to it. Large calm slabs, no checker pattern.

## harbor_basin

| Piece | Box | At most | What and where |
|---|---|---|---|
| `floor` | −5, −6, −0.5, 5, 6, 0 | 1,000 | 12 tiles in the basin, 4 × 3, also turned by 180°. Its top will lie at −4. Settings as the street tiles |
| `grate` | −6, −5, −0.5, 6, 5, 0 | 1,500 | 4 times, the floor of the drains, two after each other along X. A closed grating: a long channel along X with bars in a frame, and flat floor beside it. Bars at 0, the bottom of the channel at −0.1 at most, dark. Settings as the street tiles |
| `ramp` | −4, −5, −4.5, 4, 5, 0 | 1,000 | 8 long along X, 10 wide. Height 0 at x = +4, −4 at x = −4, **one flat slope**, closed down to −4.5. Ribs across the slope go down at most 0.1. No steps. `out=0`, exact on all sides except the top. Below the lower end of the slope, the end face at x = −4 runs from −4.5 to −4 |
| `edge_8` | −4, −0.5, −4.5, 4, 0.5, 0 | 600 | the side of the basin. −Y looks into the basin. `out=0`, `top=0.1`, dents front (`dent=0.1`), exact left, right, front, back, top |
| `edge_4` | −2, −0.5, −4.5, 2, 0.5, 0 | 350 | the same |
| `edge_post` | −0.5, −0.5, −4.5, 0.5, 0.5, 0 | 150 | a square column with the same bands on all four sides. It is the inner corner, the outer corner, and a joint between edges. No rounding on the upright edges: at most 0.05 |

- **The floor of the basin is clearly another tone than the street:** Sand Dark, with Clay Dark for a few slabs and Stone Dark or Clay Dark lines. The street is Cream Dark, which lies close to Sand Dark in brightness, so Clay Dark may take the larger part. Try both next to `harbor_ground_cream` colors and choose what separates best. The ramp and the drains use the same colors.
- **The rim** is the top of the edge pieces: **Mist Light**, 1 wide, exactly at 0 and flat, relief only down and at most 0.05. The upper 0.4 of the front is Mist Light too, so the rim shows from below.
- **The front of the edge** is calm: Mist or Mist Dark, with one or two level lines for the old waterline at the same heights on all three pieces, over the joints. Nothing sticks out of the front, nothing looks like a step or handle. Agents (dark) must stand out in front of it.
- The heights of all bands are the same in the three pieces, and all bands run on around the corners of `edge_post`.
- Along the ramps the ramp itself hides the lower part of `edge_8`, so its visible part follows the slope. No separate piece is needed.
- The floor tiles lie between −4.5 and −4, the edge goes down to −4.5 behind them.

## basin_cover

| Piece | Box | At most | Settings |
|---|---|---|---|
| `pipe_valve_west` | −2, −3, 0, 2, 3, 8 | 4,000 | dents front, back, right; `top=0.25`, exact left. **+X stands against the wall** and is plain. Its face is −X |
| `pipe_valve_east` | −2, −3, 0, 2, 3, 8 | 4,000 | dents front, back, left; `top=0.25`, exact right. **−X stands against the wall** and is plain. Its face is +X |
| `ice_boxes` | −2, −3, 0, 2, 3, 4 | 1,500 | dents front, back, right; `top=0.1`, `out={"top": 0.1, "front": 0.25, "back": 0.25, "right": 0.25}`, exact left. **+X stands against the wall**. Its face is −X |

- **Players hide behind these,** so −Y and +Y are finished as well as the face, and nothing can be seen through.
- The body of a valve is one closed, heavy block that fills the box within 0.5 everywhere below 8. The wheel is large (about 3.4 wide) and lies in a shallow round hollow or flat on the block, at most 0.25 out of the box. Its middle lies above or below head height, so that 3 to 6 studs stays light and calm. A large wheel in Teal or Clay in the middle of that band would hide a head: put it above 5.5 or make it Teal Light with a quiet rim.
- **Different outlines:** for example west a square block with a wide flange cap and the wheel high up, east a block with cut corners and a stack of two thick pipe rings around it, or a domed top within 0.25. They must be told apart in black and white from 40 studs.
- West: Teal Light, trim Clay. East: Teal Light, trim Teal, with frost in Mist Light and Cream Light as flat, clean caps along the edges.
- `ice_boxes`: two or three cool boxes that touch each other without a slit deeper than 0.5, with lids, thick handles that lie flat, corner blocks. Mist Light and Mist, accents in Teal. The tops lie level.

## basin_details

Without collision, at most 500 triangles each, `out=0`. The wall is y = 0 and the origin is where the piece is fixed.

| Piece | Box | What and how |
|---|---|---|
| `swim_ring` | −1.7, −1.1, −3.6, 1.7, 0, 0.5 | the joke: a swimming ring with wide stripes in Teal and Cream Light, 10 to 12 sides, hanging 3 to 5° crooked from a chunky hook at z = 0. About 3.2 across, with a small rope or valve as an accent |
| `frost_pipe` | −4, −0.9, −1.6, 4, 0, 0.6 | on a wall, 8 long: a thick pipe that comes out of the wall, runs along it and goes back in, with two clamps, icicles of different lengths below it and a flat layer of frost on top. Teal Light, Mist Light, Cream Light. Finished at both ends |
| `flour` | −3, −0.25, 0, 3, 0, 1.6 | a thin drift of flour at the foot of a wall: three or four low, overlapping, clean shapes with cut corners. Cream Light and Sand Light. It lies flat on the wall and covers it: at least 0.13 out where it covers the plinth, which sticks out 0.1 |

## basin_rest

The plain blocks behind and below the finished walls, straight from the plan. Made by the Blender session itself.
