# Byte: look and abilities

**Status:** look and abilities approved by the project owner on 2026-12-25. The model was made for `Blender/requests/020-byte-branch.md` and is in Overclocked DEV since the same day. The abilities are built since 2026-12-26 and he can be chosen. The objects were made for `Blender/requests/024-byte-branch-objects.md` and are in the game since the same day. The abilities have their own sounds in the game since the same day too, see [ability-sounds.md](ability-sounds.md#byte-and-branch).

Byte is the second Initiator, next to [Ping](agent-ping.md). How he fits with the other agents is in [agents.md](agents.md).

![Sketch of Byte](agent-byte-sketch.png)

The sketch shows the idea, the colors and where things are. The model gets the level of detail of Surge and Haze.

## Who

A man in his early twenties from Hanoi, Vietnam, who builds toys from old tins and broken electronics. He is shy with people and very proud of his mice. He would rather send something with wheels around the corner than go himself, and he laughs at his own tricks a second too early.

**In one line:** he isn't there, but his mouse is.

**Next to Ping:** Ping looks once, in one place, and knows everything there. Byte sends something ahead and makes the enemy guess.

## Person

- **Face:** Skin Fair, large round glasses with thin frames, and a small smile. One tooth shows, but barely: a clear tooth together with round glasses came close to an old, hurtful caricature of Asian people. The project owner approved the model like this on 2026-12-25. The glasses have no glass, so the eyes always stay visible.
- **Hair:** Hair Black, straight, with an uneven fringe and a small knot on top.

## Clothes

- **Shirt:** a work shirt in Midnight with light buttons, sleeves rolled up, and small tools in the chest pocket.
- **Trousers:** in Canvas, with a pocket on each thigh, turned up at the ankle.
- **Shoes:** brown, with light laces.
- **Watch:** on the left wrist, so the player sees it in first person.

**Home shows in his toys:** in Khuong Ha, a village that is now part of Hanoi, people made toys from recycled tins for the Mid-Autumn Festival. His mice are made the same way.

## Abilities

All values are first guesses, to tune in playtests.

| | Slot | What it does | Values |
|---|---|---|---|
| **Mouse** | Signature | A wind-up mouse that drives straight ahead and squeaks when it finds an enemy | 2 charges per round. 20 studs per second, up to 70 studs |
| **Playback** | Basic | A thrown speaker that plays fake footsteps and shots | Up to 2 charges, 200 credits each. Starts after 0.5 s, for 6 s |
| **Multitask** | Overclock | Five mice at once, spread out like a fan | 7 points. Up to 80 studs, each holds on for 3 s |

### Mouse

- It drives on the floor and stops at a wall. It doesn't jump, but it does roll off an edge.
- When an enemy is within 8 studs and in its sight, it stops, squeaks, and Byte's team gets a mark at that spot for 2 seconds. It is the same mark as Ping's Pulse: it stays where the enemy stood.
- **How to counter it:** everyone hears it ticking, and one hit breaks it.

### Playback

- It plays shots of the weapon Byte carried when he threw it, or footsteps if that was the Bayonet. So he chooses with his weapon keys. Enemies hear them exactly like real ones, from the place where the speaker lies.
- Teammates see a small sign above the speaker, so they aren't fooled.
- It never shows a fake person. Players must always be able to trust what they see.
- **How to counter it:** look before you believe it, or shoot the speaker.

### Multitask

- Each mouse goes to the first enemy it finds, marks that spot, and holds on: the enemy moves at 60% speed for 3 seconds. One enemy can have only one mouse.
- **How to counter it:** shoot them while they are coming, or stand somewhere higher than the floor.

### In hand

| Ability | In hand | Projection |
|---|---|---|
| Mouse | The mouse | The line it will drive, up to the first wall |
| Playback | The speaker | The throw, and where it lands |
| Multitask | A wind-up key | The five lines |

## Abilities you can see

| Ability | On the body |
|---|---|
| **Mouse** | A tin mouse with two round ears, on the right side of the belt |
| **Playback** | A small square speaker on the left side of the belt |
| **Multitask** | A flat pack on the back with a large wind-up key |

The small joke is the key: it looks as if Byte himself has to be wound up every morning.

## Colors

| Part | Color |
|---|---|
| Shirt | **Midnight** `#2E3566` (new), lighter `#434B82`, darker `#22284E` |
| Trousers | **Canvas** `#5F5230` (new), lighter `#77683F`, darker `#494024` |
| Pack | Graphite, Ink |
| Shoes, belt | Leather |
| Mouse, speaker | Gunmetal |
| Accent, planned 10 to 15%, 9.95% on the approved model | **Byte** `#FDCBF8` (new), darker `#D99CD4` |

**Checked** by calculation, for normal vision and three kinds of color blindness:

- Midnight and Canvas stay further from every wall color than Gunmetal does.
- **The accent is very light and comes close to the light walls.** So it always lies on or next to dark parts, like Ping's green. On Midnight it stands out very clearly.
- Midnight is much darker than the ally blue.

## Limits for the model

The same as for Haze: the body and skeleton of Surge, clothes close to the body, nothing that hangs loose, no glow, and an open face. The key lies flat on the pack and sticks out no further than Surge's battery. The frames of the glasses are thick enough to be a closed shape.

## To check when it is built

1. **Fake sounds,** approved by the project owner on 2026-12-25. Players can't trust their ears any more when Byte is in the match. The same goes the other way: players who can't hear the game are never fooled.
2. ~~Whether the mouse gets stuck on ramps and small edges of Boardwalk.~~ **Checked on 2026-12-26** with 4,037 random paths: no. It takes both ramps up and down, and stopped at an edge that a player can get over in 0.6% of the paths.
3. Whether two marks per round from Mouse are too many, next to a Pulse from Ping. This needs real matches.
4. Whether the ticking of a mouse is loud enough to notice in time. Everyone within 40 studs hears it.
