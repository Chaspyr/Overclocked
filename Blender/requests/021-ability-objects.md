# 021: The six ability objects of Ping and Patch

**Needed for:** what Ping and Patch hold in the right hand before they use an ability. Plain blocks stand in for them now. The project owner asked for this on 2026-12-25: "Request the six ability models from the Blender session".

| Model | Ability | Agent | Where it is seen |
|---|---|---|---|
| `pulse_scanner` | Pulse | Ping | In the hand, in the air, and stuck to a wall |
| `jolt_charge` | Jolt | Ping | In the hand, in the air and on the ground |
| `packet_loss_antenna` | Packet Loss | Ping | In the hand |
| `tripwire_spool` | Tripwire | Patch | In the hand |
| `barrier_panels` | Barrier | Patch | In the hand |
| `firewall_roll` | Firewall | Patch | In the hand |

**Read first:** "Interface and effects" in `Docs/art-direction.md`, "In hand", "Abilities you can see" and "Colors" in `Docs/agent-ping.md` and `Docs/agent-patch.md`, and request 015, because these are the same kind of model as `vapor_canister`.

**Not part of this request:** the wall of Barrier, the screen of Firewall, the wire with its two ends, and the wave of Packet Loss. The game builds those itself.

## Rules for all six

- **Kind:** small object held in the hand, seen from very close in first person, and from up to about 20 studs in the hands of others
- **The same object as on the body.** Each one is what the agent carries on the belt or back in `ping.py` and `patch.py`, taken in the hand. It keeps that design, but is larger and gets more detail.
- **Mesh:** one per model, with the name of the model. No separate or moving parts, and no glow.
- **Triangles:** at most 900 each
- **Colors:** the agent palette (`palette="agent"`), which must not change
- **Size:** the sizes below are the real size in the hand, give or take 0.05. The hold only fits at that size.
- **Origin:** the center of the full size
- **Direction:** up is +Z, the front is −Y, away from the player
- **Told apart by shape, not by color.** Ping's green and Patch's pink are weak with color blindness. As a black outline, the six must differ from each other, from `strobe_canister` (tall, eight sides) and from `vapor_canister` (round, like a gas bottle).
- **Must not have:** orange, enemy red, anything that glows, text, letters, numbers or brands, or anything that makes it look like the bomb

## pulse_scanner

- **What it is:** a round, flat scanner with one large lens, like a friendly eye. Ping throws it, it sticks to the first thing it touches, and it looks around once.
- **Size (studs):** 0.6 wide × 0.26 deep × 0.6 high
- **Shape:** a flat disc with a beveled Gunmetal case, a raised ring in the Ping accent, and a sunken Ink lens with one or two steps in it. A few details that show how it works, such as small grips around the edge.
- **Front and back:** the lens looks to −Y. The back (+Y) is flat, with a few low suction pads or claws, because that side sticks to the wall. Players see the back in first person and while it tumbles, so it gets detail too.
- **In the air and on the wall** the game shows it 1.6 times as large. Enemies have to find it and shoot it there within 0.8 seconds, so ring and lens must be clear from 30 studs.

## jolt_charge

- **What it is:** a short, square block that shakes everyone close to it when it lands
- **Size (studs):** 0.54 × 0.54 × 0.62
- **Shape:** the block from the belt: square with cut corners, Gunmetal with Gunmetal Light edges and a wide accent band around the middle. Something that shows it is about to shake, such as thick springs or rubber bumpers between the band and the two ends. Short and heavy, clearly wider than a Strobe.
- **Bottom and top** both get detail, because it tumbles. In the air it is 1.6 times as large too.

## packet_loss_antenna

- **What it is:** a small antenna with three bars that rise like the signal bars of a phone, the small sister of the radio on Ping's back
- **Size (studs):** 0.5 wide × 0.24 deep × 0.55 high
- **Shape:** a low Gunmetal base with an Ink strip, and three upright Gunmetal Light bars with accent tips, **low on her left and high on her right,** the same order as on her back. The bars are chunky, at least 0.1 thick. Leave clear gaps between them.
- **In the hand:** it rests in the open right hand, with the palm up. The three bars must be visible from the front, from behind and in first person.

## tripwire_spool

- **What it is:** a large spool of pink wire, like a spool of sewing thread
- **Size (studs):** 0.54 × 0.54 × 0.62, standing
- **Shape:** two Ink ends with a hole in the middle, and between them wire in the Patch accent and its darker tone. The wire lies in a few thick, uneven rows, so it reads as wound wire and not as a pink cylinder. One loose end is tucked into a notch in the rim, close to the spool.
- **In the hand:** the hand closes around the wire, between the two ends

## barrier_panels

- **What it is:** a wall of Gunmetal panels, folded together like a harmonica, with one accent band around it
- **Size (studs):** 0.42 wide × 0.46 deep × 0.92 high
- **Shape:** at least four thick panels with cut upper corners, in Gunmetal and Gunmetal Light in turn, with visible hinges on the folds. The top must show the zigzag of the fold. The band sits above the hand, and has a few light Cream stitches or a Leather buckle, as something Patch made himself.
- **Must read as:** something that folds out into a wall

## firewall_roll

- **What it is:** the rolled-up screen from Patch's back, held upright
- **Size (studs):** 0.42 × 0.42 × 1.12
- **Shape:** a Gunmetal roll with a loose edge along its whole length, so it reads as rolled-up cloth or mesh, and thicker ends in the Patch accent with an Ink core. One narrow Leather strap closes it. On the outer layer, a coarse grid of thin raised or sunken lines hints at the grid of the real screen.
- **In the hand:** the hand closes around the middle, and both accent ends stay visible. Clearly longer and thinner than a Strobe.

## The hands

For each model, measure how the right hand holds it, as was done for `vapor_canister`:

- Use the right hand of Ping for the first three and of Patch for the last three. Say in the report whether the hold also fits the other hand of the two.
- Give the hold as a line for `RightHold`, seen from the center of the model, in the coordinates of the game.
- Fingers may sink in up to about 0.03, but must not disappear, and there must be no visible air between the palm and the object. If a size makes that impossible, change the size by up to 0.08 and say so.
- Check the pose in the hands of others and the one in first person. The forearm must not cut into the object.
- **First person:** suggest a place in front of the camera (`View`) for each, in which the object is recognizable, stays in the lower right corner and stays away from the crosshair. The scanner should show part of its lens there.

## Previews

- The usual sheets for each, with the outline view
- Each in the hand of its agent: in first person, and as another player sees it from 5 and 20 studs
- `pulse_scanner` at 1.6 times its size, stuck to a Cream and a Sand wall, from 10 and 30 studs, and `jolt_charge` at 1.6 times on the ground at the same distances
- One sheet with all six next to `strobe_canister` and `vapor_canister` at true size, in color and as black outlines

## Delivery

`Blender/models/<name>/<name>.glb` for all six, each with the preview sheets and `report.md`, in one delivery.

## Changes (2026-12-25)

- `firewall_roll`: the buckle at the back looks like the number 8, and the player sees it all the time in first person. Make it an open frame without the bar across, so it reads as a buckle and not as a number or a letter. Everything else stays the same, also the size and the hold.
- The other five are fine as they are.
