# Patch: look and abilities

**Status:** look and abilities approved by the project owner on 2026-12-25. The model was made for `Blender/requests/018-ping-patch.md`. It is in Overclocked DEV since the same day, and so are the abilities. The three objects in the hand were made for `Blender/requests/021-ability-objects.md` and are in the game since 2026-12-26. The standing Barrier was made for `Blender/requests/022-barrier-wall.md` and is in the game since the same day.

Patch is the Sentinel: he holds a place and watches the way in. The general rules are in [art-direction.md](art-direction.md) and [game-design.md](game-design.md). How he fits with the other agents is in [agents.md](agents.md).

![Sketch of Patch](agent-patch-sketch.png)

The sketch shows the idea, the colors and where things are. The model gets the level of detail of Surge and Haze.

## Who

A man in his sixties from the south of Bangladesh, where the rivers meet the sea. He has repaired everything that ever broke in a harbor: boats, nets, radios and trousers. He never throws anything away, hums while he works, and is kind to everyone who wipes their feet.

**In one line:** if it's broken he fixes it, and if you're not supposed to be here, he fixes that too.

| | Surge | Haze | Ping | Patch |
|---|---|---|---|---|
| **Home** | Brazil | Finland | Ghana | Bangladesh |
| **Age** | Twenties | Forties | Late twenties | Sixties |
| **Mood** | Restless, cocky | Calm, dry | Curious, cheerful | Warm, stubborn |
| **Shapes** | Sharp and angled | Soft and round | Rising bars | Square and layered |
| **Colors** | Dark blue and yellow | Green, plum and purple | Rust, petrol and light green | Denim blue, brown and pink |
| **From behind** | Swept-back hair, square battery | One bun, round tank | Two puffs, three bars | Flat cap, long roll across the back |

## Person

- **Face:** Skin Tan, a broad nose, lines beside the eyes, thick gray eyebrows and a friendly smile in a short, full gray beard.
- **Hair:** Hair Gray, short.
- **Cap:** a dark, flat work cap with a pink band, and a pencil behind one ear. The cap also separates the gray hair from light walls. The peak is short, so the eyes stay visible.

## Clothes

- **Jacket:** a denim work jacket with the sleeves folded up. It has been repaired many times, with pink patches and rows of cream stitches.
- **Shirt:** plain, in Graphite.
- **Trousers:** brown, turned up at the ankle, with a patch on one knee.
- **Boots:** brown work boots.

**Home shows in one everyday thing:** the rows of small, straight stitches. They refer to kantha, the Bengali craft of stitching layers of old cloth together to give them a second life. The jacket is not a traditional costume, only a jacket that someone knew how to save.

## Abilities

All values are first guesses, to tune in playtests.

| | Slot | What it does | Values |
|---|---|---|---|
| **Tripwire** | Signature | A thin wire between two walls that marks and slows the first enemy who crosses it | 2 charges per round. Up to 16 studs long, 1 stud above the floor |
| **Barrier** | Basic | A wall that players can shoot down | Up to 2 charges, 200 credits each. 6 studs wide, 8 high, unfolds in 1 s, 500 health |
| **Firewall** | Overclock | A see-through screen that stops bullets but not players | 7 points. 24 studs wide, 12 high, for 10 s |

### Tripwire

- An enemy who crosses it moves at 60% speed for 1.5 seconds. Patch's team hears it and gets a mark at that spot for 2 seconds, the same kind of mark as Ping's Pulse. After that, the wire is used up.
- It stays until the round ends or Patch is eliminated. Teammates don't set it off.
- **How to counter it:** enemies can see the wire from about 20 studs away and shoot either end. They can also jump over it, but the landing can be heard.

### Barrier

- It stops players, sight and bullets of both teams. An invisible part on top keeps players from climbing over it.
- It fills a normal doorway. The openings between the areas of Boardwalk are 10 to 14 studs wide, so there one Barrier covers about half, and two close most of it.
- It breaks in three steps that everyone can see. One player with an AK47 needs 13 shots, or about 1.2 seconds. With the bayonet it takes ten hits.
- It can't be placed against a player, on the bomb, or in the starting area of a team.
- **How to counter it:** shoot it down, which is loud, or take another way. Every site has at least two.

### Firewall

- Bullets of both teams stop at it, from both sides. Players, thrown abilities and the bomb go through.
- You can see everyone behind it. It has a grid of thin pink lines and a clear edge, so it never looks like glass by accident.
- **How to counter it:** walk through it, or wait ten seconds.

It is the opposite of Haze's Blackout, which makes both easy to remember:

| | Sight | Bullets | Players |
|---|---|---|---|
| **Vapor and Blackout** (Haze) | Stopped | Pass | Pass |
| **Firewall** (Patch) | Passes | Stopped | Pass |
| **Barrier** (Patch) | Stopped | Stopped until it breaks | Stopped until it breaks |

### In hand

All three have the confirmation phase, with an aqua projection:

| Ability | In hand | Projection |
|---|---|---|
| Tripwire | The spool | The whole wire. Patch aims at one wall, and the game finds the other end straight across |
| Barrier | A folded panel | The wall at its real size |
| Firewall | The rolled-up screen | The screen at its real size |

If a place isn't possible, there is no projection and the ability can't be confirmed. They work with the same buttons as the abilities that exist, so they also fit phones and controllers.

## Abilities you can see

| Ability | On the body |
|---|---|
| **Tripwire** | A large spool of pink wire, on the right side of the belt |
| **Barrier** | Folded panels with a pink band, on the left side of the belt |
| **Firewall** | A rolled-up screen across the lower back, held by two straps |

The small joke is that his whole kit looks like a sewing box: thread, patches and a roll of cloth.

## Colors

| Part | Color |
|---|---|
| Jacket | **Denim** `#36547C` (new), lighter `#4A6A94`, darker `#294263` |
| Trousers | **Cocoa** `#5E4334` (new), lighter `#735545`, darker `#483226` |
| Cap, shirt | Graphite, Ink |
| Boots, belt, straps | Leather |
| Screen, panels | Gunmetal |
| Stitches | Cream |
| Pencil | Hair Blonde, which is already in the palette |
| Accent, 10 to 15% | Patch `#E0568F`: patches, cap band, spool, and the ends of the screen |

**Checked** by calculation, for normal vision and three kinds of color blindness:

- Denim and Cocoa stay further from every wall color than Gunmetal does, which already works on Surge.
- Denim stays far from the ally blue, because it is much darker.
- **Patch's pink comes close to enemy red,** most of all with blue-yellow color blindness, where it also comes close to the bomb's orange. That is why the pink stays on small parts, and no ability is recognizable by this color alone: the wire is thin, the Barrier has panels and the Firewall has a grid.
- Pink on Denim is weaker with red-green color blindness. The cream stitches around every patch keep it visible.
- Gray hair comes close to the Stone color. The cap and the collar keep the head visible.

## Limits for the model

The same as for Haze: the body and skeleton of Surge, clothes close to the body, a roll that sticks out no further than Surge's battery and fits between the arms, nothing that hangs loose, no glow, and an open face.

## To check when it is built

1. **Placing before the round starts.** Nobody can use abilities during the buy phase now. Patch may need to place a wire or a wall by then. The proposal is to try it with the current rule first.
2. Whether two Barriers hold up attackers for too long. If so, their health goes down first.
3. Whether the wire is fair on a small phone screen.
4. The outline of an enemy Patch, next to the pink.
