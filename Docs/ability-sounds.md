# Ability sounds

**Status:** the project owner approved a trial with four sounds and the folder `Audio/` on 2026-12-24. On the same day the owner chose Dash A, Strobe C, Vapor A and Blackout A. The owner then approved uploading the full set and putting it in the game. All 22 sounds are uploaded and play in Overclocked DEV since that day. After a simple playtest on the same day, the owner is happy with them for now. The distances can still change in later playtests.

This started as a proposal. It covers the six abilities of Surge and Haze, and sets rules that later sounds can follow too.

## What the sounds have to do

[game-design.md](game-design.md) says that every ability has a clear sound and a way to counter it. A player who hears an ability should know within half a second **which one** it is and **where** it is.

## Rules

1. **Each agent sounds like one person.** Surge is short, sharp and electric. Haze is soft, slow and full of air. The first half second already tells them apart.
2. **Same sound for everyone.** Both teams hear an ability equally loud from the same distance.
3. **Footsteps come first.** Sounds that keep going are quiet and only reach a short distance, so nobody can hide footsteps behind them.
4. **Sound comes from the right place:** the player for Dash, the canister for Strobe, the cloud for Vapor.
5. **Never only a sound.** Everything important can also be seen, for players who can't hear well or play without sound.
6. **Playful, not silly.** A spring in Dash and a kettle in Blackout fit the art style. No voices, jokes or cartoon noises that get annoying after ten rounds.

## The sounds

The longest sight line on Boardwalk is 126 studs, and the map is 228 × 212 studs.

### Surge

| Moment | Sound | Heard up to |
|---|---|---|
| **Dash** | A spring snapping loose, then a short rush of air | 70 studs |
| **Strobe** thrown | The click of the pull ring | 30 studs |
| **Strobe** bounces | A light metal tick, slightly different each time | 50 studs |
| **Strobe** goes off | A dry electric crack, without a deep boom, so it never sounds like the bomb | 100 studs |
| **Blinded** | A thin ringing that fades as sight comes back | Only the blinded player |
| **Redline** starts | Jumper cables sparking, then a motor revving up | 100 studs |
| **Redline** runs | A quiet, fast electric hum around Surge | 30 studs |
| **Redline** gets longer | The motor revs up once more, briefly | 30 studs |
| **Redline** ends | The motor winding down | 30 studs |

- **Blinded players still hear everything else.** Listening is what they have left, so the ringing stays quiet.
- **Surge's own Redline** has no feedback yet, because Surge can't see their own glow. The hum and the winding down solve the sound half of that.

### Haze

| Moment | Sound | Heard up to |
|---|---|---|
| **Vapor** appears | A deep, soft puff of steam | 70 studs |
| **Inside Vapor** | A soft hiss | Only inside |
| **Vapor** disappears | A short sigh of air | 40 studs |
| **Coolant** spreads | A spray, then ice crackling outwards. It lasts exactly the half second before the slowing starts | 70 studs |
| **Coolant** lies there | Now and then a soft creak of ice | 25 studs |
| **Coolant** ends | Ice cracking once | 40 studs |
| **Blackout** rises | A kettle whistle that sinks into a very low tone, as if the power goes out | The whole map |
| **Blackout** stands | A low, empty hum along the wall | 25 studs |
| **Blackout** ends | The low tone rises back and stops | 100 studs |

- **Blackout is the only sound for the whole map.** The wall is 120 studs long and 40 high, so players far away can usually see it too.
- **Haze stays hidden.** Vapor and Coolant sound where they land, not where Haze stands. Only Blackout starts at Haze.

### For the player themselves

| Moment | Sound |
|---|---|
| Overclock is ready | Two short, rising notes, once |
| Ability can't be used | A dull, soft tick |

That is 20 sounds, or 22 files, because the Strobe's bounce has three versions.

## Where the sounds come from

| Source | For | Against |
|---|---|---|
| **Professional library** in the Creator Store (Pro Sound Effects) | Real recordings, free to use in Roblox games | Hard to search. Nothing made for our abilities |
| **Made by us**, calculated by a script | Fits exactly, belongs to the project, and is easy to change | Good for electric tones, hum and air. Weak for real materials, such as ice and metal |
| **Other sounds in the Creator Store** | A lot of choice | Not safe. A search turned up sounds from Counter-Strike, Call of Duty and Mario |

**Proposal:** use the library for real materials and make the rest ourselves. Never use sounds from other uploaders in the store, even when they have a verified account, because the Call of Duty sound came from one.

Found in the library so far. I chose these by their description and length, and nobody has listened to them yet:

| For | Name | ID | Length |
|---|---|---|---|
| Coolant spreads | Ice Freeze Large Piece Crackles 3 | `9125611419` | 2.5 s |
| Strobe bounces | Metal Container 2 | `9116546109` | 2.6 s |
| Vapor appears | Air Regulator Scuba Tank 4 | `9113073932` | 5.3 s |
| Blackout stands | Metallic Glow, Deep Ticking Bassy Hum 1 | `9125674129` | 13.5 s |

A spring, a rush of air, an electric crack and a motor did not turn up there. Those are the ones to make ourselves.

**Important:** I can't hear. I can measure length, loudness and distance, but whether a sound is good is up to the project owner.

## How it works in the game

- **Code:** `Client/AbilitySounds` decides when a sound plays, `Client/ThrownView` does that for the Strobe, and `Client/Sounds` plays it. Files, loudness and distances are in `Shared/Config/SoundConfig`. A sound without an ID there is silent.
- **Roblox's newer audio objects** (`AudioPlayer`, `AudioEmitter`, `AudioListener`), which Roblox recommends over the old `Sound`.
- **Where we listen:** at the camera, so a spectator hears what the watched player hears.
- **Distance:** full loudness up to 8 studs, or a quarter of the range if that is less. From there it fades to nothing at the distance in the tables above. Blackout never gets quieter than 30%.
- **Walls muffle sound:** behind a building or high cover, high tones are 24 decibels quieter, middle tones 9 and low tones 3. Low cover doesn't muffle. Blackout rising goes through walls, because the whole map has to hear it.
- **Why not Roblox's own muffling:** measured from one spot on Boardwalk, it let sound bend around buildings almost without loss. Eleven places behind a building or cover, 63 to 193 studs away, lost at most 2.2 decibels of their high tones.
- **Only a picture for the ears:** every client plays the sounds itself. The server's decisions don't change. The server only counts how often a Strobe has bounced.
- **Timing:** your own Dash and Redline sound at once. Those of others sound at the moment you see them, or sound and picture would not match.
- **Your own sounds** come from no direction, or they would move around while you turn.
- **Once per use:** a correction from the server never plays a sound twice.
- **New round:** loops stop, and abilities that are cleared away make no ending sound.
- **Volume:** a slider in the settings menu.
- **Files** are in the folder `Audio/`, with the script that makes them. The main session keeps that folder. The IDs of uploaded sounds go in [assets.md](assets.md).

### Test results (2026-12-24)

Two tests with three players, with library recordings as stand-ins for our own sounds:

- **Moments:** every ability sound played once and at the right moment, also with Strobe, Blackout, Redline, Vapor and Coolant right after each other. Afterwards nothing was left behind, also after a new round.
- **Walls:** the start of Redline measured 0.141 at 34 studs in the open, 0.111 at 46 studs over low cover, and 0.044 at 40 studs behind a silo.
- **No script errors** on the consoles that were checked.

A third test with three players, with our own 22 sounds:

- **All 22 play,** each at the right moment, and they load with the same length as the files. The loudness was measured for everything together. Quiet sounds that always played together with louder ones, such as Blackout's hum and Coolant's creaking, were not measured on their own.
- **Spectating:** the watching player hears the ringing and Redline of the player they follow, just like that player does.
- **Redline after an elimination:** the end isn't muffled and stays where the player stood. In the earlier tests, the body fell into the floor and muffled it.
- **New round:** Vapor and Coolant stop at once, without an ending sound, and nothing is left behind.
- **To tune later:** close by, Strobe and Blackout reach a peak of 1.12 to 1.14 at full volume, together with the other sounds of that moment. Above 1 a sound can distort. That belongs to the final loudness.
- **Not tested yet:** added ping, and how a slower computer handles it. Nobody has judged how the sounds feel during a real match.

## The trial

Open `Audio/trial/listen.html` to listen. All 12 sounds are made by `Audio/trial.py`, without recordings.

**Chosen by the project owner:** Dash A, Strobe C, Vapor A and Blackout A.

| Sound | A | B | C |
|---|---|---|---|
| **Dash** | Clear spring, then a rush of air | Mostly air, with a little spring | Electric: a zap with sparks and air |
| **Strobe goes off** | Dry crack with loose sparks | Crack with a buzzing arc, like welding | Pop with a glassy ring, like an old camera flash |
| **Vapor appears** | One deep, soft puff | A valve hisses first, then the puff | Two round puffs, small and large |
| **Blackout rises** | Kettle whistle that sinks into a low tone | Short whistle, a machine running down, silence, one low hit | Two whistles that rub against each other and sink |

- **Lengths:** Dash and Strobe 0.5 to 0.7 seconds, Vapor 1.5 to 1.6, Blackout 3.6 to 4.2.
- **Fair comparison:** the versions of one sound are equally loud.
- **To change a sound:** change its numbers in the script and run it again, as described at its top. It always gives the same files.

## The full set

Open `Audio/sounds/listen.html` to listen. `Audio/make_sounds.py` makes all 22 files in `Audio/sounds/`, in the style of the four chosen sounds and without recordings.

- **Loudness:** the page plays every sound at a first guess of its loudness in the game, heard from close by. The files themselves are as loud as they can be, and the game sets the volume.
- **Repeating sounds** (Redline runs, Inside Vapor, Blackout stands) join without a seam. Coolant's creaking lasts 8 seconds, just like the field, so it plays once.
- **Coolant spreads:** the largest crack comes after exactly half a second, when the slowing starts.
- **Self-made instead of the library:** the plan was to use recordings for the ice, the bounce and the hum. The self-made versions come first, so the whole set can be judged as one. The recordings listed above remain the alternative.

## Ping and Patch

**Status:** trial sounds made on 2026-12-25. On 2026-12-26 the project owner chose Pulse A, Jolt B, Packet Loss C, Tripwire B, Barrier A and Firewall B, and approved uploading the full set of 12 files. They play in Overclocked DEV since that day. While they fly, Pulse and Jolt use the throw and the bounce of the Strobe.

### The trial

Open `Audio/trial_ping_patch/listen.html` to listen. All 18 files are made by `Audio/trial_ping_patch.py`, without recordings.

**Two people:** Ping sounds like signals and radio. Patch sounds like a workshop and a sewing box.

| Ability | You hear | A | B | C |
|---|---|---|---|---|
| **Pulse** | It scans, a scanned enemy is told, it is shot | Sonar: one round, clear tone that comes back from the walls | Radio: searches between the stations, then three rising notes | Scanner: quick ticks and a glassy sweep |
| **Jolt** | It goes off | Spring: a thud and a large spring that wobbles | Phone: a huge phone that buzzes over a table | Quake: beats that shake the ground, and everything loose rattles |
| **Packet Loss** | The wave, for 3 seconds | Bad connection: a chord that breaks up | Dial-up: two old modems that drown in noise | Pulse wave: heavy beats that roll away and get lower |
| **Tripwire** | It is placed, Patch's team is warned, the enemy is told | String: a wire that rings like a guitar | Shop bell: the bell above the door of his workshop | Sewing machine: fast stitches, a cut thread, torn cloth |
| **Barrier** | It unfolds in 1 second, it is shot down | Steel panels: fold out one by one and lock | Roller shutter: rattles and slams shut | Wooden jack: cranked up with a ratchet |
| **Firewall** | It goes up, it disappears | Cloth: thrown open, snaps tight and hums | Grid: the lines switch on one after the other | Gas stove: three clicks, and a wide flame catches |

- **One letter per ability** decides all its moments, 12 sounds in total.
- **Fits the game:** the last panel of the Barrier locks after exactly 1 second, when it starts to stop players, and Packet Loss can be heard until its wave ends.
- **Fair comparison:** the versions of one ability are equally loud.
- **Checked by measuring:** no file clips, none stops abruptly, everything stays audible on small speakers, and the script always gives the same files.
- **Compared with every sound in the game.** The first versions of a breaking Barrier started like a gunshot, Quake was like the bomb, and two sounds of Pulse were like a bullet that flies past. Those were made again. The comparison is rough, so listening decides.

### The full set

Open `Audio/sounds/listen_ping_patch.html` to listen. `Audio/make_ping_patch_sounds.py` makes the 12 files in `Audio/sounds/`.

| Sound in `SoundConfig` | File | Seconds | Volume | Who hears it |
|---|---|---|---|---|
| `Pulse` | `pulse.wav` | 1.4 | 0.39 | Everyone within 70 studs |
| `Scanned` | `scanned.wav` | 0.85 | 0.38 | Only the scanned enemy |
| `PulseBroken` | `pulse_broken.wav` | 0.6 | 0.51 | Everyone within 50 studs |
| `Jolt` | `jolt.wav` | 1.5 | 0.99 | Everyone within 70 studs |
| `PacketLoss` | `packet_loss.wav` | 3.2 | 0.81 | The whole map |
| `Tripwire` | `tripwire.wav` | 0.9 | 0.93 | Everyone within 30 studs |
| `TripwireAlarm` | `tripwire_alarm.wav` | 1.2 | 0.62 | Only Patch's team |
| `Tripped` | `tripped.wav` | 0.9 | 0.81 | Only the enemy who is caught |
| `Barrier` | `barrier.wav` | 1.5 | 1.03 | Everyone within 70 studs |
| `BarrierBroken` | `barrier_broken.wav` | 1.5 | 0.70 | Everyone within 70 studs |
| `Firewall` | `firewall.wav` | 1.6 | 0.69 | Everyone within 100 studs |
| `FirewallEnd` | `firewall_end.wav` | 1.0 | 0.37 | Everyone within 70 studs |

- **Checked by measuring:** no file clips, none stops abruptly, and the script always gives the same files. On small speakers, such as those of a phone, each loses at most 1.5 decibels.
- **To listen for:** the alarm of the Tripwire has a pitch close to the beep of the bomb. The alarm is six uneven strokes of a bell and the bomb is one even beep, so they should stay apart.

**Tested on 2026-12-26** with three players, and the sounds each of them heard were recorded:

- **All 12 play once and at the right moment.** The last panel of the Barrier locks as the wall becomes solid.
- **Only the right players hear the warnings:** the enemy who is scanned or caught, and both teammates for the alarm, also from the other side of the map.
- **Shooting** the scanner and the wall makes their breaking sounds. A new round clears wires, walls and screens without any sound.
- **Loud moments:** a Barrier 5 studs away reached a peak of 1.16 together with other sounds. The limiter in `Client/Sounds` turns such peaks down, so they don't distort.
- **Devices:** by tapping on a small phone (Ping) and a tablet (Patch), and on console and handheld screens. A real phone speaker and a controller were not tried.
- **Nobody has judged** the sounds during a real match yet.

## Loop and Banner

**Status:** on 2026-12-26 the project owner chose Undo A, Kick B, Refresh B, Pop-up A, Mute B and Incognito C. The full set of 13 files is made. The owner then approved uploading it, and all 13 play in Overclocked DEV since that day.

Open `Audio/trial_loop_banner/listen.html` to listen. All 18 files are made by `Audio/trial_loop_banner.py`, without recordings.

**Two people:** Loop sounds like tapes, air and stunts. Banner sounds like wood, cloth and theater.

| Ability | You hear | A | B | C |
|---|---|---|---|---|
| **Undo** | He puts the tape down, he jumps back, someone shoots the tape | Cassette: into the slot, rewound at full speed, and tape that runs out of its case | Record: the needle drops, the record is pulled back by hand, and the needle skids off | Bungee: a rope is clipped on, pulls tight and shoots him back, or snaps |
| **Kick** | The blast of air | Piston: shoots out with a hiss and slides back in | Air cannon: one round, deep blow and the wind behind it | Stage door: kicked open with a boot, and the draught |
| **Refresh** | It starts, an elimination gives health, it ends | Tape player: the reels get up to speed with a warm chord | Workout tape: a synthesizer from the eighties that runs up | Drum roll: what a stunt show plays before the jump, and the crash |
| **Pop-up** | The sign opens, someone closes it | Folding screen: wooden panels that clap open and fall shut | Pop-up book: a page that swings up with a pop and is crumpled | Shop sign: a sheet of tin that swings up and rattles down |
| **Mute** | Everything goes quiet, the sound comes back | Felt: a heavy cloth flops down, and all sound sinks into it | Piano: a chord that is put out at once | Television: a switch, and the sound falls away to a dot |
| **Incognito** | The dome closes, it opens | Theater curtain: rings on a rail, and a heavy curtain that falls | Umbrella: a giant one that opens with one deep blow | Bell jar: a huge glass that is put over everything |

- **One letter per ability** decides all its moments, 13 sounds in total.
- **Fits the game:** Loop lands after exactly 0.3 seconds, when he is back at his tape, and the felt lies down after 0.3 seconds, when it starts to silence.
- **Fair comparison:** the versions of one ability are equally loud.
- **Checked by measuring:** no file clips, none stops abruptly, and the script always gives the same files. On a small speaker, only the end of the Drum roll gets clearly quieter, by 5 decibels.
- **Compared with the 104 finished sounds.** The first versions of two Kicks and of the snapping rope were like gunshots, and the tape player ended like Redline. Those were made again. The comparison is rough, so listening decides.
- **Solved in the game:** Mute doesn't silence its own sound.

### The full set of Loop and Banner

Open `Audio/sounds/listen_loop_banner.html` to listen. `Audio/make_loop_banner_sounds.py` makes the 13 files in `Audio/sounds/`. The distances are a proposal, in line with the other agents.

| Sound in `SoundConfig` | File | Seconds | Volume | Who hears it |
|---|---|---|---|---|
| `Undo` | `undo.wav` | 0.55 | 0.82 | Everyone within 30 studs |
| `UndoReturn` | `undo_return.wav` | 0.8 | 0.92 | Everyone within 70 studs |
| `UndoBroken` | `undo_broken.wav` | 0.7 | 0.74 | Everyone within 50 studs |
| `Kick` | `kick.wav` | 1.0 | 0.96 | Everyone within 70 studs |
| `Refresh` | `refresh.wav` | 1.7 | 0.97 | Everyone within 100 studs |
| `RefreshHeal` | `refresh_heal.wav` | 0.6 | 0.54 | Everyone within 30 studs |
| `RefreshEnd` | `refresh_end.wav` | 0.9 | 0.57 | Everyone within 30 studs |
| `PopUp` | `pop_up.wav` | 0.95 | 1.05 | Everyone within 70 studs |
| `PopUpClosed` | `pop_up_closed.wav` | 0.8 | 0.86 | Everyone within 70 studs |
| `Mute` | `mute.wav` | 1.0 | 1.00 | Everyone within 50 studs |
| `MuteEnd` | `mute_end.wav` | 0.8 | 0.53 | Everyone within 40 studs |
| `Incognito` | `incognito.wav` | 1.9 | 1.13 | Everyone within 100 studs |
| `IncognitoEnd` | `incognito_end.wav` | 1.2 | 0.97 | Everyone within 70 studs |

- **Different from the trial:** the peaks at the start of `Refresh` and `Incognito` are rounded off, because they would go above full volume. The dome is also a little quieter.
- **Checked by measuring:** no file clips, none stops abruptly, and the script always gives the same files. On small speakers, each loses at most 2.5 decibels.
- **On the felt of Mute,** Mute and Incognito are always heard. The other sounds of Loop and Banner are silent there.
- **Going back with Undo** sounds at the tape, so whoever waits there hears him coming. It stops when the return is cancelled.
- **A new round** clears signs, felt, domes and tapes without a sound.
- **Tested on 2026-12-26** with a real server and three real clients: each sound played once, at the right moment and with the right length for all three players, also when Loop was eliminated during Refresh. Players 125 studs away didn't hear the endings. There were no script errors. The devices are in [devices.md](devices.md).
- **Not tested:** a real speaker or headphones, and how loud they are next to a real fight.

## Byte and Branch

**Status:** on 2026-12-26 the project owner chose Mouse A, Playback C, Multitask C, Recovery C, Tangle B and Safe Mode C. The full set of 15 files is made. Nothing is uploaded yet, and the abilities are silent in the game until then.

Open `Audio/trial_byte_branch/listen.html` to listen. All 18 files are made by `Audio/trial_byte_branch.py`, without recordings.

**Two people:** Byte sounds like tin toys, clockwork and small speakers. Branch sounds like plants, clay, water and cable.

| Ability | You hear | A | B | C |
|---|---|---|---|---|
| **Mouse** | It drives, it finds an enemy, someone shoots it | Wind-up toy: fast clockwork, two tin squeaks, and a spring that jumps out | Music box: a small tune while it drives, a quick jump upwards, and teeth that break off | Friction motor: a toy car that was pulled back, a rubber squeak, and a flywheel that runs down |
| **Playback** | It switches on, someone shoots it | Tin radio: a knob and a short crackle, and a radio that dies | Amplifier: a plug with a soft pop and a hum, and a squeal | Toy robot: two happy blips that tumble over each other when it breaks |
| **Multitask** | Five mice are let go, what an enemy hears when one holds on | Large key: five turns of a ratchet, and tin teeth that snap shut | Tin drum: a toy drummer who counts in five mice, and a roll that stumbles | Clock shop: five clocks that start and strike, and a clock that runs wild |
| **Recovery** | The plant grows, it heals, someone shoots it | Watering can: water in the pot, single drops, and a pot that falls apart | Thumb piano: warm notes that climb, two calm notes, and they fall with the pot | Growing: a stem that stretches, a calm breath, and it is torn |
| **Tangle** | The cable is laid down, an enemy is caught, someone shoots it | Cable reel: loops that fall off the roll, a cable that pulls tight, and one that is cut | Vine: something that creeps, wraps around a leg, and is torn off | Power cable: a plug and a hum, a buzz around the leg, and a short circuit |
| **Safe Mode** | Everyone close to her is protected, it runs out | Greenhouse: glass windows that close and ring together, and open again | Safe start: an old computer that starts with a warm chord, and switches off | Singing bowl: one deep, calm stroke, and a hand that ends it |

- **One letter per ability** decides all its moments, 15 sounds in total. The five mice of Multitask drive with the sound that is chosen for Mouse.
- **Playback stays believable:** only whoever is close should hear that it switches on, and that is over before the fake sounds start, half a second after it lands. The proposal is 15 studs.
- **Fair comparison:** the versions of one ability are equally loud.
- **Checked by measuring:** no file clips, none stops abruptly, nothing gets more than 3 decibels quieter on a small speaker, and the script always gives the same files.
- **Compared with the 117 finished sounds.** The first versions of the cable were like footsteps, being caught was like someone drawing a gun, and the music box started like Ping's Pulse. Those were made again. The comparison is rough, so listening decides.
- **For the full set:** the driving and the healing have to repeat without a seam. They do, see below.

### The full set of Byte and Branch

Open `Audio/sounds/listen_byte_branch.html` to listen. `Audio/make_byte_branch_sounds.py` makes the 15 files in `Audio/sounds/`. They were uploaded on 2026-12-26 and play in Overclocked DEV. The IDs are in [assets.md](assets.md).

| Sound in `SoundConfig` | File | Seconds | Volume | Who hears it |
|---|---|---|---|---|
| `MouseDrive` | `mouse_drive.wav` | 2.0, repeats | 0.48 | Everyone within 40 studs, for every driving mouse |
| `Found` | `found.wav` | 0.55 | 0.30 | Only the enemy who is found |
| `MouseBroken` | `mouse_broken.wav` | 0.8 | 0.42 | Everyone within 50 studs |
| `Playback` | `playback.wav` | 0.48 | 0.50 | Everyone within 15 studs |
| `PlaybackBroken` | `playback_broken.wav` | 0.85 | 0.47 | Everyone within 50 studs |
| `Multitask` | `multitask.wav` | 1.6 | 0.65 | Everyone within 100 studs |
| `Grabbed` | `grabbed.wav` | 0.95 | 0.75 | Only the enemy a mouse holds on to |
| `Recovery` | `recovery.wav` | 1.3 | 0.73 | Everyone within 40 studs |
| `RecoveryHeal` | `recovery_heal.wav` | 4.0, repeats | 0.25 | Everyone within 25 studs, while the plant heals |
| `RecoveryBroken` | `recovery_broken.wav` | 1.0 | 0.57 | Everyone within 50 studs |
| `Tangle` | `tangle.wav` | 0.95 | 0.49 | Everyone within 30 studs |
| `Tangled` | `tangled.wav` | 1.0 | 0.84 | Only the enemy who is caught |
| `TangleBroken` | `tangle_broken.wav` | 0.8 | 0.47 | Everyone within 50 studs |
| `SafeMode` | `safe_mode.wav` | 2.0 | 0.78 | Everyone within 100 studs |
| `SafeModeEnd` | `safe_mode_end.wav` | 0.95 | 0.56 | Everyone within 70 studs |

- **Different from the trial:** only the driving and the healing were made again, so they can repeat. The healing breathes once per second, as in the trial.
- **Seams measured:** the tick at the start of `MouseDrive` is as strong as the same tick at six other places, and the join of `RecoveryHeal` lies in the quietest moment between two breaths.
- **Checked by measuring:** no file clips, none stops abruptly, and the script always gives the same files. On small speakers, each loses at most 2.9 decibels.
- **Compared with all other sounds in the game:** none is very alike. The closest are the starts of `Grabbed` and `RefreshEnd`, and those of `SafeModeEnd` and `Dash`. The comparison is rough, so listening decides.
- **Five mice:** each mouse of Multitask plays at 0.55 of the volume. By calculation, all five together are 1 decibel louder than one normal mouse, and at most 2.2.
- **Playback** sounds when the speaker lands, and is over before the fake sounds start.
- **Mute** silences all of them on its felt, except `Found`, `Grabbed` and `Tangled`, which only the victim hears.
- **Safe Mode ends** once for everybody, also when several players lose the protection together. It also sounds when the protection of one player is shot away.
- **A new round** clears everything without a breaking or closing sound. That went wrong at first, for the abilities of all agents, see [technical-design.md](technical-design.md).
- **Tested on 2026-12-26** with a real server and three real clients: all 15 played at the right moment, and the three for a victim only with the victim. Someone about 29 studs away didn't hear the speaker land, and someone 140 studs away didn't hear Safe Mode. On a Mute, the mouse, the speaker, their breaking and the placing of the cable were at zero. There were no script errors. The devices are in [devices.md](devices.md).
- **Not judged yet:** the loudness on real speakers, because nobody has listened to them in the game.

## Order

1. **Trial with four sounds:** done.
2. **The other sounds,** in the style that was chosen: done.
3. **Into the game,** with distances, walls and the volume slider: done.
4. **Test** with several players: done, with stand-ins and with our own sounds.

**The final loudness comes later.** Our own footsteps and gunshots don't exist yet, and abilities can only be balanced against those. The proposal for them is in [movement-and-gun-sounds.md](movement-and-gun-sounds.md).

## Decided

The style, the mix of sources, Blackout across the whole map, the folder `Audio/` and uploading the full set were settled by the project owner on 2026-12-24. Uploads are permanent, so a sound that changes later gets a new ID.
