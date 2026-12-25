# The two orbs

**Status:** confirmed by the project owner on 2026-12-25. The rules, the progress bar and the sparks are built and tested, see [technical-design.md](technical-design.md#orbs). The model (request 016) is in the game too. The owner chose the Processor sound on the same day. Already in [game-design.md](game-design.md): there are two orbs on the map, and capturing one gives one Overclock point.

## Why

An orb is a small reward for leaving a safe place. It gives both teams a reason to meet outside the bomb sites, and helps a player who is behind to reach their Overclock.

## Where

One at the Quay (−102, 26) and one in the Alley (90, 8), as planned in [boardwalk.md](maps/boardwalk.md). Defenders are there 1 to 2 seconds earlier, but far from their site.

## How it works

| Part | Rule | Why |
|---|---|---|
| **When** | Both appear every round, when the barriers open | Every round has the same choice |
| **Who** | Both teams. The first to finish gets it, and then it is gone until the next round | It becomes a small fight |
| **How** | Stand next to it and hold E for 3 seconds. The gun is away, like when planting | Planting takes 4 seconds. This is a little shorter, but still a real risk |
| **Letting go** | The progress is lost | Nobody can collect it in small, safe bits |
| **Reward** | One Overclock point for the player who captured it | As decided earlier |
| **Overclock already full** | This player can't capture it | The point would be wasted, and a teammate can still take it |
| **Carrying the bomb** | Allowed | The choice and the risk are for the player |
| **Warmup** | No orbs | Overclocks are free there |

An Overclock costs 6 points for Surge and 7 for Haze, so one orb is a real step, but never enough alone.

## What players see and hear

- **The orb:** a floating, slowly turning processor core in a small open cage, about 1.5 studs wide, at chest height. It fits a world made of computer parts, and it is too small to hide behind. Players and bullets go through it.
- **Color:** light green (`#78FFAA`), the green that already means "ready" in the ability bar. It is not used by the bomb, the teams, Coolant or the projections. Ping's planned accent is close to it, so that has to be checked when Ping gets a model.
- **Captured:** the core bursts into a few green sparks. A small dark base stays on the ground, so everyone who passes can see that it is gone.
- **On the screen:** the same progress bar as for planting, and a short line when it is done. No marks through walls and no message to the other team.
- **Sound:** a soft hum that rises while someone captures it, and a short tone when it is done. Others hear it from about as far as a running player, so capturing gives a position away.

## What has to be made

1. **Blender session:** the core, its cage and the base (a new request, 016).
2. **Main session:** the rules, the progress bar, the sparks and the test with three players.
3. **Sounds:** a trial version of the two sounds, for the owner to judge.

## The trial sounds

Open `Audio/trial_orbs/listen.html` to listen. `Audio/trial_orbs.py` makes them, without recordings. The owner chose **A, Processor**. The final files are `orb_capture.wav` and `orb_taken.wav` in `Audio/sounds/`, made by `Audio/make_sounds.py`. They are uploaded and play in Overclocked DEV since 2026-12-25. Every version has the sound of 3 seconds of capturing and the sound of getting the point:

- **A, Processor:** a low hum that speeds up like a fan, then two clear notes.
- **B, Glass:** a soft chord that swells, then two glass tones.
- **C, Loading:** small ticks that climb and follow each other faster, then three quick notes.

## To check in a playtest

Whether 3 seconds is too safe or too risky, and whether defenders get the orbs too easily because they arrive first.
