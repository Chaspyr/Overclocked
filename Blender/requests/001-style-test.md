# 001: Style test

**Needed for:** judging the style before a map is made. The owner will see these five models next to each other in Studio. They approved sending this test. The setting and Surge's design are still proposals that this test helps them judge.

**Goal:** the five models clearly belong to the same game. Quality matters more than speed.

**Also deliver:** one extra sheet with all five models together at true size, in `Blender/models/style_test/`.

## Round 3: approved, with one last change

The owner approved the looks of all five models for upload to Roblox, once Surge's hair is lowered. Surge sets the standard for agents and the Vector for guns.

- **surge:** lower the hair so nothing is above 5.15 studs. Keep the shape, the face and everything else the same.
- **All five:** export again with the final palette, so every file contains exactly the same palette picture. The shapes of the other four don't change.

## Round 2: changes from the owner

The owner looked at round 1 and asked for two big changes, now worked into `Docs/art-direction.md`:

1. **Base weapons** are simple, mostly dark and don't stand out. Guns have no sight, except the sniper. Skins come later.
2. **Agents** are much more human and show their human parts. Each has a style and vibe that fits their abilities.

**Rebuild `vector` and `surge`** from the sections below, which replace the old ones. Start both designs again from the main shapes instead of adjusting the old ones. Technical parts that worked, such as the skeleton and the closed joints, can stay.

**Leave `crate`, `wall_doorway` and `fan_windmill` as they are.** The owner had no remarks about them.

**Group sheet:** make it again with the new models, and add one picture of Surge holding the Vector with both hands.
## crate

- **Kind:** medium prop, used as low cover
- **What it is:** a heavy equipment case. It stops bullets, so it looks like thick metal, not wood. Chunky corner guards, one latch, one vent panel, bolts on the edges.
- **Size (studs):** 4 × 4 × 4. The top is flat, because players stand on it.
- **Triangles:** at most 2,000
- **Colors:** Sand body, Mist metal, Teal vent
- **Separate parts:** none
- **Origin:** bottom center
- **Must have:** recognizable from all four sides, but not the same on each
- **Must not have:** anything sticking out more than 0.1 studs from the 4 × 4 × 4 shape

## wall_doorway

- **Kind:** building piece
- **What it is:** a wall with an open doorway, made like the outside of a computer case. The doorway is shaped like a port with cut corners and has a light frame.
- **Size (studs):** 16 wide × 2 deep × 12 high. The opening is centered, 6 wide and 8 high, measured at its narrowest.
- **Triangles:** at most 2,500
- **Colors:** Cream wall, light Cream frame, Clay trim along the top, Stone along the ground
- **Separate parts:** none
- **Origin:** bottom center
- **Collision:** also deliver `wall_doorway_collision.glb` with three plain boxes: left, right and above the doorway
- **Must have:** left and right ends that are flat and closed, so copies fit together without a gap or a visible jump. Both long sides are finished, because players see both.
- **Must not have:** detail between 3 and 6 studs high, apart from the frame. Nothing sticking into the opening, and no doorstep.

## fan_windmill

- **Kind:** landmark
- **What it is:** a windmill whose blades are a computer cooling fan, on a tapered tower. It should be recognizable from across the map. Give it one small joke of your own choice, following the art direction.
- **Size (studs):** 30 high in total, tower base about 8 × 8, fan 16 across. The blades stay at least 14 studs above the ground.
- **Triangles:** at most 15,000 for everything
- **Colors:** Mist and Stone tower, Teal blades, Sand hub
- **Separate parts:** `fan_windmill_tower` and `fan_windmill_rotor`. The rotor turns around the axis pointing to −Y, and its origin is on that axis at the center of the hub.
- **Origin:** tower at the bottom center
- **Must have:** a tower that is calm and closed between 0 and 8 studs, because players take cover behind it

## vector

- **Kind:** weapon, seen in first person
- **What it is:** a long, straight, precise rifle in its plain base version. A few large, clean shapes: receiver, slim barrel, handguard, grip, magazine, stock. It looks reliable and quiet, not special.
- **Size (studs):** about 0.4 wide × 3.2 deep × 0.85 high, including the magazine
- **Triangles:** 2,500 to 5,000 for everything. Use fewer if the shapes don't need more.
- **Colors:** Graphite body, Ink for the grip, stock and magazine, Gunmetal for the barrel, bolt and small metal parts
- **Separate parts:** `vector_body`, `vector_magazine` (slides down and out, origin at its top center) and `vector_bolt` (slides back, origin at its center when closed). Write the direction and distance of both movements in the report.
- **Origin:** body at the grip, where the palm holds it
- **Must have:**
  - A flat, empty strip on top of the receiver, about 0.2 wide and 0.7 long, where a holographic sight will appear when scoping. Write the position of its center in the report.
  - A free view along the top from behind
  - An outline that says long, straight and precise without help from color
  - Clean shapes from behind and from the left, which the player sees in first person. Add a preview from that view.
- **Must not have:** a front or rear sight, an accent color, light metal, glow, arrows or other symbols, rows of small decoration, a face, or a real manufacturer's design or logo

## surge

- **Kind:** agent
- **What it is:** a human courier in their twenties who can't stand still and rewired their own gear. Restless, cocky, always about to run. Someone who sees the model should describe a person first and the gear second.
- **Face:** open and fully visible, Skin Brown. Eyes with an iris, one raised eyebrow, nose, a crooked grin, ears, and a plaster across the nose. Stylized and likeable, with clear flat faces.
- **Hair:** Hair Black, short at the sides, swept back as if by wind, only the tips in the Surge accent. It reads as hair, not as spikes or a helmet.
- **Clothes:** short courier jacket with a dark collar and sleeves pushed up to the elbow, bare forearms, fingerless gloves with visible fingers, tapered trousers. Folds and pockets in a few flat faces. No armor plates.
- **Gear that shows the abilities:**
  - Dash: chunky boots with a large, visible spring under the heel
  - Strobe: two flash canisters on the belt
  - Redline: a small battery on the back, thick jumper cables across the chest with clamps you can recognize, and a rev meter on one wrist
  - Goggles pushed up on the forehead, not over the eyes
- **Size (studs):** 5.15 high, standing with the arms down. Everything stays inside these boxes, give or take 0.15:
  - Head with hair: 3.95 to 5.15 high, 1.2 × 1.2. The head fills this box, so it is larger than in round 1.
  - Body with arms and gear: 2.05 to 3.95 high, 2.0 wide × 1.1 deep
  - Legs: 0 to 2.05 high, 2.0 wide × 1.1 deep
- **Triangles:** 8,000 to 10,000 in total, and per part at most: head 4,000, upper and lower torso together 1,750, each arm 1,248, each leg 1,248. Spend most of the head's share on the face.
- **Colors:** Ink and Graphite clothing, Leather boots, gloves and belt, Gunmetal for metal, Skin Brown, Hair Black, and the Surge accent on 10 to 15%. Dark clothing and hair cover at least 60%. The whites of the eyes are the lighter Cream.
- **Skeleton:** Roblox's standard R15, exactly as in https://create.roblox.com/docs/avatar/character-bodies/specifications.md
  - 15 meshes with Roblox's names, such as `UpperTorso_Geo` and `LeftHand_Geo`
  - Roblox's standard bone hierarchy and names, starting at `Root`
  - Every part is stiff: each vertex belongs fully to the bone of its own part
  - Every part is closed at the joints, with rounded ends that stay filled when an elbow or knee bends
  - No finger bones, facial animation, cages or attachments
- **Origin:** follow Roblox's rules for the root, with the feet on the ground otherwise
- **Export:** `surge.fbx` with the skeleton, and `surge.glb` without it for judging the look
- **Extra previews:** the face large from the front, from an angle and from the side; the hands; and the bent, aiming and running poses from round 1
- **Must have:** a face that looks good up close and from 16 studs, and a clear outline at the head and back, readable at 100 studs
- **Must not have:** a covered face, a mask or visor, a robot or armor look, glow, team colors, cables that hang loose from the body, or a likeness to a real person or a character from another game
