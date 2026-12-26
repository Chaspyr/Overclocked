# Banner: look and abilities

**Status:** look and abilities approved by the project owner on 2026-12-25. The model was made for `Blender/requests/019-loop-banner.md` and is in Overclocked DEV since the same day. The abilities are built and playable since 2026-12-26, and have their final objects since the same day (`Blender/requests/023-loop-banner-objects.md`). The sounds are in the game since that day too, see [ability-sounds.md](ability-sounds.md#loop-and-banner).

Banner is the second Controller, next to Haze. How she fits with the other agents is in [agents.md](agents.md).

![Sketch of Banner](agent-banner-sketch.png)

The sketch shows the idea, the colors and where things are. The model gets the level of detail of Surge and Haze.

## Who

A woman in her late thirties from Mexico City, who paints signs. Half the shops in town have her letters above the door. She is loud, proud and theatrical, and thinks that a wall without paint on it is a missed chance. People see what she wants them to see.

**In one line:** look over here, not over there.

**Next to Haze:** Haze makes clouds and lets them drift. Banner puts up something straight, large and impossible to ignore.

## Person

- **Face:** Skin Brown, strong eyebrows, dark eyeliner and a smile that says she already knows how this ends.
- **Hair:** Hair Brown, in a thick braid around her head like a crown, with a paint brush stuck through it. The brush stays inside the head's hitbox.
- **Ears:** round earrings in her accent color.

## Clothes

- **Shirt:** in Mustard, with a collar and the sleeves rolled up.
- **Dungarees:** in Wine, with brushes in the chest pocket and splashes of paint.
- **Boots:** brown work boots.
- **Armband:** in her accent color, on the left forearm, so the player sees it in first person.

**Home shows in her work:** the hand-painted shop signs of Mexico City, called rótulos, are a craft of their own. Her signs get her own lettering and never copy a real shop or brand.

## Abilities

All values are first guesses, to tune in playtests.

| | Slot | What it does | Values |
|---|---|---|---|
| **Pop-up** | Signature | A large sign that blocks the view, until someone closes it | 2 charges per round. 14 studs wide, 10 high, up to 80 studs away, for 18 s |
| **Mute** | Basic | A circle on the ground in which nothing can be heard | Up to 2 charges, 200 credits each. 12 studs in every direction, for 10 s |
| **Incognito** | Overclock | A large dome that nobody can look into or out of | 7 points. 20 studs in every direction, for 15 s |

### Pop-up

- It stops sight from both sides. Bullets and players go through, as with smoke.
- **It has a cross in the top corner, on both sides. Whoever shoots the cross closes the sign,** also teammates.
- It is just wide enough for the openings on the map, which are 10 to 14 studs.
- **How to counter it:** shoot the cross, walk through it, or shoot through it.

### Mute

- Footsteps, shots, reloading and defusing inside the circle can't be heard by anyone, inside or outside.
- The bomb is the exception. Its beep, its blast and the sound of planting stay audible, because everyone needs those.
- The circle has a felt floor and a clear edge, so everyone sees that something is going on.
- **How to counter it:** use your eyes. The circle hides sound, not people, and the minimap still shows who is seen.

### Incognito

- Inside, everyone sees everyone. From outside you only see the dome, and from inside you only see its wall.
- Bullets and players go through. It works for both teams.
- **How to counter it:** go in, or wait it out from the exits.

### In hand

| Ability | In hand | Projection |
|---|---|---|
| Pop-up | A small folded sign | The sign at its real size, with the cross |
| Mute | A round piece of felt | The circle on the ground |
| Incognito | A small dome above an open hand | The dome at its real size |

## Abilities you can see

| Ability | On the body |
|---|---|
| **Pop-up** | A stack of small folded signs with a cross, on the right side of the belt |
| **Mute** | A round piece of felt with a line through it, on the left side of the belt |
| **Incognito** | A sign on the back, standing on its point, with a closed eye |

The small joke is the Pop-up: everybody has wanted to shoot one of those.

## Colors

| Part | Color |
|---|---|
| Shirt | **Mustard** `#765516` (new), lighter `#927031`, darker `#5B4010` |
| Dungarees | **Wine** `#5E2438` (new), lighter `#76344B`, darker `#481A2A` |
| Back of the signs | Graphite, Ink |
| Boots, belt | Leather |
| Gear | Gunmetal |
| Accent, planned 10 to 15%, 3.4% on the approved model | **Banner** `#CC70F2` (new), darker `#A24FC8` |

**Checked** by calculation, for normal vision and three kinds of color blindness:

- Mustard and Wine stay as far from every wall color as Gunmetal does, or further.
- **Her accent is the closest to another agent:** it is a light, pinkish purple, and Haze's is a deep one. They differ most in brightness, and the outlines of the two are very different.
- With one kind of red-green color blindness it comes close to the ally blue, just like Haze's. The outline shows the team.

## Limits for the model

The same as for Haze: the body and skeleton of Surge, clothes close to the body, a sign that sticks out no further than Surge's battery, nothing that hangs loose, no glow, and an open face. The braid is one solid ring on the head.

## Checked in the game on 2026-12-26

1. **What is on the signs:** one mustard disc for now, and no people, because a painted person could be mistaken for a player.
2. **The cross** is 1.8 studs wide and closes the sign with one hit, for enemies and for Banner herself.

**Still open, for real matches:** whether the cross can be hit fairly on a phone and with a controller, and whether a silent defuse inside Mute is exciting or unfair.

### Small rules that came up while building

- The cross is one object that shows on both sides, normally in the top corner on Banner's right. If something is in the way there, it moves to the left and then lower, to a spot where it can be shot from both sides. The projection shows where. A bullet stops on it.
- Mute also silences abilities used on the felt. Blackout and Packet Loss are the exceptions, because they are heard through walls. So are Mute itself and Incognito: the dome is larger than the felt, so its sound is always heard. Menu sounds stay too.
- The dome can be placed up to 60 studs away, and Mute too.
- If Banner stands inside the future dome, she sees its panels as projection around her.
