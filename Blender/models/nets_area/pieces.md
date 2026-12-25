# Pieces of Nets and Steps

Made by the Blender session for request 012. It says how the request becomes pieces that fit together. The request itself is `Blender/requests/012-nets-steps.md`: where this file is silent, the request counts. Every number is in Blender studs, seen from the origin of the piece, with the front to −Y and up +Z.

Copy the boxes into the `Kit` of your script exactly. They were worked out from `Docs/maps/boardwalk.json` and tried out with rough blocks in the whole area.

**"Rules for all pieces" in `Blender/models/bakery_area/pieces.md` count here too**: boxes, joints, feet, hidden sides, calm from 3 to 6 studs, trims, straight.

A piece without rotation has its front (−Y) to the **north** of the map. Its +X is then **west**, its −X **east**, its +Y **south**. In `Item`, "left" is +X and "right" is −X.

**Around it:** Nets is a yard of 34 × 42 with Sand walls 16 high and Clay roof edges. A street of 10 wide runs east from it to Steps, a bend of 12 wide with Cream walls that goes north to the old square. Everything is flat at height 0. The sun comes from the southeast. The highest landmark of the map is the lighthouse beside it, 34.8 above the street.

## harbor_walls_nets

Four small pieces for places where the existing walls don't fit. All are 16 high in one piece or belong on top of a wall, and all copy the profile of `harbor_walls` exactly, so every band runs through. `recolored("harbor_walls", ...)` gives the helpers, and `face_4` and `face_upright` in `Blender/models/harbor_walls_cream/harbor_walls_cream.py` show how a thin piece lies on a plain wall. For the thin ones use `FACE_FIT` from that script.

| Piece | Box (x0, y0, z0, x1, y1, z1) | At most | What |
|---|---|---|---|
| `roof_4` | the box of `roof_4` in `harbor_walls` | 2,500 | the existing shape in Cream: `BASE.item("roof_4")` and `BASE.build(m, ("roof_4",))` with the colors of `harbor_walls_cream` |
| `face_3` | −1.5, −0.25, 0, 1.5, 0, 16 | 2,500 | like `face_4`, but 3 wide, with a **Sand** wall up to 12 (Cream trim, as `harbor_walls_sand`) and a **Clay** roof edge above it (as `harbor_walls`). It lies on a plain wall between an `upright` and an `end` |
| `face_end` | −0.5, −0.25, 0, 0.5, 0, 16 | 2,500 | the `end` of `harbor_walls_cream`, but thin: the same outline from the front and the same bands at the same heights |
| `face_corner` | −1, −0.25, 0, 0.015, 2, 16 | 2,500 | a light post around a plain outer corner of a neighbor. The corner is the line x = 0, y = 0, and the plain building lies at x < 0, y > 0 |

- `face_corner` has a front slab, x −1 to 0 and y −0.25 to 0, that looks like `face_upright` in Cream Light. Around the corner lies a skin of **exactly 0.015** thick, x 0 to 0.015, y 0 to 2, 16 high: its first stud (y 0 to 1) in Cream Light, the second (y 1 to 2) in Cream. The front slab goes on to x = 0.015, so there is no slit at the corner. Nothing past x = 0.015, because an opening ends there. The hidden back of the skin goes 0.05 into the plain building, because a loose skin of 0.015 is too thin for the checks. **Its top is at 15.98**, not 16, so it doesn't lie in one plane with the roof.
- `Show`s: `end`, `wall_8`, `end`, `face_3`, `upright` in Sand; the thin `face_end` beside a real `end` and `wall_8` in Cream; `face_corner` around a plain box of 16 high, from both sides.

## harbor_ground_nets

The origin lies in the middle of the **top**. The top is exactly at 0 and relief only goes down, at most 0.1. For all: `out=0`, `top=0.1`, exact left, right, front, back, top. All edges end in half a seam with the measurements of the neighbors (`HALF = 0.08`), so two pieces make one whole seam, also when one of them is turned.

| Piece | Box | At most | Where |
|---|---|---|---|
| `yard_a` | −5, −4.75, −0.5, 5, 4.75, 0 | 1,000 | the yard of Nets, 3 wide and 4 deep, and 4 behind each other in the street, also turned by 180° |
| `yard_b` | the same | 1,500 | 2 of the 12 in the yard: the one with fine lines like the traces of a circuit board |
| `border_19` | −9.5, −1, −0.5, 9.5, 1, 0 | 1,000 | along the west and east walls of the yard, +Y at the wall. Players walk over it through two openings |
| `gate_4` | −5, −2, −0.5, 5, 2, 0 | 1,000 | in the passage to the Quay, between two borders, and at the end of the street. Players walk along Y |
| `steps_a` | −6, −5, −0.5, 6, 5, 0 | 1,000 | Steps, 12 wide, walls at −X and +X. Players walk along Y. Two behind each other, the second turned by 180° |
| `steps_turn` | −6, −10, −0.5, 6, 10, 0 | 1,000 | both corners of the bend. As built: the northwest corner, with walls at −Y (north) and at +X (west) over the whole length, and at −X (east) only for y 1 to 10. Turned by 180° it is the southeast corner |
| `steps_6` | −6, −3, −0.5, 6, 3, 0 | 1,000 | the same, 6 long |

- `yard_*`, `border_19` and `gate_4` belong to `harbor_ground_sand`: the same colors, seams and stones, made with the same helpers (`recolored("harbor_ground", SEAM="Clay Dark", DEEP=0.07)`). Next to them lie `harbor_ground_sand_border_10` and `harbor_ground_border_corner`. `border_19` is `border_18` with a fitting length.
- `yard_a` has two or three large slabs of different sizes. Three lie beside each other and four behind each other, so it may not become a clear repeating pattern: no T-joint in the same place on both sides, and no line that runs on through all of them.
- `yard_b`: a few quiet lines with corners of 45° and small round pads in Stone, as `tile_b` of `harbor_ground` and `turn_b` of `harbor_ground_cream`.
- `steps_*` belong to `harbor_ground_cream`: tiles in Cream Dark with a border of Sand Dark 1 wide along both walls, as `turn_a`, with the same helpers and seams. **Steps is only a name of a place.** No row of equal strips across the path, nothing that looks like a stair, a ledge or a curb. So the slabs differ clearly in size, with joints along the path as well as across it.
- **No border runs across the path in the bend,** because it would look like a curb there. So `steps_turn` has its border of 1 wide along −Y, along +X, and along −X only from y 1 to 10. At −X from y −10 to 1, `steps_6` joins it, turned by 90°, and its two borders go on in the corners.
- No gutters and no gratings. Stone and never wood.
- `Show`s: the yard of 3 × 4 with borders and corners from above and from 4.5 high; the street of 4 × `yard_a`, `gate_4`, `border_10`; the whole of Steps from above and at eye height, as it lies in `nets_area.py`.

## nets_crane

One mesh, a kit with one item named `""`: box −8.25, −9.75, 0, 8.25, 9.75, 17, at most 6,000, `out=0`. It stands on a flat roof at height 16. **Its top ends between 14.4 and 16.9**, so 30.4 to 32.9 above the street. Everything stays inside the box, also the boom and the spool: west of it (+X) is the water.

- **A harbor crane that lifts a spool of cable as if it were a full fishing net.** Foot, mast with a cab, one long slanting boom, a hoist rope from the tip, a hook, and a large spool below it, with loose cable that hangs around and under it in wide loops like a net.
- **The boom runs diagonally: the mast stands in the southeast (−X, +Y), the tip points northwest (+X, −Y),** at about (0.6, −0.8). Then it shows its side to Nets and to the Quay. Along this diagonal there is room for about 20.
- **Read by its outline alone,** in black. Players stand far below and look up. A roof edge hides the lower part:

| From | Eye, seen from the origin | Hidden below about |
|---|---|---|
| Nets, southeast | (−37, 5, −11.5) | 3 at the mast, 7 at the tip |
| Nets, east | (−33, −20, −11.5) | 3 at the mast, 7 at the tip |
| The street | (−80, −6, −11.5) | 2 and 4 |
| The Quay, north | (2, −95, −11.5) | 5 and 6 |
| The Quay, middle | (4, −47, −11.5) | 9 at the tip, the foot of the mast isn't visible |
| Ferry, at the barrier | (−37, 11, −11.5) | 6 |

  So the spool and its net hang high, with their middle at 9 to 10, and nothing important happens below 6. Make black pictures from those points in your very first round, before any detail. **It may not look like a gallows, a cross, or a person,** which a mast with one arm and something hanging from it quickly does: give it a cab, a counterweight behind the mast, a boom that slants up, braces, and a spool that is clearly a spool from the side, with two round flanges and a thinner core.
- The spool hangs with its axis so that at least one of its flat sides or its core shows well both from the east (Nets) and from the north (the Quay).
- **It stands.** The foot is wide, flat at 0 and wholly inside the box. Nothing hangs loose: hook, rope, spool and cable touch each other. Nothing may look as if it moves.
- **The net** is a few thick cables (0.3 or thicker) that cross each other, not many thin ones. Seen from far away it must read as a net, not as noise.
- **Colors:** frame in Sage Dark or Teal Dark, choose what stands out best against a light blue sky and Clay roofs; metal in Stone and Gunmetal; flanges and core of the spool in Cream Light; cable in Clay Dark. **Not yellow, not orange, not red.** No glow.

## steps_clock

One mesh, a kit with one item named `""`: box −10.5, −4.3, 0, 10.5, 4.3, 17.5, at most 6,000, `out=0`. The origin is the middle of the passage at roof height, 16 above the street. **Its top ends between 15.2 and 17.4**, so 31.2 to 33.4 above the street.

- **An archway with a crooked clock,** across a passage of 12 wide between two roofs. The passage is x −6 to 6.
- **Two legs, each on its own roof:** one at x 6.05 to 10.5, one at x −10.5 to −6.05, flat at 0. **Everything below height 2.1 lies at |x| ≥ 6.05.** Between the legs, the lowest point of the arch is at 2.1 or higher. The check looks at each leg by itself.
- **The clock:** the clock of a circuit board is a quartz crystal. So the case is a chunky crystal can: a wide metal can with round ends and a flange around its foot, standing on two short thick pins on top of the arch, tilted 5 to 8°. The pins are clearly visible as two separate legs of the can.
- **A clock face on the south side (+Y) and on the north side (−Y),** as large as the case allows, at least 5 across, in Cream Light with thick hands in Ink and a few thick hour marks. Both sides show the same time, and hands that look like a clock: not a line, not a cross.
- **Read by its outline alone,** as an arch with a tilted clock on it. From straight ahead, a round face on a rectangular can has to say "clock" without color, so think about what the outline itself can tell: the round ends of the can, two pins, perhaps one small bell or knob. It may not look like a person, a head on shoulders or a robot.

| From | Eye, seen from the origin | Hidden below about |
|---|---|---|
| The bend, straight below | (0, 20, −11.5) and (−4, 23, −11.5) | nothing. You look up at 40 to 50°, so you see the underside too |
| The bend, west | (8, 20, −11.5) | 0 |
| Steps, long part | (22, 30, −11.5) | 8 |
| The square, in the line of the passage | (−2, −56, −11.5) | 0 |
| The square, beside it | (−18, −56, −11.5) and (36, −64, −11.5) | 3 |
| The square, close | (4, −30, −11.5) | 0 |

  Make black pictures from those points in your very first round, before any detail.
- **The windmill stays visible through the arch:** players in the bend look under it to the north. Nothing hangs into the passage.
- **Colors:** case in Mist and Stone, arch in Cream Dark or Clay (choose what stands out best from Clay roofs and Cream walls), face Cream Light, hands Ink. **No purple, no yellow, no red.** No glow.
- Everything is finished on all sides, also the underside of the arch.

## nets_cover

A kit with one item named `""`: box −4, −4, 0, 4, 4, 8, at most 5,000, dents front, back, left, right; `top=0.25`.

- **Large cable spools, packed and strapped together into one solid block.** The only cover in the whole area. It stands free in the middle of the yard, and players look around **all four** vertical edges.
- **All four edges are straight and vertical from the street to the top, and closed:** a heavy metal frame with corner posts that fill the corners of the box. Corners cut at most 0.25, nothing sticks out past the box there by more than 0.1. Every post is at least 0.5 wide, and the same from the street to the top.
- **Nobody sees through, over or under it.** No slit deeper than 0.5 anywhere. Between round flanges and the frame lie solid panels.
- Two or three spools: for example two large ones that lie on their side with their round flanges to −Y and +Y, one on top of the other two, or one large and one flat. All four sides are finished and differ enough to know which side you are on, but every side says "cable spool": round flanges with a hub, or wound cable in thick ribs.
- **From 3 to 6 studs** calm, light and flat on all four sides, because agents are dark and their heads appear there. So large light planes there, and the cable in few thick ribs with small steps in color.
- The top is flat at 8, with nothing to stand higher on.
- **Colors:** mostly Cream Light and Mist Light, cable in Teal and Sage in small parts, frame in Mist or Stone. It has to stand out from Sand walls and a Sand Dark floor. **Metal and not wood.**

## nets_details

| Piece | Box | At most | What and how |
|---|---|---|---|
| `prize_plug` | −2, −0.9, 0, 2, 0, 3.6 | 500 | **the joke:** a network plug (the clear click plug at the end of a network cable) mounted on a board like a prize fish |

- Without collision, `out=0`. The wall is y = 0. It hangs with its underside 9.2 above the street, on a Sand wall, seen from 15 to 45 studs away, from below, often in the sun.
- **The board** has the outline of a trophy board: a wide shield or an oval with a cut edge, thick, in Clay Dark or Hair Light Brown Dark with a lighter rim. A small blank name plate below, no text.
- **The plug lies along the board like a fish,** seen from its side: a chunky block with its row of contacts at the "mouth", the click tab as the fin on its back, and the cable behind it that bends up and splits into two halves with clean ends, like a tail fin. One round Ink dot may be its eye. Plug in Mist Light, contacts in Hair Blonde Dark, cable in Teal.
- Recognizable as a plug **and** as a mounted fish within a second. Few large shapes.

## nets_rest

The plain blocks behind and below the finished walls, straight from the plan. Made by the Blender session itself.