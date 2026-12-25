# Pieces of Laundry and the Alley

Made by the Blender session for request 013. It says how the request becomes pieces that fit together. The request itself is `Blender/requests/013-laundry-alley.md`: where this file is silent, the request counts. Every number is in Blender studs, seen from the origin of the piece, with the front to −Y and up +Z.

Copy the boxes into the `Kit` of your script exactly. They were worked out from `Docs/maps/boardwalk.json` and tried out with rough blocks in the whole area.

**"Rules for all pieces" in `Blender/models/bakery_area/pieces.md` count here too**: boxes, joints, feet, hidden sides, calm from 3 to 6 studs, trims, straight.

A piece without rotation has its front (−Y) to the **north** of the map. Its +X is then **west**, its −X **east**, its +Y **south**. In `Item`, "left" is +X and "right" is −X.

**Around it:** a yard of 40 × 40 with Sage walls 16 high and Teal roof edges. A street of 10 wide comes in from the west. An Alley of 12 wide leaves in the north, with two corners. Everything is flat at height 0. The sun comes from the southeast. Two agents fight here: Surge in navy and yellow, and Haze in **dark green** and dark purple, with purple hair clips. The landmark next door is a big plug on a roof, and north of the Alley an ice cream cone.

## harbor_walls_sage

The shapes of `harbor_walls` with Sage walls, made from its script by the Blender session itself: `wall_16`, `wall_8`, `wall_4`, `corner_out`, `corner_in`, `end` and `upright`. The roof edges and ridges are those of `harbor_walls_teal`.

**Why Sage and not Sage Light:** Haze stands out from Sage a little better than from the Teal walls of the Cold Hall, in the sun and in the shade.

## harbor_ground_laundry

The origin lies in the middle of the **top**. The top is exactly at 0 and relief only goes down, at most 0.1. For all: `out=0`, `top=0.1`, exact left, right, front, back, top. All edges end in half a seam with the measurements of the neighbors (`HALF = 0.08`), so two pieces make one whole seam, also when one of them is turned.

| Piece | Box (x0, y0, z0, x1, y1, z1) | At most | Where |
|---|---|---|---|
| `yard_a` | −6, −4.5, −0.5, 6, 4.5, 0 | 1,000 | the yard, 3 wide (x) and 4 deep (y), also turned by 180° |
| `yard_b` | the same | 1,500 | 2 of those 12: the one with a few quiet lines of a circuit |
| `border_18` | −9, −1, −0.5, 9, 1, 0 | 1,000 | along all four walls of the yard, two behind each other, +Y at the wall. Players walk over it through three openings |
| `border_corner` | −1, −1, −0.5, 1, 1, 0 | 500 | the four corners of the yard, the same from all sides |
| `gate` | −2.25, −5, −0.5, 2.25, 5, 0 | 1,000 | both ends of the street. Players walk along X. Between the two lie three existing `harbor_ground_cool_tile_a` |
| `alley_10` | −6, −5, −0.5, 6, 5, 0 | 1,000 | the Alley, 12 wide, walls at −X and +X. Players walk along Y. Four behind each other in the south and two in the north, every other one turned by 180° |
| `alley_9` | −6, −4.5, −0.5, 6, 4.5, 0 | 1,000 | the same, 9 long, beside the Cold Hall. Its −Y side joins the Teal Dark border of the Cold Hall |
| `alley_turn` | −6, −5.5, −0.5, 6, 5.5, 0 | 1,000 | both corners of the Alley. As built: the northeast corner, with walls at −Y (north) and −X (east). The Alley goes on at +Y (south) and at +X (west). Turned by 180° it is the southwest corner |
| `alley_6` | −3, −5.5, −0.5, 3, 5.5, 0 | 1,000 | between the two corners: 6 long, 11 wide, walls at −Y and +Y. Players walk along X |

- **It belongs to `harbor_ground_cool`** of the Cold Hall: the same Stone slabs, seams and helpers. `recolored("harbor_ground_cool", BORDER="Sage Dark")` gives `paver`, `bed`, `rect`, `line`, `pad` and `HALF`, and `border_corner` can come straight from it. Try whether a Stone floor still looks neutral gray beside Sage walls, and a step darker than them, in the sun and in the shade.
- **Border:** Sage Dark. 2 wide in the yard, 1 wide in the Alley, along both walls.
- **No border ever runs across the path in the Alley,** because it would look like a curb. In `alley_turn` the border runs along −Y and −X, and one square of 1 × 1 in the corner (+X, +Y) goes around the outer corner of the wall, so the borders of `alley_10` and `alley_6` meet there. The same is done in `steps_turn` of `Blender/models/harbor_ground_nets/harbor_ground_nets.py`: read that script.
- **Nothing that looks like a stair, a ledge or a curb:** no row of equal strips across the path. Slabs differ clearly in size, with joints along the path as well as across it. A joint across the path stops halfway.
- **Nothing that looks like water, a puddle, foam, soap or ice.** Haze's Coolant is a field of light blue six-sided plates with a white border. So no light blue, no Mist Light or Cream Light, no round patches larger than a small pad, nothing with six sides, no drains and no gratings.
- `yard_a` lies ten times in the yard and may not become a clear repeating pattern: no T-joint in the same place on both sides, and no line that runs on through all of them.
- **An orb will float above the southern Alley, near `alley_turn`:** the first `alley_10` there is calm, like all of them.
- `Show`s: the whole yard from above and at eye height; the street with its two gates and `harbor_ground_cool_tile_a`; the whole Alley from above and at eye height, as it lies in `laundry_area.py`, with plain Sage blocks as walls, as `harbor_ground_nets.py` does it.

## laundry_line

One mesh, a kit with one item named `""`: box −12.8, −13.5, 0, 12.8, 13.5, 16, at most 6,000, `out=0`. The origin lies at roof height, 16 above the street. **Its top ends between 12.2 and 15.8**, so 28.2 to 31.8 above the street.

- **Flat ribbon cables used as washing lines, with washing on them.** Two lines that meet in a corner, so one of them always shows its side:
  - from post A at about (−11.6, −12) to post B at about (10, −12), above the roof north of the yard
  - from post B to post C at about (11.6, 12), across the street
- **Three posts, each on its own flat foot at 0.** Posts A and B, feet included, stay at y ≤ −8.5. Post C, foot included, stays at y ≥ 6 and x ≥ 5.5. **Everything lower than 2.2 belongs to a post.** The washing and the ribbon stay at 2.2 or higher everywhere. The check looks at each post by itself.
- **Seen from above, nothing hangs over the yard:** the yard is where x < 5 and y > −8.3 at the same time. Keep the washing out of there, also its corners.
- **The ribbon** is a wide flat cable, 1 to 1.6 wide and thin, with stripes along its length in Teal Dark, Cream Light, Clay and Stone Dark. It hangs in a gentle curve. It has to read as a ribbon cable: many parallel wires, and perhaps the long flat plug of such a cable at a post. Stripes must be wide enough to see from 40 studs.
- **The washing:** five to seven large pieces that differ clearly in outline: a sheet over the line, a towel with a stripe, one single shirt, two socks, a pillowcase. Large, chunky, at least 0.3 thick, with a soft fold or a slightly swinging lower edge, held by large pegs. In Cream Light, Sand, Clay Light, Mist and Teal, so neighbors differ in color.
- **Nothing may look like a person or a ghost** above the roof: no trousers at all, the single shirt not next to socks, nothing round on top of the line. And no face.
- **Colors that are forbidden:** pink, red, purple, blue, dark green, orange, yellow. Posts in Gunmetal Light, Stone or Clay Dark, not Ink and not dark brown.
- **It hangs still.**
- **Read by its outline alone,** in black: posts, line, washing. Players stand far below and look up. A roof edge hides the lower part:

| From | Eye, seen from the origin | Hidden below about |
|---|---|---|
| The yard, southeast corner | (−30, 28, −11.5) | 1 at line A–B, 3 at line B–C |
| The yard, beside the washing machines | (−4, 20, −11.5) | 3 at line A–B |
| The street, west end | (41, 0.7, −11.5) | nothing above the street |
| The street, east end | (17, 0.7, −11.5) | nothing above the street, seen steeply from below |
| Ferry, at the barrier | (−1, 40, −11.5) | 1 |
| Ferry, on the road | (−3, 48, −11.5) | 1 |

  Make black pictures from those points in your very first round, before any detail. From the street line B–C is seen from its side, so its washing has to work from the west and from the east, and also from below.

## alley_doors

One mesh, a kit with one item named `""`: box −4.15, −4.15, 0, 4.15, 4.15, 18, at most 6,000, `out=0`. The origin lies at roof height, 16 above the street. **Its top ends between 15.2 and 17.8**, so 31.2 to 33.8 above the street.

- **A crooked stack of round washing machine doors.** Each door: a thick round ring, a round bulging thick glass, a chunky hinge at one side and a handle at the other. The doors stand on their edge, on top of each other, in a frame or on the cases of the machines they came from.
- **Round doors on all four sides.** Players see it from the yard (south), the Alley (east and north) and the Cold Hall (north).
- **Not a traffic light, not a snowman, not a totem with a face.** So: not three equal circles in one straight column. Use clearly different sizes, shift every layer to the side and turn it a little, let hinges and handles stick out of the outline, and let one door stand ajar, or lean against the stack, so its outline becomes round and thin. Two doors next to each other never look like eyes.
- **It stands.** The foot is wide and flat at 0 and wholly inside the box, and nothing hovers.
- **Read by its outline alone,** in black: round doors with hinges, stacked crooked:

| From | Eye, seen from the origin | Hidden below about |
|---|---|---|
| The yard, southwest | (16, 64, −11.5) | 13.4 |
| The yard, in front of the Alley | (−12, 40, −11.5) | 11.5 |
| The southern Alley | (−16, 26, −11.5) | 7 |
| The turn of the Alley, close by | (−12, −13.5, −11.5) | 8 |
| The northern Alley | (6, −29, −11.5) | 3 |
| The Cold Hall, through the opening | (10, −65.5, −11.5) | 1 |

  Make black pictures from those points in your very first round, before any detail. Close by, only the upper half shows, so the upper half alone also has to say "doors of a washing machine".
- **Colors:** rings in Cream Light and Mist, cases in Mist Dark or Teal, glass in Ink with one lighter flat reflection in Graphite, metal in Stone. No dark green, no yellow, no orange, no red. The glass is not see-through and doesn't glow. It has to stand out from a light blue sky, Teal roof edges and Clay roofs.

## laundry_cover

| Piece | Box | At most | Settings |
|---|---|---|---|
| `washing_machines` | −5, −3, 0, 5, 3, 8 | 5,000 | dents front, back, left, right; `top=0.25` |
| `laundry_cart` | −2, −3, 0, 2, 3, 4 | 1,500 | dents front, back, right; `top=0.1`, `out={"top": 0.1, "front": 0.25, "back": 0.25, "right": 0.25, "left": 0}`, exact left. **+X stands against the wall** and is plain |

**washing_machines**

- Large washing machines in two layers, back to back, tightly packed into one solid block. The only cover in the yard. It stands free in the middle, and players look around **all four** vertical edges.
- **All four edges are straight and vertical from the street to the top, and closed.** Corners cut at most 0.25, nothing sticks out past the box there by more than 0.1. The two layers lie exactly level. `nets_cover` in `Blender/models/nets_cover/nets_cover.py` solved the same thing.
- **Nobody sees through, over or under it.** No slit deeper than 0.5 anywhere. Joints between machines are shallow grooves.
- Fronts at −Y and +Y: for example three wide machines per layer, each with a big round closed door, a panel with a knob and a drawer. The ends (−X and +X) are closed side panels with something of their own above 6 or below 3, such as a vent, hoses in a clamp or a service hatch. All four sides look finished, and you know which side you are on.
- **From 3 to 6 studs it is as calm and light as it can be,** because agents are dark and their heads appear there, at 4 to 5 high. Doors have **Ink glass, and dark glass at head height hides a dark agent.** So the glass goes below 3 and above 6: place the doors of the lower layer low and those of the upper layer high, and keep the glass small enough. Between them lie plain light panels.
- Not every machine the same: two or three kinds of front, one door with a small Teal ring, one closed drawer in Clay.
- The top is flat at 8, with nothing to stand higher on.
- **Colors:** mostly Cream Light, with Mist Light. Trim in Teal, Clay and Stone. It stands out from Sage walls and a Stone floor.

**laundry_cart**

- A heavy metal laundry cart with a closed, flat lid, against the wall. Players crouch behind it, coming from the north (−Y) and from the south (+Y).
- **Solid down to the floor,** with its wheels in the outline as thick discs in a closed skirt, no gap below. The lid is flat at exactly 4 within 0.1, with nothing on it: no handle, no washing.
- Plate steel with cut corners, a thick rim, bolts, a push bar that lies flat against the end. It stops bullets, so no cloth, no mesh, no basket.
- **Colors:** mostly Mist Light. Trim in Teal, Clay and Stone.

## laundry_details

| Piece | Box | At most | What and how |
|---|---|---|---|
| `drying_floppy` | −2, −0.9, 0, 2, 0, 3.2 | 500 | **the joke:** a floppy disk hung out to dry between two socks |

- Without collision, `out=0`. The wall is y = 0. It hangs with its underside 9.3 above the street, on a Sage wall in the sun, seen from 15 to 45 studs away, from below.
- A short washing line between two hooks in the wall, sagging a little. On it, from left to right: a sock, the floppy disk, a sock, each with one or two chunky pegs.
- **The floppy disk is the largest thing,** about 1.7 wide, and recognizable within a second: a square with one cut corner, a metal shutter at one end with its slot, and a large blank label at the other. It hangs by its corners and is tilted a little. Two or three small drops may hang from its lower edge, in Mist Dark and never light blue.
- Disk in Ink or Graphite, label in Cream Light, shutter in Mist Dark. Socks in Clay Light and Cream Light with stripes in Teal Dark or Clay Dark, clearly socks with a heel and a toe. No red, pink, purple, blue or dark green.
- Few large shapes.

## laundry_rest

The plain blocks behind and below the finished walls, straight from the plan. Made by the Blender session itself.
