# 018: Ping and Patch

**Needed for:** the bodies of the third and fourth agent. The project owner approved their look and abilities on 2026-12-25, and asked for the models of all six new agents: "Yes, approve all six and request all six".

This is the first of three requests: **018** Ping and Patch, **019** Loop and Banner, **020** Byte and Branch. The order counts: 018 first. Deliver each request as soon as it is finished, so the main session can test it while the next one is being built.

**Read first:** `Docs/agents.md`, `Docs/agent-ping.md`, `Docs/agent-patch.md`, and `Docs/art-direction.md` again, because its colors and technical limits have changed. The sketches are `Docs/agent-ping-sketch.png` and `Docs/agent-patch-sketch.png`.

## Rules for all six agents

These count for 018, 019 and 020.

**The standard is Surge and Haze** (`Blender/models/surge/` and `Blender/models/haze/`): the same quality, amount of detail and finish. All eight must clearly belong to the same game, and never be mistaken for each other. The sketches show the idea, the colors and where things are. They are flat and rough, so don't copy their shapes literally.

**People first.** Someone who sees the model should describe a person first and the gear second. Every face is made with the same care, is likeable, and is never a caricature of where someone comes from. All of them are adults.

### Palette

The shared palette has 15 free places, and these six agents need about 40 new tones. So they get **a second palette, the agent palette**:

- It is one picture that all six agents share, embedded in their exports. Use the same small cells as `MORE` has now (32 × 32 pixels in a picture of 512 × 512), with room left for later agents.
- It holds everything the six need: the tones they use from the shared palette with exactly the same values, plus the new ones below. The reserved gameplay colors are not in it.
- The main session will also use it for the things these agents hold in their hands, so give the picture its own file next to `palette.png`, and describe it in your README.
- **The shared palette stays exactly as it is.** No finished model is exported again, and Surge and Haze don't change.
- The rules stay the same: cells never move after the first delivery, and UVs stay in the middle of a cell.

New clothing colors:

| Name | Lighter | Base | Darker | Used by |
|---|---|---|---|---|
| Rust | `#A05A3E` | `#87432A` | `#6B3320` | Ping |
| Petrol | `#416B80` | `#2F5568` | `#234352` | Ping |
| Denim | `#4A6A94` | `#36547C` | `#294263` | Patch |
| Cocoa | `#735545` | `#5E4334` | `#483226` | Patch, Branch |
| Moss | `#63703F` | `#4E5A2E` | `#3C4622` | Loop, Branch |
| Mustard | `#927031` | `#765516` | `#5B4010` | Banner |
| Wine | `#76344B` | `#5E2438` | `#481A2A` | Banner |
| Midnight | `#434B82` | `#2E3566` | `#22284E` | Byte |
| Canvas | `#77683F` | `#5F5230` | `#494024` | Byte |
| Mulberry | `#924870` | `#7A3157` | `#5E2342` | Branch |

Accents:

| Name | Lighter | Base | Darker |
|---|---|---|---|
| Ping | – | `#5FE3C0` | `#3DB797` |
| Patch | – | `#E0568F` | `#B93F72` |
| Loop | – | `#3D8D9B` | `#2D6E7A` |
| Banner | – | `#CC70F2` | `#A24FC8` |
| Byte | – | `#FDCBF8` | `#D99CD4` |
| Branch | `#7CCB34` | `#62B811` | `#4A8F0C` |

Each accent covers 10 to 15% of its agent, only on the parts named in the request, and always on or next to dark parts.

### Size and shape

- **Size:** 2 × 1.2 × 5.15 studs, standing with the arms down. The hitboxes are the same for every agent. The largest sizes:

  | Part | Width × depth | |
  |---|---|---|
  | Head with hair and everything on it | 1.2 × 1.25 | 3.95 to 5.15 high |
  | Torso without arms and back gear | 1.5 × 1.05 | A collar, scarf or strap may reach 0.1 further back |
  | Back gear | 0.9 wide, unless the agent's section says otherwise | Reaches no further back than Surge's battery |
  | Hips and both legs together, with everything on the belt | 1.35 × 1.05 | Shoes as long as Surge's |
  | Whole body with arms and hands | 2 | |

- **Triangles:** at most 10,000 in total, 8,000 or more. Per part at most: head 4,000, upper and lower torso together 1,750, each arm 1,248, each leg 1,248. Spend most of the head's share on the face. The torso has little room, so where a sketch shows many small shapes, make fewer and larger ones.
- **Skeleton:** exactly the one of Surge: the same 15 mesh names, bones, positions and rotations, and the same hold points in both hands. The game's animations, crouching, weapon holding and hitboxes depend on it.
  - Every part is stiff: each vertex belongs fully to the bone of its own part
  - Every part is closed at the joints, with rounded ends that stay filled when an elbow or knee bends
  - Nothing on the upper torso cuts into the head when it looks up or down by 40 degrees or turns sideways by 40
  - Gear on the belt belongs to the lower torso, and stays clear of the thighs as well as possible when an agent runs or crouches
  - No finger bones, facial animation, cages or attachments
- **Hands:** the same size, shape and grip as Surge's and Haze's, because the bayonet and all guns fit those.
- **Origin:** the same as Surge
- **Export:** `<name>.fbx` with the skeleton, and `<name>.glb` without it for judging the look

### Must not have

A covered face, a robot or armor look, glow, team colors, flags or national symbols, text, letters, numbers or brands, anything that hangs loose from the body, an exaggerated or sexualized body, or a likeness to a real person or a character from another game.

### Previews

- Everything Haze has: the face large from the front, from an angle and from the side; the hands; the bent, aiming, running and crouching poses; and the previews in front of a Cream, a Sand and a Stone wall
- The left forearm and hand as in first person, because that is the part players see of themselves
- One picture of the agent holding the **AK47** from `Blender/models/baseline_guns/ak47/` with both hands. The Vector is no longer in the game
- The sheet in `Blender/models/agents/` with every finished agent next to each other at true size, from the front, side and back, and as black outlines. Add each pair to it, so that the last delivery shows all eight
- In that sheet, compare the outlines from behind as they look at 100 studs. Every agent must be recognizable by the head and the back alone

## ping

- **Kind:** agent
- **What it is:** a woman in her late twenties from Accra, Ghana, a radio technician who keeps the signal of the whole town running. Curious, cheerful, quick to laugh, always knows who is around the corner.
- **Face:** open and fully visible, Skin Deep. Wide open eyes with an iris, raised brows, a broad nose, full lips, and a big, honest smile that shows the upper row of teeth. She looks friendly and awake, never frightened. Enough difference between the lighter and darker tone that the face reads well in shade.
- **Hair:** Hair Black, coily, parted in the middle, smooth over the skull and tied in two round, full puffs, high on the sides and slightly to the back. The puffs read as coily hair, not as balls, buns or ears of an animal: slightly irregular, with facets in two tones. A headband in the Ping accent runs over the head in front of them.
- **On the ears:** small round earrings in the accent, close to the ear
- **Clothes:**
  - A short, open Rust jacket with a wide hem, two chest pockets, and the sleeves rolled up to just below the elbow, with bare forearms. A small badge with three rising bars on her right chest: two in Gunmetal Light, the tallest in the accent
  - A plain Graphite shirt with an Ink strip down the middle
  - A short scarf in the accent, tied close around the neck with a point on the chest. It lies flat
  - Straight Petrol trousers with a pocket on each thigh
  - Leather boots with Ink soles and accent laces
  - A Leather belt with a Gunmetal Light buckle
  - A bracelet of round glass beads on the left wrist, in the accent, light Cream and light Rust. It is seen in first person, so give the beads a clear shape
- **Gear that shows the abilities:**
  - Pulse: one round, flat Gunmetal scanner with an accent ring and a dark center, on the right side of the belt
  - Jolt: two short, square Gunmetal blocks with cut corners and an accent band, on the left side of the belt
  - Packet Loss: a flat Gunmetal radio on the back with an Ink strip at the bottom and three upright bars of rising height with accent tips, low on her left and high on her right. Leather straps over the shoulders. It ends below the neck
- **Size (studs):** 2 × 1.2 × 5.15
- **Triangles:** at most 10,000
- **Colors:** Rust, Petrol, Graphite, Ink, Leather, Gunmetal, Skin Deep, Hair Black, Cream and the Ping accent
- **Must have:** two round puffs and three rising bars that can be recognized as a black outline from behind

## patch

- **Kind:** agent
- **What it is:** a man in his sixties from the south of Bangladesh, a repairman who has mended everything that ever broke in a harbor. Warm, stubborn, hums while he works.
- **Face:** open and fully visible, Skin Tan. Friendly eyes with an iris and a few simple lines beside them, a broad nose, thick Hair Gray eyebrows, and a wide, closed smile in a short, full Hair Gray beard and mustache. He looks strong and kind, never frail, stern or ill.
- **Hair:** Hair Gray, short at the sides and back
- **On the head:** a flat, round Graphite work cap with a short Ink peak, a band and a small button on top in the Patch accent. The peak is short enough that eyes and brows stay visible from eye height and from slightly above. A pencil in Hair Blonde behind his left ear, tight against the head.
- **Clothes:**
  - A Denim work jacket, open, with a collar, a chest pocket and the sleeves folded up to just below the elbow, with bare forearms
  - Square patches in the accent on it: one low on his right front, one on the left upper arm, one in the middle of the back. Each has light Cream stitches around the edge
  - A few rows of short, straight Cream stitches next to them. Make few and large ones: they must read as sewing from 10 studs
  - A plain Graphite shirt
  - Cocoa trousers, turned up at the ankle, with one patch on the right knee
  - Leather boots with Ink soles, and a Leather belt with a Gunmetal Light buckle
- **Gear that shows the abilities:**
  - Tripwire: a large spool with wire in the accent and Ink ends, on the right side of the belt
  - Barrier: three folded Gunmetal panels with an accent band, on the left side of the belt
  - Firewall: a Gunmetal roll across the lower back, lying sideways, with accent ends, held by two Leather straps from the shoulders
- **Size (studs):** 2 × 1.2 × 5.15. The roll may be 1.2 wide. The arms must not cut into it in the running and aiming poses, so make it narrower if they do
- **Triangles:** at most 10,000
- **Colors:** Denim, Cocoa, Graphite, Ink, Leather, Gunmetal, Skin Tan, Hair Gray, Hair Blonde, Cream and the Patch accent
- **Must have:** a flat cap and a long, horizontal roll that can be recognized as a black outline from behind
- **Must not have:** a jacket that looks like a traditional costume, or clothes that look poor or dirty. Everything is mended with pride

## Delivery

`Blender/models/ping/` and `Blender/models/patch/`, each with the FBX, the GLB, the preview sheets and `report.md`, plus the agent palette and the sheet with four agents in `Blender/models/agents/`.
