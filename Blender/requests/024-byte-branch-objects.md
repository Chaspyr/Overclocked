# 024: The ability models of Byte and Branch

**Needed for:** what Byte and Branch hold in the right hand, and what their abilities leave on the map. Plain shapes stand in for all of it now. The project owner asked for this on 2026-12-26: "Yes, request the ability models and make the trial sounds".

| Model | Ability | Agent | Where it is seen |
|---|---|---|---|
| `tin_mouse` | Mouse, Multitask | Byte | In the hand (Mouse), and driving over the ground (both) |
| `playback_speaker` | Playback | Byte | In the hand, in the air, and standing on the ground |
| `windup_key` | Multitask | Byte | In the hand |
| `recovery_pot` | Recovery | Branch | In the hand |
| `recovery_plant` | Recovery | Branch | Standing on the map |
| `tangle_roll` | Tangle | Branch | In the hand |
| `tangle_cable` | Tangle | Branch | On the ground, as loose pieces |

**Not part of this request:** Safe Mode, because she holds nothing for it and the game draws the green edge at the feet itself. Also not the lines and rings of the projections, or the sign above the speaker.

**Read first:** "Interface and effects" in `Docs/art-direction.md`, "In hand", "Abilities you can see" and "Colors" in `Docs/agent-byte.md` and `Docs/agent-branch.md`, and the requests 021 (objects in the hand) and 023 (Loop and Banner), because these are the same kinds of models.

## Rules for all seven

- **Colors:** the agent palette (`palette="agent"`), which must not change
- **Must not have:** orange, enemy red, anything that glows, or text, letters, numbers or brands. **No cross on anything of Recovery,** in any color. The pot keeps the clay colors it has on Branch's belt.
- **Closed meshes,** as always

# In the hand

The rules of request 021 count here in full for `tin_mouse`, `playback_speaker`, `windup_key`, `recovery_pot` and `tangle_roll`: the same object as on the body but with more detail, at most 900 triangles, the origin in the center of the full size, the front to −Y, and the real size in the hand give or take 0.05. Only `tin_mouse` has a separate part.

**Told apart by shape.** As a black outline, the five must differ from each other and from the twelve on `ability_objects_12`. Look closely at these: `playback_speaker` next to `jolt_charge` and `pulse_scanner`, `recovery_pot` next to `vapor_canister`, and `tangle_roll` next to `mute_felt` and `tripwire_spool`.

## tin_mouse

- **What it is:** the wind-up mouse from Byte's belt, made from an old tin
- **Size (studs):** 0.36 wide × 0.64 long × 0.44 high, with ears, tail and key. The nose points to −Y.
- **Shape:** a round, bent tin body in Gunmetal Light with a visible folded seam along its back, a pointed nose with an Ink tip, two large round ears in the Byte accent, an Ink eye on each side, and a dark, flat base with a hint of wheels. A short, stiff tail that belongs to the outline, thick enough to be closed. A few small dents or rivets show that he made it by hand.
- **Meshes:** `tin_mouse`, and `tin_mouse_key` for the wind-up key on its back. The key stands upright and turns around a vertical line while the mouse drives. Its origin lies on that line. Turned all the way around, it must not touch the ears or the body. Both together have at most 900 triangles.
- **On the ground** the game shows it 2.4 times as large: 0.86 × 1.54 studs and 1.06 high. It drives at 20 studs per second, and enemies have to notice it and shoot it. So ears, nose and key must be clear from 30 studs, from the front, from the side, and from a player's eyes looking down on it. The bottom is flat.
- **Friendly, never creepy:** a toy, not a rat

## playback_speaker

- **What it is:** the small square speaker from Byte's belt
- **Size (studs):** 0.5 wide × 0.36 deep × 0.5 high
- **Shape:** a Gunmetal case with cut corners. On the front a large round cone, sunken, with a Gunmetal Light ring, an Ink cone and an accent cap in the middle. **On the back a second, smaller cone** or a clear round grille, because the game doesn't turn it to anyone: from every side, people must see that it is a speaker. Something homemade, such as a tin handle on top or a strap in Leather, that also changes the outline from that of a plain box.
- **In the air and on the ground** the game shows it 2.4 times as large, standing upright: 1.2 × 0.86 studs and 1.2 high. The bottom is flat. Enemies have to find it and shoot it within 6 seconds, so it must be clear from 40 studs.

## windup_key

- **What it is:** the wind-up key from Byte's back, taken in the hand
- **Size (studs):** 0.66 wide × 0.16 deep × 0.8 high, standing up, with the two wings on top
- **Shape:** two wide wings in the accent, each with a real hole, as on his back, and a shaft in Gunmetal that is long enough for a closed hand. At the bottom end a square socket. Beveled edges, and a collar between the wings and the shaft.
- **In the hand:** the hand closes around the shaft, and both wings with their holes stay visible above it, also in first person

## recovery_pot

- **What it is:** the clay pot from Branch's belt, with its young plant
- **Size (studs):** 0.5 × 0.5 × 0.8 high. The pot itself is about 0.42 high.
- **Shape:** a clay pot with a thick rim, soil, and five to seven thick, pointed leaves in the greens of Branch, at different heights. One small thing shows that it belongs to someone who cares, such as a strip of Leather around the pot or a small stake.
- **In the hand:** the hand closes around the pot, below the rim. No leaf goes through a finger.

## tangle_roll

- **What it is:** the roll of green cable from Branch's belt
- **Size (studs):** 0.6 wide × 0.24 deep × 0.6 high
- **Shape:** a ring of thick, wound cable in the Branch accent and its darker tone, with an open hole in the middle, tied together with one or two strips of Leather. One loose end with a small plug in Gunmetal sticks out a little, so the outline is not just a ring.
- **Must read as:** cable, not a rope, a snake or a tire
- **In the hand:** the hand holds the ring at one side or from below, and the hole stays visible

## The hands

As in request 021, with the right hand of Byte for the first three and of Branch for the other two. Give `RightHold`, `View` and, if needed, `Carry` for each.

# On the map

## recovery_plant

- **What it is:** the plant that Branch puts down. It has grown at once, and heals teammates within 8 studs for at most 12 seconds. Enemies can shoot it: it has 100 health.
- **Size (studs):** 1.5 × 1.5 × 2.5 high. It has to stay inside 1.6 × 1.6 × 2.6, because that is what bullets hit.
- **Origin:** the middle of the bottom, on the ground
- **Mesh:** one. At most 1,500 triangles.
- **Shape:** the same clay pot as `recovery_pot`, about 1.0 high, with a full, healthy plant in it: thick, pointed leaves in the three greens that spread out in layers, and a clear top. Fill the space well: whoever aims at the middle of the plant has to see a plant there, not a gap.
- **Must be clear** from 40 studs, from all sides and from above, on Sand, Cream and terracotta floors, and stand out from the plants that decorate Boardwalk. Look those up in the finished map models, and say in the report what the difference is.

## tangle_cable

One file with three small meshes. The game lays one long cable in uneven circles inside a radius of 5 studs, from 52 straight pieces that each follow the ground, and puts the plug at its outer end.

| Mesh | What it is | Size (studs) | Triangles |
|---|---|---|---|
| `tangle_cable_piece_a` | A straight piece of thick cable | 0.26 wide × 1.4 long × 0.16 high | at most 60 |
| `tangle_cable_piece_b` | The same piece, with something on it: a Leather clip, or two small leaves as on a young plant | the same, but up to 0.3 wide and 0.24 high | at most 110 |
| `tangle_cable_plug` | The plug at the end, lying flat, with two or three thick prongs | 0.42 wide × 0.8 long × 0.26 high | at most 200 |

- **Direction:** the length runs along Y. The prongs of the plug point to −Y, and the cable goes into it at +Y.
- **Origin:** the center of each mesh's own bounding box
- **Round ends:** both ends of the two pieces are half circles, seen from above, with their middle 0.13 from the end. So two pieces that turn around the same middle close the bend without a gap or a corner. Show this for bends of 20, 50 and 90 degrees. The game makes each piece up to 7% longer or shorter.
- **Shape:** a flat bottom and a rounded top, so it reads as a round cable that lies on the ground
- **Colors:** the Branch accent with its darker tone low on the sides. The plug in Gunmetal, with Gunmetal Light prongs.
- **Must be clear** on every floor from 15 studs, because from there enemies are allowed to see it. Not a toy snake.

# Checks

Besides the usual ones and those of request 021:

1. **The mouse:** turn the key all the way around in steps of 15 degrees and check that it touches nothing.
2. **The plant:** its largest size in every direction, measured in the exported file, stays inside 1.6 × 1.6 × 2.6.
3. **The cable:** the bends above, closed without a gap, measured and not only looked at.

# Previews

- The usual sheets for each, with the outline view
- The five objects in the hand of their agent: in first person, and as another player sees them from 5 and 20 studs
- One sheet with all seventeen objects for the hand at true size, in color and as black outlines
- `tin_mouse` and `playback_speaker` at 2.4 times their size on a Sand, a Cream and a terracotta floor, from 10, 30 and 40 studs with the pixels of a 1080p screen, seen from the eyes of a player. The speaker from the front, the side and the back.
- `recovery_plant` next to a player, and next to a plant of Boardwalk, from 10 and 40 studs
- One laid out cable with its plug, about 10 studs wide, on the three floors: from the eyes of a player at 5 and 15 studs, and straight from above. The way it is laid is in `Code/Client/Client/BranchView.luau`, from line 54.

# Delivery

`Blender/models/<name>/<name>.glb` for all seven, each with the preview sheets and `report.md`, in one delivery. If something here contradicts itself or doesn't work, ask before you build it.
