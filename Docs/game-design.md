# Game design

**Status:** first draft, 2026-12-23. Only the items under "Decided" are confirmed by the project owner. Everything else is a proposal, and every number is a starting value to tune in playtests.

## Decided

- Tactical 5v5 shooter on Roblox, inspired by Valorant and Counter-Strike 2.
- Players pick agents with unique abilities.
- Matches are first to 7 rounds.
- The art style is highly detailed low poly, a little cartoony and playful. See [art-direction.md](art-direction.md).
- Base weapons look plain and dark. Skins stand out more, depending on their tier. The tiers will be documented later.
- The game uses the eight baseline guns the owner chose on 2026-12-24. They have iron sights, which replaces the earlier rule that only the sniper has a sight. A holographic sight when scoping is still planned.

## Core idea

Two teams of five play short rounds with one life each. Attackers try to plant and detonate a bomb, and defenders try to stop them. Good aim and positioning win fights. Abilities create openings, information and cover, but rarely kill on their own.

Agents, names, maps and art are original. The two reference games inspire the rules, not the content.

## Match and rounds

| Setting | Value |
|---|---|
| Teams | 5 attackers, 5 defenders |
| Rounds to win | 7, sides swap after 6 |
| Overtime | At 6–6, win by two, swapping sides each round |
| Buy phase | 30 s, or 45 s in the first round of each half |
| Round time | 100 s |
| Bomb plant | 4 s |
| Bomb timer | 45 s |
| Defuse | 7 s, with progress saved at the halfway point |
| Round end | 5 s |

**Attackers win** if the bomb detonates or all defenders are eliminated.
**Defenders win** if they defuse the bomb, if time runs out with no plant, or if they eliminate all attackers before a plant. After a plant they still have to defuse.

Eliminated players spectate their own team until the next round. A match starts only when all players have finished loading.

- During the buy phase, players can walk up to the barriers of their team. Nobody can shoot or use abilities.
- Teammates can't damage each other, and bullets pass through them.
- If both teams are eliminated at the same moment, the defenders win the round.
- If a whole team leaves, the other team wins the match.
- The bomb goes to a random attacker each round. The blast eliminates everyone within 40 studs, on both teams.
- Everyone sees where the bomb is planted and how long is left. Only attackers see where it was dropped.

## Economy

| Event | Credits |
|---|---|
| Start of each half | 800 |
| Round win | 3,000 |
| Round loss, 1st / 2nd / 3rd or more in a row | 1,900 / 2,400 / 2,900 |
| Elimination | 200 |
| Bomb plant | 300 to each attacker |
| Maximum held | 9,000 |

- Survivors keep their weapon and remaining shield. Eliminated players lose both, and their primary weapon drops, or a bought sidearm if they have no primary.
- Loss streaks and credits reset at halftime.
- In overtime, everyone starts each round with 5,000 credits and no equipment from the round before.
- Players can buy a weapon and drop it for a teammate. Buying for a teammate from the menu is not built yet.
- A purchase can be refunded during the buy phase, unless the weapon was dropped or replaced.

A full buy is a rifle (2,900), a heavy shield (1,000) and ability charges (400): **4,300**. A team that spends everything in round 1, loses it and then saves can afford exactly that in round 3 (1,900 + 2,400).

## Health and shields

Everyone has 100 health. Shields absorb all damage until they run out.

| Shield | Cost | Total to take down |
|---|---|---|
| None | 0 | 100 |
| Light, 25 | 400 | 125 |
| Heavy, 50 | 1,000 | 150 |

## Weapons

Eight guns and a bayonet. The owner chose the guns on 2026-12-24. Their roles, prices and values are first proposals.

| Weapon | Role | Cost | Head | Body | Leg | Shots/s | Magazine |
|---|---|---|---|---|---|---|---|
| Bayonet | Melee | Free | – | 50 | – | 2 | – |
| Pistol | Starting pistol | Free | 78 | 26 | 22 | 6.5 | 12 |
| Desert Eagle | Heavy pistol | 800 | 155 | 55 | 46 | 4 | 7 |
| Shotgun | Pump action, close range | 1,200 | 9 × 26 | 9 × 17 | 9 × 14 | 1.1 | 6 |
| MP5 | SMG | 1,600 | 65 | 26 | 22 | 13 | 30 |
| AK47 | Precise rifle | 2,900 | 160 | 40 | 34 | 9.75 | 30 |
| M4 | Silenced rifle, easy to control | 2,900 | 140 | 35 | 30 | 11 | 25 |
| LMG | Machine gun, heavy and slow | 3,200 | 105 | 32 | 27 | 10.5 | 75 |
| Sniper | Bolt action with a scope | 4,700 | 255 | 150 | 120 | 0.7 | 5 |

Against a heavy shield (150):

- **AK47** kills with one headshot or four body shots.
- **M4** needs two headshots or five body shots, but is easier to control. It still kills a light shield with one headshot.
- **LMG** needs two headshots or five body shots. It fires for seven seconds without reloading, but takes 1.2 seconds to draw and 4.5 seconds to reload.
- **Shotgun** kills with one shot at the body up to about 15 studs, and usually needs two or more beyond 22 studs.
- **Sniper** kills with one body shot.

**Gunplay rules**

- The Sniper has a scope. Without it, its shots are inaccurate.
- **The M4 is silenced:** enemies don't see its bullet lines, so they can't tell where a shot came from. Teammates do see them. Its shots are quiet too: they are heard up to 60 studs, and those of the other guns across the whole map. See [movement-and-gun-sounds.md](movement-and-gun-sounds.md).
- **The Shotgun** fires nine pellets, and each does its own damage. Up to 22 studs they do full damage, falling to 30% at 60 studs. It loads one shell every 0.55 seconds, and firing interrupts that.
- The bayonet does 50 damage wherever it hits.
- Weapons can be dropped and picked up, and keep the ammo in their magazine. The Pistol and the bayonet can't be dropped.
- Hits are instant, with no bullet travel time.
- The first shot is accurate when standing still. Moving, jumping and landing make shots inaccurate.
- Each automatic weapon has a learnable recoil pattern with a small random spread.
- Rifles can fire through thin materials for reduced damage.

## Movement

First person only.

| State | Studs/s | Footsteps heard |
|---|---|---|
| Run, bayonet or pistol | 18 | Yes |
| Run, SMG, shotgun or rifle | 16 | Yes |
| Run, sniper or machine gun | 14 | Yes |
| Walk | 9 | No |
| Crouch | 6 | No |

There is no sprint. Being hit slows a player briefly, and landing from a height is heard.

Running and landing are heard up to 65 studs. See [movement-and-gun-sounds.md](movement-and-gun-sounds.md).

## Agents

Each agent has a role and three abilities:

| Slot | How it is earned |
|---|---|
| **Signature** | Free every round |
| **Basic** | Bought with credits, up to two charges at 200 each |
| **Overclock** | The ultimate, charged with points over several rounds |

Overclock points: one each for an elimination, being eliminated, a plant, a defuse, or capturing one of two orbs on the map. An Overclock costs 6 to 8 points.

Three abilities keep each agent quick to learn and cheaper to build and balance than a larger kit.

### Roles

- **Duelist:** takes the first fight and opens a site.
- **Controller:** blocks sight lines and divides the map.
- **Initiator:** gathers information and disrupts defenders.
- **Sentinel:** holds ground and watches flanks.

### First four concepts

All eight agents are built since 2026-12-26, with their own objects and sounds. The owner approved the six new agents on 2026-12-25. All eight are compared in [agents.md](agents.md).

| Agent | Role | Signature | Basic | Overclock |
|---|---|---|---|---|
| **Surge** | Duelist | **Dash:** a quick burst in the movement direction. One charge, regained after two eliminations | **Strobe:** a thrown flash that blinds anyone looking at it | **Redline:** faster movement and reloads for 10 s, extended by 3 s per elimination |
| **Haze** | Controller | **Vapor:** two smoke spheres placed at range, lasting 15 s | **Coolant:** a ground field that slows everyone in it | **Blackout:** a long, straight void wall across part of the map, for 20 s. Decided by the project owner on 2026-12-24 |
| **Ping** | Initiator | **Pulse:** a thrown scanner that reveals enemies in its line of sight once | **Jolt:** a charge that shakes and slows enemies nearby | **Packet Loss:** a wide wave that disables enemy abilities for 8 s |
| **Patch** | Sentinel | **Tripwire:** a sensor that marks and slows whoever crosses it | **Barrier:** a breakable wall | **Firewall:** a screen that stops bullets but not players for 10 s |

### Selection

- Players choose during warmup, and the choice is final once the match starts.
- Each agent can be in a team once. The other team can have the same one. Built on 2026-12-26.
- Whoever chooses first keeps the agent. The menu shows who has it.
- Everyone gets a free agent when they join. Until they choose, a teammate can still choose that one, and they get another.
- There are eight agents, two per role.

### Ability rules

- Every ability has a clear sound and visual cue, and a way to counter it. The sounds are described in [ability-sounds.md](ability-sounds.md).
- **Abilities that are thrown, placed or change the map have a confirmation phase.** The project owner decided this on 2026-12-25. It counts for Strobe, Vapor, Coolant and Blackout now, and for every later ability of that kind.
  - The ability key takes the ability in hand. The gun is away, so the player can't shoot.
  - A projection shows where the ability will be thrown, or how it will look when it is placed. All projections are aqua (`#00FFFF`) and 50% transparent. Only the player who holds the ability sees it.
  - The fire button confirms. Pressing the same ability key again cancels, without losing the charge. After both, the player holds the last weapon again.
- Abilities that only change the player, such as Dash, Redline and Refresh, still work at once.
- Abilities do little or no damage.
- A flash, smoke, void wall or slowing field affects teammates too, and the player who used it.
- Smoke and void walls stop sight, but not bullets or players.
- Survivors keep unused basic charges for the next round, except at halftime and in overtime.

## Maps

- Two bomb sites, a contested middle, and at least two ways into each site.
- Attackers reach a site about as fast as defenders can rotate to it.
- One map for the first playable, three for launch.
- How a layout is decided is in [map-design.md](map-design.md). The first map is [Boardwalk](maps/boardwalk.md). The owner approved its theme and layout.
- All maps and models, including rough test layouts, are made in the Blender session. See [instructions.md](instructions.md).

## Interface

- **In match:** health, shield, ammo, abilities, credits, timer, score, players alive, minimap and elimination feed.
- **Buy menu**, **agent select**, **scoreboard** and **crosshair settings**.
- **Built:** everything above except the crosshair settings.
- **Minimap:** the whole map, with your own side at the bottom. Enemies only show while you or a teammate see them.
- **Settings menu:** opens with P, or with the menu button on other devices. Enemies can be red or yellow, for players who are color blind. Sliders set the volume, and the look speed for controllers and touch. More settings, such as the crosshair, come later.

## Platforms

PC, phone, tablet, console and handheld. The owner decided on 2026-12-25 that everything must be properly usable on all of them. How each one plays, and how it is tested, is in [devices.md](devices.md).

Not decided yet: aim help for controllers and touch, and whether players on different devices meet in the same match.

## Progression and monetization

Not part of the first playable. The proposed rule is that anything sold is cosmetic, and nothing bought affects a match.

## Technical consequences

What has been built is described in [technical-design.md](technical-design.md).

- **Server Authority** is the base: the server decides movement, hits and abilities, and clients predict them to hide lag.
- **Movement abilities** such as Dash must be predicted too, so Surge is an early test of that system.
- **Hit registration under lag** works in the prototype. It still needs testing between moving players.
- **Seeing through walls:** server control stops speed and teleport cheats, but not cheats that read enemy positions the client has already received. How much can be hidden needs research.
- **Avatars:** hitboxes must be the same for everyone, whatever a player's avatar looks like.

## Build order

1. **Movement and shooting:** movement, one rifle, one pistol and hit registration on the baseplate.
2. **Round loop:** teams, buy phase, economy, bomb and scoring.
3. **First playable:** all weapons above, Surge and Haze, one map.
4. **Alpha:** Ping, Patch and a fifth agent, unique picks, and the full interface.
5. **Launch:** eight agents, three maps, matchmaking, progression, and release to Overclocked.

## Open decisions

1. **Agents:** all eight are approved. The values of the six new ones are first guesses, to tune in playtests.
2. **Platforms:** aim help for controllers and touch, and whether players on different devices meet in the same match.
3. **Monetization:** whether to commit to cosmetics only.
4. **Scoping with other guns:** which guns can scope, and what it changes, such as zoom, accuracy and movement speed. Only the Sniper can scope in the game now.
5. **Silencer on the Pistol:** its model has a silencer that can come off. The game leaves it off. It could become something players put on and take off.
