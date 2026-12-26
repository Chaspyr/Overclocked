# Ping: look and abilities

**Status:** look and abilities approved by the project owner on 2026-12-25. The model was made for `Blender/requests/018-ping-patch.md`. It is in Overclocked DEV since the same day, and so are the abilities. The three objects in the hand were made for `Blender/requests/021-ability-objects.md` and are in the game since 2026-12-26. So are the sounds of the abilities. How they work is in [technical-design.md](technical-design.md#ping-and-patch).

Ping is the Initiator: she finds out where enemies are and disrupts them. The general rules are in [art-direction.md](art-direction.md) and [game-design.md](game-design.md). How she fits with the other agents is in [agents.md](agents.md).

![Sketch of Ping](agent-ping-sketch.png)

The sketch shows the idea, the colors and where things are. The model gets the level of detail of Surge and Haze.

## Who

A woman in her late twenties from Accra, Ghana. She took her first radio apart as a child, and it worked better afterwards. Now she keeps the signal of the whole town running. She is curious, quick to laugh and talks to everyone, and she always knows who is around the corner.

**In one line:** she heard you before you heard her.

| | Surge | Haze | Ping |
|---|---|---|---|
| **Home** | Brazil | Finland | Ghana |
| **Age** | Twenties | Forties | Late twenties |
| **Mood** | Restless, cocky | Calm, dry | Curious, cheerful |
| **Shapes** | Sharp and angled | Soft, round and stacked | Upright bars that rise like steps |
| **Colors** | Dark blue and yellow | Green, plum and purple | Rust, petrol and light green |
| **From behind** | Swept-back hair, square battery | One bun, round tank | Two puffs of hair, three rising bars |

## Person

- **Face:** Skin Deep, wide open eyes, raised brows and a big smile that shows her teeth.
- **Hair:** Hair Black, coily, parted in the middle and tied in two round puffs high on the sides, with a light green headband. The puffs stay inside the head's hitbox.
- **Ears:** free, with small round earrings.

## Clothes

- **Jacket:** short, in Rust, open, with the sleeves rolled up to the elbow. A small badge on the chest shows three rising bars.
- **Shirt:** plain, in Graphite and Ink.
- **Scarf:** short and light green, tied close to the neck.
- **Trousers:** straight, in Petrol, with a pocket on each thigh.
- **Boots:** brown, with light green laces.

**Home shows in one everyday thing:** a bracelet of glass beads. In Ghana, the Krobo people make beads from ground, recycled glass, and people wear them every day as well as at celebrations. She wears it on her left wrist, so the player sees it in first person too.

## Abilities

All values are first guesses, to tune in playtests.

| | Slot | What it does | Values |
|---|---|---|---|
| **Pulse** | Signature | A thrown scanner that sticks to the first thing it touches and scans once | 1 charge per round, back 40 s after use. Scans after 0.8 s, up to 50 studs |
| **Jolt** | Basic | A thrown charge that shakes everyone close to it | Up to 2 charges, 200 credits each. Goes off 0.4 s after it lands, up to 12 studs, for 1.5 s |
| **Packet Loss** | Overclock | A wide wave that switches off the abilities of every enemy it touches | 7 points. 30 studs wide, 120 long, 40 studs per second. Lasts 8 s |

### Pulse

- **Shows where enemies were, not where they are.** Every enemy the scanner can see gets a mark in the enemy color, on the screen and on the minimap of Ping's team. The mark stays where the enemy stood for 2 seconds and doesn't move along.
- **Why:** the owner decided that enemies are never outlined through walls. A mark that stands still keeps that rule, and it is still useful.
- **How to counter it:** shoot the scanner before it scans, step behind cover, or use smoke or a void wall. A scanned enemy is told that they were seen, so they can move.

### Jolt

- Everyone in reach moves at half speed, and their shots are as inaccurate as while running. The view shakes a little.
- It affects teammates and Ping herself, like Strobe and Coolant do. It does no damage and doesn't go through walls.
- **The shaking can be switched off** in the settings, for players who get sick from it. The slowing and the inaccuracy stay, so switching it off gives no advantage.
- **How to counter it:** walk away when it lands, or stay behind a wall.

### Packet Loss

- The wave goes through walls, along the ground, in the direction Ping aims.
- An enemy it touches can't use any ability for 8 seconds. An ability in hand is put away without losing the charge. The ability buttons show a clear cross.
- Smoke, walls and fields that are already there stay. Tripwires of an enemy Patch that it touches are asleep for the same 8 seconds.
- It doesn't stop shooting, moving, planting or defusing.
- **How to counter it:** leave the path of the wave. It is loud and easy to see coming.

### In hand

All three have the confirmation phase, with an aqua projection:

| Ability | In hand | Projection |
|---|---|---|
| Pulse | The scanner | The throw, and the place where it sticks |
| Jolt | The charge | The throw, and the circle it reaches |
| Packet Loss | A small antenna in the open hand | The path of the wave on the ground |

They work with the same buttons as the abilities that exist, so they also fit phones and controllers.

## Abilities you can see

| Ability | On the body |
|---|---|
| **Pulse** | A round scanner on the right side of the belt |
| **Jolt** | Two square blocks with a light green band, on the left side of the belt |
| **Packet Loss** | A flat radio on the back with three bars of rising height, like the signal bars of a phone |

The small joke is the radio: she is the only person in town with full signal. The bars could light up one by one while Packet Loss charges. That would be an effect made in Studio later, not part of the model.

## Colors

| Part | Color |
|---|---|
| Jacket | **Rust** `#87432A` (new), lighter `#A05A3E`, darker `#6B3320` |
| Trousers | **Petrol** `#2F5568` (new), lighter `#416B80`, darker `#234352` |
| Shirt | Graphite, Ink |
| Boots, belt | Leather |
| Radio, scanner, blocks | Gunmetal |
| Accent, 10 to 15% | Ping `#5FE3C0`: scarf, headband, laces, and bands on the gear |

**Checked** by calculation, for normal vision and three kinds of color blindness:

- Rust and Petrol stay further from every wall color than Gunmetal does, which already works on Surge.
- **Ping's light green is the weakest accent.** With red-green color blindness it nearly disappears against light walls. It also comes close to the aqua projections and the green orb. Ten other greens were compared, and all of them came closer to Patch's pink or the ally blue. So the green stays, with two rules: it always lies on or next to dark clothing, and no ability is recognizable by this color alone.
- Rust comes close to enemy red with one kind of color blindness, as Haze's green does. The outline shows the team, so this is no problem.
- Rust and Skin Deep are close. The scarf and the rolled sleeves separate them.

## Limits for the model

The same as for Haze: the body and skeleton of Surge, clothes close to the body, a radio that sticks out no further than Surge's battery, nothing that hangs loose, no glow, and an open face. The radio stays below the neck, so the head can look up freely.

## To check when it is built

1. Whether Pulse leaves defenders enough room for surprise. If it is too strong, the time before it comes back goes up first.
2. Whether the mark of Pulse is clear enough on a phone.
3. The light green in the game, next to an orb and a projection.
