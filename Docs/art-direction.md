# Art direction

**Status:** first draft, 2026-12-23. Only the items under "Decided" are confirmed by the project owner. Everything else is a proposal.

This document says how the game should look. The Blender session builds from it. Sizes are in studs.

![Style sheet](art-style-sheet.png)

## Decided

- Highly detailed low poly.
- A little cartoony and playful.
- **Base weapons are simple, mostly dark, and don't stand out.** Skins stand out more, depending on their tier. The owner will document skins later.
- **The guns are the eight baseline guns.** The owner chose them on 2026-12-24 to replace the first six. They have iron sights, which replaces the earlier rule that only the sniper has a sight. How a holographic sight fits on them is not worked out yet.
- **The knife is a bayonet,** with as much detail as the guns. The owner decided this on 2026-12-24.
- **Agents look clearly human and show their human parts.** Each has a style and vibe that fits their abilities.
- **Agents come from all over the world.** Every new agent has their own home region and ethnicity, so players can choose from a wide variety of people.
- **Agents can have every common hairstyle, hair type and hair color.**
- **Clothes can have any color.** Agents don't have to be dark.
- **The first map is a sunny harbor town built on a circuit board.** See [maps/boardwalk.md](maps/boardwalk.md).
- **Two models set the standard:** Surge for the detail of agents, and the baseline guns for weapons.

## The look in one line

**A sunny toy city built out of computer parts, where everything runs a little too hot.**

The setting is a proposal that follows the names the game already has: Overclocked, Redline, Coolant, Firewall. Buildings use heat sinks as roofs and fans as windmills. Cables hang across streets like washing lines, and ports serve as doorways. People live here, so there are also plants, laundry, snack stands and hand-painted signs.

## Three rules, in order

When two rules conflict, the higher one wins.

1. **Readable.** A player spots an enemy, a doorway and the bomb at a glance. This is a competitive game first.
2. **Handmade.** Every object looks designed and solid, with detail that explains how it works.
3. **Playful.** Something in every area makes you smile, but it never moves or flashes in a fight.

## What "highly detailed low poly" means here

Detail comes from **shapes, not textures**.

| Do | Don't |
|---|---|
| Model bolts, vents, hinges, cables and panel gaps that show in the outline | Paint fake detail, dirt or scratches into a texture |
| Give each flat face one flat color | Use photo textures, noise or painted gradients |
| Cut corners with one small bevel that catches light | Leave razor-sharp cube edges, or round everything smooth |
| Show the facets: 8 to 12 sides on a pipe, 6 on a bolt | Smooth-shade round shapes until the facets vanish |
| Build detail in three sizes: big shape, medium parts, small accents | Cover a surface evenly with small parts |

**Where detail goes.** Put it around edges, on roofs, along the ground, and on things players see up close. Keep walls calm between 3 and 6 studs above the floor, because heads appear there.

## What "a little cartoony" means here

- **Chunky:** parts are 10 to 20% thicker than real ones. Nothing is thin or spindly.
- **Slightly off:** posts lean and signs hang crooked by 2 to 5 degrees. Walls, floors, cover and doorways stay straight, because players aim and move along them.
- **Simple shapes first:** every object has one shape you could draw in five seconds.
- **Small jokes:** a fan wearing sunglasses, a router with a birdhouse on it, a warning sign nobody could obey. About one per area.
- **No gore:** an eliminated agent breaks up into sparks and small squares, without blood. This disappears within 0.7 seconds and never hides anyone. The squares have the colors of the agent's clothes and hair, never of their skin.

It should not look like a baby toy, a parody or a meme game. No faces on weapons, and no giant heads.

## Color

### Environment

Light, soft and slightly warm. This is about 80% of the screen.

| Name | Hex | Use |
|---|---|---|
| Cream | `#E9DDC6` | Main walls |
| Sand | `#D9C4A0` | Walls, paths |
| Clay | `#C9AE9C` | Roofs, brick |
| Sage | `#B4BFA6` | Plants, painted metal |
| Teal | `#A3BDBA` | Shutters, machines |
| Mist | `#C3C9CF` | Metal, concrete |
| Stone | `#A3A6AB` | Floors, pipes |

Each color has one lighter and one darker tone for trim. The exact values:

| Color | Lighter | Darker |
|---|---|---|
| Cream | `#F5EDDC` | `#CFC0A3` |
| Sand | `#EADBBE` | `#BDA682` |
| Clay | `#DBC4B4` | `#AD9180` |
| Sage | `#C8D1BC` | `#98A389` |
| Teal | `#BCD1CE` | `#86A19E` |
| Mist | `#DADFE3` | `#A6ADB5` |
| Stone | `#AEB1B6` | `#8E9197` |

Strong or dark colors are allowed only on small parts, away from places where players stand.

### Players and weapons

| Name | Hex | Use |
|---|---|---|
| Ink | `#262B40` | Weapon parts, dark clothing |
| Graphite | `#3B4152` | Weapon bodies, dark clothing |
| Gunmetal | `#555B6A` | Metal on weapons and gear. Lighter tone `#6B7180` for edges |
| Leather | `#54403A` | Boots, belts, gloves, bags |
| Surge | `#FFC21F` | Accent |
| Haze | `#7B5CF0` | Accent |
| Ping | `#5FE3C0` | Accent |
| Patch | `#E0568F` | Accent |
| Loop | `#3D8D9B` | Accent |
| Banner | `#CC70F2` | Accent |
| Byte | `#FDCBF8` | Accent |
| Branch | `#62B811` | Accent |

Skin and hair:

| Name | Base | Lighter | Darker |
|---|---|---|---|
| Skin Deep | `#5C3A2C` | `#704839` | `#482C21` |
| Skin Brown | `#8A5640` | `#A06A52` | `#704433` |
| Skin Tan | `#B07A58` | `#C58F6D` | `#946347` |
| Skin Olive | `#C2966C` | `#D3AA82` | `#A47C56` |
| Skin Fair | `#D9A587` | `#E8BCA1` | `#BF8A6C` |
| Skin Pale | `#EBC3AB` | `#F4D6C4` | `#D3A78F` |
| Hair Black | `#2B2422` | `#40363A` | – |
| Hair Brown | `#4E3529` | `#674838` | – |
| Hair Light Brown | `#7A5538` | `#946B49` | `#614229` |
| Hair Blonde | `#D0A552` | `#E0BC72` | `#AD853B` |
| Hair Platinum | `#E4D2A4` | `#EFE2C0` | `#C6B283` |
| Hair Ginger | `#B9582B` | `#CF7142` | `#96431F` |
| Hair Auburn | `#743223` | `#8E4433` | `#5A2519` |
| Hair Gray | `#8A888E` | `#A3A1A7` | `#6E6C73` |
| Hair White | `#DAD7D2` | `#E8E6E2` | `#BDB9B3` |

Clothing, added per agent:

| Name | Base | Lighter | Darker | Used by |
|---|---|---|---|---|
| Pine | `#2B5A4E` | `#3A7464` | `#1F453B` | Haze |
| Plum | `#5B3A5E` | `#6E4A71` | `#4A2E4D` | Haze |
| Rust | `#87432A` | `#A05A3E` | `#6B3320` | Ping |
| Petrol | `#2F5568` | `#416B80` | `#234352` | Ping |
| Denim | `#36547C` | `#4A6A94` | `#294263` | Patch |
| Cocoa | `#5E4334` | `#735545` | `#483226` | Patch, Branch |
| Moss | `#4E5A2E` | `#63703F` | `#3C4622` | Loop, Branch |
| Mustard | `#765516` | `#927031` | `#5B4010` | Banner |
| Wine | `#5E2438` | `#76344B` | `#481A2A` | Banner |
| Midnight | `#2E3566` | `#434B82` | `#22284E` | Byte |
| Canvas | `#5F5230` | `#77683F` | `#494024` | Byte |
| Mulberry | `#7A3157` | `#924870` | `#5E2342` | Branch |

The list of skin and hair colors is a start. More skin tones and natural hair colors are added when an agent needs them.

- **Clothing can have any color** except the reserved ones. Each agent gets their own clothing colors, which are added to the palette with the request.
- **Every agent stands out from the walls.** Large parts are clearly darker or more colorful than the wall colors. This is checked with a preview in front of a Cream, a Sand and a Stone wall.
- **Skin** covers about 10 to 20%: the face, neck, hands and forearms.
- **The accent** covers about 10 to 15%, on clothing and gear. It shows **who** it is, never which team. The project owner approved three models with less on 2026-12-25: Banner (3.4%), Branch (5.87%) and Byte (9.95%).
- **Eyes** use the lighter Cream with an Ink iris.

### Reserved for gameplay

Scenery never uses these colors.

| Meaning | Hex | Also recognizable by |
|---|---|---|
| Enemy | `#F02E3C` | Outline |
| Enemy, colorblind option | `#FFE100` | Outline |
| Ally | `#2F80FF`, or `#78ACFF` for small letters in the feed and scoreboard | Outline and name |
| Bomb | `#FF7A1A` | Ink stripes, its own shape, and a blinking white light. Only the slowing field and the Strobe also use white |
| Slowing field | `#35C4FF` | White edge and flat ice plates on the floor |
| Projection of an ability | `#00FFFF`, 50% transparent | Only its own player sees it, while the ability is in hand |

The outlines of living teammates always show, also through walls and smoke. Those of enemies never do.

### What was checked

The colors were compared in the OKLab color space, for normal vision and simulated protanopia, deuteranopia and tritanopia. The results are calculated and have not been judged by colorblind players.

- Ink and Graphite are far from every wall color in all four cases.
- Enemy red and ally blue stay clearly apart in all four.
- The accents of Surge, Haze, Ping and Patch stay apart in all four. With the four newest accents, two pairs come close with color blindness: Haze and Banner, and Patch and Loop. See [agents.md](agents.md). The first choices for Ping and Patch looked the same with deuteranopia, so they were replaced.
- Yellow is the better enemy color for red-green color blindness, but it is weak against Cream with tritanopia. That is why it is an option and red is the default. Confirmed on 2026-12-24 in a simulation on pictures of the game.
- **Two accents come close to an enemy color:** Surge to the yellow option, and Patch to enemy red. The blue ally outline has to tell friends apart there. Checked with the real model of Patch on 2026-12-25, close by and at 35 studs: a blue and a red outlined Patch are clearly different. Not checked with color blindness simulated.
- **Haze's accent comes close to the ally blue** with deuteranopia. An enemy Haze could look like a friend, so the outlines have to tell them apart. Checked on 2026-12-24 in a simulation: the blue outline does that, because the red one turns dull olive.
- **Light skin, and blonde, platinum, gray and white hair come close to the wall colors.** So something around the head always contrasts clearly, such as headwear, a collar or clothing on the shoulders.
- **Ginger hair looks a little like enemy red** for some types of color blindness. The enemy marking is an outline, so hair color never has to show a team.
- **Clothing colors are checked per agent,** because they can now be anything.
- **No bomb color passed every test.** Orange comes close to enemy red for many players, so the bomb must never rely on color.

## Light

- A sunny late morning, with a clear sky and a few chunky clouds.
- The sun stands diagonally to the streets, never exactly along them. Then two of the four sides of every building are lit, and the color of an area stays visible.
- Warm sunlight and cool, slightly blue shadows. Shadows are never black: a player in shade must still be visible.
- No fog, blur, darkness, rain or flicker on competitive maps.
- **Roblox setting:** use the `Realistic` lighting style, because crisp shadows make modelled detail visible. Compared with the first five models on 2026-12-23: `Soft` washes the colors out to blue-white, while `Realistic` shows the warm cream and sand. The project owner approved `Realistic` on 2026-12-23, and Overclocked DEV uses it. The exact values are in the changelog.

## Agents

All agents share one body size, because the hitboxes are the same for everyone.

| Part | Height above the floor | Width × depth |
|---|---|---|
| Head | 3.95 to 5.15 | 1.2 × 1.2 |
| Body | 2.05 to 3.95 | 2.0 × 1.1 |
| Legs | 0 to 2.05 | 2.0 × 1.1 |

- **What you see is what you can hit.** The body, arms and gear stay inside those boxes, give or take 0.15 studs. Only the held weapon sticks out. Shots at anything outside the boxes miss.
- **A world of people.** Each agent has a home region, and their name, face, hair and voice fit it. No region is used twice among the first eight agents. Skin tones, face shapes, hair types, ages and genders also vary.
- **Home shows with respect.** It is part of who someone is, not a costume. No flags as clothing, no stereotypes, and no jokes about where someone comes from.
- **Hair can be anything people really wear:** straight, wavy, curly or coily, and short, long, shaved, braided, in locs, tied up or covered. Beards and gray hair too.
- **People first, gear second.** An agent is a person in clothes, not a robot or a suit of armor. You should be able to describe who they are before you describe what they carry.
- **Show the person:** an open face with eyes, brows, nose, mouth and ears, plus hair, neck, and hands with fingers. Goggles, headphones and hats sit on the head but never cover the face.
- **Expression:** each agent has one fixed facial expression that fits their character, because there is no facial animation.
- **Real clothes:** jackets, hoods, rolled sleeves, folds and pockets, simplified into flat faces. Hard parts are only used where they do something.
- **Proportions:** a stylized human. The head with hair fills the head box, and hands and boots are a little larger than life.
- **Style and vibe:** pose, clothes, hair and expression tell one story. Every ability has a visible source on the body.
- Each agent has a different outline at the head and back, readable at 100 studs.
- All agents are adults and original. They never resemble a real person or a character from another game.
- Agents use Roblox's standard R15 skeleton with 15 stiff parts. This suits the faceted look and works with the characters the game already uses.

| | **Surge** | **Haze** |
|---|---|---|
| **Home** | Brazil | Finland |
| **Who** | Courier who can't stand still and rewired their own gear | Cooling technician whom nothing can rush |
| **Vibe** | Restless, cocky, always about to run | Calm, dry, half asleep but never surprised |
| **Face** | Skin Brown, one raised eyebrow, crooked grin, plaster across the nose | Skin Pale, a few lines beside the eyes, heavy eyelids, small knowing smile |
| **Hair** | Hair Black, short sides, swept back as if by wind, tips in the accent color | Hair Blonde, long and thick, in a loose bun high on the back of the head |
| **Clothes** | Short courier jacket with sleeves pushed up, fingerless gloves, tapered trousers | Roomy green hoodie under a work vest, loose plum trousers, wool socks, work gloves tucked in the belt |
| **Shapes** | Sharp, angled, leaning forward | Soft, round and stacked |
| **On the head** | Goggles pushed up on the forehead | Large headphones, with one ear free |
| **Signature ability** | Dash: spring-loaded boots | Vapor: two round canisters on the belt |
| **Basic ability** | Strobe: two flash canisters on the belt | Coolant: a hose from the tank to the wrist |
| **Overclock** | Redline: battery on the back, jumper cables across the chest, and a rev meter on the wrist | Blackout: kettle-shaped tank on the back that puffs steam |

The looks of Surge and Haze are approved by the owner. The full design of Haze is in [agent-haze.md](agent-haze.md). The owner approved the other six on 2026-12-25. See [agents.md](agents.md).

## Weapons

These rules are for the **base weapons**, which everyone has. They are the quiet starting point that makes a skin feel special.

- **Simple:** a few large, clean shapes. Detail is limited to what makes it work: barrel, magazine, bolt, trigger, grip. No decoration, symbols or jokes.
- **Dark:** Graphite and Ink, with Gunmetal for metal parts. No accent color, no light metal and no glow.
- **Slightly chunky,** with clean bevels, so it still fits the world.
- **Iron sights** on the guns, and a large scope on the Sniper.
- **Recognizable by outline,** because color no longer helps. Players must see what an enemy carries.
- Moving parts are separate, for reloading and firing.

| Weapon | Outline |
|---|---|
| Bayonet | Long, pointed blade with a round, open ring above the guard |
| Pistol | Small, square pistol |
| Desert Eagle | Large, heavy pistol with a long slide |
| MP5 | Short, with a long, curved magazine |
| Shotgun | Long tube below the barrel, no magazine |
| AK47 | Slim front with a high sight, and a strongly curved magazine |
| M4 | Straight, with a thick silencer |
| LMG | Thick and heavy, with a box and a belt of bullets below |
| Sniper | Very long, with a large scope |

The guns and the bayonet use their own dark color pictures instead of the shared palette. The guns came from another project of the owner, not from a request to the Blender session.

**Skins:** three complete sets for the eight guns are stored in `Blender/models/baseline_guns`: `dragon`, `volcano` and `storm`. The owner asked to keep them for later. They are not uploaded and not in the game, and which tier they belong to is not decided.

## Maps

How layout and looks work together is in [map-design.md](map-design.md), and the first map in [maps/boardwalk.md](maps/boardwalk.md).

- **Every area has one landmark** and its own main wall color, so players can say where they are. Site A leans warm and site B leans cool.
- **Paths read by brightness:** floors are a step darker than walls, and doorways have a light frame.
- **Cover looks solid.** If bullets stop at it, it looks heavy. If bullets can pass through, it is wood or thin sheet metal.
- **No false players:** no mannequins, statues or posters at human size and height.
- **Decoration can't be stood on or hidden behind** unless it is meant as cover.

| Size | Studs |
|---|---|
| Player height, standing and crouching | 5.15 and 3.85 |
| Eye height, standing and crouching | 4.5 and 3.2 |
| Highest jump | 4.5 |
| Low cover: hides a crouching player, shows the head of a standing one | 4 |
| Full cover | 6 or more |
| Doorway | 6 wide, 8 high |

## Interface and effects

- **Interface:** flat panels in Ink with cut corners like the models (top left and bottom right), and rounded, heavy headings in Fredoka One. Numbers stay plain.
- **Minimap:** floors in Ink with a thin light edge, and cover in `#6E7686`. White is you, ally blue your teammates, a diamond in the enemy color is an enemy, and orange is the bomb.
- **Everything outside the menus blocks the view as little as possible.** The project owner decided this on 2026-12-24. It is small, close to the edges of the screen and mostly see-through, or has no panel at all. A solid black edge around the letters keeps it readable. Only menus are almost solid.
- **The gun in first person** runs from the bottom right corner towards the crosshair, large and seen from its left side, with the left forearm coming up from below. The project owner decided this on 2026-12-25.
- **Effects:** solid low poly shapes with flat colors, such as faceted smoke puffs and sharp sparks. No realistic smoke or fire.
- **Void walls** (Haze's Blackout) are the exception to the light, soft world: one flat, empty black, perfectly straight, with thin lines in a darker tone of Haze's accent (`#5A3FD0`, because the glow makes it lighter). No large glowing surfaces.
- **Smoke** is a cloud of chunky puffs in a very light purple (`#D6D0EA`). In gray it looked like stone, and in white like an ordinary cloud. Dark players stand out in front of it. From inside, everything is purplish gray.
- **Coolant** is a floor of flat, six-sided ice plates in the slowing field blue, with a white border exactly where the slowing stops. It never hides feet or dropped weapons.
- **Strobe** is the canister from Surge's belt with small glowing windows. It goes off in a glowing cream and yellow burst. Without the glow, that burst looked brown in the shade.
- Smoke must be fully solid, whatever it looks like. Decoration on it can't create gaps, and nothing sticks out of the area that counts as smoke.
- **Projections** show where an ability will land or stand, in aqua and 50% transparent. The project owner decided this on 2026-12-25. They have the real shape and size of the ability, and no glow, because a glow makes them look solid.
- **Abilities in hand** can be recognized by other players: Surge holds the Strobe canister, and Haze points the wrist hose for Coolant or holds a small void wall above an open hand for Blackout. For Vapor, Haze holds a round canister from the belt.
- **The bomb blast** uses the bomb's orange, a lighter orange (`#FFB561`) and dark puffs, and is gone within two seconds.

## Technical limits

Limits marked **Roblox** come from its documentation. The rest are our starting targets, to adjust after measuring the first map.

| Asset | Triangles |
|---|---|
| Any single mesh (**Roblox**) | 20,000 at most |
| Agent, whole body (**Roblox** limit for avatar bodies: 10,742) | 8,000 to 10,000 |
| Base weapon seen in first person | 2,500 to 5,000. The baseline guns have 2,304 to 7,540 |
| Landmark | 5,000 to 15,000 |
| Building piece | 300 to 2,500 |
| Medium prop | 500 to 2,000 |
| Small prop | 100 to 500 |

- **One shared palette texture:** 512×512 with 8×8 color cells. Models place their faces in the middle of a cell. Identical meshes with the same texture are drawn together, which keeps a detailed map fast.
- **A second palette for the six newest agents:** the shared palette is almost full. Their models use an agent palette with the same rules and the same small cells. Everything else keeps the shared one, so finished models don't change.
- **One material per mesh** (**Roblox**). Glowing parts are separate meshes, with a name ending in `_Glow`.
- **Closed meshes** without holes or faces of zero thickness (**Roblox**), and quads or triangles only.
- **Reuse:** export each prop and building piece once, then place copies in Studio. Importing a whole map as one file makes every copy a separate asset (**Roblox**).
- **Scale:** 1 Blender unit is 1 stud. Import sizes are always checked in Studio.
- **Collision:** simple boxes, separate from the visible model, so players never snag on detail.
- Weapons need separate moving parts, with the origin at the grip.

## First step: a style test

Before making a whole map, the Blender session makes five models. They go into Studio together, next to each other, for the owner to approve:

1. A crate, as low cover
2. A wall piece with a doorway
3. A fan windmill, as a landmark
4. The Vector, the first gun. Replaced by the baseline guns
5. Surge

Changing direction after five models is cheap. After a whole map it is not.

### Checklist for every model

- [ ] You can tell what it is from its outline alone.
- [ ] It has detail in three sizes, and calm areas between them.
- [ ] It uses only palette colors, and no reserved ones.
- [ ] A player standing in front of it stands out.
- [ ] It stays within the triangle target.
- [ ] It looks right in Studio, not only in Blender.

## Still to change in the game


## Open decisions

1. **Setting:** the harbor town on a circuit board is approved for the first map. Whether the whole game takes place in this world of computer parts is not confirmed separately.
2. **Agents:** whether Brazil fits as the home of Surge.
3. **Weapon skins:** tiers and looks, to be documented by the owner.
