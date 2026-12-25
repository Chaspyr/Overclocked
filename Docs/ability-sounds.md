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

- **Code:** `Client/AbilitySounds` decides when a sound plays, `Client/StrobeView` does that for the Strobe, and `Client/Sounds` plays it. Files, loudness and distances are in `Shared/Config/SoundConfig`. A sound without an ID there is silent.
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

## Order

1. **Trial with four sounds:** done.
2. **The other sounds,** in the style that was chosen: done.
3. **Into the game,** with distances, walls and the volume slider: done.
4. **Test** with several players: done, with stand-ins and with our own sounds.

**The final loudness comes later.** Our own footsteps and gunshots don't exist yet, and abilities can only be balanced against those. The proposal for them is in [movement-and-gun-sounds.md](movement-and-gun-sounds.md).

## Decided

The style, the mix of sources, Blackout across the whole map, the folder `Audio/` and uploading the full set were settled by the project owner on 2026-12-24. Uploads are permanent, so a sound that changes later gets a new ID.
