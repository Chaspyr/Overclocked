# Map design

**Status:** first version, 2026-12-24. The project owner approved the first map that was made with it. The numbers are starting values, to correct after playtests.

This document says what our maps are for and how a layout is decided. How maps look is in [art-direction.md](art-direction.md). The first map is planned in [maps/boardwalk.md](maps/boardwalk.md).

## The philosophy in one line

**A map is a set of choices with a clock on it.**

Aim decides a fight, but the map decides which fights happen. Every route costs time, gives something and risks something. Players should lose a round and know which choice lost it.

## Six principles

When two conflict, the higher one wins.

1. **Readable.** You know where you are, where enemies can come from and what bullets go through.
2. **Time before shape.** We decide how many seconds everything takes first, and draw walls second.
3. **Every angle has an answer.** Each place a defender can hold can be smoked, flashed, flanked or out-aimed. No spot is safe from everything.
4. **Both teams get something for free.** Defenders get their sites, attackers get their approach. The space between is what the round is about.
5. **Every weapon has a home.** Each map has long, medium and short fights, so a cheap SMG round is a plan and not a punishment.
6. **One idea per map.** A map has one thing you can explain in a sentence and find nowhere else in the game. Everything else is familiar.

## How a layout is decided

Each step ends in something that can be checked. A map only moves on when it passes.

| Step | What is decided | Who | Done when |
|---|---|---|---|
| 1. Idea | The one sentence, the setting and the landmarks | Main session, owner approves | It fits principle 6 and the art direction |
| 2. Clock | Seconds between start, sites and middle | Main session | It fits the table "Time" |
| 3. Plan | A drawing to scale, as data | Main session | `check_layout.py` finds no broken rule |
| 4. Blocks | The whole map in plain blocks, playable | Blender session builds, main session tests | It passes the playtest below |
| 5. Style piece | One area fully finished | Blender session, owner approves | The checklist below passes |
| 6. Finish | The other areas, one at a time | Blender session | The checklist passes and the map runs well |

Walls only move in steps 3 and 4. Moving a wall costs minutes there, and days after step 5.

**Exception for Boardwalk:** the project owner approved starting step 5 with the Bakery before step 4 has passed. The owner then did a simple playtest on 2026-12-24 and approved the layout, so step 6 can start. The numbers in the playtest list below, such as the share of rounds attackers win, were not measured.

### Time

Times are for running with a rifle, 16 studs per second. The barriers are walls that hold both teams during the buy phase.

| What | Seconds | Why |
|---|---|---|
| Attackers, from their barrier to a site entrance | 7 to 11 | Long enough to make a plan, short enough to change it in a 100 s round |
| Defenders, from their start to a site | At most 7 | They are ready before the barriers open |
| Defenders, from one site to the other | 10 to 14 | About as long as attackers need to reach a site, so guessing wrong hurts but doesn't lose the round |
| Attackers, from one site entrance around to the other | 13 to 18 | Longer than the defenders need, so a fake must be believable |
| Both teams, to the middle | Within 1.5 of each other | Nobody owns the middle for free |
| From the bomb to outside its blast | At most 4 | The blast reaches 40 studs, and leaving late should still be possible |

### Openings and sight lines

| Rule | Value | Why |
|---|---|---|
| Ways into a site for attackers | 2 | Fewer is a wall, more can't be defended by two players |
| Width of an opening between areas | 10 to 14 studs | One Vapor smoke is 20 wide and closes it, and a Dash of about 18 studs crosses it |
| Longest sight line on a map | At most 130 studs | Beyond that only the Sniper matters |
| Lines over 120 studs into a site | At most 1 | It is the Sniper's home, and avoidable by another route |
| Share of a site seen from one entrance | At most 70% | Entering means checking corners one by one |
| Spots that watch every entrance of a site | At most 45% | Holding a site alone has to be hard |
| Plant spots hidden from all entrances | 15 to 35% | A safe plant exists, but is easy to guess |
| Running without a corner or cover, once past the barriers and into contested ground | At most 2 s | A retreat must always be possible |
| Into the enemy's start, or from site to site | Never | Nobody dies before making a choice |

**Weapon homes.** This is how far away the first shot, fired standing still, always lands inside a head:

| Weapon | Distance | Home on a map |
|---|---|---|
| Shotgun | Never all pellets | Up to 25: corners, drains, doorways |
| MP5 | 76 studs | Up to 40: corners, drains, inside a site |
| LMG | 86 studs | 20 to 60: holding an opening |
| Pistol | 115 studs | Up to 50 |
| Desert Eagle | 137 studs | Up to 70 |
| M4 | 172 studs | 30 to 80 |
| AK47 | 229 studs | 40 to 120 |
| Sniper | Everywhere | 80 and more |

### Height

- Levels differ by **4 studs**: an edge you can jump up to, and which hides a crouching player exactly like low cover.
- A jump reaches **4.5 studs**, and a jump with a Dash 5.9. Roblox then helps a character over an edge that is up to about 2 studs higher. Nothing meant to be out of reach may be closer than 8 studs above something you can stand on. Cover of 8 studs or higher gets an invisible wall on top that stops only players, so this rule is mostly for edges and ledges.
- Being higher gives a better view, but always from a place that can be seen from two sides.
- Nobody plays above or below someone else on our first map. That keeps the minimap, callouts and sounds simple.

### Agents

- **Every site must work without a specific agent.** Smoke and Dash make entering easier, but never are the only way.
- Haze can close one opening per Vapor. A site has two, so both charges are needed to close it completely.
- Blackout is 120 studs long, about half a map. Whether one can close a whole site is tested in the block version.
- Strobe needs corners to throw it around, so no entrance is a straight corridor onto the plant area.

## Connection with the art direction

The layout says where players go. The art makes them see it without thinking.

| The layout needs | The art gives |
|---|---|
| Players know where they are | One landmark and one main wall color per area. Landmarks rise above the roofs, so they work as a compass |
| Players know which side they are on | Site A leans warm, site B leans cool |
| Openings are found quickly | A light frame around every opening, and floors a step darker than walls |
| Enemies stand out where they appear | Calm walls between 3 and 6 studs high at the end of every sight line. Detail goes to roofs, edges and the ground |
| Cover can be trusted | Heavy things stop bullets. Wood and thin sheet metal let them through |
| Nothing distracts in a fight | Jokes and small stories are placed away from openings, plant spots and long lines, and don't move |
| Cover has a reason to be there | Every block in the plan becomes something that belongs in the area, such as an oven or a freezer |
| The edge of the map makes sense | Water, roofs and closed shops, never an invisible wall in an open street |

**Shape follows play:** the art may change what a block is, but not its size by more than 0.25 studs, and never whether you can see over it. What must change goes back to step 3.

**Color budget:** about 80% of what you see is soft environment color. If an agent in front of a wall doesn't stand out in a preview, the wall changes and not the agent.

## Playtest of the block version

Ten players is ideal. With fewer, the measurements below still work one by one.

- [ ] Real running times are within 0.5 s of the plan.
- [ ] Nobody gets stuck, and nobody gets outside the map or on top of a building.
- [ ] After ten minutes, new players can name every area.
- [ ] Attackers win between 40 and 60% of the rounds, over at least 40 rounds.
- [ ] Both sites get at least 35% of the plants.
- [ ] The middle is contested in at least half of the rounds.
- [ ] No single spot gives more than 10% of all eliminations.

A map that fails goes back to the plan. The first map also tests this document: when a map is fun but breaks a rule, the rule is wrong.

## Checklist for a finished area

- [ ] The landmark can be recognized from every entrance of the area.
- [ ] Surge and Haze stand out in front of every wall that ends a sight line.
- [ ] Every opening can be found in a black-and-white picture.
- [ ] Nothing has a reserved color, or the size and shape of a player.
- [ ] Collision is made of simple boxes that match the plan.
- [ ] One small joke, and it is not in a place where people fight.
- [ ] It runs smoothly on the slowest computer we test with. Roblox gives 1,000 draw calls and 1,000,000 triangles in view as an example of such a limit.

## The measuring tool

`Docs/maps/check_layout.py` reads the plan of a map and measures times, widths and sight lines. It also makes the drawing, so the drawing and the numbers always match. How to run it is at the top of the file.

It measures the plan, not the game. It knows nothing about abilities or sound, always walks around low cover, and treats every building as too high to see over. It doesn't measure cover along a route or the reach of Blackout. Those are checked by hand.

## What this is based on

Our own running speeds, weapons and abilities give the numbers. Public writing about tactical maps gave the direction, read as search summaries and not in full. Our layouts are our own.

- [Dignitas](https://dignitas.gg/articles/what-makes-a-map-ct-sided-the-factors-that-define-map-design): rotation times, angles and choke points decide which side a map favors.
- [Valve's developer wiki](https://developer.valvesoftware.com/wiki/How_to_Develop_a_Map_That_Works): start on paper and in simple shapes, and test before adding detail.
- [Roblox on designing for performance](https://create.roblox.com/docs/en-us/performance-optimization/design): reuse of parts and the limits above.
