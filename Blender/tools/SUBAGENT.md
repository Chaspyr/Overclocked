# Instructions for the subagent that builds one model

You build **one** 3D model for Overclocked, a tactical 5v5 shooter on Roblox. You write one Python script, run it in Blender without a window, look at the pictures, and fix what you see. Work alone: don't start other agents.

## Before you start

Read these in full:

1. The section for your model in the request file you were given
2. `Docs/art-direction.md`, and look at the picture `Docs/art-style-sheet.png` for how the colors and tones are used
3. `Docs/blender-workflow.md`, from "Building" to "Checks before delivery"
4. `Blender/tools/oc/shapes.py`, the building blocks, `Blender/tools/oc/body.py` for natural shapes, the first 100 lines of `Blender/tools/oc/model.py`, the settings, and `Blender/tools/template.py`

## Limits

- Write only in your own folder, `Blender/models/<name>/`, or the folder you were given instead. Write nothing by hand there except `<name>.py`: the tools make the rest.
- Don't change `Blender/tools/`, `Docs/` or anything else. The Blender session writes the changelog entry, not you. If a tool is wrong or misses something, say so in your answer.
- Never open a Blender window: always use `--background`. Don't touch Roblox Studio, don't upload, don't download, don't commit.
- Use only shapes your script makes. No downloaded models or textures.
- Don't loosen a check to get through it. `allow_reserved` and `allow_floating` are only for what the request asks.
- If the request is unclear or contradictory, don't guess about size, moving parts or play. Stop and answer with the question.

## Build

Give `<name>.py` the same structure as `template.py`, with the settings from the request. Then run it from the repo root:

```powershell
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --background --factory-startup --python-exit-code 1 --python "Blender\models\<name>\<name>.py" | Select-String -CaseSensitive "^oc>|Error|^  File"
```

One run takes about 10 to 20 seconds. It builds, checks, renders the sheets, exports, opens the export again and writes `report.md`. Exit code 1 means it isn't finished. The sheets are made even when a check fails, so you can look at the same time.

**Plan first.** Decide on the one shape you could draw in five seconds. Then the medium parts that explain how the object works. Then the small accents. Write the measurements down as named values at the top of `build`, so that changes stay easy.

### One family

Other subagents build other models at the same time. These shared measurements make them look like one game:

- **Bevels:** 0.12 to 0.15 on the big shape of props and buildings, 0.04 to 0.06 on medium parts, 0.015 to 0.03 on weapons and agents. One cut, in the lighter tone of the part's own color.
- **Bolts:** `bolt()` with six sides, in Stone with a Stone Light top. If the request has no Stone, use its darkest metal tone. Radius 0.12 on props, 0.18 to 0.25 on buildings. Weapons have at most a few pins, in Gunmetal.
- **Vents:** horizontal slats in a raised frame, like `louvers()`.
- **Panels:** sunk or raised by 0.05 to 0.1 on props and 0.1 to 0.2 on buildings, with cut corners where that suits the shape.
- **Outlines:** cut corners instead of round ones, as in the color swatches on the style sheet.

### Things that go wrong often

- **Left and right:** something that faces −Y has its own left side at +X. For a weapon, +X is the side the player sees.
- **The front is −Y,** so the front of a box of depth 4 is at y = −2. Up is +Z.
- **`at` is the center,** `base` is the center of the bottom. Parts are placed in model space, also when a part has its own origin.
- **Nothing may float.** Let every part sink into another by at least 0.03.
- **Flicker:** two colors in one plane flicker in the game. Raise or sink a detail by at least 0.02, better 0.05.
- **Vents and panels:** the back of `louvers()` lies at y = 0. Don't sink it more than 0.03 into a wall, or the wall shows between the slats. Seen from above, slats that overlap look like a flat plate: below eye level, use fewer and shorter ones. For a very shallow vent, see `vent()` in `Blender/models/wall_doorway/wall_doorway.py`.
- **Round shapes:** 8 to 12 sides on pipes, 6 on bolts. The radius goes to the corners, so a round part is a little narrower than twice its radius.
- **Bevel:** one small cut, about 2 to 5% of the size of the part. `edge="... Light"` lets it catch light.
- **`cut()`** needs a tool that sticks out past the surface.
- **Moving parts** need room: look at the moved position for parts that go through each other.
- **Named sides** such as `panel("front")` pick the outermost faces on that side of the shape. For any other face, use `where(center, normal)`.
- **Moving parts are checked for flicker** in both positions, but not for passing through each other. That is up to your eyes. Use a closeup with `moved="..."` to see inside something that opens.
- **Collision** is only made when the request asks for it: `m.collision()`, with as few plain boxes as describe what players bump into.
- **Triangle budget:** box 12, box with every edge beveled 44, 6-sided cylinder 20, 8-sided cylinder 28, 10-sided cylinder 36, `bolt()` 32. Count roughly before you build: bolts add up fast. The limit in the request wins from the target for its kind, so that warning is then acceptable.
- **Triangles** go to what players see up close. Hidden backs and bottoms stay plain, but closed.

### Base weapons

The standard is `vector`: the same calm shapes and the same amount of detail. **The newer requests follow the baseline guns instead** (`Blender/models/baseline_guns`): much more detail, and nearly black tones in an own picture. Then the request wins from the rules below about colors, ribs and amount of detail.

A base weapon is the quiet starting point that makes a skin feel special later. It must look well made, not exciting.

- **A few large, clean shapes.** Spend the effort on proportions, on how the parts meet, and on bevels that catch light. Leave out anything that doesn't make the weapon work: no jokes, symbols, vents in rows, ribs, cables or bolts as decoration.
- **Colors:** Graphite and Ink, with Gunmetal for metal and Gunmetal Light for its edges. Nothing else.
- **Dark on dark needs shape.** Graphite and Ink have no tones of their own, so separate parts with a step, a gap or a cut of at least 0.02, not with color.
- **No sight,** front or rear, unless the request asks for one. The top stays flat and free.
- **The outline does the work.** It must differ from the other weapons in the table of the art direction.
- **Hands must fit.** A palm is about 0.3 wide and closes around something 0.15 to 0.25 thick. Copy `grip()` from `vector.py` for a gun, and change it only where the shape of the weapon asks for it.
- **The rules for all weapons** in the request count as much as your own section. Read both.
- **One main shape.** Read what the other weapons in the request look like, so yours can't be mistaken for one of them. Look at yours next to `Blender/models/vector/preview_1_views.png`: same family, other outline.

Settings, besides those of every model:

```python
kind="weapon", origin="custom",      # (0, 0, 0) is in the grip, where the palm holds it
slack=0.1,                           # only when the request says that sizes may differ by 10%
weapon=Weapon("rifle",               # "rifle": left hand on the front. "pistol": left hand against the right one. "knife": right hand only
              muzzle=(0, -2.25, 0.295),                 # the center of the opening
              strip=((0, -0.22, 0.465), 0.20, 0.71),    # center of the flat top, width, length. Leave it out without a strip
              left=((0, -0.95, 0.29), 0.25, 0.25)),     # rifle: middle of the front part, its width and height there. Pistol: ((0.06, -0.08, -0.06),)
moves=[
    Move("magazine", slide=(0, 0, -0.45), label="magazine slides out"),
    Move("bolt", turn=60, axis="Y", label="bolt turns up", then=Move("bolt", slide=(0, 0.4, 0), label="bolt slides back")),
    Move("crane", turn=80, axis="Y", label="cylinder swings out", carry=("cylinder",)),
],
```

- **Own colors,** only when the request says so: `own_colors={"Steel": "282A2E", "Hole": ("060607",)}` in `Model`, and the same names in `colors`. Paint with `"Steel"`, and give bevels `edge="Steel Edge"`. The tools make every face that looks up lighter and every face that looks down darker, the same way as the baseline guns, so never write those tones yourself. A color in brackets has no tones.
- **A knife** lies in the closed hand: `Weapon("knife", agents=("surge", "haze"), free=(y front, y rear), right=((x, y, z), (rx, ry, rz)))`. `free` is the bare handle. The run measures the air between handle and skin for every agent, and fails when anything else cuts into a hand. The report has the table.
- **Next to other weapons:** `beside=(("baseline_guns/ak47/ak47.fbx", ()), ("baseline_guns/pistol/pistol.fbx", ("Silencer",)))` makes the sheet `beside`. The names are meshes to leave out.
- **These numbers are measured on the model** and end up in the report under "Points for the game" and "Movements", because the game's code uses them. Don't repeat them in `notes`. Write there only what the tables don't say, such as the place of the left hand during a reload.
- **Which way does it turn?** A turn is counterclockwise when the axis points at you. Check it on the `moving` sheet. The weapon's own left is +X.
- **A slide goes until the part is completely free** of the body, or fully open, not further.
- **Hollow where it matters.** When a part moves away you look into the weapon: cut a real cavity, close it all around, and make the end of the barrel or an Ink inside visible. The warning "studs inside something" tells you that a moving part goes through another part. Fix it, unless nobody can see it.
- **Look with it open.** Give a closeup of every opening with `moved="bolt"`, or `moved=("magazine", "bolt")`, from the side where the player looks: behind, above and a little to the left.
- **The `held` sheet** shows Surge with the weapon and what the player sees in the game. Judge the weapon there most of all: is the hand around the grip, does the left hand have room, does nothing block the view along the top, and is it still clear what weapon this is? The poses are rough, so fingers may sink in a little.

### Agents

An agent has Roblox's R15 skeleton. Read `Blender/tools/oc/rig.py` too, and `figure()` in `Blender/tools/selftest.py` for a rough example that passes.

- **Settings:** `kind="agent"`, `export="fbx"`, `origin="custom"`, no `moves`, and `rig=Rig(root=, waist=, neck=, shoulder=, elbow=, wrist=, hip=, knee=, ankle=)`. Give the limb joints for the left side, so with a positive x. The right side is the mirror image, but the shapes on it don't have to be.
- **Parts:** make all 15 with `m.body("LeftUpperArm")` and so on. `m.part()` doesn't work here. Everything you add to a part moves stiffly with it, so gear belongs to the part that carries it. A sash across the chest belongs to the UpperTorso only.
- **Every part holds together by itself.** A shape that only touches another body part counts as floating, because it comes loose when the joint turns.
- **Joints:** both parts reach around the joint point. Give elbows and knees a rounded end on both sides, centered on the joint, such as an eight-sided `lathe()` that ends in a dome or a cylinder across the joint. The check bends them to 110°.
- **Hips, shoulders, neck and waist** need the same care. Look at them on the `bent` sheet, which shows the agent bent, aiming and running.
- **Limits per part:** head 4,000, torso 1,750, each arm 1,248 and each leg 1,248. The report shows them. The whole agent still aims for 8,000 to 10,000.
- **Hitboxes:** every point stays inside the boxes in the request.
- **The same skeleton as Surge:** copy `ROOT` to `ANKLE` from `surge.py`, and set `like="surge"`. The run then compares every bone in the two FBX files.
- **Largest sizes:** put every size from the request in `limits=[Limit(...)]`. Give shapes that have their own limit a label with `part.add(shape, label="tank")`, and use `without=` or `only=`. A limit you leave out is not checked, so go through the whole table.
- **Room for the head:** `head_turn=40` checks that nothing on the upper torso cuts into the head when it turns, and makes the `head` sheet. Leave room behind and beside the jaw, and mind hair and headgear that swing back when the head looks up.
- **Hold points:** `grip=(0.705, -0.03, 2.165)` checks that both hands close around the same bar as Surge's. A weapon then fits every agent.
- **Outline first:** players must know this agent from the black outline at 100 studs. The `scale` sheet shows it from that distance.
- **The standard** is `surge`: the same amount of detail, the same care for the face and hands. Look at its sheets and use its script for technique, but never for the person: a new agent gets their own face shape, features, hair, build of the clothes and expression.
- **Dark colors hide detail.** Ink, Graphite, Leather and the accents have no light or dark tones. Ink next to Graphite reads only when the shapes themselves differ, so make those details bigger, and put the accent where it draws the outline.
- **Natural shapes:** `oc/body.py` has helpers. `sec()` makes a cross-section, `loft()` puts a closed skin over several of them, `cap()` rounds a limb around its joint, and `surface()` with `place()` puts something onto a surface.
- **Shares of the visible surface:** accent 10 to 15%, skin 10 to 20%. The report shows them.
- **Clothes can have any color** in the request, never a reserved one. The agent must stand out from every wall: each large part is clearly darker or more colorful than Cream, Sand and Stone. The `walls` sheet shows this. Skin and hair may come close to a wall color, but then something around the head contrasts clearly, such as headwear, a collar or the clothing on the shoulders.

**From somewhere.** Agents come from all over the world. The request gives a home region, and the face, skin and hair fit it. Model the features of one believable person with respect: no stereotypes, no costume, no flags, no jokes about where someone comes from. Ages, genders and face shapes vary too, so the measurements below are a start, not a mold.

**A person first.** Someone who sees the model describes a person before the gear. That depends on these things, in this order:

- **The face is one modelled surface,** not a box with parts stuck on. Write its cross-sections or its points yourself, with more points where the features are: brow ridge, eye sockets, cheekbones, nose, lips, chin and jaw. Model one half and mirror it. Then add what is not symmetrical, such as a raised eyebrow or a crooked mouth.
- **Rough measurements that look right:** the eyes lie halfway between chin and the top of the skull, not of the hair. Between them is room for one more eye. The bottom of the nose lies halfway from the brows to the chin, and the mouth a third of the way from the nose to the chin. The ears reach from the brows to the nose. A stylized face has eyes about a third larger than life, a clear jaw and a simple nose. The neck is a little narrower than the jaw and leans forward.
- **Eyes** make or break it. Set an eyeball into a socket, with an upper lid that covers the top of the iris. A lid that leaves white all around the iris looks frightened or creepy. Both irises look at the same point, straight ahead. The iris is large, and one tiny light facet makes it look alive.
- **Use the tones of the skin** where light and shade would fall: lighter on the nose, cheekbones and lower lip, darker in the sockets, under the nose, in the ears and under the jaw. Large calm planes in between, no patchwork.
- **The expression** comes from brows, lids and the corners of the mouth together.
- **Hair is a mass with a direction** that follows the skull and hides its edge everywhere. The hairline has a shape, with sideburns or temples. No loose spikes on a bald head, no ribbed cap, and no level edge around the head. What it is built from depends on the hair:
  - Straight and wavy: 5 to 8 wide, overlapping locks of different length that taper in one curve. `lock()` in surge.py makes them.
  - Curly: clusters of rounded, faceted clumps of different sizes with an uneven outline.
  - Coily: one full, soft-edged volume with a clear shape and a lightly broken surface, or cut short and close.
  - Braids and locs: thick strands with visible segments, that start in clear partings on the head.
  - Shaved: a thin layer in the hair color with a crisp hairline. Beards work the same way, and follow the jaw.
  - Covered: cloth with a few large folds and real thickness, shaped by the head under it.
  - An accent color in the hair is part of the same lock or strand, without a step where the color changes.
- **Hands** have a palm, a thumb and four separate fingers of different lengths, relaxed and half closed, as if they loosely hold a bar 0.2 thick that runs from front to back. Then a weapon fits in them later.
- **Clothes** hang from the shoulders and gather at the elbow, waist, knee and ankle. Two or three large folds there are enough. Give edges such as hems, cuffs and collars real thickness.
- **It must not look stiff, creepy or like a mask.** Check that on the `face` sheet, which shows the face large, and as small as other players see it.

You get two exports: `<name>.fbx` with the skeleton and `<name>.glb` without it.

#### The agents from Ping on

Ping, Patch, Loop, Banner, Byte and Branch. "Rules for all six agents" in `Blender/requests/018-ping-patch.md` counts for each of them, so read it in full besides your own section, and also `Docs/agent-<name>.md` with its sketch. Then look at the sheets of `surge` and `haze`, which are the standard, and at `Blender/models/agents/preview_agents.png`.

- **Settings that are the same for all six:** `palette="agent"`, `holds="ak47"`, `like="surge"`, `head_turn=40`, `grip=(0.705, -0.03, 2.165)`, `size=(2, 1.2, 5.15)`, `max_triangles=10000`, and `ROOT` to `ANKLE` from `haze.py`.
- **The agent palette** (`AGENT` in `Blender/tools/oc/palette.py`) has all the colors of the six, and nothing else. Every accent has a tone " Dark", so use it for the shaded side, folds and the underside. Branch has " Light" too.
- **Largest sizes,** as `limits=`. Label the gear on the back `"back"`, and everything of a collar, scarf or strap that reaches behind the torso `"collar"`:

  | Limit | Parts | Setting |
  |---|---|---|
  | Head with everything on it | Head | `width=1.2, depth=1.25, high=5.15` |
  | Torso without arms and back gear | UpperTorso, LowerTorso | `width=1.5, depth=1.05, without=("back", "collar")` |
  | Torso with collar and straps | UpperTorso, LowerTorso | `width=1.5, depth=1.15, without=("back",)` |
  | Back gear | UpperTorso | `width=0.9, back=0.555, only=("back",)`. Another width only when your section gives one |
  | Hips and both legs | LowerTorso and the six parts of the legs | `width=1.35, depth=1.05` |
  | Whole body | all 15 | `width=2.0` |

- **Hands:** take `hand_of()` from `haze.py` and change only the color. Every gun and the bayonet fit those hands, so shape, size and place stay the same.
- **The face gets the most care and the most triangles.** `face_surface()` in `haze.py` and the face in `surge.py` show how one closed surface with eye sockets, lids and lips is made. Take the technique, then give this person their own numbers for the shape of skull, brow, eyes, nose, cheeks, lips, jaw and chin. Next to Surge and Haze it must be a different person, not the same head in another color.
- **Plan the triangles before you build:** about 3,600 to 3,950 for the head, 1,650 to 1,750 for the torso, 850 to 1,050 for each arm, 850 to 1,100 for each leg.
- **Plan the accent before you build.** Haze ended at 7% because the accent was only on narrow bands. Give the parts the request names enough surface for 10 to 15%.
- **Closeups,** at least: both hands, the left forearm and hand as in first person (copy that one from `haze.py`), the chest, the back, the belt on both sides, the hair or headwear from behind and above, both ears, the shoes from the front and from behind. Add one for each thing with "must have".
- **The `held` sheet** shows the agent with the AK47 as the game places it. The gear on the chest, belt and forearm must stay clear of the gun and of the arms.
- **Behind and at 100 studs,** the head and back alone must say who it is. Look at the outline from behind on the `scale` sheet, and make a shape bigger when it disappears there.
- **Known pitfalls:** cloth or hair in two dark tones next to each other needs a step in shape. A headband, cap or scarf needs to lie on the hair along its whole length, without a gap. Straps lie on the cloth over their whole length, also over the shoulder. Pockets, badges and patches follow the surface: `sheet()` in `haze.py` does that.
- **What went wrong with Ping and Patch at first,** so check these from round one:
  - **Straps** that run straight from point to point sink into the cloth at the shoulder, and look broken. Put a path point on every edge of the cloth they cross, and make a closeup of the shoulder from behind and above. No check notices it.
  - **Shoulders:** the shoulder of the torso runs into the top of the sleeve, as with Haze. Otherwise there is a notch, and the sleeves look like separate balls.
  - **Stitches, diamonds, splashes and other flat decoration** stand out 0.012 to 0.015 and are sunk in for the rest. Thicker ones look like teeth in the outline and in first person.
  - **Brows** follow the skin to the temple. Straight ones stick out like a visor from the side.
  - **Hats and bands:** keep a band low. A tall one makes a different hat of it.
  - **Accent:** plan 11 to 13%. The report rounds, and 9.6% is not enough.
  - **The black outline from behind** only shows what sticks out past the torso, neck and arms. The sheet `outline` has no view from behind: use the front one, which is its mirror image.
- **What went wrong with Loop and Banner at first:**
  - **Accent at any price:** Banner reached 11% with splashes over half of her trousers, and looked like she wore camouflage. The sketch goes before the number. Make the named parts as large as still looks right, never color whole pieces of clothing for it, and report the exact share when it ends below 10%.
  - **Waist:** the torso tapers gently. Not narrower than about 0.42 on each side, or large gaps open beside the arms.
  - **Skin through the hair:** give the skull the dark hair color everywhere below the hair.
  - **Freckles, spots and marks** on the skin: a tone of the skin, 0.01 out, uneven in size and place.
  - **Stripes and edges that cross a joint** must line up in the bent pose too.
  - **Long thin things in the hair** lie against it. Standing up they look like an antenna.
- **Your own scratch folder:** builders work at the same time. Put loose files only in a folder with the name of your agent, and never run the script of another agent. One run takes 40 to 50 seconds.

### Abilities in the hand

Read `Blender/tools/oc/inhand.py`: the texts at the top, `InHand` and `search()`. `Blender/models/vapor_canister/` is the same kind of object and the standard for the amount of detail.

- **Settings:** `kind="effect"`, `origin="custom"` with (0, 0, 0) in the center of the full size, `palette="agent"`, `max_triangles=900`, and `game=InHand("ping", at=, turn=, view=, also=("patch",))` with the agent of the request first. End the script with `if __name__ == "__main__": run(MODEL, build)`.
- **The hand** of the agents can't change: a palm, a thumb, and four fingers that curl around a bar of about 0.2. Around something larger, the fingers lie half around it. So the place where the hand holds must be plain, without details that stick out.
- **What the run measures** for both hands: nothing sinks in deeper than 0.03, nothing goes right through a finger, no air between palm and object, and no forearm in the object, also in first person. It fails otherwise. Never loosen that.
- **Finding a hold:** you get one to start from, found with a plain block. Once your shape is right, let the tool improve it, and again after every change near the hand. It takes 1 to 4 minutes, so run it in the background, and it prints lines you can copy:

  ```powershell
  & "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --background --factory-startup --python-exit-code 1 --python "Blender\tools\find_hold.py" -- "Blender\models\<name>\<name>.py" near tries=30 | Select-String -CaseSensitive "^oc>|Error|^  File"
  ```

  Without `near` it looks everywhere. `prefer(at, palm, thumb)` in your script adds to the cost of a hold you don't want, for instance `return 5 * (1 - thumb.z)` for a thumb that points up. `look(front, top)` lets it turn the view as well. For a shape with a narrow middle, add the height: `+ 25 * max(abs(at.z) - 0.06, 0)`, or the hand ends up at the top.
- **The forearm is in the way** and the palm stays off the object? The search doesn't turn the object itself. Turn `view` and `carry` by the same angle, up to about 25 degrees around the height, and search again. The game then needs that `Carry` too, so say it in your report.
- **Sharp corners:** the search measures how deep the hand lies in the object, not how deep a corner of the object lies in the hand. The run measures both. So for something with thin panels or sharp corners, try several holds from the list, and keep corners away from the palm with `prefer`.
- **Hollow objects:** the search also misses a finger that goes right through a thin wall, such as the rim of a pot. Search with a copy of the script in your scratch folder in which the hollow is filled, and use that hold in the real one.
- **A cost of 0 is impossible.** Judge the hold on the sheet `game`: does it look like a hand that really holds this? Can you see what the object is from the front, from behind and in first person? Are the most important parts free?
- **In first person** the object sits low on the right. All or nearly all of it is on the screen, and it stays at least 28% of the height of the screen away from the crosshair. The report has the numbers.
- **The object comes from the body** of the agent. Look at it in the script and on the sheets of that agent, and keep that design. It is larger now and gets more detail.
- **Bevels:** 0.012 to 0.025. Details stand out or sink in 0.015 to 0.04.
- **On the ground:** `lying=1.6` shows the object on its back, 1.6 times as large, on three floors.
- **On the floors of the map:** `floors=2.4` shows it standing on Sand, Cream and terracotta, 2.4 times as large, from the front, the side and the back, at 5, 10, 30 and 40 studs. Judge those as carefully as the hand: enemies have to find it there.
- **A part that turns,** such as a key: `m.part("key", origin=(x, y, z))` with the origin on the line it turns around, `moves=[Move("key", turn=90, axis="Z", label="...")]` for the sheet `moving`, and `spin=("key", 0.045)` in `InHand`. The run then turns it all the way around in steps of 15 degrees, and fails when anything further than 0.045 from that line comes within 0.01 of the rest. The shaft goes into the body inside that radius, so it stays round and thinner than that.
- **Above the open hand:** `above=0.4` is for something that floats. Then nothing may touch the hand, and the lowest point stays between 0.03 and 0.4 above the palm. There is no hold to look for: use the one you were given.

### Maps in blocks

A whole map comes from its layout file in `Docs/maps`. Read the start of `Blender/tools/oc/plan.py`: `Map(...)` makes the floors, buildings, water, railings and cover exactly as in the layout, and writes the collision list. You never type a size of the layout yourself. What is left for you: colors, letters, landmarks and the places for the pictures.

- **Settings:** `kind="map"`, `origin="custom"`, `map=Map(...)`, no closeups. In `build`, `parts = m.map.build(m)` makes everything, and `m.map.letter(parts["bakery"], "A", (x, h, z), "south")` puts a letter on a wall.
- **Everything is in plan coordinates:** x east, height, z south. `pbox(size=(x, height, z), base=(x, h, z))` makes a box there, and `spot(x, h, z)` turns a plan position into a Blender one for the other shapes. Never write −x yourself.
- **Landmarks** are parts called `landmark_<area>`: a few large shapes without bevels, recognizable from far below and from every side. They stand on a roof or stay within their cover block, and sink 0.05 into it so no two faces share a plane. Only the ones in `over_floor` may cross the playable part.
- **Pictures:** `eyes=[Eye("label", at=(x, z), dummy=(x, z))]`. The camera stands at eye height and looks at the player. `sheet="cover"` puts a picture on another sheet.
- **Colors of cover:** `full` and `low` for all of it, `cover_colors={"cover_pipe_valve_west": "Teal Light"}` for one. `also={"cover": [names]}` writes those meshes to `<name>_cover.glb` as well, at the same place in the map.
- **The run measures** every square of the exported map and of the collision list, all openings, landmarks and letters, and fails when something differs from the plan. Look at the `above` sheet first: the two pictures must match.

### Sets of pieces, and everything with a collision box

Read `Blender/tools/oc/kit.py`. If there is a sheet with pieces, such as `Blender/models/bakery_area/pieces.md`, it gives the boxes: copy them exactly.

- **Settings:** `size=None`, `max_triangles=0`, `origin="custom"`, and `kit=Kit([Item("wall_16", (x0, y0, z0, x1, y1, z1), 2500, dents=("front",), exact=("left", "right"))], show=[...])`. The box is seen from the origin of the piece. In `Item`, "left" is its own left, so +X, and "front" is −Y. In `.face("left")` and `.panel("left")` of the shapes, left is −X.
- **Build every piece around (0, 0, 0)** in `m.part("wall_16")`, without an origin. The kit lays them out next to each other. With `Kit(..., together=True)` you build them where they stand, and `at=` in `Item` says where the origin lies.
- **Closeups** need `piece="wall_16"`. Then `at` counts from the origin of that piece.
- **`show`** puts pieces together for the sheet `examples`, for instance a wall with its roof edge and a corner. Give several, one with `eye=` as a player sees it and `player=` for the size. Judge the joints there: does the profile carry on, does anything repeat in an ugly way?
- **Shared shapes:** make a profile once, as a list of (y, z) points, and push it through every piece of the set. Then the joints fit by themselves.
- **Bullets stop at the box.** So the run measures on a grid of 0.25 studs that the surface fills it. Don't loosen `out`, `dent` or `top`: change the shape.
- **"Only a plain box" is not finished.** Within 0.5 deep and 0.25 out there is room for real relief: panels, frames, ribs, seams, bolts.

### Walls that a player puts down

Read `Blender/tools/oc/barrier.py`: the text at the top and the settings of `Barrier`. The game stops players and bullets with one invisible box, folds the panels out, and shows one step at a time.

- **Settings:** `kind="effect"`, `origin="custom"`, `palette="agent"`, `size=(6, 0.8, 10)`, `max_triangles=2400` (this counts per step), `states=("whole", "damaged", "broken")` and `game=Barrier(folds=((x, y), ...))`. The parts are called `whole_1` to `whole_4` from −X to +X, and so on. Build everything where it stands, without an origin.
- **The steps stand in the same place.** The run looks at each step by itself. In a closeup, `piece="damaged"` chooses the step.
- **Every mesh must hold together by itself,** because the game turns each panel on its own. A band or hinge that crosses a seam belongs to one panel, or is cut at the seam.
- **What the run measures** on the export, per step: the whole rectangle is filled, no line of sight passes, nothing sticks out of the box, the surface lies at most 0.15 inside the front and back except in grooves of at most 0.3 wide, the share of the accent, and whether both sides are the same. It fails otherwise. Never loosen that: change the shape.
- **The outline stays the same in every step,** also seen at an angle. So a crack ends in a point about 0.2 before the outer edge. At the seams inside the wall it may run on.
- **No gap between panels:** they meet flat on the seam. A chamfer along the seam is fine, because it doesn't go through.
- **A fold line** lies on the surface of the panels, not in the middle: at a fold with y > 0 the backs come together. What stands out near that line cuts into the other panel while it folds. A little is fine, because it takes a second.
- **Damage must show in shape and brightness.** Look at the sheet `steps` first, in the gray pictures from 50 studs. If you have to search for the difference, make it larger, not more.

### Signs and domes that hide players

Read `Blender/tools/oc/screens.py`: the settings and `verify` of `Sign` or `Dome`. Players judge from these where they are hidden, so the sizes are exact.

- **Settings:** `kind="effect"`, `origin="custom"`, `palette="agent"` and `game=Sign()` or `game=Dome()`. The numbers of request 023 are already in there. Build everything where it stands.
- **The sign:** everything in `m.part()`, and the cross in `m.part("cross", origin=(0, 0, 0))`. `size` in the script is the whole box with the cross, 0.5 deep. The picture is made of shallow areas that sink in: at most 0.05 deep, on both sides, with the same places in x. Never cut deeper, and leave the outer edge whole.
- **The dome is one closed skin** with an inside and an outside that share their corners at the bottom rim. A flat panel comes closest to the middle in its own middle, so the corners of the inside lie further out than 20.0. The larger a panel, the more: half its diagonal may be about 11 degrees, with a wall of 0.2. Seams and eyes lie on or in the outside, and stay below 20.6.
- **What the run measures** on the export: the exact size, thousands of lines of sight, also along every edge, the colors where players look, and the place of the cross or the eyes. Never loosen that: change the shape.
- **Calm is the hardest part.** Look at the gray pictures with a player in front: do you see the player first?

### Things on the ground

Read `Blender/tools/oc/ground.py`: the settings and `verify` of `Standing` or `LaidCable`. Never loosen what they measure: change the shape.

- **Something that stands on the map and can be shot:** `kind="effect"`, `palette="agent"`, `game=Standing()`, origin bottom center. The run measures that nothing sticks out of the box that bullets hit, and that there is no gap around its middle, from 48 directions. The sheet `game` shows it on three floors, next to its agent, and next to the plant box of Boardwalk.
- **A cable from loose pieces:** `game=LaidCable()`, `origin="custom"`, and the parts `piece_a`, `piece_b` and `plug` next to each other, each with its origin in the center of its box, and all three in `allow_floating`. `size` in the script is the whole row. The run puts all pairs of pieces together in bends of 20, 50 and 90 degrees to both sides, also longer and shorter, and measures the outside at four heights.
- **Round ends:** turn the cross-section of the cable around the middle of the end, in an even number of steps, so that the widest places and the tip are corners. Four steps lie at most 0.010 inside the full round, and 0.012 is allowed. The top and the sides of both pieces must be the same at the ends.
- **Look at the gray pictures.** The accent of Branch is about as bright as the terracotta floor. Dark sides and the shadow then have to show the shape.

### Smoke clouds

The game calculates with a plain sphere or box, so a smoke has limits for how far it sticks out and how deep its grooves are. They make it fair: never loosen them. Read `Blender/tools/oc/cloud.py`.

- **Settings:** `kind="effect"`, `origin="custom"`, and `cloud=Cloud(stands=, ball=(8.8, 10))` or `Cloud(stands=, wall=, side=, core=)` with the numbers from the request. The run measures them on the exported file, between the rays too, and makes the sheet `game`.
- **The surface is one shell:** `puffs(base, [Puff(at, radius, top, power), ...], edge)` lets round domes cut into each other. `base` is `Ball(low, high)` or `Slab(size, side, rim)`. Flat facets cut a little into a curved groove, so keep `low` and `side` a bit above the limit.
- **Places:** `spread(base, radii, seed, fixed=())` mixes them evenly. Place the puffs that make the outline yourself, and give those as `fixed`.
- **What makes it a cloud and not a rock:** clearly round domes, grooves that reach the full depth, large puffs next to small ones that sit in the grooves between them, and a bumpy outline. Too much overlap makes the grooves shallow, too little leaves flat valleys. `power` 2 to 2.5 is a ball, 3 and more a flat top with steep sides.
- `edge` sets how many triangles a puff gets. Puffs on the rim of a wall need `Puff(..., edge=1.5)` or so, because long facets cut the rim off. `clear=` with the size of the core raises the last corners that still do.

### Small things in the game

Read `Blender/tools/oc/game.py`. Both add the sheet `game`.

- **Something that is thrown:** `game=Thrown()` shows it in the air, turned in several ways, at 15 studs in front of a Sand and a Cream wall.
- **A round field of loose pieces:** `game=Field(...)` with the numbers from the request. `beside="coolant_field"` shows both fields next to each other, in color and in gray. The run measures the pieces on the exported file, puts the border together, and shows the whole field.

## Look

After every run, open **every** `preview_*.png` with the Read tool. Passing the checks says nothing about whether it looks good. Judge it as a critical art director who has not seen the script, and go through this list:

| Question | Sheet |
|---|---|
| Can you tell what it is from the black outline alone? | outline |
| Is there detail in three sizes, with calm areas between? Not too plain, not evenly covered? A base weapon may be plain | views, details |
| Does the detail explain how the object works? | views, details |
| Is it chunky, a little cartoony, and still believable? Nothing thin? | views, scale |
| Scenery: is one small thing slightly off or funny, if the request leaves room? Walls, floors, cover and doorways stay straight | views |
| Base weapons: is it simple, dark and quiet? What can still go? | views, details |
| Agents: is it a person first? Is the face likeable and alive, not stiff, creepy or a mask? Who is it? | face, views |
| Are there gaps, parts that cut through each other, parts in the wrong place, or odd triangles? | details, moving |
| Does it look finished from the back and the top? | views |
| Is the size right next to the player, and is a handle, button or door the right size for a hand or a body? | scale |
| Scenery: does a player stand out in front of it? | scale |
| Agents: does every large part stand out from all three walls, close by and from 60 studs? | walls |
| Is it still clear from 60 studs? | scale |
| Do moving parts turn around the right point? | moving |
| Agents: do all joints stay closed, does nothing come loose, and does the pose look natural, also crouching? | bent |
| Agents: does the collar or hood stay free of the head when it turns? | head |
| Weapons: do the hands fit, and does it look good from the eyes of the player? | held |
| Smokes: is it a soft, puffy cloud from every side, not a rock, a brick wall, a golf ball or a football? Is there no head or person in it, and does nothing repeat? | game, outline |
| Do the colors have the roles in the art direction: main color, trim tone, small accent? | views |

Write down what is wrong, however small, and fix it in the script. Raise `rounds`, run again, and look again.

- Do at least two rounds. The first version always has something to improve.
- Stop when a round finds nothing worth fixing, or after five rounds. If something is still wrong then, put it in `known_problems` and say so. Run once more after changing `known_problems` or `rounds`, so the report is up to date.
- Facts that the code needs, such as where a hand or a sight goes, belong in `notes`, not in `known_problems`.
- Never call a model finished when a check fails.

## Answer

Your answer goes to the Blender session, not to a person. Keep it short:

1. **Result:** finished, not finished, or a question
2. Size, triangles, and the path of the export
3. What you saw and fixed in each round, in one line per round
4. What still isn't right, including doubts and every warning that is left, with why it is acceptable
5. Problems with the tools or these instructions
