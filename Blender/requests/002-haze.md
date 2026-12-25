# 002: Haze

**Needed for:** the second playable agent. Haze's abilities already work in the game, but Haze still has a plain Roblox body.

**Approved:** the project owner approved this look on 2026-12-24. The full design is in `Docs/agent-haze.md`, with a sketch in `Docs/agent-haze-sketch.png`. Read both, and `Docs/art-direction.md` again, because it has changed.

**The standard is Surge** (`Blender/models/surge/`): the same quality, amount of detail and finish. The two must clearly belong to the same game, and never be mistaken for each other. The sketch shows the idea, the colors and where things are. It is flat and rough, so don't copy its shapes literally.

**Also deliver:**

- One extra sheet with Surge and Haze next to each other at true size, from the front, side and back, and as black outlines, in `Blender/models/agents/`.
- One picture of Haze holding the Vector with both hands, made like the one of Surge.

**Palette:** add these two clothing colors at the end of `MORE`, as your README describes. No existing cell may move.

| Name | Lighter | Base | Darker |
|---|---|---|---|
| Pine | `#3A7464` | `#2B5A4E` | `#1F453B` |
| Plum | `#6E4A71` | `#5B3A5E` | `#4A2E4D` |

Export the five delivered models again with the new palette picture, as your README describes. Their shapes and UVs stay exactly the same, because they are already uploaded and will only get the new picture.

## haze

- **Kind:** agent
- **What it is:** a woman in her forties from northern Finland, a cooling technician who has kept machines cool her whole working life. Calm, dry, half listening to music, never surprised. Someone who sees the model should describe a person first and the gear second.
- **Face:** open and fully visible, Skin Pale. Round cheeks, nose, a few simple lines beside the eyes that show her age, heavy upper eyelids over eyes with an iris, relaxed brows, and a small knowing smile to one side. She looks calm and friendly, never angry, sad or ill. Stylized and likeable, with clear flat faces.
- **Hair:** Hair Blonde, long and thick, in a loose, round bun high on the back of the head with a purple hair tie. A few strands have come loose at the temples. It reads as hair, not as a helmet.
- **Headphones:** large, with an Ink band over the hair and purple cups. Her right ear is covered. The cup on her left is pushed back behind the ear, so that ear is free and visible.
- **Clothes:**
  - A soft, roomy Pine hoodie with the hood down behind the neck, purple on the inside, two short drawstrings that lie on the chest, and a front pocket. The right sleeve is long. The left sleeve is pushed up to the elbow, with a bare forearm.
  - An open Graphite work vest over it, with two large pockets
  - Loose, straight Plum trousers, gathered at the ankle, with a pocket on the thigh
  - Sturdy Leather work boots with Ink soles, and thick Gunmetal wool socks folded over the top, with one purple stripe
  - A Leather belt, with a pair of work gloves tucked in on her left
  - A round reflector in Mist, flat on the right side of her chest
- **Gear that shows the abilities:**
  - Vapor: two round Gunmetal canisters with a purple band, on the right side of the belt
  - Coolant: a purple hose from the tank, over the left shoulder and along the outside of the left arm, to a Gunmetal nozzle on a cuff at the wrist
  - Blackout: a round, flat Gunmetal tank on the back, shaped like a kettle, with a lid, a short spout, a purple band and a small pressure gauge
- **Size (studs):** 2 × 1.2 × 5.15, standing with the arms down. Hitboxes are the same for every agent, so loose clothes stay close to the body. The largest sizes:

  | Part | Width × depth | |
  |---|---|---|
  | Head with hair and headphones | 1.2 × 1.25 | 3.95 to 5.15 high, bun and headband included |
  | Torso without arms and tank | 1.5 × 1.05 | The hood may reach 0.1 further back |
  | Tank | 0.9 wide | Reaches no further back than Surge's battery |
  | Hips and both legs together | 1.35 × 1.05 | Boots as long as Surge's |
  | Whole body with arms and hands | 2 | |

- **Triangles:** at most 10,000 in total, 8,000 or more. Per part at most: head 4,000, upper and lower torso together 1,750, each arm 1,248, each leg 1,248. Spend most of the head's share on the face.
- **Colors:** Pine, Plum, Graphite, Ink, Leather, Gunmetal, Mist, Skin Pale and Hair Blonde, with their lighter and darker tones. The Haze accent covers 10 to 15%, only on the parts named here. The whites of the eyes are the lighter Cream. The gauge has a Cream dial.
- **Skeleton:** exactly the one of Surge: the same 15 mesh names, bones, positions and rotations, and the same hold points in both hands. The game's animations, crouching, weapon holding and hitboxes depend on it.
  - Every part is stiff: each vertex belongs fully to the bone of its own part
  - Every part is closed at the joints, with rounded ends that stay filled when an elbow or knee bends
  - The hose ends at the shoulder, elbow and wrist, and the sleeve or a cuff hides each gap. The hood and drawstrings belong fully to the upper torso, and must not cut into the head when it looks up or down by 40 degrees or turns sideways by 40.
  - No finger bones, facial animation, cages or attachments
- **Origin:** the same as Surge
- **Export:** `haze.fbx` with the skeleton, and `haze.glb` without it for judging the look
- **Extra previews:** everything Surge has: the face large from the front, from an angle and from the side; the hands; the bent, aiming and running poses; and the previews in front of a Cream, a Sand and a Stone wall. Add a crouching pose, and the left arm close up, because players see it in first person.
- **Must have:** a face that looks good up close and from 16 studs. A clear outline at the head and back, readable at 100 studs and different from Surge: a round bun, headphones and a round tank. Soft, round and stacked shapes instead of sharp ones.
- **Must not have:** a covered face, a mask or visor, a robot or armor look, glow, steam, team colors, flags or national symbols, anything that hangs loose from the body, an exaggerated or sexualized body, or a likeness to a real person or a character from another game
