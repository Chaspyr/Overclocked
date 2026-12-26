# Technical design

Covers movement, shooting, weapons, agents, rounds, the bomb and the economy.

## Foundation: Server Authority

`Workspace.AuthorityMode` is `Server` in Overclocked DEV. The server decides everything. Each client predicts its own character to hide lag, and rolls back and replays when the server disagrees.

This sets the rules for all gameplay code:

- Gameplay runs in one shared simulation, bound once with `BindToSimulation` at 60 Hz, on both client and server.
- A client simulates only its own character. `Client/OtherPlayers` turns prediction off for everyone else, because the engine otherwise predicts whoever is the player's `ReplicationFocus`.
- State that changes during play lives in attributes on the character's `HumanoidRootPart`, never in Luau variables, because only attributes roll back.
- One instance can hold at most 1,024 bytes of attributes. Beyond that, `SetAttribute` fails and the client keeps rolling back. The root has room for about 14 more numbers, so ability state lives on the character's `Humanoid`.
- Input is read only from `InputAction`s in the player's `GameplayContext`.
- Time is `time()`, and random numbers come from a seed both sides share.
- Nothing in the simulation yields, fires remotes, plays effects or writes `Humanoid.Health`. Effects and interface read the results from outside.
- Damage is decided on the server only and is never predicted.

Guides: [server authority](https://create.roblox.com/docs/en-us/projects/server-authority) and [techniques](https://create.roblox.com/docs/en-us/projects/server-authority/techniques).

## Code layout

| Module | Side | Purpose |
|---|---|---|
| `Shared/Config/Weapons` | Both | Weapon values |
| `Shared/Config/WeaponModels` | Both | How weapon models are held and how their parts move |
| `Shared/Config/MovementConfig` | Both | Movement values |
| `Shared/Combat/BodyShape` | Both | The pose of a body: crouch, jump, aim and the stance of the held weapon |
| `Shared/Combat/PoseHistory` | Both | Where a target was, and in which pose, over the last moments |
| `Shared/Combat/Hitboxes` | Both | Hitboxes on that pose, and ray tests |
| `Shared/Combat/Ballistics` | Both | Recoil, spread, pellets and damage over distance |
| `Shared/Simulation/Core` | Both | Input setup and the single simulation loop |
| `Shared/Simulation/Movement` | Both | Run, walk, crouch |
| `Shared/Simulation/Gunplay` | Both | Firing, ammo, reload, weapon switching |
| `Shared/Config/MatchConfig` | Both | Match length, phase times, and bomb and orb distances |
| `Shared/Config/MapPlan` | Both | The floors and cover of the map as rectangles, for the minimap |
| `Shared/Config/MapConfig` | Both | Start positions, bomb sites and orbs of the map |
| `Shared/Match/Rules` | Both | Pure rules: sides, round result, match winner |
| `Shared/Match/MatchState` | Both | Reads the current match state |
| `Shared/Config/EconomyConfig` | Both | Credit amounts |
| `Shared/Config/ShopItems` | Both | What can be bought, and prices |
| `Shared/Match/Sites` | Both | Which bomb site a position is in |
| `Shared/Match/Orbs` | Both | Where the orbs are and whether they are free |
| `Shared/Combat/Loadout` | Both | Which weapons a character carries and holds |
| `Shared/Combat/Dropped` | Both | Finds the closest weapon on the ground |
| `Shared/Config/Agents` | Both | The agents, their abilities, charges and costs |
| `Shared/Config/AbilityConfig` | Both | Ability values |
| `Shared/Config/SettingsConfig` | Both | Every setting a player can choose, with its options and colors |
| `Shared/Config/SoundConfig` | Both | The file, loudness and distance of every sound |
| `Shared/Combat/AbilityAim` | Both | Where an ability will land or stand. The server and the projection use the same calculation |
| `Shared/Combat/Driving` | Both | How a mouse of Byte drives over the floor. The server and the projection use the same steps |
| `Shared/Combat/Ground` | Both | Finds where something lands on the ground |
| `Shared/Combat/Zones` | Both | Whether smoke or a void wall is in the way, and slowing fields |
| `Shared/Simulation/Abilities` | Both | Taking abilities in hand, confirming, canceling and using them |
| `Shared/Simulation/HoldUse` | Both | Holding E to plant, defuse or capture an orb |
| `Shared/Simulation/Barriers` | Both | The walls that hold both teams during the buy phase |
| `Server/Main` | Server | Starts the server |
| `Server/Remotes` | Server | Creates the remotes |
| `Server/Economy` | Server | Credits and payouts |
| `Server/Scores` | Server | Counts eliminations, deaths and assists, and tells clients about each elimination |
| `Server/Spotting` | Server | Decides which enemies each team sees, for the minimap |
| `Server/Shop` | Server | Purchases, refunds and equipment between rounds |
| `Server/Bomb` | Server | Carrier, dropping, pickup, plant, defuse and blast |
| `Server/OrbCaptures` | Server | Gives a point for a captured orb |
| `Server/Drops` | Server | Dropping weapons and picking them up |
| `Shared/Match/AgentPicks` | Both | Which agents are taken in a team |
| `Server/Agents` | Server | Agent choice, charges and Overclock points |
| `Server/AbilityEffects` | Server | What every ability does in the world: smoke, walls, fields, screens and the wave |
| `Server/AbilityParts` | Server | Makes and clears the parts of abilities, and lets some of them be shot |
| `Server/ThrownAbilities` | Server | The flight of Strobe, Pulse, Jolt and Playback, and what happens where they end |
| `Server/Tripwires` | Server | Placing wires, and who crosses them |
| `Server/Tapes` | Server | The tapes of Undo, and what cancels a return |
| `Server/Mice` | Server | The mice of Mouse and Multitask: driving, finding and holding on |
| `Server/Speakers` | Server | The speakers of Playback once they lie still |
| `Server/Plants` | Server | The healing of Recovery |
| `Server/Tangles` | Server | The cables of Tangle, and who steps on them |
| `Server/Targets` | Server | Who is alive, an enemy or in sight, and sends marks and messages |
| `Server/Match` | Server | Teams, phases, scoring and round spawns |
| `Server/Spawner` | Server | Spawns players with the body of their agent |
| `Server/LagCompensation` | Server | Remembers and publishes positions, and rewinds for shots |
| `Server/ShotResolver` | Server | Decides hits and applies damage |
| `Server/TestRange` | Server | Temporary practice targets |
| `Server/PlayerSettings` | Server | Loads and saves the settings of players |
| `Client/Main` | Client | Starts the client |
| `Client/ViewLag` | Client | Decides which moment others are shown at, and reports it |
| `Client/PlayerView` | Client | Draws other players and practice targets at that moment |
| `Client/Hud` | Client | Crosshair, ammo, health, hit marker |
| `Client/Tracers` | Client | Bullet lines |
| `Client/AbilityPreview` | Client | The aqua projection of the ability in hand |
| `Client/ViewModel` | Client | The weapon or ability and arms in front of our own camera, or of the player we spectate |
| `Client/HeldWeapons` | Client | Weapons and abilities in the hands of other players |
| `Client/BodyPose` | Client | Bends the visible bodies of other players into the shared pose |
| `Client/WeaponMotion` | Client | Turns weapon state into kick, reload, drawing, knife cuts and the movement of every part |
| `Client/MatchHud` | Client | Score, timer, players alive and round messages. Our own team is in the ally blue |
| `Client/EliminationFeed` | Client | The list at the top right of who eliminated whom |
| `Client/Minimap` | Client | The map from above at the top left |
| `Client/Scoreboard` | Client | Both teams with their numbers. Also turns off the player list of Roblox |
| `Client/BarrierView` | Client | Shows the walls of the buy phase while they are closed |
| `Client/BombHud` | Client | Bomb carrier, bomb marker, and the start of the blast |
| `Client/BombView` | Client | The bomb on the ground, its blinking light and its beep |
| `Client/UseHud` | Client | Prompt and progress bar for planting, defusing and orbs |
| `Client/OrbView` | Client | The two orbs, and the sound when one is captured |
| `Client/Effects` | Client | The pictures of the bomb blast, the Strobe's flash, a captured orb and an elimination, and loading the effect shapes early |
| `Client/Eliminations` | Client | Hides an eliminated body and shows it breaking up |
| `Client/FieldView` | Client | The ice plates and white border of Coolant, and the felt of Mute |
| `Client/ThrownView` | Client | The thrown Strobe, Pulse, Jolt and Playback |
| `Client/WallView` | Client | The Barrier with its three steps of damage, and the Firewall |
| `Client/WireView` | Client | Tripwires |
| `Client/LoopView` | Client | The tape of Undo, the return and the air of Kick |
| `Client/BannerView` | Client | The signs of Pop-up and the dome of Incognito |
| `Client/ByteView` | Client | The mice and the speakers of Byte, and the fake sounds |
| `Client/BranchView` | Client | The plant and the cables of Branch, and the green edge of Safe Mode |
| `Client/WaveView` | Client | The wave of Packet Loss |
| `Client/Marks` | Client | The marks of Pulse, Tripwire and the mice on the screen |
| `Client/ViewShake` | Client | The shaking view of Jolt |
| `Client/Shapes` | Client | Simple shapes that several of these views use |
| `Client/StandardSounds` | Client | Turns off the sounds Roblox gives every character |
| `Client/Sounds` | Client | Plays sounds at a place or in our own ears, with distance, walls and the volume setting |
| `Client/AbilitySounds` | Client | Decides when the sounds of abilities play |
| `Client/MoveSounds` | Client | Decides when someone takes a step or lands |
| `Client/GunSounds` | Client | Decides when the sounds of weapons, reloading and hits play |
| `Client/MatchSounds` | Client | Decides when the sounds of the bomb and the rounds play |
| `Client/UseSounds` | Client | The sound of everyone who is planting, defusing or capturing an orb |
| `Client/BuyMenu` | Client | Buy menu |
| `Client/Settings` | Client | Our own settings, for the rest of the client to read |
| `Client/SettingsMenu` | Client | Settings menu |
| `Client/OpenMenu` | Client | Which menu is open, the buttons above it to go to another one, controllers in menus, and stops clicks beside a menu from firing |
| `Client/Device` | Client | Whether the player uses a keyboard, controller or touch, and how large the interface is |
| `Client/Controls` | Client | Crouch and silent walk that switch on and off, one button to switch weapons, and the names of buttons for texts |
| `Client/TouchControls` | Client | The touch buttons |
| `Client/Style` | Client | Shared colors, fonts, panels and buttons of the interface |
| `Client/OtherPlayers` | Client | Turns off prediction for other players, turns off the names Roblox draws, and knows who is an enemy or a teammate |
| `Client/Outlines` | Client | Red or yellow outline around enemies, blue around teammates, and the glow of Dash and Redline |
| `Client/TeammateNames` | Client | Blue names above teammates |
| `Client/AbilityHud` | Client | Ability bar and agent menu |
| `Client/AbilityView` | Client | Flash, smoke and void on our screen |
| `Client/Scope` | Client | Zoom while scoped, and the look speed of mouse, controller and touch |
| `Client/Spectator` | Client | Teammate view after elimination, and the view direction at round start |

## Hit registration

Your own character is predicted, but other players are drawn slightly in the past. If the server tested shots against current positions, players would have to aim ahead of moving enemies. The guides read so far describe no built-in rewind for instant-hit weapons, so the game does its own:

1. Each step, the server publishes its simulation time, and records every target's position and pose. It also publishes the exact position of every target under `Workspace.ServerClock`.
2. Each client picks one moment, about 60 ms older than the newest state, and draws everyone at exactly that moment, between the two nearest positions. It sends that moment to the server as an input (`ViewTimeAction`). The number wraps every 64 seconds to stay precise on long-running servers.
3. When a shot fires, the server subtracts that time from its own. The difference is the shooter's **view lag**. It rewinds every target by that much and tests the ray against those poses.
4. The rewind is capped at 400 ms, so a very laggy player can't hit people far in the past.

**Why we draw other players ourselves:** the engine draws some moving characters smoothed and others not, even on the same screen, and doesn't say which moment it shows. Shots at a smoothed runner could miss because of that. New state also arrives in bursts, about 25 times per second in our tests, so characters without smoothing moved in small jumps. `Client/PlayerView` sets the position of each root every frame. When a player is eliminated, the body stops and breaks up.

**Eliminations:** every client sees the `Health` of a root reach 0, and `Client/Eliminations` hides that body and lets `Client/Effects` show it breaking up, from the pose that client drew last. No remote is needed.

- **Look:** about 29 squares that start inside the body parts, in the colors of the agent's hair, top and legs, with one in five in the accent color, and 10 glowing sparks. Everything is gone after 0.7 seconds. No skin color is used, so it never looks like gore. The colors are in `Config/Agents`, and a new agent needs them too.
- **Your own elimination** shows 4 studs in front of you, because you would otherwise stand inside the squares.
- **The body on the server** is anchored and has no collisions, see `stopBody` in `ShotResolver`. It blocks no players, shots or view. The Humanoid's `EvaluateStateMachine` is off for this, because the Humanoid otherwise turns the collisions back on.
- **Practice targets** break up in their own colors, and come back when their health does.
- **Load:** making ten at once took 14 ms on the test computer. Not measured on a real phone.

**The cost:** others are shown about 60 ms later than before. The delay is `DELAY` in `Client/ViewLag`. A smaller value shows newer positions, but then movement stops for a moment when state arrives late.

### Hitboxes

The boxes follow the body, but their sizes are the same for every agent, so an agent's look never changes how easy they are to hit.

- **Ten boxes:** head, chest, shoulders and hips, and a thigh, shin and foot for each leg. The chest, shoulders and hips count as body.
- **One pose for both sides:** `Shared/Combat/BodyShape` works out the pose from the position, aim, crouch, jump and held weapon. The client bends the visible body with it, and the server places the boxes with it. Change the pose only there.
- **Crouching is gradual:** the boxes go down together with the body.
- **Skeleton:** the boxes sit on a standard skeleton with Surge's measurements. New agents need the same joint positions.
- **Not counted:** forearms, hands and weapons. A shot through them hits whatever is behind.
- **Running legs** swing in Roblox's animation, which the server can't follow exactly. The leg boxes are larger while running instead.

Measured with three real clients (2026-12-23 and 2026-12-24), as the share of points in Surge's visible body parts that were inside a box:

| Pose | Head | Chest | Hips | Thighs | Shins | Feet |
|---|---|---|---|---|---|---|
| Standing | 100% | 100% | 100% | 100% | 100% | 100% |
| Running | 98% | 99% | 99% | 97% | 76% | 62% |
| Walking | 99% | 99% | 100% | 92% | 81% | 66% |
| Crouching | 100% | 100% | 100% | 92% | 92% | 100% |
| Crouch-walking | 97–99% | 97–99% | 97–99% | 97–99% | 97–99% | 97–99% |
| Jumping, also while running or crouching | 99–100% | 100% | 100% | 100% | 100% | 100% |

Real shots with the Vector, a rifle the game no longer has, aimed at the visible body part from about 25 studs:

| Target | Added lag | Result |
|---|---|---|
| Head, standing | None | 5 of 5 head |
| Head, running sideways | None | 6 of 6 head |
| Head, crouch-walking | None | 6 of 6 head |
| Head, crouching and looking 60 degrees up | None | 4 of 4 head |
| Left foot, crouch-walking | None | 3 leg and 2 body of 5 |
| Just beside the head | None | 0 of 6 |
| Head, running sideways | 100 ms | 4 of 5 head |
| Head, jumping | 100 ms | 1 head, 1 body and 1 miss of 3 |

Haze's plain body also keeps its head inside the box in the air. The practice targets in warmup are built from the same boxes and register head and leg hits.

### Test results (2026-12-23)

Measured in a solo Studio playtest, with the shooter standing still and a block target strafing at 16 studs per second, 50 studs away. The aim was locked to the target as drawn on the client's screen. Each shot was scored twice on the server: with the rewind and without it.

| Added ping | View lag per shot | Hits with rewind | Hits without rewind |
|---|---|---|---|
| 80 ms | 200–233 ms | 8 of 8 | 1 of 8 |
| 160 ms | 250–317 ms | 8 of 8 | 0 of 8 |

- Four more shots, two per row, were fired while the target was already down. They missed, as they should, and are left out.
- The published time matched the drawn target position to within 0.1 ms at 0, 60 and 120 ms of added ping. This was a block target. For players it was not always true, which is why the client now draws them itself.
- View lag was about 100 ms with no added ping. The cap itself was not reached in a test.

A later check with 100 ms of added ping hit a real player running sideways about 40 studs away with 4 of 4 shots of the Kernel, a revolver the game no longer has.

Not tested yet: a moving shooter, packet loss and jitter.

### Test results of our own drawing (2026-12-24)

Three real clients on one computer. The shooter had 100 ms of added lag, unless noted.

- **Position:** two players who ran, turned and jumped were drawn within 0.006 studs of the server's history on average, and 0.37 studs at worst. Before, a smoothed runner was off by about half a stud.
- **Hit check every step:** with the aim locked on the visible head, and without recoil or spread, the check gave a head hit on 731 of 731 steps. Both players stood, ran, turned, jumped and crouched.
- **Real shots** at the head of a running player: 5 of 5 on one player and 5 of 7 on the other. The two misses match recoil and spread, because the check above never missed. Standing still at 40 studs: 7 of 7.
- **Smoothness:** a runner moved at 14 to 17 studs per second from frame to frame, at a real speed of 16.
- **View lag** without added lag was 140 ms alone in Studio and about 240 ms with three clients on one computer.
- The moving practice target gave a head hit on 339 of 339 steps, without added lag.
- Falling over, spectating, respawning and a new round worked. Drawing others ourselves caused no rollbacks.

### Known limits

- Bumping into another player causes rollbacks, with and without our own drawing (14 to 34 in 1.5 seconds). Not looked into yet.
- The server publishes every position to every client. A cheat could show players that are out of sight. This was already possible, because characters nearby are sent to every client.
- A player can be hit just after reaching cover, because the shooter still saw them. The cap limits how much.
- Clients report their own view lag. A cheater can lie, but only within the cap.
- Spread uses a seed both sides know so that the client can draw the right bullet line. A cheat could predict it. Deciding spread only on the server would close that, at the cost of less accurate bullet lines.

## Weapons

All values are in `Shared/Config/Weapons`. Damage, fire rate and magazine size follow [game-design.md](game-design.md). Recoil, spread, reload and equip times are first guesses.

- **Slots:** 1 is the primary weapon, 2 the sidearm and 3 the knife. Everyone always has a sidearm, at least the free Pistol.
- **Knife:** its weapon id is `Bayonet`. The slot, the input action and the sounds are still called Knife. It uses the same shot and hit check as guns, with a reach of 5.5 studs from the eye and the same damage everywhere.
- **Names:** a weapon's id is also its name on screen and the name of its model, such as `Desert Eagle`.
- **Shotgun:** `Pellets` in `Weapons` gives the number of pellets. `Ballistics.Directions` gives each one its own slice of the spread, so a shot is never empty in the middle. The server adds up the damage per target and reports the best body part.
- **Damage over distance:** `Falloff` in `Weapons`. Only the Shotgun has it.
- **Loading shell by shell:** `SingleReload`. The ammo goes up by one per shell, and firing stops it.
- **Silenced:** the server doesn't send shots of a weapon with `Silenced` to enemies, so a cheat can't show them either. A player who is hit still sees the damage.
- **Sniper:** holding the right mouse button looks through the scope. Being scoped is part of the simulation, because shots without it are inaccurate. Zoom and slower mouse movement are only on the client.
- **Dropping (G)** throws the held weapon up to 6 studs ahead, stopping at walls. Neither the Pistol nor the knife can be dropped.
- **Picking up (F)** takes the closest weapon within 5 studs and leaves the one it replaces. Ammo in the magazine stays with the weapon.
- **Elimination** drops the primary weapon, or a bought sidearm if there is no primary.
- **Refunds:** dropping or replacing a weapon ends its refund, so it can't be handed over and refunded.
- Drops and pickups are decided on the server after the step and are not predicted. Everything on the ground is removed when a round starts.

Every weapon has a model, in hands and on the ground. See [Models](#models).

Not built yet: shooting through thin walls.

Roblox's standard character sounds are off, because they also played while walking silently. `Client/StandardSounds` does that at the start. Our own sounds replace them. See [movement-and-gun-sounds.md](movement-and-gun-sounds.md) for how they work and what was tested.

- **The bomb, the menus and the rounds:** all 18 sounds are uploaded and in the game. See [match-sounds.md](match-sounds.md).
- **Reuse:** `Client/Sounds` keeps the objects of a sound that ended and uses them again. A sound outside its range isn't started at all.
- **Limits:** at most 24 shots of others sound at once, and an `AudioLimiter` stops many loud sounds from distorting.
- **Remotes:** `ShotResolver` sends `WasHit` to the player who is hit, `NearMiss` to an enemy when a bullet passes within 5 studs, and `KnifeHit` to everyone. `NearMiss` also goes out for silenced guns, but only with the point where the bullet passed.

### The eight new guns: test results (2026-12-24)

Tested with a real server and three real clients on one computer, without added ping, in four sessions.

- **Damage:** right for head and body with every gun, and for legs with the Pistol, AK47, M4, MP5 and LMG.
- **Fire rate:** within 1% of the design for the MP5, AK47, M4 and LMG.
- **Shotgun damage by distance,** aimed at the body, in ranges over several shots:

  | Distance | Damage |
  |---|---|
  | 10 studs | 153 |
  | 15 studs | 162 to 180 |
  | 22 studs | 111 to 154 |
  | 30 studs | 80 to 131 |
  | 40 studs | 29 to 61 |
  | 55 studs | 0 to 29 |

  Some pellets hit the head from 15 studs on, which is why the damage can be higher there. One shot eliminated a player with a heavy shield at 12 studs.
- **Shells** load every 0.55 seconds, and every 0.34 during Redline. Firing stops the loading.
- **Silencer:** three shots with the M4 were sent to a teammate and not to an enemy. Shots with the AK47 and Shotgun reached both.
- **Sniper:** 150 damage with a scoped shot at the body from 45 studs. The bolt moves after each shot.
- **Buying in a round:** every price, swapping between all guns, refunding, and refusing a gun that no longer exists.
- **Dropping:** the LMG kept its 41 bullets, and the free Pistol couldn't be dropped.
- **Look:** all guns in first person, in the hands of Surge, the Shotgun with Haze, crouching with the LMG, and the Shotgun through the eyes of a spectated player. The hands are within 0.002 studs of their place. The long guns don't stick out of the back, looking straight ahead or aiming down. That was checked from behind at about 30 degrees down for all six, and at more angles for the LMG and Shotgun. At about 70 degrees down, the LMG's stock comes up next to the neck. From 35 degrees down, the left hand can be up to 0.1 studs away from the gun.
- **Moving parts:** reloading the AK47, Desert Eagle, LMG and Shotgun, the Shotgun's pump and the Sniper's bolt.
- No script errors.

**Not tested:** added ping, ten players, recoil by feel, picking the new guns up again, leg damage of the Desert Eagle, Shotgun and Sniper, and the Pistol's, MP5's and M4's reload up close. Rollbacks were not counted.
### Weapon test results of the first guns (2026-12-23)

The guns in the results below that no longer exist (Vector, Bit, Kernel, Burst, Cipher and Longshot) were replaced on 2026-12-24.

Tested alone in warmup, then with a real server and four real clients.

- Measured fire rates were within 1% of the design for Burst, Cipher and the knife. Kernel and Longshot fired once per click, and Longshot refused a second shot after half a second.
- Damage was right for body hits with all five new weapons. Head and leg hits were not tested for them.
- Longshot eliminated a standing player 150 studs away with one scoped shot.
- Handing a weapon to a teammate, swapping, ammo staying with the weapon, drops on elimination, carrying over to the next round and the halftime reset all worked.
- Pressing G while planting did nothing.
- One drop with 100 ms of added ping caused one rollback, as expected for something that is not predicted.

Not tested yet: ten players, recoil by feel, and two players picking up the same weapon at once.

## Models

The models live in Studio, not in `Code/`: agents in `ServerStorage.AgentModels`, weapons in `ReplicatedStorage.WeaponModels`. [assets.md](assets.md) describes how to prepare a new one.

- **Agent body:** `Spawner` clones the model named after the player's agent and makes it their character. Roblox's own animation scripts are added at that moment. Every agent in `Shared/Config/Agents` needs a body: without one, the server stops with an error when it starts.
- **Changing agent in warmup** respawns the player on the same spot with the new body.
- **Same height for everyone:** the root stands 3.02 studs above the ground, which is what the hitboxes expect.
- **Weapons are for show only.** They are made on each client, have no collision and never influence a hit.
- **First person:** the arms are copies of the character's own arms, bent in code so the hands reach the weapon. Everything is drawn at 35% size close to the camera, which looks the same but keeps the barrel out of walls.
- **Place on the screen:** the project owner chose this on 2026-12-25 with a picture from Valorant as the example. Every gun points at the crosshair and sits about twice as far to the right of it as below it, close to the camera. The muzzle is on nearly the same spot for every gun, the end of the stock is out of view, and the left forearm comes up from below. The field of view of the world stays 70 degrees. A new gun gets its `View` in `Shared/Config/WeaponModels` from its own muzzle and length in the same way.
- **Other players:** the weapon follows their body and vertical aim. `IKControl` keeps both hands on it, and the upper body turns so the left hand can reach the front: 60 degrees for the long guns, 8 for pistols and none for the knife. This is `Stance` in `WeaponModels`, and the hitboxes turn along.
- **Bullet lines** start at the muzzle. The hit check still starts at the eye.
- **Adding a weapon:** put its model in `ReplicatedStorage.WeaponModels` and its values in `Shared/Config/WeaponModels`. The name must be the weapon id. Without an entry there, the scripts give errors. `Code/Tools/build_guns.luau` makes the models of the eight guns from the uploaded ones.
- **Moving parts:** `Moves` says how far each part slides or turns. `Action` picks when they move: `Automatic` (bolt, hammer and magazine), `PumpAction` (the left hand works the pump after each shot), `BoltAction` (the right hand works the bolt after each shot) or `Knife` (a cut).
- **Cutting:** `Swing` is how far the knife moves in our own view, and `CarrySwing` in the hands of others. That one is shorter, because with the full movement the hand came 0.29 studs loose from the grip. Now it stays within 0.001.
- **Aiming up and down:** `HeldWeapons` moves the guns of other players along with the vertical aim. Aiming down, a gun goes forward, or its stock goes through the back. Aiming up, it goes down and back, or the left hand can't reach it. The left hand also slides back over a long gun when aiming down. `AimDown` in `WeaponModels` gives a gun its own distance, which only the Shotgun has. This is only for show: hitboxes and bullets don't change.
- **Left hand:** the palm lies about 0.1 studs below the point in `LeftHold`, so that point has to be that much above the underside of the gun. Otherwise the gun floats above the hand.
- **Loading early:** `ViewModel` loads all weapon models and both color palettes of the agents when the game starts. Without that, a gun or an agent was gray for a second or two the first time. The bodies are in `ServerStorage`, where a client can't find them, so the palettes are listed in the script. A new palette has to be added there.
- **Reloading in the hands of others:** the magazine goes less far down than in first person, because the arm can't reach further.
- **Through the scope,** our own weapon is hidden.

The bodies of all eight agents are in `ServerStorage.AgentModels`. Only an agent in `Shared/Config/Agents` can be chosen, and all eight are since 2026-12-26.

### Poses of other players

`Client/BodyPose` bends the joints of other players on top of Roblox's animations, following the pose from `Shared/Combat/BodyShape`. The hitboxes use the same pose, see [Hitboxes](#hitboxes).

- **Legs:** `IKControl` places both feet: a kneeling pose when crouching still, small steps when crouch-walking, and tucked feet in the air.
- **Jumping:** Roblox's jump and fall animations throw the body up to a stud away from the player's position. `Spawner` replaces them with the idle animation, and the air pose is added in code.
- **Joint limits:** a Roblox body has joint limits for when it falls over, and `IKControl` obeys them. With those limits the legs can't fold and the hands miss the weapon by up to 0.3 studs, so they are off. An eliminated body never falls over, so they are not needed.
- **Speed:** the steps use the measured movement of the body. `AssemblyLinearVelocity` read 0 for a moving player in our test.
- **Aiming:** the neck does most of the vertical turning, and the body leans a little.

Test results (2026-12-23 and 2026-12-24), three real clients on one computer:

- A foot on the ground stays within about 0.3 studs while the body moves over it.
- Crouching, crouch-walking and jumping gave no rollbacks.
- An elimination while crouched, standing up again, crouching without a visible weapon, and Haze's plain body all worked.

### Model test results (2026-12-23)

These are about the first guns. For the guns the game has now, see [the eight new guns](#the-eight-new-guns-test-results-2026-12-24).

Tested alone in warmup, then with a real server and three real clients, without added lag.

- Surge runs, jumps, idles and dashes. A first test of running and jumping had no rollbacks. In the test with three clients, a dash and a jump by a player who had just been hit gave one rollback. Its cause was not looked into.
- Other players hold the Vector with both hands while standing, running and aiming 35 degrees up.
- Firing, reloading, dropping and picking up the Vector worked in first person.
- A spectator saw the weapon and arms of the player they watched.
- A real shot between clients did the right damage. Bullet lines started exactly at the shooter's muzzle.
- Switching to Haze and back in warmup worked, and so did a new round with a different agent.
- **Haze's own body (2026-12-24, three clients):** choosing Haze, standing, running, crouching, holding the Vector, first person with the hose on the arm, using Vapor and Coolant, falling over when eliminated, and getting the body back in the next round all worked.
- **The six other weapons (2026-12-24, three clients):**
  - Surge held all six correctly, and Haze the knife and Longshot. Crouching and aiming 35 degrees up were checked with Longshot, and running with Cipher.
  - Real shots and reloads moved the right parts on Kernel, Burst and Longshot. Bit was only reloaded, and Cipher's moving parts were not watched.
  - The hands stay within 0.04 studs of their place. While a magazine is out, the left hand is up to 0.23 studs behind it.
  - The Bit hit the visible chest, shin and head of a standing player for body, leg and head damage. The knife did 50 damage to a real player. Longshot eliminated with a scoped shot at the head.
  - Longshot, Cipher and Burst lie flat on the ground after dropping. Cipher was picked up again with its ammo. A spectator saw the Cipher and arms of the player they watched.
  - No script errors. Rollbacks were not counted, and hits on running players were not repeated with the pistol and knife stances.
- **Haze in the hitboxes:** the share of the visible surface inside a box, without arms, armed and in the same poses as Surge. Nothing stuck out more than 0.13 studs.

  | | Surge | Haze |
  |---|---|---|
  | Standing | 96.5% | 92.4% |
  | Crouching | 94.7% | 93.2% |

- **Not tested with Haze's body:** the jump pose, reloading, and spectating.

Not tested yet: added lag, ten players, aiming down, and a reload seen on another player.

## Agents

Values are in `Shared/Config/Agents` (charges, prices, points) and `Shared/Config/AbilityConfig` (behavior). Speeds, ranges, sizes and times that are not in [game-design.md](game-design.md) are first guesses.

- **Choosing:** N opens the agent menu during warmup. The choice locks when the first round starts. A player who joins mid-match can choose until their first spawn.
- **Each agent once per team:** `Shared/Match/AgentPicks` tells who has an agent, and both `Server/Agents` and the agent menu use it. The server decides, so of two choices at the same moment the first one counts.
  - A player keeps an agent once they chose it (`AgentChosen`) or the match started (`AgentLocked`). Without a choice, a player has the first free agent in `AgentOrder` of `AbilityConfig`. The first four of those have different roles.
  - When a teammate chooses that agent, the player gets the first free one, with its body, and a message for 5 seconds.
  - `Match` calls `Agents.JoinTeam` when someone gets a team or is moved to the other one. Whoever chose the agent in that team first keeps it.
  - Choices stay for the next match, until the player chooses again.
- **Tested on 2026-12-26** with three clients: choosing an agent that is free, taken or not chosen yet by a teammate, the same agent in both teams, two choices in one frame, changing teams in all four combinations, choosing while eliminated, during a round and in the next warmup, and an agent of someone who left. No team had an agent twice, every body that the game gave fitted, and there were no script errors.
- **Not tested:** a full team of five, and someone who joins during a match.
- **Keys:** C is the basic, Q the signature and X the Overclock. Abilities can't be used during the buy phase or while planting or defusing.
- **Confirmation phase:** every ability except Dash, Redline, Refresh and Safe Mode is taken in hand first. See [Confirmation phase](#confirmation-phase).
- **Predicted:** taking an ability in hand, putting it away, spending a charge, Dash and Redline. **Decided by the server:** everything others can see, such as smoke, fields and flashes. The player who uses those sees them one round trip late.
- **Dash** sets the character's speed directly for 0.22 seconds and covers about 15 studs. It then drops to running speed, so nobody slides past cover.
- **Strobe** bounces and goes off after 1.1 seconds. It blinds for 2.2 seconds within 60 degrees of the view, and for 0.9 seconds up to 90 degrees. Walls and smoke block it, and it also blinds the thrower.
- **Coolant** starts slowing half a second after use. Every client knows about the field by then, so the slowdown needs no correction.
- **Vapor and Blackout** stop sight but not bullets. Inside, the screen is filled with one color: gray in Vapor and black in Blackout.
- **Blackout** is one black box of 4 × 40 × 120 studs, exactly the area the game counts as void, with thin purple lines along its edges. Its material is `Neon`, which takes no light or shade, so it looks empty instead of like a black wall. Tested on 2026-12-24 with three players: enemies with a red outline, an enemy with a yellow one and teammates stood out in front of it, an enemy behind it was hidden, shots went through it, a Strobe behind it blinded nobody on the other side, and it lasted 20 seconds.
- **Overclock points** are kept between rounds and reset when a match ends. See [Orbs](#orbs).
- **Charges:** the signature refills every round. Survivors keep unused basic charges, except at halftime and in overtime.
- **Warmup** refills everything three seconds after the last use.

**Decision:** Dash uses the default Humanoid, not Roblox's Character Controller Library, whose custom abilities still need a Studio beta. Dash had no rollbacks in the lag test, so there is no reason to switch now.

- **Vapor** has three parts: an invisible sphere, which is the area that counts as smoke; the cloud, which never sticks out of it, or a player could look out of a puff unseen; and a plain ball inside, which blocks sight while a player's game is still loading the cloud. Tested on 2026-12-24 with three and four players: from about 45 and 15 studs away, a teammate and an enemy near it, the view from inside, and the 15 seconds.

- **Coolant's look:** the server makes one invisible part per field, and `Client/FieldView` builds the picture on every client: 61 whole plates, 24 smaller ones along the rim and 24 border pieces. The border lies at exactly the 12 studs in which players are slowed. The plates spread out during the half second before the slowing starts and shrink away in 0.25 seconds after it ends.
- **Coolant on other heights:** the game slows players whose feet are at most 2 studs above or 8 studs below the center of the field. Every piece lies on the ground below it, within those heights, so a lower floor or a ramp shows ice too.
- **Strobe's look:** the server moves an invisible part, and `Client/ThrownView` lets a tumbling canister follow it smoothly, 3 to 4 studs behind at full speed. It has caught up by the time it lies still. Where the Strobe goes off, `Client/Effects` shows a glowing burst with 14 sparks for half a second. A Strobe removed by a new round doesn't flash.

- **Ability sounds:** all 22 are uploaded and in the game. See [ability-sounds.md](ability-sounds.md) for how they work and what was tested. `SoundService.DefaultListenerLocation` has to be `None` in the place, or Roblox adds a second listener that ignores the volume setting. Overclocked needs that too before a release.

Not built yet: a glow for the player's own Redline.

### Ping and Patch

Built and tested on 2026-12-25. What the abilities do is in [agent-ping.md](agent-ping.md) and [agent-patch.md](agent-patch.md).

- **Parts in the world** are in two folders: `workspace.AbilityZones` for areas and walls, and `workspace.AbilityObjects` for things that are thrown or attached. A new round clears both. The wires of a Patch who is eliminated or leaves disappear.
- **Things that can be shot** have the attribute `Health`. `EnemiesOnly` holds the `UserId` of the owner, and only enemies of that player can damage them. A Barrier takes damage from both teams.
- **Marks** go only to the players of the team that made them (remote `Marked`), so other clients never learn about them. `Client/Marks` draws them on the screen, because labels that show through walls did not appear in tests. The marked player gets a message through the remote `Affected`.
- **Pulse** needs a free line to the chest or head of an enemy. Walls, smoke and void walls block it. If the scanner lies next to a cloud, the cloud hides everyone behind it.
- **Jolt** measures from 2 studs above the charge, so a curb doesn't shield anyone. A ledge of 4 studs does.
- **Slowing and silencing** are times on the `Humanoid` (`JoltEndsAt`, `SilencedEndsAt`), so the player's own computer and the server use the same values.
- **Packet Loss** is worked out from the time that has passed. Clients draw the wave from the same numbers.
- **Barrier** is refused against a player, on the bomb and in the starting areas in `MapConfig.StartAreas`. The charge stays, and the player sees "Not possible here".
- **Firewall** blocks nothing by itself. `Zones.BulletStop` calculates where a bullet crosses it, and `Server/ShotResolver` ends the shot there. The bayonet goes through.
- **Pulse comes back** 40 seconds after use: `RegainTime` in `Agents` and `SignatureBackAt` on the character.
- **Objects:** `Code/Tools/build_ability_objects.luau` makes the six objects in the hand and the thrown Pulse and Jolt, 1.6 times as large, from the uploaded models in `ServerStorage`. The Blender session measured how they are held: `inHand` in `Config/WeaponModels`. A scanner on a wall has its center 0.21 studs from it (`STICK_OUT` in `AbilityAim`), half its depth, so its back lies on the wall.
- **Standing Barrier:** `Client/WallView` builds it from `ReplicatedStorage.EffectModels.Barrier`: four panels, each `Whole`, `Damaged` and `Broken`. In 1 second the folded wall appears (until 0.32 s) and opens in two pulls (0.64 and 0.97 s), on the blows of its sound. It starts with every panel turned 60 degrees, because the band cuts into the next panel when it is folded further. It becomes solid at the moment it is flat. The steps change below two thirds and one third of its health. A dark core inside the panels blocks sight for a player whose game has not loaded them yet.
- **Depth:** Barriers and Firewalls go 2 studs into the floor (`SINK` in `AbilityAim`), because 1 stud left an opening on the ramp into the Basin. The model has the same depth, so change both together. An opening of at most 1 stud wide is left when a Barrier hangs diagonally over a corner of the Basin. It leads into a corner half a stud deep, so nobody can use it.
- **Sounds:** 12 files, in the game since 2026-12-26. See [ability-sounds.md](ability-sounds.md#ping-and-patch).

Tested with a real server and three real clients:

- **Pulse:** scans once, marks for the whole team, warns the enemy, can be shot, and comes back after 40 seconds. Through smoke it sees nobody.
- **Jolt:** half speed for 1.5 seconds for an enemy, a teammate and Ping herself. The view leans up to 2 degrees and the aim doesn't move. With "Shaking view" off it doesn't lean, and the slowing stays.
- **Packet Loss:** 8 seconds without abilities for the enemy and not for the teammate, no lost charge, and an enemy wire that sleeps.
- **Tripwire:** marks and slows to 60%, can be jumped over, and only enemies can break it.
- **Barrier:** breaks after 13 shots with the AK47 or ten hits with the bayonet, and can't be climbed.
- **Firewall:** stops bullets from both sides and lets players and a Jolt through.
- **Around it:** nothing works in the buy phase, a new round clears everything, and the abilities of Surge and Haze still work.
- **Not tested:** added ping, ten players, the bomb going through a Firewall, refusing a Barrier on the bomb, and spectating someone with these abilities.

### Loop and Banner

Built and tested on 2026-12-26. What the abilities do is in [agent-loop.md](agent-loop.md) and [agent-banner.md](agent-banner.md).

- **Undo** is part of the simulation (`Simulation/Abilities`), so Loop's own computer predicts the jump and the server makes the same one. `UndoAt`, `UndoEndsAt` and `UndoReturnAt` are on the `Humanoid`. `Server/Tapes` only keeps the part that enemies can shoot.
- **Kick** is decided by the server. It sets `PushVelocity` and `PushEndsAt` on whoever it reaches, and `Simulation/Movement` moves them. A speed of 42 for 0.3 seconds gives 11.6 or 12.3 studs, depending on the step it starts on. The area is 4 studs wide at Loop and 20 at the end, needs a free line, and turns thrown abilities around.
- **Refresh** is `RefreshEndsAt`. `Server/Agents` gives the health and the magazine at each elimination, and sets `RefreshedAt`, so clients play the sound even if his health was already full.
- **Glow:** `Colors.Glow` in `Config/Agents` replaces the accent as the glow of the body. Loop needs it, because his dark accent didn't show.
- **Pop-up and Incognito** stop sight through `Zones`, like the other smoke, so outlines, spotting, Strobe and Pulse follow by themselves. The server's part is invisible and `Client/BannerView` draws it. The cross is its own part with 1 health. When it breaks, the sign goes with it. `AbilityAim.Cross` chooses its place with raycasts, for the server and the projection alike: the first of 7 × 5 spots, from the top right, with 3 studs of room on both sides, or else the one with the most room. The server puts the place in the attribute `Cross` of the sign. If there is no room anywhere, the sign can't be placed.
- **Mute** works in `Client/Sounds`: a sound that is made on the felt (`Zones.IsMuted`) gets volume 0. Sounds with `NeverMuted` in `SoundConfig` (the bomb, Mute itself and Incognito), sounds that go through walls and menu sounds are left out.
- **Projections:** the strips of Kick follow the floor, and stay flat on the lower floor at a ledge. From inside the future dome, a ball can't be seen, so `AbilityPreview` shows the dome itself then, from `BannerView.Dome`.
- **Objects:** `Code/Tools/build_ability_objects.luau` makes them from the uploaded models. The sign, the dome and the felt always show in full detail (`RenderFidelity.Precise`), because they hide players.
- **Hidden core:** a plain plate inside the sign and a ball just inside the dome block sight for a player whose game hasn't loaded the models yet, and for a camera inside the wall of the dome. A ball only shows from the outside, so players in the dome don't notice it.

Tested with a real server and three real clients:

- **Undo:** one jump on the screens of Loop and an enemy, the first shot 0.48 seconds after it, the tape gone after 8 seconds, broken by an enemy and by a Barrier, not by a teammate. Planting, Packet Loss and someone on the tape work as described.
- **Kick:** enemies and teammates move, not behind a wall, not behind Loop and not past 15 studs. It turned back three Jolts and a Pulse, and stopped a planter.
- **Refresh:** from 30 to 80 health with one elimination, shield unchanged, a full magazine.
- **Pop-up:** hides from both sides, bullets and players go through, and the cross closes it.
- **Mute:** steps, shots, reloads and defusing on the felt were silent for the player and an enemy. Planting, the beep of the bomb and a shot from beside it were heard.
- **Incognito:** hides between inside and outside, not between two players inside. A Strobe outside it blinds nobody inside. 47 frames per second with it and 46 without, with five Studio windows on one computer.
- **Around it:** a new round clears everything, a spectating teammate sees the hand and the projection of Kick, and there were no script errors.
- **Not tested:** added ping, ten players, two eliminations earning back Undo (it uses the same rule as Dash), and a Pulse against a dome.

### Byte and Branch

Built and tested on 2026-12-26. What the abilities do is in [agent-byte.md](agent-byte.md) and [agent-branch.md](agent-branch.md).

- **Mice** move on the server with `Combat/Driving`, in steps of 2 studs along the floor. They climb edges up to 1.2 studs, roll off ledges, and stop at a wall, a Barrier or where the floor ends. The projection uses the same steps, so its line is the real path. It costs at most 0.5 ms per frame, on this PC.
- **Finding someone:** the closest enemy within 8 studs, without a wall or smoke in between. A mouse of Multitask then turns towards that enemy for at most 2.5 seconds, and holds on at the feet. While it holds on, nobody can shoot it.
- **Playback** remembers the weapon in `Weapon` when the speaker is thrown. The server only sends a seed, and every client makes the same series of sounds from it, with the functions that also play real shots and steps. They start when a client first sees the speaker. Before that, the first two shots came at the same moment, which gave the fake away.
- **Tangle and Multitask** set `HeldEndsAt` and `GrabbedEndsAt` on the `Humanoid`. `Simulation/Movement` reads them, so the player's own computer predicts it too.
- **Recovery** gives one health at a time to every hurt teammate in the circle whom the plant can see, until its 60 are gone. The ring gets shorter with what is left.
- **Safe Mode** is `ExtraShield` and `ExtraEndsAt` on the `Humanoid`. `Server/ShotResolver` takes damage from it first. The health text shows it as `+50`.
- **Models:** `Code/Tools/build_ability_objects.luau` makes them from the uploaded files. The key of a driving mouse turns with the distance it covers, 1.6 times per second at full speed. `Client/ByteView` does that.
- **Cable:** 52 straight pieces and a plug at the outer end, laid by `BranchView.LayCable`. A piece is as long as the distance between its two points plus the full width of the cable, so its round ends lie on those of the next piece and no bend is open. One in six has leaves. The projection uses the same pieces, so its joints are a little brighter where two of them overlap.
- **Sounds:** `Client/ByteView` and `Client/BranchView` play those of the objects, `Client/ThrownView` that of a landing speaker, and `Client/AbilitySounds` those of Multitask and Safe Mode. The server marks these two with a zone that lasts half a second (`addMoment` in `Server/AbilityEffects`), as it does for Kick. The attribute `Ability` on a mouse tells whether it belongs to Multitask. The speaker still borrows the sounds of the Strobe while it flies.
- **Broken or cleared away:** `MatchState.IsClearing` tells whether objects disappear because a new round or warmup starts. The code of all agents asks it before it plays a breaking or closing sound. Only looking for the buy phase was not enough: on a client, objects often disappear just before the phase changes. The server therefore also publishes `PhaseStartedAt`. In six new rounds and one new warmup with three clients, that happened 36 times and nothing sounded. Shooting a speaker and a cable during a round still did.

Tested with a real server and three real clients:

- **Mouse:** stopped 7.8 studs from an enemy. Both teammates got the mark for 2 seconds, the enemy only a message. A shot breaks it. A Barrier stopped it, and it didn't find the enemy behind that.
- **Multitask:** five mice, one of which held a running enemy: 10 studs per second instead of 16, for 3 seconds. An enemy on a crate was not caught.
- **Playback:** shots of the AK47 and footsteps, at the same place for everyone. Only teammates saw the sign. An enemy shot it.
- **Recovery:** two hurt players got 60 health together in 3 seconds, an enemy beside it nothing. A teammate's shots did nothing, and three of an enemy's AK47 broke it.
- **Tangle:** a teammate walked over it. An enemy was held for 2 seconds, also when pressing jump. A shot or the elimination of Branch removes it. An enemy sees it fully from 15 studs from its edge, and not at all from 19.
- **Safe Mode:** Branch and a teammate got 50, the enemy nothing. Three hits of 40 took the 50 first, then 25 shield, then 45 health.
- **Around it:** charges, prices and points in a real round, and a new round clears everything. No script errors.
- **Not tested:** added ping, ten players, a Kick against a thrown speaker, Packet Loss against these abilities, Tangle next to a Tripwire, and Safe Mode with a full team.

### Confirmation phase

`Aim` in `Shared/Config/Agents` decides whether an ability has this phase: `Throw` (Strobe, Pulse, Jolt, Playback), `Place` (Vapor, Coolant, Blackout, Tripwire, Barrier, Firewall, Packet Loss, Undo, Kick, Pop-up, Mute, Incognito, Mouse, Multitask, Recovery, Tangle) or nothing (Dash, Redline, Refresh, Safe Mode). `Verb` changes the word on the fire button, such as "kick" instead of "place".

- **In hand:** the ability key puts the slot in the attribute `Readied` on the `Humanoid`, and a reload stops. `Simulation/Gunplay` does nothing while it is set. The gun underneath stays the held weapon, so running speed doesn't change.
- **Confirming:** the fire button uses the ability and spends the charge. Taking it in hand lasts 0.2 seconds (`DrawTime`). A click before that is remembered in `Confirmed` and counts as soon as the time is over.
- **Putting away without using the charge:** the same key again, a weapon key, planting or defusing, being eliminated, and a new round. Another ability key switches to that ability. Dash and Redline work while an ability is in hand, and it stays there.
- **Back to the gun:** the last weapon is drawn in its normal time. `TriggerLocked` keeps it from firing until the fire button has been released once, so confirming never fires a shot.
- **The projection** is made by `Client/AbilityPreview`, only for the player who holds the ability and for whoever spectates them. It shows the path, the bounces and the end point of Strobe, the cloud of Vapor, every plate of Coolant on the real floor, and the wall of Blackout. It is `SmoothPlastic` in `Style.Projection` with a transparency of 0.5. `Neon` looked solid at the same transparency.
- **Strobe moves in fixed steps** of 1/60 second on the server, so it follows exactly the line that was shown. Players don't stop it, so the line ignores them too.
- **Models in hand** are in `ReplicatedStorage.AbilityModels`, and `Shared/Config/WeaponModels` says how to hold them. Coolant has no object: Haze points the hose on the left wrist. The hold of Vapor's canister was measured by the Blender session and only fits at full size.

Tested on 2026-12-25 with a real server and three real clients:

- **Rules:** all of the above, and that nothing happens without a charge, during the buy phase, or when pressing reload or drop with an ability in hand.
- **Accuracy:** 12 Strobes ended within 0.03 studs of their projection, also after bounces and off the pier. For 6 Vapors, 6 Coolants and 6 Blackouts the difference was at most 0.06 studs and 0.02 degrees.
- **While running, with 100 ms of added ping:** 9 Strobes and 9 placed abilities ended within 0.8 studs of the last picture before the click. That is how far a player runs in one or two frames.
- **Who sees it:** the holder and a spectating teammate see the projection. A teammate standing next to the holder does not.
- **Speed:** a frame took 23.8 ms with the projection of Coolant and 23.7 ms without, with five Studio windows on one computer.

A controller and touch were tested on the same day, see [devices.md](devices.md#test-results-2026-12-25). Not tested yet: slower computers and real phones.

### Coolant and Strobe test results (2026-12-24)

Tested with a real server and three real clients in Studio, without added ping.

- **Coolant** on the edge of the Basin and on a ramp: ice on both floors, no plate past the border, and running players slowed to 8 studs per second on both floors. On the ramp, the ice stopped at the height where the slowing stops, to within a stud.
- **Strobe:** two players who looked at it were blinded for 2.2 seconds, and one who looked away was not.
- **New round:** a field and a Strobe in the air disappeared at once, without a flash.

### Agent test results (2026-12-23)

Tested alone in warmup, then with a real server and four real clients.

- **Dash with 100 ms of added ping:** no rollbacks, and the client and server ended in the same place. It stopped at a wall half a stud thick.
- **Coolant with 100 ms of added ping:** a running player slowed down and sped up on the same step on both sides, with no rollbacks.
- **Strobe** blinded whoever looked at it and nobody who looked away. A wall and a Vapor each protected the player behind them. A spectator saw the flash of the player they watched.
- **Redline** gave the right speed, cut the reload of the Vector (now replaced) from 2.5 to 1.5 seconds, and an elimination added 3 seconds. Two eliminations earned Dash back.
- **Points** for an elimination, being eliminated, a plant and a defuse were right, and using the Overclock spent them.
- **Buying:** two charges with real clicks, a refund, and keeping them after surviving a round.
- Choosing another agent after the match started was refused, as was using Dash while planting or during the buy phase.
- Zones were gone at the start of the next round.

Not tested yet: ten players, the weaker flash between 60 and 90 degrees, throwing a Strobe with added lag onto a moving player, and charges at halftime and in overtime.

### Outlines of players

`Client/Outlines` puts one `Highlight` on every living player except yourself: red for enemies, or yellow if the player chose that in the [settings](#settings), and blue for teammates. The teammate you are spectating has none, because you look through their eyes. Roblox shows only one `Highlight` per character, so the glow of Dash and Redline is the fill of the same one. The glow has no outline of its own: the color of an outline always shows the team. The practice targets of warmup have one too.

**Living teammates always show,** also through walls and smoke and at any distance on the map. The project owner decided this on 2026-12-24. Everyone else is hidden by walls and smoke.

- The glow of a teammate shows through walls as well, because it shares the outline's `Highlight`.
- Inside smoke, `Client/AbilityView` covers the view with a part right in front of the camera. It used to be a layer over the screen, which would also hide the outlines of teammates.
- A flash still hides everything while it blinds you.

The glow is Surge's accent yellow, because orange is reserved for the bomb. It follows `ViewLag.Time`, the moment we see others at, and not the current time. That moment is about 0.2 seconds ago, as long as a whole dash, so with the current time the glow was nearly over before the dash was seen.

Tested on 2026-12-24 with four players:

- Enemies have a red outline, for Surge and Haze, in warmup and in a round, up to 70 studs away. It includes the weapon.
- Teammates have a blue one, for Surge and Haze, seen up to 45 studs away. With a teammate and an enemy who both play Haze next to each other, you see at once who is who.
- The outline of a teammate showed behind low cover, behind Vapor, from inside Vapor, and through every wall in between at 199 studs. It stays blue with Redline and disappears when the teammate is eliminated. After spectating, it comes back in the next round.
- In a simulation of red-green color blindness (protanopia and deuteranopia), blue stays bright while enemy red turns into a dull olive. Teammates can still be told apart, but enemies stand out much less.
- An enemy who crouched behind low cover, stood behind Vapor or stood inside it could not be seen, outline included. From inside Vapor, nothing outside was visible.
- It stays red around an enemy with Redline, disappears when the enemy is eliminated, and also shows while spectating a teammate.
- It still shows at the lowest graphics setting.
- The glow lasts the whole dash (12 or 13 frames, 15 studs) and the 10 seconds of Redline, for teammates and enemies. Next to the yellow enemy outline, the outlines still show who is who, also in the color blindness simulation.

Not tested: real phones, and players who are color blind. A device with little memory may not load players far away, and then their outline is missing too.

### Names of teammates

`Client/TeammateNames` puts the name of every living teammate above their head, in the ally blue of the outline. Enemies have no name, and neither does the teammate you are spectating. The names Roblox draws itself are turned off for everyone in `Client/OtherPlayers`.

- Walls and smoke hide a name, because it is an ordinary label in the world. A name floats a little above the head, so it can stick out above low cover while the teammate behind it is hidden. Only teammates can see that.
- The lighting darkens such labels. `BRIGHTNESS` makes up for that, so the blue looks the same as the outline.
- **For testing:** pictures taken through the Studio connection show ordinary labels, but leave out labels with `AlwaysOnTop`.

Tested on 2026-12-24 with four players: close by and about 45 studs away, low cover, Vapor, elimination, spectating and the next round.

### Look of the interface

`Client/Style` holds the colors, fonts, panels and buttons that every menu and display shares. New parts of the interface use it too, so they look the same.

- **Menus** (`Style.Menu`) are Ink and almost solid, with Graphite buttons. They lie in front of the crosshair and the other displays.
- **While playing** (`Style.HudPanel`), panels are small and 70% see-through. `Style.HudStroke` puts a solid black edge around the letters, which keeps them readable on any background. Health, ammo, weapons and credits have no panel.
- **Choices:** A white line around a button marks the current choice, so it doesn't depend on a color.
- **Cut corners:** Roblox only has round corners. `Style.Cut` hides the top left and bottom right corners with a diagonal transparency gradient, so no pictures are needed. It works from a size in pixels, so it has to run again if a panel changes size.
- **Fonts:** Fredoka One for headings, Gotham Bold for everything else, including numbers.

Tested on 2026-12-24 with two and three players: all three menus with the mouse, buying, the score, planting, the round messages and spectating. Phones, tablets, TVs and controllers followed on 2026-12-25.

**Other devices:** `Style.Screen` makes every screen with the right size and safe area for the device, and `Controls.Hint` puts the right button in a text. How each device plays, the rules and the tests are in [devices.md](devices.md).

### Elimination feed and scoreboard

`Server/Scores` counts. The numbers are the attributes `Eliminations`, `Deaths` and `Assists` on each Player, and `InRound` says who is still in the round. Clients can't see that for themselves, because they don't receive characters far away. Everything goes back to 0 in warmup, and nothing counts there.

- **Assist:** at least 40 damage (`AssistDamage` in `MatchConfig`) to someone whom a teammate then eliminates in the same round. Flashes, smoke and slowing don't count.
- **Without an attacker,** such as the bomb or a reset, only the death counts. `Match` sees that someone is out in the same step as the shot, maybe before the shot is reported, so `Scores` waits one step before it says nobody did it.
- **Feed:** the attacker, `+1` for an assist, the weapon, a target for a hit on the head, and who was eliminated. Each line stays 6 seconds, five at most, or three on a low screen. Lines with you in them have a white border.
- **Weapon pictures** are made in the client from the models in `ReplicatedStorage.WeaponModels`, as a white shape in a `ViewportFrame`. A new weapon gets one by itself, without an upload.
- **Scoreboard:** a keyboard shows it while **Tab** is held, and the player keeps walking and shooting. Other devices open it with their menu button, which goes straight there while the shop and agent menu are closed. A controller can keep walking. It opens by itself 2.5 seconds after the end of a match.
- **Credits** are only shown for your own team.
- **The player list of Roblox is off,** because it uses Tab and the same corner.

Tested on 2026-12-25 with three players: a shot, a hit on the head, the knife, an assist, the bomb, a reset, someone leaving, shooting while holding Tab, the end of a match and the return to warmup. Ten rows were only checked with copied rows, not with ten players.

### Minimap

`Client/Minimap` draws the whole map from the floors and the cover in `Config/MapPlan`, which are copied from the plan in `Docs/maps`. So a new map needs no picture and no upload. The builder of the map stops with an error if the two differ.

- **Direction:** the start of your own team is always at the bottom. The map turns around when the teams swap sides, and never turns while you walk.
- **Players:** you are white, teammates are ally blue, both with a point that shows where they look. While you spectate, white is the player you watch.
- **Enemies** are a diamond in the chosen enemy color, so it doesn't depend on the color alone.
- **Who sees an enemy:** `Server/Spotting` checks ten times per second. An enemy counts while a living player has them on screen, no wall, smoke or void wall is in between, and the player isn't blinded. It uses the real shape of the screen and the zoom of the scope. Only the team that sees them is told, and all of that team. A diamond stays one second after the last sight and fades.
- **Bomb:** orange. Attackers see who carries it and where it was dropped. Defenders see it once it is planted, as with the marker in the view.
- **Not shown:** during the end of a match, and in warmup on touch and on low screens, where the text about the menus needs the room.
- **Known limit:** the client still receives the positions of all enemies, so this doesn't stop cheats that read them.

Tested on 2026-12-25 with three players: a wall, turning away, smoke, blinding, a teammate on the other side of the map, planting, a dropped bomb, spectating, swapping sides and someone leaving. The 200 lines of sight that ten players would need at most take about 0.5 ms on this computer.

### Settings

**P** opens the settings menu, at any moment of a match and also while spectating. Other devices reach it through their menu button. Changes work at once.

- **Enemy color:** red or yellow, for the outline of enemies and the enemy score.
- **Volume:** a slider from 0 to 100% in steps of 5, for all sounds. The real loudness is the square of it, because half as loud to the ear is far less than half in numbers.
- **Look speed:** a slider for controllers and touch. The mouse follows the setting in the Roblox menu.

- **Adding a setting:** add it to `Shared/Config/SettingsConfig`, with `Options` for buttons or `SliderStep` for a slider, and read it with `Settings.Get` in the client. The menu, the checks on the server and saving follow the list. The ids are saved, so don't rename them.
- **Private:** the server sends settings only to the player they belong to, because they can show that someone is color blind.
- **Saving:** in the data store `PlayerSettings`, under `User_<user id>`, when a player leaves or the server closes. Only changed settings are written, so a failed load never overwrites saved ones.
- **In Studio** saving needs **Enable Studio Access to API Services** (File > Experience Settings > Security). The owner turned it on for Overclocked DEV on 2026-12-24. Leave it off for Overclocked, because tests in Studio would then change the data of real players. The published game does not need it. Without it, nothing is saved in Studio, and the output shows "Could not load settings", which is harmless.
- **Before release:** register the template `User_{UserId}` for this data store in Creator Hub, so Roblox can delete a player's data on request.
- **One menu at a time:** the agent, buy, score and settings menus share a place on the screen. While one is open, clicks beside its buttons do nothing. Without that, they fire the weapon.

Tested on 2026-12-24, alone and with four players: choosing with a real click, switching between the three menus, holding fire while opening a menu, a round, spectating, and that one player's choice doesn't change what another sees. Loading and saving were tested in Studio with the real data store of Overclocked DEV: yellow was saved on leaving, came back on the next visit, and changing it to red was saved too. That was one player and one server at a time.

The volume slider was tested on the same day with the mouse: clicking, dragging past both ends, releasing outside the menu, and saving and loading. Both sliders were tested with touch and a controller on 2026-12-25.

In a simulation of red-green color blindness, the yellow outline stays bright in front of the cream cover, where red almost disappears. With blue-yellow color blindness (tritanopia) it is the other way around, so red suits those players better.

## Map

The map is `Workspace.Map`, saved in the place. It is sent to every player as a whole (`Persistent`), so nobody falls through a floor that has not arrived yet.

| Part of the map | What it does |
|---|---|
| `Visual` | The meshes you see: the plain water, the 109 pieces of the finished Bakery in the folder `bakery_area`, the 311 pieces of the finished Basin in `basin_area`, the 118 pieces of the finished Cold Hall in `cold_hall_area`, the 91 pieces of the finished Quay in `quay_area`, the 193 pieces of the finished Nets and Steps in `nets_area`, the 196 pieces of the finished Laundry and Alley in `laundry_area`, the 163 pieces of the finished Ferry in `ferry_area`, and the 176 pieces of the finished Post Office in `post_area`. No collision, and bullets ignore them. The builder still needs the second model with lighter cover, but nothing of it shows anymore |
| `Collision` | 77 invisible boxes that stop players and bullets |
| `Border` | Invisible walls that stop only players: above buildings and above cover of 8 studs or higher, and along the water |
| `Barriers` | Eight walls for the buy phase, three for attackers and five for defenders. Each has an invisible part on top, up to 60 studs |
| `SiteMarks` | Lines on the floor around both plant areas |
| `fan_windmill` | The windmill, with its own collision boxes |

- **Building it:** `Code/Tools/build_map.luau` makes all of this from the plan in `Docs/maps/`, the collision list and the uploaded model. How to run it is at the top of that file. It replaces the whole map, so change the plan and not the parts.
- **Finished areas:** the table `FINISHED` at the top of the builder says which plain meshes an area replaces. The pieces come from `ServerStorage.MapPieces`, and their places from `<area>.json` and `<area>_pieces.json` in `Blender/models/<area>`. The collision stays that of the plain blocks, so a finished area plays the same. The builder stops with an error when a piece is missing or has another size.
- **Direction:** the uploaded map comes in with a random rotation, like every model. The builder puts it back using the water mesh. No half turn is needed.
- **Barriers:** the simulation switches their collision, on the client and the server. Parts that stand still are not predicted by themselves, so the client asks for it. One set is enough for both teams, because a team can only reach its own.
- **Old test ground:** the baseplate, the spawn pad and the style test models are in `ServerStorage`, in `OldTestGround` and `StyleTest`.
- **Collision groups:** characters are in `Players` and the border walls in `Border`, which only touch each other. That is how shots, Strobes and dropped weapons pass through the border. Turning off `CanQuery` is not enough, because Roblox ignores that on parts that collide. The builder makes the groups, and `Server/Spawner` puts characters in theirs.
- **No climbing:** `Shared/Simulation/Movement` turns off the `Climbing` state on the client and the server. Otherwise Roblox lets players climb each other like ladders.
- **Start lines** are slanted (`Step` in `MapConfig`), so nobody has a teammate in the middle of the screen.
- **Sun:** `ClockTime` 10.25 and `GeographicLatitude` 47.5 put it in the south-east, 55 degrees high. It lights the south and east sides of walls, and nobody looks into it.

### Test results (2026-12-24)

Two multiplayer tests on one computer, with three and two clients. Studio itself adds 50 ms of delay in each direction. A script steered the players along the shortest route while the real W key was held down.

- **Barriers:** a player pushed against the closed wall for 18 seconds and was through within 0.1 seconds after the round went live, without a jump back. Defenders were held too.
- **Walking times** with a rifle, against the plan: Quay 7.7 (7.6), West Drain 10.7 (10.5), Alley 8.3 (8.4), East Drain 11.5 (11.0), defenders to B 6.3 (6.2).
- **Water:** jumping and dashing into the railing did not get a player over it. Jumping and dashing together lifts a player 5.9 studs instead of 4.5.
- **Cover:** four shots at the body behind low cover did nothing, and shots at the head above it eliminated.
- **Bomb:** planted at B, inside the lines.
- **Start positions, warmup and practice targets** are right. No script errors.

A later and stricter test found several problems: [playtest of Boardwalk](playtests/2026-12-24-boardwalk.md).

### The finished Basin, test results (2026-12-24)

Measured in Studio on the uploaded pieces, then tested with three clients run by a script.

- **Rest of the map:** only the four plain meshes of the Basin are gone. Every other part has the same place, size, collision and mesh as before.
- **Floors:** in 5,040 squares, what you see is at most 0.23 studs away from the collision.
- **Lines of sight:** 1,500 looks at player height were compared with the collision, and 10 differ. Seven pass right along an edge, and three started inside a valve, where nobody can stand.
- **Walking:** both drains, both ramps, the four openings, and jumping down over the rim. Nobody got stuck.
- **Shooting:** hits from street to street, from the basin up and from the street down. The rim protects a crouched player from the street behind it, but not a standing one. The west valve, the ice boxes and the windmill stop bullets.
- **Abilities:** Vapor stands across the rim without a gap, and Coolant lies on the basin floor.
- **Barriers** at both drains hold the defenders while buying, and open after it.

| Seen from | Draw calls, plain | Draw calls, finished | Triangles, plain | Triangles, finished |
|---|---|---|---|---|
| M1, over the Basin | 14 | 42 | 11,790 | 42,414 |
| M2, over the Basin | 14 | 39 | 9,866 | 29,888 |
| Basin floor | 15 | 44 | 9,582 | 44,284 |
| A1, at the Bakery | 32 | 35 | 33,918 | 34,258 |

During the test, a client at the rim ran at 57 frames per second with 61 draw calls, while the server and three clients shared one computer. Slower computers and phones are not tested.

### The finished Cold Hall, test results (2026-12-24)

Tested the same way as the Basin.

- **Rest of the map:** only the nine plain meshes of the Cold Hall are gone. Every other part has the same place, size, collision and mesh as before.
- **Floors and cover:** in 2,107 of 2,112 squares, what you see is at most 0.25 studs away from the collision. The other five lie in corners. Roblox's rough shape of a mesh fills those up, but the real triangles leave them free.
- **Lines of sight:** 1,500 looks at player height were compared with the collision, and 30 differ. 27 pass right along an edge. The other three were checked against the real triangles: two end or start against a piece, and one is free, as it should be.
- **Walking:** three routes of 83 to 136 studs, through all three openings and around the cover. Nobody got stuck.
- **Shooting:** hits through all three openings and under the beams. The ice machine, the shelf, the freezer row and the stacked freezers stop bullets. The counter and the cool boxes protect a crouched player, and the counter doesn't protect a standing one.
- **Abilities:** Coolant is clearly different from the gray floor, Vapor fills the entrance from the Alley, and a Strobe flies past the beams.
- **Round:** the barriers at the Alley and the East Drain hold a defender while buying and open after it. The bomb can be planted between the ice machine and the shelf.

| Seen from | Draw calls, plain | Draw calls, finished | Triangles, plain | Triangles, finished |
|---|---|---|---|---|
| North-east corner of the hall | 23 | 60 | 10,804 | 78,214 |

During the test, a client in the opening from the East Drain ran at 60 frames per second with 48 draw calls and 105,088 triangles, players and weapons included. The server and three clients shared one computer. Slower computers and phones are not tested.

### The finished Quay, test results (2026-12-24)

Tested the same way as the Cold Hall.

- **Rest of the map:** only the four plain meshes of the Quay are gone. Every other part has the same place, size, collision and mesh as before.
- **Floors and cover:** in all 1,064 squares, what you see is at most 0.3 studs away from the collision.
- **Lines of sight:** 4,000 looks at standing and crouching height were compared with the collision, half of them into the Bakery. 17 differ, all right along an edge.
- **Walking:** three routes of 91 to 143 studs, from Nets to the Bakery, back, and close along the railing, the stall and the crates. Nobody got stuck.
- **Shooting:** hits along the long line past the stall, and from the Quay into the Bakery. The stall stops bullets, and the crates protect a crouched player but not the head of a standing one.
- **Abilities:** Dash stops at the railing, the stall, the crates and the wall. Coolant and Vapor stand out clearly. A Strobe blinds a player who looks at it, but not one who looks away or stands behind the stall.
- **Round:** the barrier at A1 holds a defender while buying and opens after it. The attackers can walk from Nets through the Quay and plant the bomb at A.

| Seen from | Draw calls, plain | Draw calls, finished | Triangles, plain | Triangles, finished |
|---|---|---|---|---|
| South of the Quay, looking north | 35 | 56 | 27,490 | 64,840 |
| North of the Bakery, looking south | 60 | 75 | 75,342 | 102,310 |

During the test, a client in the south of the Quay ran at 60 frames per second with 71 draw calls and 125,582 triangles, players, weapons, Coolant and Vapor included. The server and three clients shared one computer. Slower computers and phones are not tested.

### The finished Nets and Steps, test results (2026-12-25)

- **Rest of the map:** only the five plain meshes of Nets and Steps are gone. Every other part has the same place, size, collision and mesh as before.
- **Seen against collision:** 2,892 floor squares and 29,878 random looks. No square differs. 57 looks differ right along an edge. One more differed because our test point was inside a building. Roblox's own collision shapes of the big plain models (Ferry, Laundry) and inner corners are not exact, so differences were checked again with the real triangles.
- **Routes:** Ferry through Nets, the street and M1 to the square 142 studs in 9.0 s, the Quay to Ferry 110 studs in 7.1 s, Laundry to Ferry 100 studs in 6.4 s. Nobody got stuck or fell through the floor.
- **Dash:** nine dashes into the walls and into three sides of the spools all stop at the collision.
- **Shooting:** hits through the street, past the spools, through M1, from Laundry and from the Quay through the passage. The spools and the walls stop bullets.
- **Round:** the barriers from Ferry to Nets and to Steps hold a player while buying, also with Dash, and open after it.

Cost to draw, from a camera in Studio:

| View | Draw calls before | After | Triangles before | After |
|---|---|---|---|---|
| Ferry into Nets | 12 | 29 | 5,686 | 22,822 |
| Nets through the street | 15 | 43 | 6,258 | 37,510 |
| Steps through M1 | 26 | 39 | 18,814 | 30,958 |
| Square to Steps | 36 | 39 | 26,764 | 35,600 |
| North of the Bakery, looking south | 75 | 77 | 102,310 | 109,230 |
| South of the Quay, looking north | 56 | 66 | 64,840 | 82,804 |

During the test, a client ran at 38 to 60 frames per second. The server and three clients shared one computer. Showing and hiding the new area in turns gave the same swings, and in Nets the area costs about 1 ms per frame at most, so the low values come from the busy computer. The highest measured value with the area in view was 59.8. Slower computers and phones are not tested.

### The finished Laundry and Alley, test results (2026-12-25)

- **Rest of the map:** only the six plain meshes of Laundry and the Alley and the four thin wall pieces of `nets_area` at x 14 are gone. Every other part has the same place, size, collision and mesh as before.
- **Seen against collision:** 3,178 floor squares and 5,000 random looks, all with the real triangles. No square differs. 21 looks differ, all right along an edge.
- **Routes:** Steps through the street, the yard and the whole Alley into the Cold Hall, Ferry through the yard to Steps 136 studs in 8.6 s, and the Cold Hall back to the yard close along the walls and the cart 190 studs in 13.2 s. Nobody got stuck or fell through the floor. The first route has no time, because our end point was inside the shelf of the Cold Hall.
- **Dash:** eight dashes into the walls, the washing machines and the cart all stop at the collision. A ninth, at the outer corner of the turn, slides around it into the Alley.
- **Shooting:** hits from Steps to the east wall (105 studs), through the Alley (80 studs) and past the cart. The washing machines, the walls and the corner of the turn stop bullets, and so does the cart when both players crouch.
- **Round:** the barriers from Ferry to Laundry and from the Cold Hall to the Alley hold a player while buying, also with Dash, and open after it.

Cost to draw, from a camera in Studio:

| View | Draw calls before | After | Triangles before | After |
|---|---|---|---|---|
| Yard from the south | 13 | 33 | 4,630 | 40,402 |
| Yard from Ferry | 10 | 27 | 3,922 | 29,848 |
| Yard through the street | 35 | 56 | 28,454 | 71,034 |
| Yard through the Alley | 17 | 40 | 11,290 | 58,784 |
| Alley to the yard | 8 | 21 | 3,844 | 12,530 |
| Northern Alley to the turn | 17 | 22 | 5,782 | 9,148 |

During the test, a client in the yard ran at 55 to 58 frames per second with the new area and at 57 to 60 without it, while the server and three clients shared one computer. Slower computers and phones are not tested.

**These numbers depend on whether Studio leaves out what is hidden behind walls.** All tables above were measured while it did. Later on 2026-12-25 it did not, and then the numbers are much higher:

| View, before the starts are finished | Draw calls | Triangles |
|---|---|---|
| Ferry to the north, through Steps | 189 | 367,218 |
| North of the Bakery, looking south | 137 | 223,132 |
| Ferry through the street to Nets | 116 | 187,868 |
| The Post Office to the square | 124 | 240,560 |

Why it differs is not known. So measure before and after in the same session, and use the higher numbers as the worst case. In the running game it does leave them out, see the next test.

### The finished Ferry and Post Office, test results (2026-12-25)

- **Rest of the map:** only the six plain meshes of the two starts and the one thin wall piece of `nets_area` next to Ferry are gone. Every other part has the same place, size, collision and mesh as before. Of the plain blocks, only the water is left.
- **Seen against collision:** 5,912 floor squares and 5,169 random looks, all with the real triangles. No square differs. Three looks differ, all right along an edge.
- **Routes:** nine, from 22 to 206 studs, through all streets of both starts, close along the walls and through the gap of 2 behind the ticket booth. All arrive at full speed, 14 to 16 studs per second. Nobody got stuck or fell through the floor.
- **Dash:** nine dashes into the walls, the booth, the kiosk and the railing all stop at the collision.
- **Shooting:** hits from Steps into the Post Office (95 studs), from the Quay into the street to Nets (86), from the Cold Hall into the Post Office (77), along the booth (95) and through the gap behind it. The booth, the kiosk and the corner of the street stop bullets.
- **Round:** both teams start in the right place. The barriers to Nets, Steps, Laundry and the square hold a player while buying, also with Dash, and open after it.

Cost to draw. In Edit, Studio did not leave out what is hidden behind walls:

| View in Edit | Draw calls before | After | Triangles before | After |
|---|---|---|---|---|
| Ferry to the north, through Steps | 189 | 206 | 367,218 | 444,804 |
| The Bakery to the Post Office | 150 | 175 | 295,860 | 385,116 |
| The Post Office to the square | 124 | 141 | 240,560 | 299,754 |
| Ferry through the street to Nets | 116 | 133 | 187,868 | 222,318 |
| The street to Laundry, from Ferry | 105 | 126 | 173,274 | 211,260 |

In the running game it does leave that out, and the same map costs much less, weapon and players included:

| View in the game | Draw calls | Triangles | Frames per second |
|---|---|---|---|
| Ferry to the north, through Steps | 61 | 67,474 | 50 to 57 |
| The Bakery to the Post Office | 105 | 113,466 | 44 to 50 |
| The yard of the Post Office | 58 | 68,786 | 58 to 59 |

The server and three clients shared one computer. In Ferry the frame rate was the same with and without the two starts (56 and 50), and even without all finished areas it stayed between 53 and 56. So the low values come from the busy computer. Slower computers and phones are not tested, and it is not known whether Roblox leaves out hidden parts there too.

## Rounds

The server runs the match and publishes it as attributes on `Workspace.Match`. Those attributes are the only copy of the state: the server, the simulation and the interface all read them.

| Phase | Ends when | Next |
|---|---|---|
| `Warmup` | Everyone has loaded, both teams have enough players, and a 20 s countdown finishes | `Buy` |
| `Buy` | 30 s pass, or 45 s in the first round of each half | `Live` |
| `Live` | A team is eliminated, or 100 s pass | `RoundEnd` |
| `Live` | The bomb is planted | `Planted` |
| `Planted` | The bomb is defused, it detonates after 45 s, or the defenders are eliminated | `RoundEnd` |
| `RoundEnd` | 5 s pass | `Buy`, or `MatchEnd` |
| `MatchEnd` | 10 s pass | `Warmup` |

- **Teams** keep the fixed names Alpha and Bravo for the whole match, and sides swap between them. Alpha attacks first. In overtime, sides swap every round.
- **Every round respawns everyone** with a fresh character. All combat state lives on the character, so nothing carries over by accident.
- **During the buy phase** players can move, reload and switch weapons, but not shoot or use abilities. Barriers hold both teams, see [Map](#map). The simulation compares its own clock with the published end time, so everything opens on the exact step without a correction.
- **Eliminated players** see through a living teammate's eyes and click to switch. Clients can't read each other's cameras, so the simulation shares each player's vertical aim as the `AimPitch` attribute.
- **Joining mid-match** puts a player on the smaller team, spectating until the next round. If a whole team leaves, the other team wins the match.
- **Bullets pass through teammates** and do no damage to them.

- **Streaming:** clients only receive the world around their own character. The server points an eliminated or waiting player's `ReplicationFocus` at a living teammate, or there would be nothing to spectate.


### Test results (2026-12-23)

Tested with a real server and three to six real clients on one computer, without added lag. Studio starts these from code with `StudioTestService:ExecuteMultiplayerTestAsync`, or by hand through **Test > Clients and Servers**. Phases were shortened, and most eliminations and time-outs after the first round were forced by the test.

- One full match to 7–5 and one overtime from 6–6 to 8–8: sides, spawns, scores and buy times were right in every round checked.
- An overtime win by two was only checked in the rules code, not in a running match. The rules also ended 2,000 simulated random matches on a valid score.
- Movement, jump and fire inputs did nothing during the buy phase, which held players in place at that time. The player who held forward was released one frame after the end time, with no rollbacks.
- Real shots between clients eliminated both opponents and did not hurt a teammate.
- Spectating, joining mid-match and a whole team leaving worked. The late join first showed an empty view, which the streaming rule above fixed.

Not tested yet: ten players, and a full match with added lag.

**Correction:** this test missed two bugs, both fixed while testing the weapons. A player who had been eliminated kept the camera, and the aim, of the place they fell during the whole next round. Their client also logged errors while spectating.

## Bomb

The bomb's state is part of `Workspace.Match`: `BombState`, `BombHolder`, `BombPosition`, `BombSite` and `DefuseCheckpoint`.

- **Carrying:** a random attacker gets the bomb each round. It drops where the carrier is eliminated or leaves, and any attacker picks it up by walking over it. It can't be dropped by choice yet.
- **Planting and defusing** run in the shared simulation, so progress is predicted. Holding E stops movement and shooting. Letting go cancels it.
- **Completion** is decided on the server only and is never predicted.
- **Half defuse:** once a defuse reaches the halfway point, every later attempt that round starts from there.
- **Blast:** everyone within 40 studs is eliminated, on both teams. Walls don't protect yet.
- **How it looks:** `Client/Effects` moves copies of four shapes for 1.6 seconds: two bursts, a ring, 20 puffs and 28 sparks. The ring grows to exactly the 40 studs in 0.4 seconds. Tested on 2026-12-24 with a planted bomb and four players: those at 37 and 39 studs were eliminated, those at 42 and 50 were not.
- **Interface:** everyone sees where a planted bomb is and how long is left. Only attackers see a dropped bomb.

- **Look:** `Client/BombView` shows the bomb on every client from `ReplicatedStorage.EffectModels.Bomb`, with the parts `Body` and `Glow` and the pivot at the bottom center. The server only keeps its position. The light blinks white once per second while the bomb is planted, and twice per second in the last 10 seconds. It stays below three flashes per second for players who are sensitive to them. When dropped or defused, it is dark.
- **Tested on 2026-12-25** with two players: the light follows the timer to within 0.1 seconds, and planting, defusing (7.1 seconds), dropping and the blast work as before.

- **With the real model,** three players on 2026-12-25: clear on both sites, in sun and shade, with the light on and off, and from 29 studs.
- **A dropped bomb is fully visible,** because the body of an eliminated carrier disappears.

## Orbs

Two orbs reward leaving a safe place. The plan and the reasons are in [orbs.md](orbs.md), confirmed by the project owner on 2026-12-25.

- **Rules:** `Shared/Match/Orbs` knows where they are and whether they are free. Holding E runs through `Shared/Simulation/HoldUse`, the same code as planting and defusing, so the player stands still with the gun away. `Server/OrbCaptures` gives the point.
- **State:** `Workspace.Match` has `OrbQuay` and `OrbAlley`: the UserId of who captured it this round, or 0.
- **Values:** `OrbTime` (3 seconds) and `OrbReach` (5 studs) in `MatchConfig`, and the places in `MapConfig`. `build_map.luau` checks that the places match the map plan.
- **Look:** `Client/OrbView` makes both orbs on every client from `ReplicatedStorage.EffectModels.Orb`, with the parts `Core`, `Glow`, `Cage` and `Base`. The cage only turns around the vertical axis, because its bars cross the light when it tilts. They turn faster while someone captures them. After a capture only the base stays, and the same during the buy phase and warmup.
- **Color:** Neon makes a color much lighter, and `#78FFAA` turned almost white. Glowing parts use `#5AA075`, which looks the same as `#78FFAA` on the screen.
- **Sound:** `OrbCapture` is as long as the capture itself, so whoever hears it knows how far it is. The player who captures hears both in their own ears, everyone else within 65 studs hears them from the orb.

### Test results (2026-12-25)

Three real clients, with plain blocks instead of the model:

- **Capturing** took 3.02 seconds and gave one point. The player couldn't walk away meanwhile (0.06 studs).
- **Nothing happened** in the buy phase, after letting go at 1.8 seconds, at a captured orb, from 6.5 studs away, with a full Overclock, and when the player was eliminated halfway.
- **Two players at the same orb:** only the one who started first got the point. The other stopped at once.
- **New round:** both orbs were back.
- **After the bomb was planted,** an orb could still be captured. Planting (4 seconds) and defusing with its saved halfway point still worked.
- **With a Strobe in hand,** starting a capture put it away unused. Firing and pressing C did nothing meanwhile.
- **Sounds,** with two players: they started with the capture, stopped within 0.4 seconds after letting go, and the second one followed about 0.3 seconds after the first ended. A player 15 studs away heard them, one at the other orb didn't.
- **With the real model,** three players at both spots, and later two for the sounds: it looks right, both captures gave a point, and both orbs were back in the next round. The hum lasted 2.97 seconds, and the burst, the 10 sparks and the second sound followed together on both screens. No gap is visible where the base in the Alley crosses a groove in the floor. An eliminated player who watches a teammate sees and hears the capture too.
- **With 200 ms of extra delay,** the bar ran for 3 seconds without flicker, and the message came 0.3 seconds later.

## Economy

Amounts are in [game-design.md](game-design.md) and `Shared/Config/EconomyConfig`.

- **Credits** are the player attribute `Credits`, changed only by the server. A client that edits its own copy changes nothing but its own screen.
- **Buying** is a request to the server, which checks the phase, the item and the credits. Purchases are not predicted.
- **Refunds:** buying something again in the same buy phase returns it. Choosing another item in the same category swaps it and refunds the old one.
- **Between rounds**, survivors keep their weapons, with full magazines, and their remaining shield. Everyone else starts with only the Pistol.
- **Halftime** resets credits, loss streaks and equipment. **Every overtime round** resets credits and equipment.
- **Joining mid-match** gives 800 credits. **Warmup** starts everyone with an AK47 and a heavy shield, and everything in the buy menu is free.

Not built yet: buying for a teammate from the menu. Players can buy a weapon and drop it for them.

### Bomb and economy test results (2026-12-23)

Tested with a real server and two to four real clients on one computer. Phases were shortened. From round 3 on, eliminations and one plant were forced by the test.

- **Buying** with real clicks: buy, refund, swap and refusing an item that is too expensive. Invalid requests and a client that set its own credits to 9,000 got nothing.
- **Payouts:** wins, all three loss steps, plant, elimination, the 9,000 cap, halftime and overtime. The third loss step was only checked in the rules code.
- **Plant and defuse** with a held key: 4.0 s to plant, and 3.5 s to finish a defuse after an earlier attempt passed halfway. Letting go cancelled both. Holding forward while planting did not move the player.
- **Dropping and picking up:** after an elimination and after the carrier left. A defender could not pick the bomb up.
- **Round results:** defused, detonated, time, and defenders eliminated after a plant. Eliminating the attackers after a plant did not end the round.
- One plant with 100 ms of added ping had no rollbacks.

Not tested yet: ten players, buying or defusing with added lag, shooting while planting, joining mid-match with the new economy, and overtime past round 15.

## Recoil

The camera is part of the player's input, so recoil never moves it. Bullets leave the crosshair along the weapon's pattern instead, and the player pulls against it.

## Movement

The prototype uses the default Humanoid and sets `WalkSpeed` in the simulation. Roblox recommends its newer Character Controller Library for new games, but custom abilities in it still need a Studio beta. See the decision under Agents.
