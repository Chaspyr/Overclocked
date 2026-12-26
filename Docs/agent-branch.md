# Branch: look and abilities

**Status:** look and abilities approved by the project owner on 2026-12-25. The model was made for `Blender/requests/020-byte-branch.md` and is in Overclocked DEV since the same day. The abilities are built since 2026-12-26 and she can be chosen. The objects were made for `Blender/requests/024-byte-branch-objects.md` and are in the game since the same day. The abilities have their own sounds in the game since the same day too, see [ability-sounds.md](ability-sounds.md#byte-and-branch).

Branch is the second Sentinel, next to [Patch](agent-patch.md). How she fits with the other agents is in [agents.md](agents.md).

![Sketch of Branch](agent-branch-sketch.png)

The sketch shows the idea, the colors and where things are. The model gets the level of detail of Surge and Haze.

## Who

A woman in her fifties from Amman, Jordan, who keeps the gardens of the town alive between all the cables. She taught biology for twenty years, and she still has the voice for it. She is patient, dry and strict, and nobody in her team goes home hungry or hurt.

**In one line:** sit down, drink something, and then we continue.

**Next to Patch:** Patch guards a place with things. Branch keeps the people standing.

## Person

- **Face:** Skin Olive, brown eyes with dark lashes, lines beside the mouth and a calm, warm smile.
- **Headscarf:** in Mulberry, folded neatly around the face and neck, with a thin edge in her accent color. It is simply how she dresses, never a joke or a costume. It covers all of her hair and always stays on, also on skins.

## Clothes

- **Coat:** in Mulberry, to just above the knee, with long sleeves that are narrow at the wrist.
- **Apron:** in Moss, with a large pocket for tools.
- **Trousers:** brown.
- **Boots:** high, dark rubber boots.

**Home shows in one everyday thing:** a sprig of wild thyme in the apron pocket. Together with other herbs it goes into za'atar, which many people in Jordan eat at breakfast.

## Abilities

All values are first guesses, to tune in playtests.

| | Slot | What it does | Values |
|---|---|---|---|
| **Recovery** | Signature | A plant that heals teammates who stand near it | 1 charge per round. 8 studs in every direction, 10 health per second, 60 in total, for at most 12 s |
| **Tangle** | Basic | A patch of cables that holds the first enemy who steps on it | Up to 2 charges, 200 credits each. 5 studs in every direction, holds for 2 s |
| **Safe Mode** | Overclock | Extra protection for every teammate close to her | 8 points. Up to 25 studs away, 50 extra protection for 10 s |

### Recovery

- **This is the first healing in the game,** approved by the project owner on 2026-12-25. Fights leave fewer lasting marks. It is limited on purpose, with one plant per round and 60 health for the whole team together.
- It gives back health, never shield, up to the normal 100. It heals Branch too.
- **How to counter it:** shoot the plant, which has 100 health, or attack while they stand together.

### Tangle

- The enemy can't walk or jump for 2 seconds, but can look, shoot and use abilities. After that, the patch is used up.
- It waits until the round ends or Branch is eliminated. Teammates don't set it off.
- **How to counter it:** it is visible from about 15 studs. Shoot it, or walk around it: most openings are wider than the patch.

### Safe Mode

- The extra protection is used up before the shield. What is left disappears after 10 seconds.
- Everyone who has it gets a clear green edge at the feet, so enemies know it too.
- **How to counter it:** wait ten seconds, or push them apart before she uses it.

### In hand

| Ability | In hand | Projection |
|---|---|---|
| Recovery | A small pot | The plant, and the circle in which it heals |
| Tangle | A roll of cable | The patch on the ground |
| Safe Mode | Works at once, like Redline | None |

## Abilities you can see

| Ability | On the body |
|---|---|
| **Recovery** | A clay pot with a small plant, on the right side of the belt |
| **Tangle** | A roll of green cable on the left side of the belt |
| **Safe Mode** | A small greenhouse with a round roof on the back |

The small joke is that one of the plants in the greenhouse is a cable with a plug.

## Colors

| Part | Color |
|---|---|
| Headscarf, coat | **Mulberry** `#7A3157` (new), lighter `#924870`, darker `#5E2342` |
| Apron | **Moss** `#4E5A2E`, the same as Loop's vest |
| Trousers | **Cocoa** `#5E4334`, the same as Patch's trousers |
| Boots | Ink, Graphite |
| Belt, box | Leather |
| Frame of the greenhouse | Gunmetal |
| Inside of the greenhouse | The darker Pine, which is already in the palette |
| Pot | Hair Auburn and Hair Ginger, which are already in the palette |
| Accent, planned 10 to 15%, 5.87% on the approved model | **Branch** `#62B811` (new), darker `#4A8F0C`. The leaves have a lighter tone, `#7CCB34` |

**Checked** by calculation, for normal vision and three kinds of color blindness:

- Mulberry and Moss stay further from every wall color than Gunmetal does.
- The accent is a grassy green, clearly darker and yellower than the green of the orbs.
- **With one kind of red-green color blindness the accent looks like the bomb's orange.** The bomb already has stripes, its own shape and a white light for that reason.

## Limits for the model

The same as for Haze: the body and skeleton of Surge, nothing that hangs loose, no glow, and an open face.

- **The coat** stops above the knee and is split at the front and back, because the legs are stiff parts. It stays close to the legs.
- **The headscarf** belongs to the head, and the part around the neck to the body. They must not cut into each other when she looks up or down.

## To check when it is built

1. **How healing feels in a match.** If it slows the game down too much, Recovery gives back less health first.
2. Whether Tangle and a Tripwire from Patch next to each other are too strong.
3. Whether Safe Mode decides rounds together with a full team.
