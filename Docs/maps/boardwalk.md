# Boardwalk

**Status:** the project owner approved the theme and the layout on 2026-12-24. The block version is in Overclocked DEV and can be played. A [playtest with bots](../playtests/2026-12-24-boardwalk.md) found problems. The serious ones are solved. After a simple playtest on 2026-12-24, the owner is happy with the layout, so the walls stay where they are. All areas are finished and in the game since 2026-12-25. Only the water is still a plain block. It follows [map-design.md](../map-design.md) and [art-direction.md](../art-direction.md).

![Layout](boardwalk.png)

The plan itself is `boardwalk.json`. The drawing and every measurement below come from it, using `check_layout.py`.

## The idea

**Whoever holds the middle can reach either site, but only through the lowest ground.**

The middle is a drained cooling basin, 4 studs below the street. From there it takes about 6 seconds to either site, while going around takes attackers 14. But everyone on the rim looks down on you.

The two drains also cut the rim in half. Attackers reach the southern half first and defenders the northern half, so both can look, and the first to jump in takes the risk. The basin's edge is exactly as high as low cover: stand next to it to look over it, crouch to disappear.

The name has two meanings: a wooden seaside promenade, and a circuit board you can walk on.

## The place

A sunny harbor town built on the edge of a giant circuit board. It used to cool itself with seawater. The basin is dry now, and everyone found their own way to deal with the heat: the baker bakes on it, and the ice seller fights it.

That gives the two sites their character. **Bakery is warm** and open. **Cold Hall is cool** and tight.

| Area | Main wall color | Landmark | What happens there |
|---|---|---|---|
| **Ferry** | Mist | A ferry shaped like a USB plug, docked in its port | Attackers start |
| **Nets** | Sand | A crane lifting a spool of cable like a fishing net | Attackers choose between Quay and the middle |
| **Quay** | Sand | A lighthouse made of a giant plug | The one long line, 126 studs. Home of the Sniper |
| **Bakery (A)** | Clay | A chimney shaped like a heat sink, on an oven in the middle | Open site with medium fights |
| **Steps** | Cream | An archway with a crooked clock | A short bend that hides attackers going to the middle |
| **Basin** | Cream | The fan windmill, which already exists | The contested middle |
| **Laundry** | Sage | Ribbon cables with washing, high between the roofs | Attackers choose between the Alley and the middle |
| **Alley** | Sage | A stack of round washing machine doors | Two corners, for short fights |
| **Cold Hall (B)** | Teal | A giant ice cream cone on the ice machine | Tight site with short fights. Home of the MP5 and the Shotgun |
| **Post Office** | Mist | A tower of parcels with an antenna | Defenders start |

- **Water** uses the darker Teal, never blue, because blue means ally and a slowing field.
- **Landmarks** are 25 to 35 studs high and stand above roofs of 12 to 20 studs. The heat sink, windmill and ice cream cone are visible from most of the map.
- **Both drains look the same in the plan.** The west one has Clay trim and flour dust in clean shapes, the east one Teal trim and frosted pipes, so players always know which one they are in.
- **The windmill stands still** during rounds, following the rule that nothing playful moves in a fight.
- **Cold Hall has no closed roof.** Beams with open sky keep it as bright as the rest, and leave room to throw a Strobe.

Small jokes, one per area and away from fights: a seagull with headphones on a Quay lamp post, a bread shaped like a computer mouse in the shop window, a snowman with a fan at Cold Hall. At the Basin, a swimming ring on a hook next to the empty pool. They stay far below human size.

## Measured against the rules

| Rule | Wanted | Boardwalk |
|---|---|---|
| Attackers, barrier to a site entrance | 7 to 11 s | Quay 7.6, West Drain 10.5, Alley 8.4, East Drain 11.0. Walked in the game: 7.7, 10.7, 8.3 and 11.5 |
| Defenders, start to a site | At most 7 s | A 6.5, B 6.2 |
| Defenders, site to site | 10 to 14 s | 11.9 |
| Attackers, one entrance around to the other | 13 to 18 s | 14.3 |
| Both teams to the middle | Within 1.5 s | Attackers 5.4, defenders 4.3 |
| Bomb to outside its blast | At most 4 s | 2.5 for both |
| Openings between areas | 10 to 14 studs | 10 to 14 |
| Longest sight line | At most 130 studs | 126, along the Quay |
| Lines over 120 studs into a site | At most 1 | 1, the same line |
| Site seen from one entrance | At most 70% | A 67 and 58%, B 65 and 54% |
| Spots that watch every entrance | At most 45% | A 44%, B 44% |
| Hidden plant spots | 15 to 35% | A 30%, B 30% |
| Running without a corner or cover | At most 2 s | 2.0 at most, in the drains (measured by hand) |
| Seeing the enemy's start, or the other site | Never | Never |

The playable part is 228 × 212 studs, with about 23,000 square studs of floor.

**Closest to the limit:** the East Drain is the slowest way in, and took 11.5 seconds in the game. Both sites are nearly too easy to watch from one spot, and the drains have the longest run without cover. The owner's playtest gave no reason to change them. Look there first if a site turns out too easy or too hard.

## How rounds could go

- **Fast at A:** run the Quay behind a Strobe, before the second defender has rotated.
- **Split B:** two through the East Drain, three through the Alley, entering together after about 10 seconds.
- **Fake:** make noise at Nets, then go through the basin to B.
- **Defenders push:** take the southern rim early and catch attackers at Steps. If it fails, a site stands open.
- **Cheap round:** MP5, Shotgun and Pistol fight at close range in Cold Hall, the Alley and the drains.
- **Two orbs,** at the Quay and in the Alley, reward leaving a safe place. Defenders reach them 1 to 2 seconds earlier but stand far from their site.

## What has to be made

### 1. Block version (done)

One request to the Blender session: the whole map in plain blocks, in the flat colors of the areas, with simple collision boxes. No detail. It uses the exact sizes from `boardwalk.json`.

The main session then added:

- Barriers for the buy phase.
- Real start positions, bomb sites and plant areas.
- A border that nobody can leave.

The orbs work since 2026-12-25, see [orbs.md](../orbs.md).

### 2. Style piece

**Bakery first.** It has the most open walls, the strongest shape and the warm side of the palette, so it shows whether the style works at full size. The existing crate gets used here, and the doorway wall is the example for the style of the walls.

**Requested on 2026-12-24,** before the playtest with real players. The project owner chose this. If walls move after the playtest, parts of the Bakery have to be made again. The other areas waited for the playtest, which the owner did on the same day. The request is `Blender/requests/007-bakery.md`. 

**In Overclocked DEV since 2026-12-24.** It replaces the plain blocks of the Bakery. The sizes, the cover and the collision are the same as before.

### 3. Building set

Made once and used everywhere, which keeps the map fast:

| Set | Pieces |
|---|---|
| Walls, 12 high | 16, 8 and 4 wide, inner and outer corner, a finished end |
| Openings | Frames of 10, 12 and 14 wide |
| Roofs | Heat sink ridge, flat edge, corner |
| Ground | Street tile, curb, 4-stud basin edge with corner, ramp of 8 long, grating for the drains |
| Edge of the map | Quay wall with railing, closed shop front, water |
| Street details | Lamp post, cable bundle, vent, pipe, plant box, sign |

### 4. Areas

Finished one at a time: Basin, Cold Hall, Quay, Nets with Steps, Laundry with Alley, then both starts. Each area is its landmark, its cover and its small details.

**The Basin was requested on 2026-12-24,** together with the square around it and both drains, up to the doors of the two sites. The request is `Blender/requests/009-basin.md`. It is in Overclocked DEV since the same day. The sizes and the collision are the same as before. The roof edges are Clay on the west side and Teal on the east side, so players know which drain they are in.

**The Cold Hall was requested on 2026-12-24.** The request is `Blender/requests/010-cold-hall.md`. It is in Overclocked DEV since the same day. The sizes and the collision are the same as before. It has a few slender beams high above the hall. The pink cherry on the ice cream cone is gone, because it came too close to enemy red.

**The Quay was requested on 2026-12-24.** The request is `Blender/requests/011-quay.md`. It is in Overclocked DEV since the same day. The sizes and the collision are the same as before. The walls and the floor stay extra calm, because of the long line of sight. The lighthouse loses its red bands, because red belongs to the enemy. The floor is stone and not wood, because steps sound like stone.

**Nets and Steps are finished and in the game since 2026-12-25.** They are one area. The request is `Blender/requests/012-nets-steps.md` and the result is in `Blender/models/nets_area/`. The crane isn't yellow and the clock isn't purple as in the block version, because yellow can be the enemy outline and purple belongs to Haze.

**Laundry and the Alley are finished and in the game since 2026-12-25.** They are one area. The request is `Blender/requests/013-laundry-alley.md` and the result is in `Blender/models/laundry_area/`. The washing has no pink, red or purple as in the block version, because red belongs to the enemy and purple to Haze. Nothing on the floor may look like water, foam or ice, because of Haze's Coolant.

**Ferry and the Post Office are finished and in the game since 2026-12-25,** as the last two areas. The request is `Blender/requests/014-ferry-post-office.md`. Their roof edges show the way: Clay toward A, Teal toward B and Cream in the middle. The result is in `Blender/models/ferry_area/` and `Blender/models/post_area/`. Only the water is left of the plain blocks.

The crate, doorway wall and fan windmill already exist and can be used as they are. The windmill stands on the basin floor, so its blades still turn at least 10 studs above the street if we ever let them move.

## Open decisions

1. **Buy phase:** the game now lets defenders walk to both sites while buying, and attackers up to their three barriers. The other choice is that both teams stay at their start. The layout also works that way: defenders reach an entrance at least 4 seconds before attackers.
2. **Name:** Boardwalk is a working name. Whether other games already use it for a map has not been checked.
