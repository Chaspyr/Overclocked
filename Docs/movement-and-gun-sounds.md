# Footstep and gunshot sounds

**Status:** the project owner approved the trial with four sounds on 2026-12-24. On the same day the owner chose Running B, AK47 A, M4 C and Sniper A. All 50 sounds are uploaded and in Overclocked DEV, including the hit sounds. They are tested with three players run by a script. After a simple playtest on 2026-12-24, the owner is happy with how they sound for now. The distances and numbers can still change in later playtests.

It covers moving, the eight guns, the knife and being hit. It follows the rules of [ability-sounds.md](ability-sounds.md). The sounds of the bomb, the menus and the end of a round are in [match-sounds.md](match-sounds.md).

## Solved first: Roblox's standard sounds are off

Overclocked DEV played the standard sounds that Roblox gives every character. The running sound was just as loud while running, walking and crouching, reached 150 studs, and skipped our volume slider and walls. So walking gave no advantage.

**Off since 2026-12-24,** on the project owner's choice. `Client/StandardSounds` removes Roblox's script and the sounds it already made. Our own footsteps replace them. Being eliminated makes no sound for others.

- **Tested with two players:** no standard sound is left, not from yourself, not from the other player, and not after an elimination or in a new round. Our own Dash still sounds, also from the other player.
- **Why from our own code:** the usual way is a replacement script in `StarterPlayerScripts`. Roblox overwrites that with its own copy when the game starts, which others [reported too](https://devforum.roblox.com/t/rbxcharactersounds-overwrites-itself-in-starterplayerscripts/4871930).

## What the sounds have to do

1. **Footsteps tell where someone is.** You hear direction, distance, and whether there is a wall in between.
2. **Gunshots tell which gun it is,** and where the fight is.
3. **Your own gun feels good,** round after round, without tiring your ears.

## Rules

1. **Footsteps win from everything except a gunshot.** Shots are loud but short, so steps can be heard again right after.
2. **Same for everyone.** Teammates and enemies are equally loud, and so is every agent. Nobody picks an agent for quiet shoes.
3. **Running can be heard, walking and crouching can't.** There is nothing in between that players have to guess.
4. **Your own steps are half as loud,** so you can still hear others.
5. **Never only a sound,** for players who can't hear well. Footsteps are the exception. See the open decisions.
6. **Real weight, clean shape.** Guns sound serious and plain, like their models. The playful part stays with the abilities.

## Moving

| Moment | Sound | Heard up to |
|---|---|---|
| **Running** | A soft rubber sole with a dull pat, in six versions, so it never sounds like a machine | 65 studs |
| **Landing** from a jump or a drop | One heavier thud with both feet, in two versions | 65 studs |
| **Walking, crouching** | Nothing | – |

- **65 studs** is about four seconds of running with a rifle. That is enough warning to turn around, but the two sites are about 180 studs apart, so nobody hears one from the other.
- **One step every 5.5 studs.** That gives 3.3 steps per second with a knife or pistol, 2.9 with a rifle and 2.5 with the Sniper or LMG. You can hear that someone carries something heavy.
- **Tapping the keys doesn't help.** The game remembers the distance between two short runs.
- **Coolant** halves all speeds. Running through it is still heard, and walking through it still isn't.
- **During a Dash** there are no steps, only the sound of the Dash.
- **Jumping into the basin** is heard. Walking down a ramp isn't.
- **One kind of ground first:** stone. Metal gratings in the drains would be a good second one, because the sound then tells where someone is. That can wait until those areas are built.

## Guns

From loud to quiet:

| Gun | Shot | Heard up to |
|---|---|---|
| **Sniper** | A hard crack with a long, rolling end | The whole map |
| **Shotgun** | A wide, dark blast that presses more than it cracks | The whole map |
| **Desert Eagle** | A heavy bang with a barrel that rings after it | The whole map |
| **LMG** | Deep and rattling, with the ammo belt | The whole map |
| **AK47** | A dry, low crack with a wooden knock | The whole map |
| **Pistol** | A short, bright pop | The whole map |
| **MP5** | Light, hollow and fast, with more clicking than booming | The whole map |
| **M4** | A short, high spit, like a valve | 60 studs |

- **The whole map** means that a shot never gets quieter than 15%. Far away or behind buildings mostly the deep part is left, so you can tell near from far.
- **The M4 is the exception.** Enemies don't see its bullet lines, and beyond 60 studs they don't hear it either. That is its reason to exist next to the AK47.
- **Blackout** also reaches the whole map.
- **Three versions** for the four automatic guns and the Pistol, or a long burst sounds like a machine. One version for the three slow guns.

### Everything around the shot

| Moment | Sound | Heard up to |
|---|---|---|
| **Reloading** | Three separate clicks: magazine out, magazine in, bolt or slide | 30 studs |
| **Shotgun** | One click per shell, and the pump after each shot | 30 studs |
| **Sniper** | The bolt, worked by hand after each shot | 30 studs |
| **Drawing** a gun or the knife | A short rustle with a click | 20 studs |
| **Empty magazine** | A dry click | Only you |
| **Knife** cuts | A short swish | 20 studs |
| **Knife** hits | A dull thud | 40 studs |

The clicks are separate because they then follow the hands on the screen, also when Redline makes reloading faster. If you stop halfway, the rest simply doesn't play.

### Hitting and being hit

| Moment | Sound | Heard by |
|---|---|---|
| You hit someone | A short, dull tick | Only you |
| You hit a head | A higher, clear tick | Only you |
| You eliminate someone | The tick with a short, low note | Only you |
| You are hit | A dull knock | Only you |
| A bullet just misses you | A short snap, on the side where it passes | Only you |
| A bullet hits a wall | A small, dry tap | 30 studs |

An M4 bullet that just misses makes the snap as well. The shooter stays hidden, but you know that someone is shooting at you. An enemy's M4 bullet that hits a wall makes no tap, because the server keeps the path of those bullets secret.

## How many files

| Group | Files |
|---|---|
| Steps and landing | 8 |
| Shots | 18 |
| Reloading, pump and bolt | 9 |
| Drawing and the empty click | 4 |
| Knife | 3 |
| Hitting, being hit, misses and walls | 8 |
| **Total** | **50** |

Pistols share their reload clicks, and so do the larger guns. Uploads are free: Roblox allows 100 audio files per 30 days, or 2,000 with a verified account. With the 22 ability sounds that makes 72. I don't know which limit applies to your account.

## Where the sounds come from

| Source | For | Against |
|---|---|---|
| **Made by us,** with the script we already have | Fits exactly, belongs to the project and is easy to change | Weak for real materials. A footstep is the hardest one |
| **Professional library** in the Creator Store (Pro Sound Effects) | Real gun recordings, free to use in Roblox games | No usable footsteps found. Many files hold several shots, and we can only play a part of them, not edit them |
| **Free sounds from outside Roblox** with a public domain license (CC0) | Real footsteps, which we may edit and upload | The license has to be checked for each file |
| **Your own recording** | Real, and certainly ours | Needs a quiet place, a phone and hard shoes |
| **Other sounds in the Creator Store** | A lot of choice | Not safe. The search again gave copies from Counter-Strike, Call of Duty and other games |

**Proposal:** make everything ourselves first, so it sounds like one whole. If the self-made footstep isn't good enough in the trial, use a CC0 recording or your own.

Real recordings in the library to compare with. I chose them by description, and nobody has listened to them yet:

| Compare with | Name | ID | Length |
|---|---|---|---|
| AK47 | Assault Rifle 14 (an M4A1 in bursts) | `9113184771` | 4.5 s |
| M4 | Pistol Single Shots 2 (silenced 9mm) | `9117399110` | 4.7 s |
| Desert Eagle | Revolver Standard Bullets 2 | `9118162823` | 3.0 s |
| Shotgun | 12 Gauge Shotgun 2 | `9112912191` | 3.4 s |
| Reloading | Ppsh Burp Gun 1 | `9117889370` | 3.4 s |

A single sniper shot didn't turn up. Places to look for CC0 footsteps are [RPG Audio by Kenney](https://www.kenney.nl/assets/rpg-audio) and [footsteps on concrete at OpenGameArt](https://opengameart.org/content/metal-footsteps-on-concrete). Nothing has been downloaded.

**Important:** I can't hear. I can measure length, loudness and timing, but whether a sound is good is up to you.

## How it works in the game

- **Three scripts.** `Client/Sounds` plays everything, with distance, walls and the volume slider. `Client/MoveSounds` decides when someone steps or lands, and `Client/GunSounds` does everything around weapons and hits.
- **Steps** follow from how fast someone moves on your screen, so sound and picture match. The game never sends whether someone holds the walk key. A fall of 1.5 studs or more is a landing.
- **Your own shots** sound at once. Those of others sound together with their bullet line.
- **The M4** needs no new information either. Your computer already knows when someone nearby fires, because it shows the kick of the gun.
- **From the server** come only the things your computer can't know: that you were hit, that a bullet passed within 5 studs of your upper body, and that a knife hit someone.
- **Spectators** hear what the watched player hears, with that player's steps and shots as if they were their own.
- **Cheats:** a cheat program could show steps on the screen, but it can already read the positions they come from. These sounds give away nothing new.
- **Many sounds at once.** Ten players who all fire can mean 60 sounds at the same time. So the game reuses sounds instead of making new ones, and lets at most 24 shots of others sound at once. The quietest are left out first. Steps are never left out.
- **No distortion.** Strobe and Blackout already go slightly above the maximum. Roblox's limiter catches such peaks at the end.

## The trial

Open `Audio/trial_guns/listen.html` to listen. All 12 sounds are made by `Audio/trial_guns.py`, without recordings.

**Chosen by the project owner:** Running B, AK47 A, M4 C and Sniper A.

| Sound | A | B | C |
|---|---|---|---|
| **Running,** eight steps | Firm shoe: a solid heel and a short scrape | Soft rubber sole: mostly a dull pat | Work boot: a hard heel, grit, and a faint rattle of gear |
| **AK47,** one shot and a burst of six | Dry and low, with a wooden knock | Sharp and bright, with rattling metal | Round and heavy, like a drum. The most playful one |
| **M4,** one shot and a burst of six | A breath of air with a clear metal click | A dull thump, with little metal | A short, high spit, like a valve |
| **Sniper,** one shot and the bolt | Hard crack that rolls on between the buildings | Whip crack: sharp and thin, and over sooner | Cannon: a deep, round boom |

- **Real speed:** the steps, the bursts and the bolt have the same timing as in the game.
- **Fair comparison:** the versions of one sound are equally loud. The M4 sounds as loud as the AK47 here, but will be much quieter in the game.
- **Checked:** no file clips, none stops abruptly, and the script always gives the same files.

## The full set

Open `Audio/sounds/listen_guns.html` to listen. `Audio/make_gun_sounds.py` makes all 50 files in `Audio/sounds/`, in the style of the four chosen sounds and without recordings.

- **As in the game:** the page plays steps, bursts, reloads, the pump and the bolt with the timing of the game, at a first guess of their loudness from close by.
- **Telling guns apart:** measured by tone, the Shotgun, Desert Eagle, Pistol, MP5 and M4 each stand on their own. The AK47 is closest to the Sniper and the LMG. Those differ mostly in length, speed and the bolt or belt, so listen to those first.
- **Hit sounds are included.** The project owner approved them for the game on 2026-12-24.
- **Checked:** no file clips, none stops abruptly, every file is on the page, and the script always gives the same files. The 22 ability sounds didn't change.

## Test results (2026-12-24)

Tested with a real server and three clients on one computer, without added ping. A script moved the players and wrote down every sound that started.

- **Steps:** a player who ran 416 studs during a fight made 76 steps, exactly one every 5.5 studs. Walking, crouching and a Dash give none.
- **Coolant:** running through it gives steps, walking doesn't.
- **Landing:** heard after every jump, by yourself and by others, but not by a player 128 studs away. Running down the ramp into the basin gives only steps. The first version missed most jumps, and is fixed.
- **Guns:** all eight have the right shot, reload clicks, pump and bolt, for the shooter and for an enemy. No shot sounded twice or was missing. Switching weapon stops the rest of a reload.
- **The M4** was heard by an enemy 30 studs away. The edge at 60 studs wasn't tested apart.
- **Hits:** body, head, elimination, knife, being hit, near misses and walls each gave the right sound to the right player.
- **Walls** muffle shots and steps. A new round starts without a burst of drawing sounds.
- **Long fight:** two players fired about 620 shots in 24 seconds. The number of kept sounds stopped growing after about 12 seconds.
- **Nine shooters,** imitated on one computer with 108 shots per second: the limit of 24 held, plus a few that were fading out. The game stayed at 60 frames per second, and starting the sounds took 0.3 milliseconds per frame.
- **Not tested by the script:** how it sounds (the owner approved that later the same day), added ping, ten real players, and slower computers or phones.

## Order

1. **Trial with four sounds,** in three versions each: made.
2. **The owner chooses** a version for each: done. The self-made footstep is good enough.
3. **The full set** of 50 files, again on a page: made.
4. **Uploading and into the game:** done.
5. **Test** with several players run by a script: done, see above.
6. **Final loudness** of footsteps, guns and abilities together. This can only be judged by people who play.

## Open decisions

1. **Help for players who can't hear:** a small mark on the edge of the screen could show the direction of nearby steps. It would help them, but everyone could use it, and it covers a bit of the view. I would leave it out now and look at it again before release.
