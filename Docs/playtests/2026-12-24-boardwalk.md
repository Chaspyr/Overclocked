# Playtest of Boardwalk, 2026-12-24

**Status:** problems 1 to 5 were fixed and tested again on the same day, see [Second test](#second-test-after-the-fixes). For problem 6, enemies now have a red outline and high cover is lighter. The list below describes the game as it was before the fixes.

Played in Overclocked DEV with four test players, later seven, on one computer. Scripts pressed the real controls, so running, jumping, shooting and abilities went through the same path as for a person. Bots aim perfectly and don't make plans, so this says nothing about balance or fun.

## Problems, worst first

### 1. Players climb each other, over walls and barriers (must fix)

- Walking into another player lifts you onto their head, without jumping. Two players who keep running into each other rise like on a ladder: seen up to 45 studs, while buildings are 16 high and barriers 20.
- **Abuse:** during the buy phase, an attacker got over the Steps barrier with the bomb, in the third try. The buy phase had more than a minute left.
- It happened in about half of the tries when two players ran straight at each other, both with teammates and with enemies. It did not happen in a normal rush of two players to B.
- **Cause:** Roblox characters climb anything that looks like a ladder to them, including other characters. The server logged the state `Climbing`.
- **Proposed fix:** turn climbing off for all characters, then repeat this test.

### 2. Cover that should be out of reach can be climbed (must fix)

- The design counted on a jump with a Dash reaching 5.9 studs. Roblox also lifts a character over an edge that is up to about 2 studs higher than its feet.
- **The 14-high blocks inside both sites** can be reached with one Dash from the 8-high cover next to them: the oven and flour silo at A, the ice machine at B. At B nobody has to help: cool boxes, shelf, Dash.
- **8-high cover** can sometimes be reached from the ground with a Dash, depending on the timing. Standing on a teammate's head also works.
- A bomb dropped on top of the ice machine stays there. A teammate standing next to it can't pick it up.
- **Proposed fix:** an invisible wall for players on top of cover that is 8 or higher, the same as above the buildings.

### 3. Invisible walls stop bullets and Strobes (should fix)

- A Strobe thrown over the Ferry railing bounced back from thin air, and shots stop there too. The walls above the roofs have the same setting, so a Strobe can't be thrown over a building either.
- They were meant to stop only players. In Roblox, the setting that lets shots through does nothing on a part that stops players.
- **Proposed fix:** let shots, Strobes and dropped items ignore these walls.

### 4. Both teams start looking at a teammate's back (should fix)

The start line runs in the direction players look, so a teammate fills the middle of the screen. This came with the new start directions. **Proposed fix:** turn the lines, so players stand next to each other.

### 5. The new light makes most walls grey (should fix)

- The sun stands exactly in the east. Of the four sides a wall can have, only the east side gets direct sun. Both teams mostly look at north and south sides, so the color of an area is hard to see. That color is how players should know where they are.
- **Proposed fix:** turn the sun about 30 to 45 degrees toward the south-east or north-east, and compare both starts again for glare.

### 6. Enemies are hard to see and to recognize (should fix)

- Cover is dark grey, and so are the clothes of Surge and part of Haze. In the Alley, at 70 studs, a dark figure stands in front of dark cover.
- Two players with the same agent look the same in both teams. Nothing shows who is an enemy.
- **Proposed fix:** lighter cover, and an outline for enemies. The outline is a design choice for the project owner.

### 7. Very slow connections miss (keep in mind)

| Ping | Shots that hit a player running sideways, 48 studs away |
|---|---|
| About 160 ms | 15 of 15 |
| About 225 ms | 15 of 15 |
| About 325 ms | 5 of 15 |

The server looks back at most 0.4 seconds, on purpose: more would let slow players hit people who are already behind a wall. Running and jumping stayed smooth at all three.

### 8. The teams may meet very early (watch in a real playtest)

Calculated, not played: if both teams run straight ahead, they can see each other after 2.5 seconds in the east, 2.7 in the middle and 3.0 in the west. That leaves little time to use abilities first.

## What works

- **Edges of the map:** 116 random runs with jumps and Dashes from all over the map. Nobody got out or got stuck.
- **Barriers:** all eight hold when one player pushes and jumps against them, at three places each. Nobody can see an enemy during the buy phase, checked over 137,789 lines of sight.
- **Bomb:** planted at A and B, also on top of low cover. A defuse that was interrupted halfway continued from the saved point. The blast eliminated everyone within 40 studs.
- **Money, score and the side swap** in round 7 were right. The score before the swap was set by the test.
- **Smoke:** one Vapor closes the Quay entrance completely. Coolant and Blackout work on the map. Strobe blinds only players with a clear view of it, including the thrower.
- **Shots** on a standing and a moving target with the normal test delay: 15 of 15 each.
- **Weapon drops** at the railing stay on the map.
- **Speed:** about 26 draw calls and 37,000 triangles in view. No script errors.

## Second test, after the fixes

Four test players, the same way of testing.

| Problem | Fix | Result |
|---|---|---|
| 1. Climbing each other | Climbing is turned off | 10 times two players ran into each other: nobody rose more than 0.2 studs. 8 tries to cross the barrier: none got over |
| 2. High cover | Invisible walls for players above cover of 8 or higher | 36 aimed jumps, most with a Dash: nobody got on top |
| 3. Walls stopping shots | The walls touch only players | Strobes flew over the railing and over a building. Players still can't cross |
| 4. Start view | Slanted start lines, looking at an exit | The middle of the screen is free for both teams |
| 5. Grey walls | Sun in the south-east | Walls that attackers look at are lit now. Walls that face north and west are still in the shade |

- **Again:** 116 random runs. Nobody got out, got stuck or stood on high cover.
- **Again:** a round with a barrier, a plant at B and a defuse. Three shots at a player all hit. No script errors.
- **Also changed:** a weapon dropped toward the water lands at the player's feet, because it would now fall into the sea. The barriers go up to 60 studs, so a stack of teammates can't get over.
- **Still possible:** standing on a teammate's head, as in other tactical shooters. Players who jump on each other reached 11 studs.
- **Not repeated:** slow connections and seven players. The five-player start lines were checked by measuring, with four players in the game.

- **Problem 6, added later that day:** high cover is light cream and the two pipe valves light teal. Dark agents stand out in front of it. At the East Drain entrance to site B, the freezer row and the frame beside it have the same color, and in the shade their edges are hard to tell apart.

## Not tested

- Ten players. Seven left 4.7 GB of memory free on this computer, so the test stopped there.
- Balance, finding your way and fun. Those need people.
- A whole match played without help from the test.

Studio gives every test player 50 ms of delay in both directions. Earlier results that say "without added lag" had this delay too.
