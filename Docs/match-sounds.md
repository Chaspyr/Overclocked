# Sounds of the bomb, the menus and the rounds

**Status:** trial sounds made on 2026-12-25, at the project owner's request. On the same day the owner chose Alarm clock (A), Explosion (A), Soft tones (B) and Arcade (C). All 18 sounds are uploaded with the owner's approval and play in Overclocked DEV since that day. Nobody has judged them during a real match yet.

It follows the rules of [ability-sounds.md](ability-sounds.md) and [movement-and-gun-sounds.md](movement-and-gun-sounds.md).

## The trial

Open `Audio/trial_match/listen.html` to listen. All 12 sounds are made by `Audio/trial_match.py`, without recordings.

**Chosen by the project owner:** Alarm clock, Explosion, Soft tones and Arcade.

| Sound | A | B | C |
|---|---|---|---|
| **The bomb is planted and beeps** | Alarm clock: two quick, clear beeps | Processor: a round, low pulse with a small tick | Kitchen timer: wound up with clicks, then a dry tick and a small bell |
| **The bomb goes off** | Explosion: one heavy bang that rolls through the streets | Overload: the power is sucked in, then a tight bang and a falling tone | Short circuit: a crack and a deep thud, with sparks that keep jumping |
| **Menus:** open, choose, buy, refund, close | Keyboard: keys, with a soft note when you buy | Soft tones: short, round notes that go up or down | Switches: switches and relays of a large machine |
| **The end of a round:** won, then lost | Melody: three clear notes up, or three down | Power: the power comes on with a chord, or it goes out | Arcade: a short fanfare with a drum |

- **Fair comparison:** the versions of one sound are equally loud.
- **Checked:** no file clips, none stops abruptly, and the script always gives the same files.
- **I can't hear.** Whether a sound is good is up to the project owner.

## The full set

Open `Audio/sounds/listen_match.html` to listen. `Audio/make_match_sounds.py` makes all 18 files in `Audio/sounds/`, in the style of the chosen versions and without recordings. No file clips, none stops abruptly, and the script always gives the same files. The other sounds in that folder didn't change.

### The bomb

| Moment | Sound | Heard up to |
|---|---|---|
| **Planting** | Someone types a code, faster and higher towards the end. As long as planting itself, 4 seconds | 50 studs |
| **Planted** | The confirmation of the trial | The whole map |
| **Beep** | With every blink of the light: once per second, twice in the last 10 seconds | 90 studs |
| **Defusing** | Screws are turned, and a wire is cut at the saved half and at the end. As long as defusing itself, 7 seconds. After a break it continues at the saved half | 50 studs |
| **Defused** | The notes of planting, but downwards, and the power goes out | The whole map |
| **Goes off** | The blast of the trial | The whole map |
| **Picked up** | A short click | Only the player who gets it |

- **Planting and defusing can be heard** by enemies who are close, like capturing an orb. Letting go stops the sound at once.
- **Planted, defused and the blast** go through walls, because everyone also sees them on the screen.

### Rounds

| Moment | Sound |
|---|---|
| The last 3 seconds before the barriers open, or before a match starts | A tick per second, with a low drum |
| The round starts | A short chord that answers the ticks |
| Round won or lost | As in the trial. It waits up to 1 second for the blast, the defuse or the last elimination |
| Match won or lost | A longer version of the same: the fanfare climbs on, or a lower chord follows |

Only the player hears these, and everyone hears the one of their own team.

### Menus

Opening, choosing, buying, refunding and closing. Something too expensive gives the dull tick that an ability gives when it can't be used.

- **Only what the player does makes a sound.** A menu that opens or closes by itself is silent.
- **Holding Tab** for the scoreboard is silent too, because players do that in the middle of a fight.

## How it works in the game

- `Client/MatchSounds`: the bomb and the rounds, from the match state.
- `Client/UseSounds`: planting, defusing and capturing an orb, for every player who holds the use key.
- `Client/BombView`: the beep, because it belongs to the light.
- `Client/OpenMenu`, `BuyMenu`, `AbilityHud` and `SettingsMenu`: the menus.
- `Shared/Config/SoundConfig`: the files, loudness and distances. The loudness is calculated, and nobody has judged it in a match yet.

## Test results (2026-12-25)

With uploaded sounds as stand-ins, and three players run by a script:

- **The bomb:** planting, letting go and starting again, planted, the beep at both speeds, half a defuse that continued at 3.5 seconds, defused, the blast, and dropping and picking up. A player on the other site heard planted, but not the beep.
- **Rounds:** the countdown, the start, and won and lost for the right team. A match has its own sounds.
- **Spectating:** an eliminated player hears it when the player they watch picks up the bomb.
- **Orbs** still sound the same after their code moved to `UseSounds`.
- **Menus** on PC (keys and mouse), iPhone 17 Pro (touch) and Xbox (controller). On the controller, buying wasn't pressed in this test.
- **Found and fixed:** the scoreboard that opens after a match also made the menu sound.

### With the real sounds

- **All 18 load** with the same length as the files, and play at the right moment, with three players run by a script.
- **Loudness:** measured for everything together, standing at the bomb, the blast peaks at 0.65. Above 1 it could distort. The beep peaks at 0.15.
- **Menus** on PC, iPhone 17 Pro and Xbox, now also buying with the controller.
- **Not tested:** ten real players, a real phone or console, and added ping.

## Order

1. **Trial with four sounds,** in three versions each: made.
2. **The owner chooses** a version of each: done.
3. **The full set** of 18 sounds, again on a page: made.
4. **Uploading,** after the owner's approval, and testing with the real sounds: done.
5. **Final loudness,** together with footsteps, guns and abilities. This can only be judged by people who play.
