# Loop: look and abilities

**Status:** look and abilities approved by the project owner on 2026-12-25. The model was made for `Blender/requests/019-loop-banner.md` and is in Overclocked DEV since the same day. The abilities are built and playable since 2026-12-26, and have their final objects since the same day (`Blender/requests/023-loop-banner-objects.md`). The sounds are in the game since that day too, see [ability-sounds.md](ability-sounds.md#loop-and-banner).

Loop is the second Duelist, next to Surge. How he fits with the other agents is in [agents.md](agents.md).

![Sketch of Loop](agent-loop-sketch.png)

The sketch shows the idea, the colors and where things are. The model gets the level of detail of Surge and Haze.

## Who

A man in his thirties from Shetland, Scotland. He does stunts for a living, and he has practised every one of them until it worked. He is fearless, but not reckless: he always knows the way back. If something goes wrong he grins, rewinds and tries again.

**In one line:** that didn't happen, watch again.

**Next to Surge:** Surge runs in and doesn't look back. Loop goes in, takes a look, and is gone again.

## Person

- **Face:** Skin Pale with freckles, one raised eyebrow and a wide, crooked grin. A short ginger beard.
- **Hair:** Hair Ginger, a large mop of curls. It stays inside the head's hitbox.
- **On the head:** nothing. The curls are his outline.

## Clothes

- **Vest:** knitted, in Moss, with two patterned bands in his accent color and cream.
- **Shirt:** dark, with the sleeves rolled up.
- **Trousers:** dark sports trousers with a stripe in his accent color down the side.
- **Shoes:** sturdy brown shoes with laces in his accent color.

**Home shows in one everyday thing:** the vest. The island of Fair Isle, part of Shetland, is known for knitwear with bands of small patterns.

## Abilities

All values are first guesses, to tune in playtests.

| | Slot | What it does | Values |
|---|---|---|---|
| **Undo** | Signature | Leaves a tape on the ground, and takes Loop back to it | 1 charge, earned back with two eliminations. Return within 8 s |
| **Kick** | Basic | A blast of air that pushes everyone in front of him away | Up to 2 charges, 200 credits each. 15 studs far, pushes 12 studs |
| **Refresh** | Overclock | Every elimination gives back health and fills the magazine | 6 points. For 12 s, 50 health per elimination |

### Undo

- Loop puts the tape at his feet. Pressing the ability key again within 8 seconds takes him back after 0.3 seconds. He can't shoot during the first half second after that.
- He keeps the health he has. It undoes his place, not his mistakes.
- It doesn't work while he is planting, defusing or held by Branch's Tangle.
- **How to counter it:** enemies can see and hear the tape. They can shoot it, which cancels the return, or wait next to it.

### Kick

- It moves teammates too, does no damage, and doesn't go through walls. Nobody can be pushed over the edge of the map.
- It also pushes back anything in the air, such as a Strobe or a Pulse.
- Whoever is pushed stops planting or defusing.
- **How to counter it:** keep some distance, or stand with your back against a wall.

### Refresh

- It gives back health, never shield, up to the normal 100.
- It doesn't make him stronger in the first fight, only in the next one. Redline does the opposite: it makes Surge faster at once.
- **How to counter it:** fight him together, so that he doesn't get the time to use what he earned. A glow shows that it is on.

### In hand

| Ability | In hand | Projection |
|---|---|---|
| Undo | The tape | The tape at his feet |
| Kick | The air piston on his right arm | The area it reaches, on the ground |
| Refresh | Works at once, like Redline | None |

## Abilities you can see

| Ability | On the body |
|---|---|
| **Undo** | A cassette tape on the right side of the belt |
| **Kick** | A small air piston on the right forearm, and an air bottle on the left side of the belt |
| **Refresh** | A flat tape player with two large reels on the back |

The small joke is the tape player: he is far too young for it. The reels could turn while Refresh is on. That would be an effect made in Studio later, not part of the model.

## Colors

| Part | Color |
|---|---|
| Vest | **Moss** `#4E5A2E` (new), lighter `#63703F`, darker `#3C4622` |
| Trousers, shirt | Graphite, Ink |
| Shoes, belt | Leather |
| Tape player, piston | Gunmetal |
| Pattern | Cream |
| Accent, 10 to 15% | **Loop** `#3D8D9B` (new), darker `#2D6E7A` |

**Checked** by calculation, for normal vision and three kinds of color blindness:

- Moss stays further from every wall color than Gunmetal does, which already works on Surge.
- The accent is a calm blue-green, darker than the ally blue. With blue-yellow color blindness the two come closer, so the outline has to show the team, as with Haze.
- On Moss the accent is a little weak. The cream lines around the bands fix that.
- Ginger hair can look a little like enemy red. The enemy marking is an outline, so this was already allowed.

## Limits for the model

The same as for Haze: the body and skeleton of Surge, clothes close to the body, a tape player that sticks out no further than Surge's battery, nothing that hangs loose, no glow, and an open face.

## Checked in the game on 2026-12-26

1. **Undo is one clean jump.** The server and Loop's own screen agree on it, and an enemy sees it as one jump too.
2. **Kick is safe at the water.** At the Quay a pushed enemy stops at the railing. It moves players 11.6 to 12.3 studs, and less when a wall is in the way.

**Still open, for real matches:** whether Undo makes it too safe to look around a corner, and whether Kick is fair next to ledges.

### Small rules that came up while building

- An enemy who shoots the tape cancels the return. Teammates can't break it, but a Barrier placed on top of it does.
- Starting to plant or defuse during the 0.3 seconds cancels the return, but the tape stays. Packet Loss blocks it for as long as it lasts.
- If someone stands on the tape, Loop ends up beside them.
- Loop can't put a tape down in the middle of a deep fall.
- After a Kick, a planter has to press the key again.
- Refresh fills the magazine of the gun in his hand, not of the other one.
