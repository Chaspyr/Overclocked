# Changelog

Every step made or changed in the project, newest first.

## 2026-12-25

### Overclocked DEV is saved (15:44)

- **Saved** at the owner's request, as version 133. It includes the bomb model, `ScreenOrientation` and `AutoJumpEnabled`, which were not saved before. Nothing was published.

### Every device can play the game (15:43)

- **New rule from the owner:** everything has to be properly usable on every type of device, and every test includes them. Added to `instructions.md` as rule 6.
- **New document:** `devices.md` with the controls of every device, how screens adapt, rules for everything we build, the device test and its results.
- **Touch:** buttons for firing (also while aiming), reloading, crouching, silent walk, the scope, weapons, dropping, picking up, planting, defusing, orbs, abilities, menus and spectating. New `Client/TouchControls`.
- **Controllers:** every action has a button. Crouch and silent walk switch on and off, and one button switches between the two guns. All menus work with the D-pad and buttons. New `Client/Controls`.
- **Menus:** a row of buttons above them goes to another menu or closes it. The buy menu shows the time left and the credits.
- **Texts** name the right button for the device, also for PlayStation. New `Client/Device`.
- **Screens:** the interface is larger on TVs and handhelds, menus fit on low phone screens, and everything stays away from the camera notch.
- **New setting:** look speed, for controllers and touch.
- **Fixed on phones with a notch:** the crosshair was 10 pixels below the real aim point, and a flash didn't cover the edge.
- **Fixed for controllers:** while some buttons were held, the server ignored all input of that player. The input contexts that only the client has are now in `ReplicatedStorage`.
- **In Overclocked DEV, not saved yet:** `StarterGui.ScreenOrientation` is `LandscapeSensor` and `StarterPlayer.AutoJumpEnabled` is off.
- **Tested** in Studio's simulators on PC, three phones, two tablets, Xbox, PlayStation and a handheld, and with three players on different devices. No script errors. Not tested on real devices.
- **Updated:** `instructions.md`, `game-design.md` and `technical-design.md`.

### The bomb is finished in the game (14:59)

- **Uploaded** `bomb` to the Overclocked Team group, with the owner's approval. Roblox approved it. The ID is in `assets.md`.
- **In Overclocked DEV:** `ReplicatedStorage.EffectModels.Bomb` with `Body` and `Glow` replaces the plain stand-in. The original is in `ServerStorage.bomb`.
- **Tested** with three players on both sites: planted, dropped, in sun and shade, light on and off. No script errors.
- **Also tested:** an eliminated player who watches a teammate capture an orb sees the orb and hears both sounds. That was still open.
- **Found:** the body of the eliminated carrier falls onto the dropped bomb and hides part of it. Not changed.
- **Updated:** `assets.md` and `technical-design.md`. Request 017 is approved.

### The bomb blinks, and its model is checked (14:38)

- **Model checked:** the main session measured `bomb.glb` of 14:33 again: 1,428 and 252 triangles, and the sizes match the report. It looked at the sheets with all sides, the scale and the game views. The bomb is clear in gray and with the light off too.
- **Changed in the code:** every client now shows the bomb itself with the new `Client/BombView`. The server no longer makes a block and only keeps the position. The light blinks white once per second while planted, and twice per second in the last 10 seconds.
- **In Overclocked DEV:** `ReplicatedStorage.EffectModels.Bomb` is a plain stand-in. The place has to be saved, or the bomb is invisible.
- **Tested** with two players: planting, the blinking until the blast, defusing and dropping. No script errors.
- **Waits** for the owner's approval of the upload.
- **Updated:** `technical-design.md`.

### Blender: the bomb is ready (14:35)

- **Made for request 017:** `bomb.glb` with two meshes, `bomb_body` (1,428 of 1,500 triangles) and `bomb_glow` (252 of 300). It is a low orange case with wide dark stripes that run diagonally over the top and down all four sides, four thick capacitors, two fat cables, a handle, and a warning light on top.
- **Without color:** the stripes, the outline and the light keep it recognizable in gray, also with the light off. Only on a floor as dark as Graphite do the dark parts fade at 60 studs.
- **Light:** visible from every direction, from eye height and from the ground.
- **Tried on the finished map** (in Blender) at both sites, in sun and in shade, with the light on and off, in color and in gray. It stands out everywhere.
- **Not checked:** how it looks in Roblox Studio. No other model file changed.

### The bomb model requested (14:23)

- **Asked by the owner:** a real model for the bomb, which is still a plain block. The request is `Blender/requests/017-bomb.md`.
- **The idea:** an overcharged power pack of computer parts, orange with wide dark stripes, and a warning light that will blink white. About as large as the block. The shape, the stripes and the light must make it clear without its color.
- **Added afterwards,** after a question from the Blender session: the "Colors" line now also names Cream Light for the light. The request itself stays the same.
- **The owner saved the place** with the orb model in it.

### The orbs are finished in the game (14:22)

- **Uploaded** `orb` to the Overclocked Team group, with the owner's approval. Roblox approved it. The ID is in `assets.md`.
- **In Overclocked DEV:** `ReplicatedStorage.EffectModels.Orb` with `Core`, `Glow`, `Cage` and `Base`, and the original in `ServerStorage.orb`. The texture is removed from `Glow` there, so `OrbView` no longer does that itself.
- **Tested** with three players at the Quay and in the Alley, and with two for the sounds. The look, capturing, the sounds, the sparks and the next round all work, without script errors. No gap is visible under the base in the Alley, so both orbs stay where they are.
- **Not tested with the real model:** an eliminated player who watches a teammate capture an orb.
- **Updated:** `assets.md`, `orbs.md` and `technical-design.md`. Request 016 is approved.

### The final orb checked by the main session (14:16)

- **Checked:** `orb.glb` of 14:14, with the new cage of four upright bars. The main session measured it again: 1,368 triangles, and the sizes and centers match the report. It looked at the sheets with all sides and with the game views. This replaces the check of 14:07.
- **Changed in `Client/OrbView`:** the cage only turns around the vertical axis, as the Blender session advised, and the light parts lose their texture so they can be green. Not seen in the game yet, because that needs the model.
- **Waits** for the owner's approval of the upload.

### Blender: the orb is ready (14:16)

- **Made for request 016:** `orb.glb` with four meshes: `orb_core`, `orb_glow`, `orb_cage` and `orb_base`. Together 1,368 of the 1,700 triangles allowed. The core is a dark processor with pins and a light window on all six sides, and the base is an empty processor socket.
- **The cage changed after 14:07.** The first one had slanted rings. On the finished map it looked like a prohibition sign from the side. It now has four upright bars between two open collars. `orb_glow` is Cream in the file now, and the shape of the other three meshes stayed the same.
- **Measured:** core and cage stay at least 0.053 studs apart in every position. From eye height, at least one light window is always 60% free or more.
- **Tried on the finished map** (in Blender) at the Quay and in the Alley: clear at up to 60 studs, with nothing in the way.
- **Keep the cage upright in the game.** When it tilts, its bars run slanted across the light again.
- **Not checked:** how it looks in Roblox Studio. None of the uploaded files changed.

### The orb sounds play in the game (14:13)

- **Uploaded** `orb_capture` and `orb_taken` to the Overclocked Team group, with the owner's approval. The IDs are in `assets.md`. Roblox was still reviewing them.
- **Tested** with two players: the sounds start and stop at the right moments, from the right place, and can't be heard at the other orb. No script errors. How they sound and how loud they are is for the owner to judge.
- **Updated:** `assets.md`, `orbs.md` and `technical-design.md`.

### The orbs get the Processor sound (14:10)

- **Chosen by the owner:** version A, Processor.
- **Final files:** `orb_capture.wav` (3 seconds) and `orb_taken.wav` (0.8 seconds) in `Audio/sounds/`. `make_sounds.py` makes them now too, and the page `listen.html` has them.
- **Checked:** the 22 ability sounds are exactly the same as before.
- **Loudness in the game:** 0.3 and 0.35 in `SoundConfig`, a first guess. Capturing is a little softer than a Strobe that bounces.
- **Not uploaded yet,** so the orbs are still silent.
- **Updated:** `orbs.md` and `technical-design.md`.

### The orb model checked by the main session (14:07)

- **Files:** `Blender/models/orb/orb.glb` is complete. The Blender session stopped before it sent its delivery message, so the main session checked the files itself. It turned out to be still working: the cage may get one more round, and the light parts become Cream in the file. Both have to be checked again.
- **Request changed:** `016-orb.md` now names Cream for `orb_glow`, after a question from the Blender session. In the game the light stays green.
- **Measured again:** four meshes with 1,344 triangles together, and the sizes and centers match the report.
- **Looked at** all five picture sheets. The orb is clear from every side and from 60 studs, and the base alone looks empty.
- **Not seen yet:** the orb in Roblox Studio. Uploading waits for the owner's approval.

### The two orbs work (14:04)

- **Approved:** the owner confirmed the proposal in `orbs.md`.
- **Requested** the model from the Blender session: `Blender/requests/016-orb.md`.
- **Rules:** an orb at the Quay and one in the Alley, every round once the barriers open. Holding E for 3 seconds gives one Overclock point. Letting go loses the progress, and a player with a full Overclock can't capture it.
- **On the screen:** a green progress bar, "+1 Overclock point" when it is done, and "Your Overclock is already full" when you can't use the orb. The last text wasn't in the proposal.
- **New modules:** `Shared/Match/Orbs`, `Server/OrbCaptures`, `Client/OrbView` and `Client/UseHud`. `Shared/Simulation/BombUse` is now `HoldUse`, because it also handles orbs. The prompt and progress bar moved from `BombHud` to `UseHud`.
- **Tested** with three players and plain blocks instead of the model. The results are in `technical-design.md`. No script errors. Planting and defusing use the renamed code too, so they were tested again: both work, and so does the progress that is saved halfway through defusing.
- **Improved after the first test:** the sparks were too large for the player who stands next to the orb, and the green looked almost white. Both looked right in the second test.
- **Trial sounds:** three versions in `Audio/trial_orbs/`, made by `Audio/trial_orbs.py`. The orbs are silent until the owner has chosen.
- **Updated:** `orbs.md`, `technical-design.md` and `boardwalk.md`.

### The gun sits differently in first person (13:55)

- **Asked by the owner,** with a picture from Valorant as the example.
- **Before:** the gun sat low and close to the middle, so players looked down on it and saw little of its side.
- **Now:** all eight guns sit further to the right, higher and closer to the camera. They run from the bottom right corner towards the crosshair, and the left forearm comes up from below. In a 16:9 screen the muzzle of the M4 is on the same spot as in the example.
- **Unchanged:** the bayonet and the abilities, which already fit with this, and everything other players see. Where bullets land doesn't change either.
- **Tested:** every gun, reloading a pistol, the Desert Eagle, the AK47 and the Shotgun, the bolt of the Sniper, firing, standing against a wall, both agents and spectating. No script errors. Lifting the guns more while reloading was tried too, but blocked more of the view.
- **Good to know:** the gun covers more of the bottom right than before, and the arm is behind the last box of the ability bar. The text stays readable.
- **Not tested:** phones.
- **Updated:** `technical-design.md` and `art-direction.md`.

### Proposal for the two orbs (13:49)

- **New file** `orbs.md` with a proposal for how the orbs at the Quay and in the Alley work, look and sound. Nothing is built. It waits for the owner's answer.

### Haze holds the Vapor canister (13:49)

- **Uploaded** `vapor_canister` to the Overclocked Team group, with the owner's approval. The ID is in `assets.md`.
- **In the game:** Haze holds it in the right hand while Vapor is in hand, with the hold that the Blender session measured. In first person it sits a little further to the right than they suggested, so it stays clear of the ability bar.
- **Tested** with three players: first person, an enemy next to Haze and one at the side, crouching, looking up, and placing the smoke. The hand closes around the canister, and the smoke stands where the projection was. No script errors. The new place in first person was checked alone.
- **Changed in the place:** `ReplicatedStorage.AbilityModels.Vapor` and `ServerStorage.vapor_canister`. The place has to be saved for this.
- **Updated:** `assets.md`, `technical-design.md` and `art-direction.md`.

### The Vapor canister checked by the main session (13:44)

- **Looked at** the preview sheets and measured the file separately: 0.62 x 0.62 x 0.95 studs, 896 triangles, one mesh, with its origin in the center. It has the design of the canisters on Haze's belt and can't be confused with the Strobe. No changes needed.
- **Not checked yet:** how it looks in Roblox Studio. That needs the upload, which waits for the owner's approval.

### Blender: the Vapor canister is ready (13:45)

- **Made for request 015:** `vapor_canister`, the canister that Haze holds in the right hand before placing the smoke. It is one mesh of 896 triangles (900 allowed) and exactly 0.62 × 0.62 × 0.95 studs. It has the design of the canisters on the belt: a round gunmetal bottle with a wide purple band, and a dark valve with a round knob on top.
- **Measured in the real hand of Haze:** palm, thumb and three fingers touch the bottle and sink in at most 0.026 studs. The index finger stays 0.022 above it. The place and turn of the hand are in `report.md`, also written for Roblox.
- **Looked at** in the hand from all sides, in first person, and beside Surge with the Strobe from 20 studs in front of a Sand and a Cream wall. The two are easy to tell apart.
- **Added ourselves:** a small gray plug in the purple band, on the side the player sees.
- **Not checked:** how it looks in Roblox Studio. None of the uploaded files changed.

### Abilities have a confirmation phase (13:41)

- **New rule from the owner:** abilities that are thrown, placed or change the map are taken in hand first. This counts for Strobe, Vapor, Coolant and Blackout. Dash and Redline still work at once.
- **How it works:** the ability key takes the ability in hand instead of the gun, so the player can't shoot. Left click throws or places it. The same key again cancels and brings back the last weapon, without losing the charge.
- **Projections** in 50% transparent aqua show the path and end point of Strobe, the cloud of Vapor, the plates of Coolant on the floor and the wall of Blackout. Only the player holding the ability sees them, and teammates who spectate that player.
- **In hand:** Surge holds the Strobe canister, Haze points the wrist hose for Coolant and holds a small void wall for Blackout. Others see this too. A line above the ability bar shows which buttons to use.
- **Requested** a Vapor canister from the Blender session (request 015). Until it is in the game, Haze's hand is empty with Vapor.
- **Changed after the first test:** the projections looked almost solid, the line of Strobe was too thick close by, its canister was too big for the hand, and a very fast click was lost.
- **Tested** with three players: all rules, 12 throws within 0.03 studs of their projection and 18 placed abilities within 0.06 studs. While running with 100 ms of added ping it was at most 0.8 studs. No script errors and no measurable effect on speed.
- **Not tested:** a controller, and slower computers and phones.
- **Changed in the place:** the new folder `ReplicatedStorage.AbilityModels`. The place has to be saved for this.
- **Repaired:** two words in this changelog that the main session had damaged by mistake earlier today.
- **Updated:** `game-design.md`, `technical-design.md` and `art-direction.md`.

### The finished Ferry and Post Office are in the game (13:10)

- **All areas of Boardwalk are finished now.** Only the water is still a plain block.
- **Uploaded** eight models to the Overclocked Team group, with the owner's approval: `harbor_walls_mist`, `harbor_ground_mist`, `ferry_plug`, `post_parcels`, `start_cover`, `start_details`, `ferry_rest` and `post_rest`. The IDs are in `assets.md`.
- **Built** in Overclocked DEV with `Code/Tools/build_map.luau`, which has `ferry_area` and `post_area` in its list of finished areas now. The map has 1,358 meshes. The collision did not change.
- **Compared** every part of the map with before: only the six plain meshes and the one thin wall piece of Nets and Steps are gone, and the 339 new pieces are added.
- **Tested** with three players: nine routes, nine dashes, eight shots and all four barriers next to the starts. Everything works, without script errors. What you see matches what stops players and bullets, except right along edges.
- **Speed:** in the running game Roblox leaves out what is hidden behind walls. The heaviest view measured, from the Bakery to the Post Office, then draws 113,466 triangles. In Edit it did not, and one view from Ferry draws 444,804. The two starts make no measurable difference in frames per second on this computer.
- **Not tested:** slower computers and phones.
- **Cleaned up:** all temporary files and test parts are removed.
- **Updated:** `assets.md`, `technical-design.md` and `maps/boardwalk.md`.

### Ferry and Post Office checked by the main session (12:37)

- **Looked at** both finished starts from above, from an angle, at eye height and along the longest lines of sight with and without the scope, at the plug and the parcels from several sides, and at Surge, Haze and the blue teammate outline in front of the Mist walls. No changes needed.
- **Measured separately** from the Blender session: all 2,544 floor squares of Ferry and 3,368 of the Post Office are covered exactly once at the right height. Of 31,859 random looks 48 differ, all at an edge. Sizes, middles and triangles match the lists, and all files use the existing color palette.
- **The whole map:** all 22,966 squares have the right height, with all eight finished areas together. It has 501,122 triangles in total.
- **Compared** all 43 uploaded files with the codes written down earlier: unchanged. The new list of Nets and Steps has 193 pieces, and the thin one next to Ferry is gone.
- **Accepted:** from Laundry players see the back of the plug, and from their own start defenders see only the top of the parcels. In the sun the gray floor is only a little darker than the walls.
- **Not checked yet:** how it looks and runs in Roblox Studio. That needs the upload, which waits for the owner's approval.
- **Updated:** `maps/boardwalk.md`. Nothing changed in the game.

### Blender: the finished Ferry and Post Office are ready (12:33)

- **Made for request 014:** both starts and the streets that lead away from them, in `Blender/models/ferry_area/` and `Blender/models/post_area/`. Ferry has 163 pieces of 44 different meshes with 55,684 triangles, the Post Office 176 pieces of 30 meshes with 59,408 triangles. At most 45 meshes and 60,000 triangles were allowed. The lists have the same format as before.
- **Eight new models to upload:** `harbor_walls_mist`, `harbor_ground_mist`, `ferry_plug`, `post_parcels`, `start_cover`, `start_details`, `ferry_rest` and `post_rest`. The other pieces are uploaded already, and none of the 43 uploaded files changed.
- **A new `nets_area.json`:** 193 pieces instead of 194. Compared line by line: only `harbor_walls_nets_face_corner` is gone. It has to be used together with the new list of Ferry.
- **Checked per area:** no holes, no square that differs from the plan, nothing that floats, and all openings as wide as planned. Surge and Haze stand out from every wall and cover, in the sun and in the shade. The blue outline of teammates does too.
- **Checked once for the whole map:** all eight areas with the windmill and the water have 1,360 pieces and 501,122 triangles. No hole in 487,100 looks, and every square has exactly one floor. The check and its pictures are in `Blender/models/boardwalk_finished/`.
- **Known limits:** from Laundry players see the plug from behind, and from Steps only a part of it. From their own start the defenders see only the top of the parcels. In the sun the gray floor is only a small step darker than the walls.
- **Not checked:** how it looks and runs in Roblox Studio.

### The finished Ferry and Post Office are requested (11:31)

- **Requested** from the Blender session, with the owner's approval: both starts and the streets that lead away from them, in `Blender/requests/014-ferry-post-office.md`. They replace six plain meshes. After this, only the water is left of the plain blocks.
- **Measured first in Studio:** which walls and sides of the cover lie in the sun and in the shade, where the longest lines of sight end (126 studs, from Steps to the sorting kiosk and from the Cold Hall to the west wall of the Post Office), where the plain landmarks stand, and which finished pieces already stand at the edges.
- **Our own choices:** two separate areas that share their models. Roof edges in Clay toward A, Teal toward B and Cream in the middle, so players see which way they go. The jokes are a departure board that never finishes loading and a paper airplane stuck in the wall. The parcels are lighter than the strong brown of the block version.
- **A small change to Nets and Steps comes with it:** one thin wall piece on the plain wall of Ferry goes, because that wall gets finished.
- **Found while measuring:** Studio did not leave out what is hidden behind walls this time. A view from Ferry to the north then draws 367,218 triangles in 189 draw calls, nearly the whole map. Earlier numbers, up to 109,230 triangles, were measured while it did leave that out, so the two can't be compared. Why it differs is not known. Because of this, each start gets at most 60,000 triangles.
- **Updated:** `maps/boardwalk.md` and `technical-design.md`. Nothing changed in the game.

### The finished Laundry and Alley are in the game (10:15)

- **Uploaded** seven models to the Overclocked Team group, with the owner's approval: `harbor_walls_sage`, `harbor_ground_laundry`, `laundry_line`, `alley_doors`, `laundry_cover`, `laundry_details` and `laundry_rest`. The IDs are in `assets.md`.
- **Built** in Overclocked DEV with `Code/Tools/build_map.luau`, which has `laundry_area` in its list of finished areas now. The map has 1,026 meshes, of which 7 are still plain. The collision did not change.
- **Compared** every part of the map with before: only the six plain meshes and the four thin wall pieces of Nets and Steps are gone, and the 196 new pieces are added.
- **Tested** with three players: three routes, nine dashes, seven shots and both barriers. Everything works, without script errors. What you see matches what stops players and bullets, except right along edges.
- **Speed:** the heaviest new view, through the street into the yard, draws 71,034 triangles. That is less than the heaviest view of the map. In the yard the area costs about 2 frames per second on this computer with five Studio windows open.
- **Not tested:** slower computers and phones.
- **Cleaned up:** all temporary files and test parts are removed.
- **Updated:** `assets.md`, `technical-design.md` and `maps/boardwalk.md`.

### Laundry and the Alley checked by the main session (03:24)

- **Looked at** the finished area from an angle, at eye height, along the longest lines of sight with and without the scope, at the washing line and the doors from several sides, and at Surge and Haze in front of the walls and the cover. No changes needed. Haze stands out in front of the green walls, also in the shade.
- **Measured separately** from the Blender session: all 3,178 floor squares are covered exactly once at the right height. Of 15,943 random looks 40 differ, all at an edge. Everything on the roofs stands on a building. Sizes, middles and triangles match the list, and all files use the existing color palette.
- **Compared** all 36 uploaded files with the codes written down earlier: unchanged. The new list of Nets and Steps has 194 pieces, and the four thin ones are gone.
- **Accepted:** from the yard only the top of the washing machine doors shows, and in the sun the gray floor is about as light as the walls. The color and the dark border still separate them.
- **Not checked yet:** how it looks and runs in Roblox Studio. That needs the upload, which waits for the owner's approval.
- **Updated:** `maps/boardwalk.md`. Nothing changed in the game.

### Blender: the finished Laundry and Alley are ready (03:21)

- **Made for request 013:** the yard, its street and the Alley up to the Cold Hall as finished pieces, in `Blender/models/laundry_area/`. It has 196 pieces of 34 different meshes (45 allowed), with 71,776 triangles of the 80,000 allowed. The two lists have the same format as before.
- **Seven new models to upload:** `harbor_walls_sage`, `harbor_ground_laundry`, `laundry_line`, `alley_doors`, `laundry_cover`, `laundry_details` and `laundry_rest`. The other pieces are uploaded already, and none of the 36 uploaded files changed.
- **A new `nets_area.json`:** 194 pieces instead of 198. Compared line by line: only the four thin pieces at x 14 are gone. It has to be used together with the new list of Laundry and the Alley.
- **Checked:** no square differs from the plan, there are no holes or overlapping faces, nothing floats, each post of the washing line stands on its own building, and all five measured openings have their exact width.
- **Lines of sight:** of 24,000 pairs of points 57 differ, all right along an edge.
- **Surge and Haze** stand out from every wall, also in the shade (34 to 43 difference in color), and from the washing machines (39 to 52). At the cart it is at least 29. The walls did not have to be lighter.
- **Our own choices:** one cable across the southern Alley instead of two, because the second one hung in front of the washing machine doors, seen from the yard. The street uses floor tiles of the Cold Hall.
- **Known problems:** from the yard only the top of the doors shows, and only along the south and east side. In the sun the gray floor is about as light as the walls, so there only the color and the border separate them.
- **The fault in the crane:** the check accepts only the one spot it found. The same fault has a second end, 1.3 studs lower, that no check ran into. It is in the report of `nets_area`, and still counts as an error if it ever turns up.
- **Changed in `Blender/tools`:** an area can have a known fault in one exact place, and the search for holes no longer mistakes a rounding error along an edge for a hole. The Basin, the Bakery, the Cold Hall and the Quay still give exactly the same lists.
- **Tested:** the whole self-test of the tools passed, with fifteen new cases. Two of the new cases were wrong at first and were corrected, not the checks.
- **Not checked:** how it looks and how fast it runs in Roblox Studio.

### A tiny fault in the crane stays (01:34)

- **Found by** the Blender session during request 013: on the cab of `nets_crane`, a piece of the window frame of about 0.1 by 1 stud folds over itself. It is 23 studs above the street, and players don't see anything wrong.
- **Decided by the main session:** the uploaded crane stays as it is. A new upload is permanent and not worth it for this. The correction is written in the report of `nets_area`, for if the crane ever has to be uploaded again.
- **Asked:** the check has to accept only this one spot, so it still finds every other fault.

### The finished Laundry and Alley are requested (01:03)

- **Requested** from the Blender session, with the owner's approval: the yard where attackers choose between the Alley and the middle, and the Alley up to the Cold Hall, in `Blender/requests/013-laundry-alley.md`. It replaces six plain meshes.
- **Measured first in Studio:** which walls lie in the sun and in the shade, where the longest lines of sight end (111 studs, from Steps to the east wall), where the plain landmarks stand on the roofs, and which finished pieces already stand at the edges.
- **Our own choices:** one area for both, Sage walls with Teal roof edges, washing without the colors of the enemy, the allies or Haze, a floppy disk hung out to dry as the joke, and at most 80,000 triangles. That is less than for earlier areas, because the map gets heavier with every finished area.
- **Extra attention:** Haze wears dark green and has to stand out in front of green walls.
- **A small change to Nets and Steps comes with it:** four thin wall pieces on the plain wall of Laundry go, because that wall gets finished.
- **The owner saved** the place with the finished Nets and Steps.
- **Updated:** `maps/boardwalk.md`. Nothing changed in the game.

### The finished Nets and Steps are in the game (00:32)

- **Uploaded** seven models to the Overclocked Team group, with the owner's approval: `harbor_walls_nets`, `harbor_ground_nets`, `nets_crane`, `steps_clock`, `nets_cover`, `nets_details` and `nets_rest`. The IDs are in `assets.md`.
- **Added in Overclocked DEV:** the seven models in `ServerStorage.MapPieces`.
- **Rebuilt** `Workspace.Map`: 198 finished pieces replace the five plain meshes of Nets and Steps. Compared part by part: nothing else changed, and the collision is the same.
- **Tested with three players run by a script:** walking all routes, Dash into the walls and the spools, shooting past and at the cover, and the two barriers from Ferry. All good, without script errors.
- **Frame rate:** between 38 and 60 frames per second during the test. Showing and hiding the new area in turns made hardly any difference (about 1 ms per frame at most), so the drops come from running a server and three clients on one computer.
- **Two of our own tests were wrong at first:** Roblox's collision shapes for the big plain models are not exact, so the lines of sight were checked again with the real triangles. A shot "through the wall" went through the open passage. The game was right both times.
- **Heavier to draw:** from Nets through the street 43 draw calls instead of 15 and 37,510 triangles instead of 6,258. The heaviest view measured, from the north of the Bakery, went from 102,310 to 109,230 triangles.
- **Not tested:** real people, slower computers and phones.
- **Changed in `Code/Tools/build_map.luau`:** Nets and Steps are in the list of finished areas.
- **Updated:** `assets.md`, `technical-design.md` and `maps/boardwalk.md`.

### Nets and Steps checked by the main session (00:21)

- **Looked at** the finished Nets and Steps from an angle, at eye height, along the longest lines of sight with and without the scope, at the crane and the clock from all sides, and at Surge and Haze in front of the walls and the spools. No changes needed.
- **Measured separately** from the Blender session: all 2,892 floor squares are covered exactly once at the right height, no piece runs through a finished piece of the Quay or the Basin, and nothing floats. Sizes, middles and triangles of all 43 meshes match the list, and all files use the existing color palette.
- **Compared** 23 uploaded files with the codes written down earlier: unchanged. The six files of the Quay were not written to after their upload.
- **Accepted:** from the middle of the Quay, a roof ridge hides the lower half of the crane. From Nets, the street and the north of the Quay it is easy to recognize, so the finished Quay stays as it is.
- **For later:** thin wall pieces lie on the plain walls of Ferry and Laundry. They have to go when those areas are finished, except `harbor_walls_nets_face_3`.
- **Not checked yet:** how it looks and runs in Roblox Studio, and the lines of sight there. That needs the upload, which waits for the owner's approval.
- **Updated:** `maps/boardwalk.md`. Nothing changed in the game.

### Blender: the finished Nets and Steps are ready (00:19)

- **Made for request 012:** the two places between Ferry, the Quay and the middle as finished pieces, in `Blender/models/nets_area/`. It has 198 pieces of 43 different meshes (45 allowed), with 61,336 triangles of the 100,000 allowed. The two lists have the same format as those of the Quay.
- **Seven new models to upload:** `harbor_walls_nets`, `harbor_ground_nets`, `nets_crane`, `steps_clock`, `nets_cover`, `nets_details` and `nets_rest`. The other pieces are uploaded already, and those 29 files did not change.
- **Checked:** no square differs from the plan, there are no holes or overlapping faces, nothing floats, each leg of the clock stands on its own building, and you can't see through the spools. Six of the seven openings have their exact width. Ferry to Steps is 0.015 narrower, because a thin post covers a plain corner of Ferry.
- **Lines of sight:** of 24,000 pairs of points 24 differ, all right along an edge. None of them is between this area and the Quay or the Bakery.
- **Surge and Haze** stand out clearly from all walls and all four sides of the spools (36 to 47 difference in color). The walls did not have to be lighter.
- **Our own choices:** the crane is Sage and lifts a spool in a net. The clock is an alarm clock with two bells, because with one bell it didn't look like a clock. The floor of Steps has a corner tile, because two border strips across the bend looked like a curb.
- **Known problems:** from the middle of the Quay a roof ridge of the finished Quay hides the lower half of the crane. In the long part of Steps the clock only shows from the northwest.
- **Changed in `Blender/tools`:** an area can replace two groups of plain meshes, check lines of sight between chosen parts, and check that a landmark on several legs has solid ground under each. The Basin, the Bakery, the Cold Hall and the Quay still give exactly the same lists.
- **Tested:** the whole self-test of the tools passed, with seven new cases for this area.
- **Not checked:** how it looks and how fast it runs in Roblox Studio.

## 2026-12-24

### The finished Nets and Steps are requested (22:54)

- **Requested** from the Blender session, with the owner's approval: the two places where attackers choose between the Quay and the middle, in `Blender/requests/012-nets-steps.md`. It replaces five plain meshes.
- **Measured first in Studio:** which walls lie in the sun and in the shade, where the longest lines of sight end, and which finished pieces already stand at the edges and on the shared roofs.
- **Our own choices:** one area for both, a crane that isn't yellow, a clock that isn't purple, a network plug mounted like a prize fish as the joke, and at most 100,000 triangles.
- **Extra check:** the whole self-test of the Blender tools, because the last change to it was only tested in part.
- **The owner saved** the place with the finished Quay.
- **Updated:** `maps/boardwalk.md`. Nothing changed in the game.

### The finished Quay is in the game (22:24)

- **Uploaded** six models to the Overclocked Team group, with the owner's approval: `harbor_walls_sand`, `harbor_ground_sand`, `quay_lighthouse`, `quay_cover`, `quay_details` and `quay_rest`. The IDs are in `assets.md`.
- **Added in Overclocked DEV:** the six models in `ServerStorage.MapPieces`.
- **Rebuilt** `Workspace.Map`: 91 finished pieces replace the four plain meshes of the Quay. Compared part by part: nothing else changed, and the collision is the same.
- **Tested with three players run by a script:** walking from Nets to the Bakery and back, shooting past and at the cover, Dash, Coolant, Vapor and Strobe, the barrier at A1, and planting the bomb at A. All good, without script errors, at 60 frames per second.
- **Two of our own tests were wrong at first** and were done again: the lines of sight into the Bakery missed some pieces, and the Strobe went off behind the player. The game was right both times.
- **Heavier to draw:** from the south of the Quay 56 draw calls instead of 35 and 64,840 triangles instead of 27,490. The heaviest view measured, from the north of the Bakery, went from 75,342 to 102,310 triangles.
- **Not tested:** real people, slower computers and phones.
- **Changed in `Code/Tools/build_map.luau`:** the Quay is in the list of finished areas.
- **Updated:** `assets.md`, `technical-design.md` and `maps/boardwalk.md`.

### Quay checked by the main session (22:15)

- **Looked at** the finished Quay from an angle, at eye height, in black and white, along the longest line of sight with and without the scope, and with Surge and Haze in front of the walls and the cover. No changes needed.
- **Measured separately** from the Blender session: all 1,064 floor squares are covered at the right height, no floor pieces overlap, both openings are empty, nothing on the roofs floats or runs through a finished piece of the Bakery or the Basin, and the lamp posts stand outside the railing. Sizes, middles and triangles of all 31 meshes match the list, and all six new files use the existing color palette.
- **Compared** 18 of the 23 uploaded files with the codes written down earlier: unchanged. For the five other Cold Hall files we rely on the check of the Blender session.
- **Accepted:** the lower half of the lighthouse is hidden behind the roofs from most places. This comes from its place in the plan, and the striped tower with two pins still stands out against the sky.
- **Not checked yet:** how it looks and runs in Roblox Studio, and the lines of sight there. That needs the upload, which waits for the owner's approval.
- **Updated:** `maps/boardwalk.md`. Nothing changed in the game.

### Blender: the finished Quay is ready (22:13)

- **Made for request 011:** the waterfront route to site A as finished pieces, in `Blender/models/quay_area/`. It has 91 pieces of 31 different meshes, with 36,136 triangles of the 80,000 allowed. The two lists have the same format as those of the Cold Hall.
- **Six new models to upload:** `harbor_walls_sand`, `harbor_ground_sand`, `quay_lighthouse`, `quay_cover`, `quay_details` and `quay_rest`. The other pieces are uploaded already, and those files did not change.
- **Checked:** no square differs from the plan, A1 and the passage to Nets have their exact width, there are no holes, nothing floats, and no slits in the cover. Of 8,000 lines of sight in the Quay 16 differ, and of 8,000 between the Quay and the Bakery 34 differ, all right along an edge.
- **Surge and Haze** stand out clearly from both shaded walls (38 to 40 difference in color with the wall), also at 126 studs through the scope. The walls did not have to be lighter.
- **Our own choices:** no awnings on the east wall, because they covered the fish boards of the shop fronts. The seagull with headphones stands on the lamp post near the passage to Nets.
- **Known problems:** from most of the map only the upper half of the lighthouse shows above the roofs, and from the middle of the Quay and close below it, it looks more like a plug than a lighthouse. Some slabs in the floor are up to 5.2 deep.
- **Changed in `Blender/tools`:** an area can check extra openings and lines of sight to a finished neighbor, pictures can show crouching agents and one piece as an outline, and a ray exactly along an edge no longer counts as a hole. The Basin, the Bakery and the Cold Hall still give exactly the same lists.
- **Tested:** 30 of the 31 cases in the area part of the self-test passed. The last one had a wrong expectation. It is replaced by two cases that both pass when run separately, but the whole self-test was not run again after that.
- **Not checked:** how it looks and how fast it runs in Roblox Studio.

### The finished Quay is requested (21:15)

- **Requested** from the Blender session, with the owner's approval: the finished waterfront route to site A, in `Blender/requests/011-quay.md`. It replaces four plain meshes.
- **Our own choices:** extra calm walls and floor along the longest line of sight, a lighthouse without red bands, a stone floor instead of wood, and at most 80,000 triangles, because you see the Quay and the whole Bakery at once.
- **Extra check:** lines of sight between the Quay and the Bakery, and pictures of both agents at the far end, also through the scope of the Sniper.
- **The owner saved** the place with the finished Cold Hall.
- **Updated:** `maps/boardwalk.md`. Nothing changed in the game.

### The finished Cold Hall is in the game (20:54)

- **Uploaded** seven models to the Overclocked Team group, with the owner's approval: `harbor_walls_cool`, `harbor_ground_cool`, `cold_hall_machine`, `cold_hall_cover`, `cold_hall_store`, `cold_hall_details` and `cold_hall_rest`. The IDs are in `assets.md`.
- **Added in Overclocked DEV:** the seven models in `ServerStorage.MapPieces`.
- **Rebuilt** `Workspace.Map`: 118 finished pieces replace the nine plain meshes of the Cold Hall. Compared part by part: nothing else changed, and the collision is the same.
- **Tested with three players run by a script:** walking through all three openings, shooting past and at the cover, Coolant, Vapor and Strobe, the barriers at the Alley and the East Drain, and planting the bomb at B. All good, without script errors, at 60 frames per second.
- **Heavier to draw:** from the north-east corner 60 draw calls instead of 23, and 78,214 triangles instead of 10,804.
- **Not tested:** real people, slower computers and phones.
- **Changed in `Code/Tools/build_map.luau`:** the Cold Hall is in the list of finished areas.
- **Updated:** `assets.md`, `technical-design.md` and `maps/boardwalk.md`.

### Cold Hall checked by the main session (20:40)

- **Looked at** the finished Cold Hall from above, from an angle, at eye height, in black and white, with Coolant on the floor, and with Surge and Haze in front of every wall and high cover. No changes needed.
- **Measured separately from the Blender session,** using the box around every piece: all 2,112 squares have exactly one floor piece at the right height, nothing stands in the three openings, and nothing floats above any area of the map. The sizes in the list match the files, and the color picture is the one that is already on Roblox.
- **Decided:** the walls stay Teal. Haze stands out a little less than Surge, but is clear in every picture, also in the shade. The ice cream cone stays as it is: from B1 only its outline is less clear, and its colors make up for that.
- **Not checked:** lines of sight were not measured again, and how it looks in Studio.
- **Next:** the owner's approval to upload. Nothing changed in the game.
- **Updated:** `maps/boardwalk.md`.

### Blender: the finished Cold Hall is ready (20:38)

- **Made for request 010:** site B as finished pieces, in `Blender/models/cold_hall_area/`. It has 118 pieces of 33 different meshes, with 56,646 triangles of the 150,000 allowed. The two lists have the same format as those of the Basin.
- **Seven new models to upload:** `harbor_walls_cool`, `harbor_ground_cool`, `cold_hall_machine`, `cold_hall_cover`, `cold_hall_store`, `cold_hall_details` and `cold_hall_rest`. The other pieces are uploaded already, and those files did not change.
- **Checked:** no square differs from the plan, all three openings have their exact width, there are no holes, nothing floats, and no slits in the cover. Of 8,000 lines of sight, 70 differ, all right along an edge.
- **Our own choices:** the cold store is a model of its own. The scoops are cream, light brown and chocolate, because Clay Light looked pink and Skin Tan looked orange. Two beams run north to south and a third crosses above them, all away from the plant area.
- **Rebuilt once more:** the first ice cream cone looked like a head on shoulders when only its outline was visible. The new one has a straight cone with corners and three separate scoops. From B1 its outline is still less clear than from B2 and B3.
- **Known problem:** Haze stands out from the Teal walls a little less than Surge: 40 against 42 in the sun, and 34 against 38 in the shade (difference in color with the wall).
- **Changed in `Blender/tools`:** the check of openings now allows its two walls to stand on different sides, and an area picture can show Coolant. The Basin and the Bakery still give exactly the same lists. The area part of the self-test passes, with four new cases for the Cold Hall.
- **Not checked:** how it looks and how fast it runs in Roblox Studio.

### The floating ridges of the Basin are fixed (19:55)

- **Corrected by the Blender session:** four roof ridges and two cables on the east side moved a few studs, so they stand on a building. Nothing was uploaded.
- **Rebuilt** `Workspace.Map` in Overclocked DEV with the new list. Compared part by part: only those six pieces have another place.
- **Checked in Studio:** all 31 roof ridges of the Bakery and the Basin stand completely on a building, and it looks right from the Cold Hall, the Alley and the East Drain. Not tested again with players, because these pieces have no collision.
- **Changed in `Code/Tools/map_data.ps1`:** it skips areas that aren't in the builder's list of finished areas, so it no longer stumbles over the unfinished Cold Hall.
- **Updated:** `maps/boardwalk.md`.

### Blender: the floating ridges of the Basin are corrected (19:54)

- **Changed for the correction of request 009:** six pieces in `Blender/models/basin_area/basin_area.json`: four Teal ridges and two cables. All six moved 2.25 studs west, and the pair near the Cold Hall also moved 17 studs south, to where the Alley is the neighbor. There the building is 4 studs wide, which is enough for a ridge. The six pieces now lie at z −14 and z −30.
- **Not changed:** every other piece, `basin_area_pieces.json` and all models. Nothing has to be uploaded again.
- **New check in `Blender/tools/oc/area.py`:** every piece from 8 studs up must stand on a building or cover over its whole footprint, hang on a wall, or reach from one solid end to another. It compares with all areas of the plan. The Basin and the Bakery both have no floating pieces now.
- **Tested:** the check finds both old ridges and a cable without a ridge at one end.
- **Not checked:** how it looks in Roblox Studio.

### The finished Cold Hall is requested, and a mistake in the Basin found (19:33)

- **Approved by the project owner:** requesting the finished Cold Hall from the Blender session.
- **Requested** in `Blender/requests/010-cold-hall.md`: site B with its walls, floor, ice machine, ice cream cone and six pieces of cover. It replaces nine plain meshes. All collision stays as it is.
- **Our own choices:** nothing on the floor may look like ice, because Coolant looks like that. At most four slender roof beams, because they have no collision and a Strobe flies through them. No pink on the cone, because it comes close to enemy red. The snowman with a fan stands on the roof of the cold store.
- **Mistake found:** two roof ridges of the finished Basin float above open street, one above the Cold Hall and one above the Alley. The earlier check only compared the Basin with its own floor, so it missed them. They have no collision, so they don't affect play. The Bakery has no such pieces.
- **Asked to correct** at the bottom of `Blender/requests/009-basin.md`. Only the list of places changes, so nothing is uploaded again.
- **Updated:** `maps/boardwalk.md`. Nothing changed in the game yet.

### The finished Basin is in the game (19:19)

- **Approved by the project owner:** uploading the seven models of the Basin and putting them in Overclocked DEV. Roblox approved all seven. The IDs are in `assets.md`.
- **Replaced:** the four plain meshes of the Basin, the two valves and the ice boxes are now 311 finished pieces in `Workspace.Map.Visual.basin_area`. The windmill, the collision and the rest of the map did not change. That was compared part by part.
- **Changed in `Code/Tools/build_map.luau`:** the Basin is in the list of finished areas.
- **Measured:** the floors match the collision to within 0.23 studs. Of 1,500 lines of sight, 10 differ: seven right along an edge, and three that started inside a valve.
- **Tested with three players run by a script:** walking through both drains and over both ramps, jumping into the basin, shooting between both heights, cover, Vapor and Coolant at the rim, and the barriers. The game gave no script errors.
- **Speed:** looking over the Basin now takes about 40 draw calls instead of 14. One client ran at 57 frames per second with three clients on one computer.
- **Not tested:** real people, slower computers and phones, and shots at the east valve.
- **Updated:** `assets.md`, `technical-design.md` and `maps/boardwalk.md`.

### Basin checked by the main session (19:06)

- **Looked at** the finished Basin from above, from an angle, at eye height, in black and white, and with Surge and Haze on both floors. No changes needed.
- **Measured separately from the Blender session,** using the box around every piece: all 5,104 squares have a floor at the height of the plan, no wall comes too far into the playable part, and everything that hangs on a wall is at least 8.3 studs above the street.
- **Files:** the sizes and triangles of the seven new models match the lists, and they use the color picture that is already on Roblox.
- **Next:** the owner's approval to upload. Nothing changed in the game.

### Blender: the finished Basin is ready (19:05)

- **Made for request 009:** seven new models: `harbor_walls_cream`, `harbor_walls_teal`, `harbor_ground_cream`, `harbor_basin`, `basin_cover`, `basin_details` and `basin_rest`. `Blender/models/basin_area/` puts them together with the pieces of the Bakery: 311 pieces, 87,484 triangles and 44 different meshes. The most allowed is 150,000 and 45.
- **Checked:** both floors and the ramps have the heights of the plan, the rim lies between −0.045 and 0, and the four openings have their exact width. Lines of sight only differ right at an edge. There are no holes or overlapping faces, also not at the Bakery. The six uploaded models are still the same files.
- **Our own choices:** beside M1, thin Cream plates lie on the plain wall of Steps, so the square has one finished wall. The two valves differ in outline: a wide flat cap with a high wheel in the west, two pipe rings and a sloped white top with a low wheel in the east.
- **Fixed while checking:** the cap of the west valve lay at the same height as a wall trim, and a flour mark that looked like a small cloud is gone.
- **Changed in `Blender/tools/`:** `oc/area.py` can now check two floor levels, ramps, a rim, a finished neighbor and unchanged files. `oc/recolor.py` is new and makes a finished kit in other colors. The selftest has seven new cases, and the Bakery still gives exactly the same lists and report.
- **Not checked:** how it looks and runs in Roblox Studio.

### The finished Basin is requested (18:36)

- **Approved by the project owner:** requesting the finished Basin from the Blender session.
- **Requested** in `Blender/requests/009-basin.md`: the square, the basin, both drains with their ramps, and the corridors up to the doors of the Bakery and the Cold Hall. It replaces four plain meshes. The windmill and all collision stay as they are.
- **Reused:** the wall shapes, street details and Clay roof edges of the Bakery. New are Cream walls, Teal roof edges, lighter street tiles, the pieces below the street, and three pieces of cover.
- **Extra attention:** players fight here from two heights, so the rim has to be flat and easy to see, and the lines of sight are checked between both floors.
- **Our own choice:** the small joke of this area is a swimming ring on a hook next to the empty pool.
- **Updated:** `maps/boardwalk.md`. Nothing changed in the game.

### The owner's playtest: map layout and sounds approved (18:34)

- **Playtest by the project owner:** a simple one. The owner is happy with the layout of Boardwalk and with the sounds for now.
- **What this means:** the walls of Boardwalk stay where they are, and the other areas can get their final look. The sounds stay as they are.
- **Not measured:** the numbers in the playtest list of `map-design.md`, such as the share of rounds attackers win. Those need more rounds and more players.
- **Updated:** `maps/boardwalk.md`, `map-design.md`, `movement-and-gun-sounds.md` and `ability-sounds.md`. Nothing changed in the game.

### The knife is called Bayonet (18:31)

- **Asked for by the project owner:** the screen now says Bayonet instead of Knife.
- **Changed:** the weapon id in `Config/Weapons`, `Config/WeaponModels`, `Combat/Loadout` and `Client/GunSounds`, and the name of the model in `ReplicatedStorage.WeaponModels`. The slot, the input action and the sounds keep the word Knife, because players never see those.
- **Tested alone in warmup:** the name, the model in first person, and the sounds of drawing and cutting. There were no script errors.
- **Updated:** `game-design.md`, `technical-design.md`, `art-direction.md` and `assets.md`.

### Blender: the first-person picture of a knife follows the game again (18:29)

- **Changed in `Blender/tools/oc/hold.py`:** the new `View` and `RightHold` of the bayonet from `Shared/Config/WeaponModels`.
- **Tested:** the weapon part of the selftest passes, and the bayonet still builds exactly the same. The delivered sheets are not made again, so they still show the old place in first person.

### The bayonet is in the game (18:28)

- **Approved by the project owner:** uploading the bayonet and replacing the knife with it. Roblox approved the upload. The IDs are in `assets.md`.
- **Replaced:** the model `Knife` in `ReplicatedStorage.WeaponModels` is now the bayonet. The game still calls it Knife, and its damage, speed and reach didn't change.
- **Changed in `Shared/Config/WeaponModels`:** a new grip that fits the thicker handle, and a lower place further to the side in first person, so the longer blade stays away from the crosshair. The cut is a clear sweep from right to left.
- **Fixed while testing:** with that sweep, the hand of other players came loose from the handle. They now have their own shorter cut, `CarrySwing`, used by `Client/WeaponMotion`, `Client/ViewModel` and `Client/HeldWeapons`.
- **Tested with three players run by a script:** Surge and Haze, their own view and seen by others, crouching, aiming up, spectating, a hit at 4 studs (50 damage), no hit at 7 studs, switching weapons, and that it can't be dropped. The game gave no script errors.
- **Not tested:** real people, added ping, and how it looks on a narrow screen.
- **Updated:** `assets.md`, `technical-design.md` and `game-design.md`.

### Blender: the bayonet is finished (18:07)

- **Built:** `Blender/models/bayonet/`, request 008. It has 3,628 triangles, one mesh, and its own color picture in the dark tones of the baseline guns. It still has to be approved, uploaded and put in the game. The old knife model is unchanged.
- **Compared** with the AK47, Desert Eagle and Pistol on one sheet. After that, the back of the blade got a shallow channel and the screws on the side plates got more space, because those two spots were weaker than the guns.
- **Grip:** the handle is 0.235 wide in the middle and has 0.42 of free length. It fits the hands of Surge and Haze, and nothing else cuts into a hand. This needs a new `RightHold` in the game, which is in the model's `report.md`.
- **Added to the tools:** an own color picture for a model whose request says so, held views with both agents, a measurement of the space between handle and hands, and a sheet next to other weapons. The first-person view of a knife now follows the values of the game.
- **Tested:** all ten parts of the selftest pass, and all delivered models still build exactly the same.
- **Not tested:** how it looks in Roblox Studio.
- **Updated:** `README.md` and `SUBAGENT.md` in `Blender/tools`.

### The bayonet is requested (17:52)

- **Decided by the project owner:** the knife is remade completely as a bayonet, with as much detail as the guns.
- **Requested** from the Blender session in `Blender/requests/008-bayonet.md`. The game keeps the old knife until the new one is finished and approved.
- **Changed for this model:** it follows the baseline guns instead of the Vector, and uses their dark tones instead of the blue-gray ones of the old knife.
- **Updated:** `art-direction.md`.

### Footstep, gun and hit sounds are in the game (17:43)

- **Approved by the project owner:** uploading all 50 sounds and putting them in the game, including the hit sounds.
- **Uploaded:** 50 sounds to the Overclocked Team group. Roblox approved all of them. The IDs are in `assets.md`.
- **Added:** `Client/MoveSounds` for steps and landing, and `Client/GunSounds` for shots, reloading, drawing, the knife and hits. `Client/Main` starts them, and `Client/Tracers` passes on shots.
- **Changed:** `Client/Sounds` reuses sounds that ended, plays at most 24 shots of others at once, skips sounds out of range, and has a limiter against distortion.
- **Changed:** `Server/ShotResolver` tells players that they are hit, that a bullet just missed them, and that a knife hit someone. An enemy learns no more about an M4 shot than the point where the bullet passed.
- **Fixed while testing:** most landings after a jump weren't heard. The game now measures how far someone fell instead of how fast.
- **Tested with three players run by a script:** steps, all eight guns, reloading, hits, walls, Coolant, spectating, a new round and a long fight. There were no script errors. The results are in `movement-and-gun-sounds.md`.
- **Not tested:** how it sounds, real people, added ping and slower computers.
- **Known limit:** an enemy's M4 bullet that hits a wall makes no sound.
- **Updated:** `movement-and-gun-sounds.md`, `game-design.md`, `technical-design.md` and `assets.md`.

### The full set of footstep and gun sounds is made (17:18)

- **Chosen by the project owner:** Running B, AK47 A, M4 C and Sniper A.
- **Made:** `Audio/make_gun_sounds.py`, which makes 50 files in `Audio/sounds`, and the page `Audio/sounds/listen_guns.html`. It has steps, landing, all eight guns, reloading, drawing, the knife, and hitting and being hit.
- **Changed after measuring:** the Shotgun, Desert Eagle, LMG and MP5 got a clearer sound of their own, because five guns were too much alike in tone. The sound of a bullet that just misses was too sharp and clipped.
- **Changed:** in `Audio/trial_guns.py`, the Sniper's shot is now separate from its bolt. The trial files stayed the same.
- **Checked:** nothing clips or stops abruptly, all players on the page work, and the ability sounds didn't change. Nobody has listened to the set yet. Nothing is uploaded or in the game.
- **Updated:** `movement-and-gun-sounds.md`.

### Trial sounds for footsteps and guns, and Roblox's standard sounds are off (17:09)

- **Approved by the project owner:** making the trial sounds and turning off the standard sounds.
- **Added:** `Client/StandardSounds`, started from `Client/Main`. It removes Roblox's script for character sounds and what that script already made. Running, jumping, landing and being eliminated make no sound until our own footsteps are ready.
- **Didn't work first:** an empty replacement script in `StarterPlayerScripts`. Roblox overwrites it when the game starts. It is removed again, so nothing in the place itself changed.
- **Tested with two players:** no standard sound is left for either player, also after an elimination and in a new round. Our own Dash still sounds. There were no script errors.
- **Confirmed:** the standard running sound also played while crouching.
- **Made:** `Audio/trial_guns.py`, which makes three versions each of running, the AK47, the M4 and the Sniper, and the page `Audio/trial_guns/listen.html`. The first try had too much bass and was rebuilt.
- **Checked:** all 12 files load on the page, none clips, and steps and shots have the speed of the game. Nobody has judged how they sound. Nothing is uploaded.
- **Updated:** `movement-and-gun-sounds.md`, `game-design.md` and `technical-design.md`.

### Proposal for footstep and gunshot sounds (17:04)

- **Written:** `movement-and-gun-sounds.md`, with the rules, every sound and how far it is heard, the sources, the technique, a trial with four sounds and three open decisions. Nothing is made, uploaded or put in the game.
- **Found:** Roblox's standard character sounds still play. In a short test with one player, the running sound played at the same volume while running (16 studs per second) and walking silently (9). It also ignores our volume slider and walls. Crouching wasn't checked. Not solved yet, because it waits for a decision of the project owner.
- **Searched** the Creator Store: the professional library has real gun recordings, but no usable footsteps. Nobody has listened to them. Nothing was added or downloaded.
- **Updated:** `ability-sounds.md`, `game-design.md` and `technical-design.md` point to the proposal and name the problem.

### Blender: the lists of an area keep their format (16:46)

- **Request 007 is approved** by the main session, without changes.
- **Noted** in `Blender/tools/README.md`: `<area>.json` and `<area>_pieces.json` keep the same format for later areas, because the map builder reads them. No script or model changed.

### The ability sounds are in the game (17:00)

- **Uploaded** all 22 ability sounds to the Overclocked Team group, after the project owner shared the folder `Audio/sounds` with Studio. The IDs are in `assets.md`. Roblox approved 21 of them within minutes. `redline_longer` was still in review at 17:00, but already played in the test.
- **Changed:** `Shared/Config/SoundConfig` now has those IDs, so abilities are no longer silent. No other code changed.
- **Tested with three players:** every sound plays at the right moment, also while spectating. A saved volume of 35% makes everything quieter. A new round stops the sounds without endings. There were no script errors.
- **Confirmed:** the end of Redline after an elimination is no longer muffled. That fix wasn't tested before.
- **Found, for later:** Strobe and Blackout peak just above the maximum when you stand close, which can distort. To solve with the final loudness, once footsteps and gunshots exist.
- **Not tested:** added ping, slower computers, and how the sounds feel in a real match.
- **Updated:** `ability-sounds.md`, `assets.md` and `technical-design.md`.

### The Bakery is in Overclocked DEV (16:50)

- **Approved by the project owner:** uploading the seven Bakery models and putting the Bakery in the game.
- **Uploaded** to the Overclocked Team group: `harbor_walls`, `harbor_ground`, `harbor_details`, `bakery_oven`, `bakery_shop`, `bakery_cover` and `bakery_rest`. The IDs are in `assets.md`. Roblox recognized the color palette, so there is no new picture.
- **Placed:** 109 pieces instead of the nine plain meshes of the Bakery. A comparison before and after shows that everything else on the map is the same, including all collision, borders, barriers and site lines.
- **Changed tools:** `build_map.luau` and `map_data.ps1` can now put finished areas on the map. The next areas can use the same way.
- **Checked in Studio:** all 2,704 squares have the height of the plan, at most 0.23 studs off. Of 1,823 looks from the side, 31 differ from the collision, all right at an edge.
- **Tested with two players:** Surge and Haze walked through the three openings and around the cover without getting stuck. Shots hit in the open and over the sacks, and stop at the van, silo, racks and oven. The barrier at A1 works, and the bomb can be planted on A. There were no script errors.
- **Speed:** from A1, the Bakery adds 37 draw calls (16 to 53) and about 60,000 triangles (37,000 to 97,000). It stayed at 60 frames per second on this computer.
- **Not tested:** slower computers and phones, ten players at once, and playing with real people.
- **Updated:** `assets.md`, `technical-design.md` and `maps/boardwalk.md`.

### Bakery checked by the main session (16:30)

- **Looked at** the finished Bakery from above and from an angle, at eye height, in black and white, and with Surge and Haze in front of the walls and cover. No changes needed.
- **Checked the files** with a separate script: 109 pieces, 41 meshes and 68,090 triangles, as reported. All 2,704 squares have the height of the plan.
- **Cover against its collision:** nothing sticks out more than 0.25 studs, and dents below 8 studs are at most 0.50. Only the gap between the two crates is 0.55 deep, which is too little to matter.
- **Palette:** the same picture as in the earlier models.
- **Not checked:** how it looks and runs in Roblox Studio. Nothing is uploaded or placed yet. That waits for the project owner.

### Blender: the Bakery is finished (16:27)

- **Made** for request 007, in `Blender/models`: `harbor_walls` (13 pieces), `harbor_ground` (10 pieces), `bakery_oven` with its chimney, `bakery_shop`, `bakery_cover` (5 pieces) and `harbor_details` (8 pieces).
- **Put together** in `bakery_area`: 109 pieces, 41 different meshes and 68,090 triangles. `bakery_area.json` has the place of every piece, `bakery_area_pieces.json` the size and middle of every mesh, and `report.md` how to place them.
- **Extra model, not in the request:** `bakery_rest`, with the plain roofs and back walls behind the finished walls. Without it there would be holes in the roofs. It also closes a slit between the two crates.
- **Checked against the plan:** all 2,704 squares have the right height, and A1, A2 and A3 keep their width. There are no holes or overlapping faces. About 1% of 8,000 lines of sight differ from the collision boxes, all right at an edge.
- **Different from the request:** the walls are 1 stud deep instead of 2, because the plain blocks of the neighbors begin 1 stud behind the front.
- **Choices:** the railing is a closed panel, because its collision is solid. The bread racks have closed drawers at head height, so agents stand out.
- **Fixed while checking:** a gap under the northern wall, roof ridges that looked like a broken fence, a sign that covered the letter A, and the slit between the crates.
- **New tools:** `oc/kit.py` for sets of loose pieces and `oc/area.py` for putting an area together and checking it. Both can be used for the next areas. The selftest now has ten parts, and all passed.
- **Earlier models stay the same:** 17 delivered models, built again with the changed tools, gave exactly the same `.glb` files.
- **Not checked:** how it looks and how fast it runs in Roblox Studio. Nothing was uploaded or changed there.

### Bakery requested as the first finished area (15:51)

- **Approved by the project owner:** requesting the Bakery (site A) from the Blender session now, before real players have tested the map. Normally the playtest comes first.
- **Risk:** if the playtest moves walls, parts of the Bakery have to be made again. That is why the walls, ground and street details are loose pieces that other areas can use too. The other areas wait for the playtest.
- **Requested** in `Blender/requests/007-bakery.md`: a wall set, a ground set, the oven with its heat sink chimney, the shop, the cover, street details, and a list of where every piece goes.
- **Stays the same:** the layout, the sizes and the collision of the map.
- **Changed:** the doorway wall from the style test is only an example for the style, because the Bakery has no doorway of that size.
- **Updated:** `maps/boardwalk.md`, which still said the problems from the bot playtest were open, and `map-design.md`. Nothing changed in the game.

### Guns no longer show through the back when aiming down (15:07)

- **Reported by the project owner:** the LMG showed through the back when aiming down.
- **Cause:** a gun turned around the middle of the body, while the shoulders hardly moved along. A calculation showed that all six long guns had this, not only the LMG. When aiming up more than about 20 degrees, the left hand couldn't reach the gun either.
- **Fixed:** the guns of other players now move forward when aiming down, and down and back when aiming up. The left hand slides back a little when aiming down. The Shotgun moves further than the rest, because its stock still showed in the first test.
- **Tested** twice with two players: all six long guns from behind while aiming down, the LMG and Shotgun also at other angles, crouching and from the side, the LMG aiming up and with Haze, and a reload while aiming down. The hands of seven guns were measured at up to eight angles. No script errors.
- **Known:** from 35 degrees down, the left hand can be up to 0.1 studs away from the gun. When aiming down steeply, the left hand holds the Shotgun just behind its pump, and at about 70 degrees the LMG's stock comes up next to the neck.
- **Changed:** `Client/HeldWeapons` and `Shared/Config/WeaponModels`. Only for show, so hitboxes and bullets are the same. Updated `technical-design.md`.

### Guns no longer float above the left hand (14:56)

- **Reported by the project owner:** the guns seemed to float above the left hand.
- **Cause:** the holding point was at the underside of each gun, but the palm lies lower than that point. That left about 0.1 studs of air on all six long guns. The hand also held too far back, on the AK47 partly inside the magazine.
- **Fixed:** the left hand now rests against the handguard, for ourselves and for other players.
- **Needed for this:** players with a long gun turn their upper body 60 degrees, and hold the gun closer to the chest. It was 38 degrees, or 52 for the Shotgun and LMG. The hitboxes turn along.
- **Tested** with two players: all six guns in first person, the AK47, Shotgun and LMG from the side, three guns from behind, crouching, and Haze with the Shotgun. Shots at the head, chest and hips still did the right damage. No script errors.
- **Known:** when a player aims down 15 degrees or more, the stock of the LMG shows through their back.
- **Changed:** only `Shared/Config/WeaponModels`. Updated `technical-design.md`.

### Eight new guns replace the first six (14:20)

- **Requested by the project owner:** replacing all guns with the baseline guns from another session, rewriting the logic for them, and storing the other guns.
- **New guns:** Pistol, Desert Eagle, Shotgun, MP5, AK47, M4, LMG and Sniper. Bit, Kernel, Burst, Vector, Cipher and Longshot are out of the game. Their files stay in `Blender/models`.
- **Stored:** the eight guns and the skins `dragon`, `volcano` and `storm`, in `Blender/models/baseline_guns`. `realistic` was left out. The skins are not uploaded and not in the game.
- **Uploaded:** the eight guns. Their IDs are in `assets.md`.
- **New kinds of guns:** a shotgun with nine pellets, less damage at a distance and shells that load one by one, and a slow machine gun with 75 rounds.
- **Silenced M4:** enemies don't see its bullet lines. A choice of the main session, like all roles, prices and values.
- **Different from earlier rules:** these guns have iron sights, and their own color pictures instead of the shared palette. The Pistol is shown without its silencer, which can come off.
- **Moving parts:** slides, hammer, magazines, the LMG's box, the M4's charging handle, the Shotgun's pump and the Sniper's bolt. The code for the revolver is gone.
- **Fixed while testing:** fixed parts of a gun sat in the wrong place in the hands of others, left hands didn't reach the front, the stocks of the Shotgun and LMG stuck out of the back, guns were gray for a moment the first time, and the guns filled too much of the screen.
- **Buy menu:** rows are a little lower, because six primary weapons didn't fit on a small screen.
- **Changed code:** `Weapons`, `ShopItems`, `WeaponModels`, `Ballistics`, `Gunplay`, `ShotResolver`, `Shop`, `Drops`, `Tracers`, `Hud`, `WeaponMotion`, `ViewModel`, `HeldWeapons` and `BuyMenu`. New: `Code/Tools/build_guns.luau`.
- **Tested** in four sessions with three players: damage, fire rates, reloading, buying, dropping, scope, silencer, eliminations, Haze and spectating. No script errors. The results are in `technical-design.md`.
- **Not tested:** added ping, ten players, how the guns feel, and picking the new guns up again.
- **Updated:** `game-design.md`, `art-direction.md`, `map-design.md`, `maps/boardwalk.md`, `technical-design.md`, `assets.md` and `blender-workflow.md`.

### Ability sounds built into the game, upload waiting (13:48)

- **Approved by the project owner:** uploading the 22 ability sounds and putting them in the game.
- **Upload blocked:** Studio's Assistant has no access to the folder `Audio/sounds`. Only the owner can give that. Nothing was uploaded, so the game is still silent.
- **Built:** every ability sound plays at the right moment and place, gets quieter with distance, and is muffled behind buildings and high cover. New are `Client/Sounds`, `Client/AbilitySounds` and `Shared/Config/SoundConfig`.
- **Volume slider** in the settings menu. It is saved like the enemy color.
- **Changed for this:** `Client/Main`, `Client/StrobeView`, `Client/SettingsMenu`, `Shared/Config/SettingsConfig` and `Server/AbilityEffects`, which now counts the bounces of a Strobe.
- **In Overclocked DEV:** `SoundService.DefaultListenerLocation` is now `None`.
- **Tried and dropped:** Roblox's own muffling. On Boardwalk it hardly muffled anything behind buildings, so the game now does it with two simple checks per sound.
- **Tested** twice with three players and library recordings as stand-ins, which are removed again. The slider was tested separately, including saving. The owner's own volume is back at 100%.
- **Changed after the last test, not tested yet:** the end of Redline after an elimination now stays where the player stood.
- **Not tested:** our own sounds in Roblox, spectating, added ping, touch and controllers.
- **Updated:** `ability-sounds.md`, `technical-design.md`, `game-design.md` and `assets.md`.

### The full set of ability sounds (13:21)

- **Chosen by the project owner:** Dash A, Strobe C, Vapor A and Blackout A.
- **Made:** the other sounds in that style. Together they are 22 files in `Audio/sounds/`, and `listen.html` in that folder plays them all.
- **Split the script:** `synth.py` holds the building blocks, `trial.py` keeps the trial, and `make_sounds.py` now makes the sounds for the game. The trial files stayed exactly the same.
- **Improved after looking at the first version:** Blackout's standing hum was almost only very low tones, which small speakers can't play.
- **Different from the proposal:** the ice, the bounce and the hum are self-made too, instead of recordings from the library. The recordings remain the alternative.
- **Checked:** length, loudness and pictures of the sounds, no seams in the three repeating ones, the same files every time, and that all 22 play in the browser.
- **Not checked:** how they sound. The project owner listens and decides.
- **Not changed:** nothing in the game, and nothing was uploaded.
- **Updated:** `ability-sounds.md`.

### Trial sounds for four abilities (13:13)

- **Approved by the project owner:** the folder `Audio/` and a trial with four sounds.
- **Made:** three versions each of Dash, Strobe going off, Vapor appearing and Blackout rising, in `Audio/trial/`. `listen.html` in that folder plays them all.
- **How:** `Audio/make_sounds.py` calculates them, without recordings. It runs with Blender's Python and gives exactly the same files every time.
- **Improved after looking at the first version:** the Dash versions were too alike, two Blackouts stopped abruptly, a silence in the third was not silent, and Vapor was too low for small speakers.
- **Checked:** length, loudness, low tones and the pictures of the sounds, and that all 12 play in the browser. The versions of one sound are equally loud.
- **Not checked:** how they sound. The project owner listens and chooses.
- **Not changed:** nothing in the game, and nothing was uploaded.
- **Updated:** `ability-sounds.md`.

### Proposal for the ability sounds (13:07)

- **Requested by the project owner:** a proposal for the sounds of the abilities. It is in the new `ability-sounds.md`, with a link in `game-design.md`.
- **Proposed:** six rules, 20 sounds for Surge, Haze and the player themselves, how far each is heard, where the sounds come from, and a trial with four sounds first.
- **Found:** the Creator Store also offers sounds copied from other games, even from verified accounts. The proposal only uses the professional library Pro Sound Effects and sounds we make ourselves.
- **Not checked:** nobody has listened to the four library sounds in the proposal yet.
- **Not changed:** nothing in the game, and nothing was uploaded.

### New look for Coolant and Strobe in the game (13:00)

- **Approved by the project owner:** uploading `strobe_canister` and `coolant_field`. Their IDs are in `assets.md`.
- **Coolant:** blue ice plates with a white border at exactly 12 studs, instead of a see-through disc. The 61 plates that fit whole are filled up with 24 smaller ones along the rim, so no ice sticks out past the border. Every piece lies on the ground below it, also on lower floors and ramps.
- **Strobe:** a tumbling canister with glowing windows instead of a glowing ball, and a burst of light where it goes off. Before, nothing showed where that was.
- **Not changed:** range, duration, slowing and blinding.
- **New code:** `Client/FieldView` and `Client/StrobeView`. Changed: `Client/Main`, `Client/Effects`, `Server/AbilityEffects` and `Shared/Combat/Zones`.
- **New in Overclocked DEV:** four shapes in `ReplicatedStorage.EffectModels`, and the uploaded originals in `ServerStorage`.
- **Improved after the first test:** the burst looked brown in the shade, so it now glows. The canister moved unevenly, so it now follows the server's position more smoothly.
- **Tested** twice with three players: on the edge of the Basin, on a ramp, the slowing on both floors, the blinding, and a new round while both were active. No script errors.
- **Known:** plates at the edge of a ledge stick out over it by up to about a stud. During warmup, a piece can land on top of a practice target.
- **Not tested:** added ping, phones and controllers.
- **Updated:** `technical-design.md`, `art-direction.md` and `assets.md`.

### Blender: Strobe canister and Coolant field delivered (12:38)

- **Built for request 006:** `Blender/models/strobe_canister/` (body 272 and glowing windows 112 triangles) and `Blender/models/coolant_field/` (two ice plates of 60 triangles each and a border piece of 56).
- **Canister:** the one from Surge's belt, larger, with a safety lever and a yellow pull ring. Measured from 200 directions, the glowing windows always cover at least 9% of what you see of it.
- **Border:** in the exported file, the outer corners lie at exactly 12 studs. 24 pieces close into a circle, with no gap or overlap above 0.001 studs.
- **Found:** with 2.5 studs between their centers, only 61 plates fit inside the border whole. The 85 plates in the request would reach 12.77 studs, past the border.
- **Checked twice:** by the tools, and by a separate script that reads the exported files itself.
- **Tools:** new `oc/game.py` puts a round field together and measures it, and shows thrown objects in front of walls. `selftest.py` has a new part for the field, and all eight parts pass. The crate, knife, Vapor smoke and bomb blast still export byte for byte the same.
- **Not checked:** how it looks in Roblox Studio. The facets on the plates are faint in the previews, and from 40 studs the field is an even blue.

### Requested the shapes for Coolant and Strobe (12:13)

- **Requested by the project owner:** a new look for Coolant and Strobe, the last two abilities that are plain shapes.
- **Requested from the Blender session:** `Blender/requests/006-coolant-strobe.md`, with the flash canister from Surge's belt, two ice plates and a piece of white border.
- **Found:** Coolant also slows players on a floor up to 8 studs lower, such as in the Basin, while its flat disc hangs in the air above them. The new field is made of loose plates that lie on the ground, so it shows where players are slowed.
- **Not changed yet:** nothing in the game. The code follows after the delivery and the upload.

### New smoke cloud and bomb blast in the game (12:11)

- **Approved by the project owner:** uploading `smoke_vapor` and `bomb_blast`. Their IDs are in `assets.md`.
- **Vapor:** a faceted cloud of puffs instead of a smooth ball. Each cloud is turned differently. The size, the 15 seconds and what it blocks did not change.
- **Color:** four colors were compared in Studio. Gray looked a little like stone, so it became a very light purple. The view from inside is purplish gray. A first, more purple version made the blue outlines hard to see.
- **Bomb blast:** an orange burst, dark and orange puffs, sparks and a light ring along the ground, instead of Roblox's standard explosion. The ring stops at exactly the 40 studs in which players are eliminated. Everything is gone after 1.6 seconds.
- **New code:** `Client/Effects`. Changed: `Client/Main`, `Client/BombHud`, `Client/AbilityView` and `Server/AbilityEffects`.
- **New in Overclocked DEV:** `ReplicatedStorage.EffectModels`, and the uploaded originals in `ServerStorage`.
- **Tested** with three and four players: Vapor from afar, up close and from inside, its 15 seconds, and a really planted bomb that went off. Two players within 40 studs were eliminated, two outside it were not. No script errors.
- **Known:** the ring follows the height of the ground under the bomb, so higher or lower ground hides part of it.
- **Updated:** `technical-design.md`, `art-direction.md` and `assets.md`.

### Blackout is a void wall instead of smoke (12:03)

- **Decided by the project owner:** smoke doesn't fit the name Blackout. It becomes a straight void wall.
- **Built:** a flat, empty black wall with thin purple lines along its edges. Inside it, the screen is black instead of gray. The description in the agent menu now says "void wall".
- **Not changed:** the size (120 long, 40 high, 4 thick), the 20 seconds, and that it stops sight but not bullets or players.
- **Tried first:** glowing edges over the whole end of the wall. From close by that was one large pink surface, so only thin lines are left.
- **Cancelled:** the model `smoke_blackout` in request 005. Vapor and the bomb blast continue.
- **Changed code:** `Server/AbilityEffects`, `Shared/Combat/Zones`, `Client/AbilityView` and `Shared/Config/Agents`.
- **Tested** with three players: players in front of, behind and inside the wall, shooting through it, a Strobe behind it, the 20 seconds, and the view inside Vapor. No script errors.
- **Updated:** `game-design.md`, `technical-design.md`, `art-direction.md` and `Blender/requests/005-effects.md`.

### Blender: Vapor smoke and bomb blast delivered (12:00)

- **Built for request 005:** `Blender/models/smoke_vapor/` (one cloud, 1,488 triangles) and `Blender/models/bomb_blast/` (four separate meshes: burst 196, puff 200, spark 24 and ring 216 triangles).
- **Fair smoke:** in the exported file, the whole surface of Vapor lies 8.83 to 10.00 studs from the center. The limits are 8.8 and 10. No face folds over another one.
- **Checked twice:** by the tools, and by a separate script that reads the exported files itself.
- **Cancelled:** `smoke_blackout`, because the project owner chose a straight void wall. Its folder stays with a note in `report.md`. It has no export and must not be used.
- **Tools:** new `oc/cloud.py` makes smoke clouds from round puffs, measures their limits on the export and shows them at the height of the game. `selftest.py` has a new part for it, and `SUBAGENT.md` and `README.md` explain it. All seven parts of the selftest pass. The crate still exports byte for byte the same. The knife and the Boardwalk did too, before one last check was added to `cloud.py`.
- **Not checked:** how it looks in Roblox Studio. From 15 studs, the flat gray facets of Vapor still look a little like stone in the previews.

### Requested the smoke and bomb blast models (10:30)

- **Requested by the project owner:** a new look for the bomb blast and Haze's smoke.
- **Requested from the Blender session:** `Blender/requests/005-effects.md`, with a round cloud for Vapor, a long cloud wall for Blackout, and four small shapes for the blast: a burst, a puff, a spark and a ring.
- **Fair smoke:** the clouds may not stick out of the area the game counts as smoke. Otherwise a player could look out of a puff without being seen.
- **Not changed yet:** nothing in the game. The code follows after the delivery and the upload.

### Smaller and see-through interface outside the menus (10:28)

- **Requested by the project owner:** everything except the menus blocks the view much less. The menus did not change.
- **Panels:** the score and the ability bar are 67% smaller and 70% see-through instead of 8%. Together they cover about 90% less of the view. The planting bar is smaller too.
- **Messages:** round messages, such as "BUY PHASE", are smaller and moved up to just below the score, away from the middle of the screen.
- **Text:** health, ammo, weapons, credits, the bomb texts and the spectating text are smaller and closer to the edges.
- **Readable:** all this text has a solid black edge, because there is hardly any panel behind it. The number of players alive is white now, because small blue letters were hard to read. The scores keep the team colors.
- **Changed code:** `Client/Style`, `MatchHud`, `AbilityHud`, `BombHud`, `Hud` and `Spectator`.
- **Tested** with three players on bright and dark backgrounds: warmup, the buy phase, the buy menu, planting, the round messages and spectating. The lighter gray for small text was checked afterwards in a solo test. No script errors.
- **Not changed:** the names above teammates, the crosshair and the weapon in your hands.
- **Updated:** `technical-design.md` and `art-direction.md`.

### New look for the interface panels (10:21)

- **Built:** the buy, agent and settings menus, the score, the ability bar and the planting bar now follow the art direction: dark blue Ink panels with two cut corners, and rounded, heavy headings.
- **Choices:** the chosen agent has a white line around it, like the settings, instead of a green card. Rows in the buy menu that can't be used are faded. Gray text is lighter, so it is easier to read.
- **Orange:** an agent's role is now gray and the Redline countdown is Surge's yellow, because orange is reserved for the bomb.
- **Fixed:** the bomb text showed through the buy menu, the crosshair lay on top of the menus, and the agent menu overlapped the ability bar in a small window.
- **New code:** `Client/Style`. Changed: `BuyMenu`, `AbilityHud`, `SettingsMenu`, `MatchHud`, `BombHud` and `OpenMenu`.
- **Tested** with two players: every menu with the mouse, buying a shield, the score, planting and the round messages. The panels were made less see-through after that test, and checked in a short solo test. No script errors.
- **Not changed:** health, ammo, weapons and credits are still text without a panel.
- **Updated:** `technical-design.md` and `art-direction.md`.

### Teammate outlines always show (10:08)

- **Requested by the project owner:** the blue outline of a living teammate now shows through walls and smoke, at any distance on the map. Eliminated teammates have none. Enemies are still hidden by walls and smoke.
- **Inside smoke:** the gray layer over the screen is now a part right in front of the camera, so the outlines of teammates show through it. It has nearly the same color as before and still covers the whole view.
- **Side effect:** the yellow glow of a teammate who uses Dash or Redline also shows through walls.
- **Not changed:** names are still hidden by walls and smoke, a flash still hides everything, and the teammate you are spectating has no outline.
- **Changed code:** `Client/Outlines` and `Client/AbilityView`.
- **Tested** with four players: behind low cover, behind Vapor, from inside Vapor, 199 studs away behind walls, with Redline, elimination, the next round and spectating. No script errors.
- **Updated:** `technical-design.md` and `art-direction.md`.

### Ally blue in the interface and a yellow glow on Surge (09:59)

- **Team blue:** the score, the players alive and the round messages of our own team now use the ally blue `#2F80FF`, like the outline and the names.
- **Score panel:** this blue is hard to read in front of the sky, so the score has a dark panel behind it, and the large messages have a solid black edge.
- **Glow:** Dash and Redline now glow in Surge's accent yellow `#FFC21F` instead of orange, which is reserved for the bomb.
- **Fixed:** other players saw the glow of a dash for only 1 or 2 frames, because it ran ahead of the moment they see others at. Now it lasts the whole dash.
- **Changed code:** `Client/MatchHud` and `Client/Outlines`.
- **Tested** with four players: Redline close by, with red and with yellow enemies. With yellow enemies also about 50 studs away and in the color blindness simulation. Dash was measured, not judged by eye. The score and the messages for a won and a lost round were checked too, with the result set by hand. No script errors.
- **Updated:** `technical-design.md` and `art-direction.md`.

### Blue names above teammates (09:51)

- **Built:** living teammates have their name above their head, in the same blue as their outline. Enemies have none, and neither does the teammate you are spectating. Walls and smoke hide names.
- **Replaced:** the names Roblox draws itself are now off for everyone. Their color could not follow the art direction.
- **New code:** `Client/TeammateNames`. Changed: `Client/OtherPlayers`, `Client/Outlines` and `Client/Main`.
- **Tested** with four players: close by and about 45 studs away, low cover, Vapor, elimination, spectating and the next round. No script errors.
- **Known:** a name can stick out above low cover while the teammate behind it is hidden. Only teammates see it, so it stays.
- **Updated:** `technical-design.md` and `art-direction.md`.

### Saving settings tested for real (09:46)

- **Changed by the project owner:** Studio access to API services is on for Overclocked DEV. It should stay off for Overclocked, which was not checked.
- **Tested** with the real data store of Overclocked DEV: the enemy color was saved on leaving, loaded on the next visit, and saved again after another change. No errors.
- **Left behind:** the project owner's own entry in the data store `PlayerSettings`, set to red, which is the default.
- **Updated:** `technical-design.md`, and a comment in `Server/PlayerSettings`.

### Settings menu with a yellow enemy color (09:37)

- **Built:** a settings menu, opened with P, also during a round and while spectating. Its first setting makes enemies red or yellow: the outline and the enemy score. Red stays the default. The warmup text now mentions P.
- **Saving:** settings are kept for the next visit, and only the player themself receives them.
- **Fixed:** with a menu open, a click beside a button fired the weapon. Found in the new menu; the fix also covers the buy and agent menus, which were built the same way.
- **New code:** `Shared/Config/SettingsConfig`, `Server/PlayerSettings`, `Client/Settings`, `Client/SettingsMenu` and `Client/OpenMenu`. Changed: `Core`, both `Main` scripts, `Outlines`, `MatchHud`, `BuyMenu` and `AbilityHud`.
- **Tested** alone and with four players, without script errors. In a color blindness simulation, yellow stays bright with red-green color blindness, where red almost disappears.
- **Not tested:** saving with the real data store. Studio has no access to it, so a stand-in was used.
- **Updated:** `technical-design.md`, `art-direction.md` and `game-design.md`.

### Blue outline around teammates (09:28)

- **Built:** living teammates have a blue outline (`#2F80FF`), next to the red one of enemies. Walls, cover and smoke hide both. The teammate you are spectating has none. Changed `Client/Outlines`.
- **Tested with four players,** in warmup and in rounds: Surge and Haze, an enemy and a teammate with the same agent side by side, low cover, Vapor, Redline, elimination and spectating. No script errors.
- **Checked for color blindness** with a simulation on a picture of the game. With red-green color blindness, blue stays bright, but enemy red turns into a dull olive. The yellow option for enemies is still needed.
- **Not checked:** the names above teammates, because floating labels are missing from the pictures I can take. The art direction wants them in ally blue, which is not built.
- **Updated:** `technical-design.md`, `art-direction.md` and `agent-haze.md`.

### Lighter cover is on the map in Overclocked DEV (09:22)

- **Uploaded** `boardwalk_blocks_cover.glb` to the Overclocked Team group with the project owner's approval, asset `112110381812801`. It uses the palette that is already on Roblox.
- **Map rebuilt:** the 17 pieces of high cover have their new colors. Compared before and after in Studio: no other part changed place, size or collision.
- **Changed tool:** `Code/Tools/build_map.luau` takes these pieces from `ServerStorage.boardwalk_blocks_cover`, so a rebuild keeps the new colors.
- **Checked** in a running game with one player: both sites look right, all 24 pieces of cover have their collision box, and no script errors.
- **Known:** at the East Drain entrance to site B, the freezer row and the frame beside it blend together in the shade.

### Blender: lighter cover on Boardwalk (09:18)

- Changed the colors of 17 cover meshes for the changes to request 004: full cover from Stone to Cream Light, the two Pipe valves to Teal Light. Low cover stays Mist Light.
- `boardwalk_blocks.glb` is updated. The new `boardwalk_blocks_cover.glb` holds only those 17 meshes, at the same place in the map.
- **Compared byte by byte with the approved file:** only the colors of those 17 meshes differ. The collision list is identical, and 0 of 22,966 squares differ from the plan.
- **Pictures:** the new sheet `preview_4_cover.png` shows a dark player in front of cover in both sites and at both Pipe valves. The picture of the attackers' start uses its new place. Landmarks and collision are now sheets 5 and 6.
- **Tools:** `plan.py` and `run.py` can give one cover item its own color and write chosen meshes to a second file. The map part of the selftest passes, and the crate still comes out exactly the same.
- **To look at in Studio:** full cover now has the same color as the frames of the openings, so the two can blend where they overlap, such as at B2.

### Red outline around enemies, and lighter cover requested (09:17)

- **Enemy outline:** every living enemy has a red outline (`#F02E3C`), including their weapon. Walls, cover and smoke hide it. Teammates have none. The practice targets of warmup have it too.
- **New code:** `Client/Outlines`. The orange glow of Dash and Redline moved there from `Client/AbilityView` and lost its orange outline, so an outline always means enemy. `Client/OtherPlayers` and `Client/Main` changed with it.
- **Tested** with four players: both agents, 20 to 70 studs, behind cover, behind and inside smoke, with Redline, after elimination, while spectating and at the lowest graphics setting. No red showed for hidden enemies, and no script errors.
- **Lighter cover:** tried colors on the map in Studio and removed the test copies. Sent `CHANGES 004` to the Blender session: full cover becomes Cream Light and the two pipe valves Teal Light. Low cover keeps its color, Mist Light.
- **Checked the new export** with a separate script: the 17 recolored meshes have the right color and the same shape and place in both files, and 0 of 22,966 squares differ from the plan. The delivery message followed at 09:18, for exactly these files. Nothing is uploaded: that waits for the project owner.
- **Not built yet:** the yellow option for color blindness and the blue ally outline.

### Fixed five problems from the Boardwalk playtest (09:11)

- **Climbing:** players can no longer climb each other, which let teams over roofs and barriers (`Movement`). The barriers also got an invisible part on top, up to 60 studs.
- **High cover:** invisible walls for players above cover of 8 studs or higher, and above the windmill.
- **Shots and Strobes** pass over railings and roofs. Characters and border walls now have their own collision groups, `Players` and `Border` (`Spawner`, `build_map.luau`).
- **Dropped weapons** thrown at the water land at the player's feet (`Drops`).
- **Start lines** are slanted and look at an exit. The attackers' start moved from (18, 107) to (17, 98). Changed in `MapConfig`, `Match`, the plan and the drawing. The plan still passes all measurements.
- **Sun** moved from the east to the south-east (`ClockTime` 10 to 10.25, `GeographicLatitude` 23.5 to 47.5). The rest of the approved lighting is unchanged.
- **New tool:** `Code/Tools/playtest_bot.luau` turns test players into bots that press the real controls. It is not part of the game.
- **Tested again** with four players. All five fixes work, results are in `Docs/playtests/2026-12-24-boardwalk.md`.
- **Still open:** dark agents in front of dark cover, and nothing shows who is an enemy.

### Critical playtest of Boardwalk (08:45)

- Tested the map with four and then seven scripted players at the project owner's request: climbing, edges, barriers, bomb, abilities, slow connections and looks. All results are in `Docs/playtests/2026-12-24-boardwalk.md`.
- **Two serious problems:** players can climb each other and get over the buy-phase barriers and roofs, and Surge can get on top of the high cover inside both sites.
- **Also found:** invisible walls stop bullets and Strobes, players start behind a teammate's back, the new sun leaves most walls without direct light, and dark agents are hard to see in front of dark cover.
- **Corrected in the documents:** the rule for how high something must be to stay out of reach (8 studs, not 6), what the border walls stop, and that Studio adds 50 ms of delay to every multiplayer test.
- Nothing was changed in the game or on the map.

### Boardwalk can be played in Overclocked DEV (07:51)

- **Uploaded** `boardwalk_blocks.glb` to the Overclocked Team group with the project owner's approval, asset `80914150999019`. It uses the palette that is already on Roblox.
- **Built the map** in `Workspace.Map`: meshes, collision boxes, border, buy-phase barriers, lines around the plant areas and the windmill. Compared with the plan in Studio: 0 of 22,966 squares differ, and every mesh is within 0.01 studs of its place.
- **Moved, not deleted:** the baseplate and spawn pad are in `ServerStorage.OldTestGround`, and the style test models in `ServerStorage.StyleTest`.
- **Buy phase:** players can walk now, up to the barriers of their team. Before, they were held in place. Shooting and abilities are still off.
- **Starts and sites** come from the new `Shared/Config/MapConfig`. In warmup, players start at their own team's place. The practice targets stand in the Basin and at Quay.
- **Sun:** moved from the north to the east (`ClockTime` 10.5 to 10, `GeographicLatitude` -35 to 23.5). Attackers looked straight into it and most streets were in shadow. The approved lighting style and colors are unchanged.
- **Fixed in `check_layout.py`:** the times to the two drain entrances went through the site itself. The right values are 10.5 and 11.0 seconds instead of 10.1 and 9.8.
- **New code:** `Shared/Config/MapConfig`, `Shared/Simulation/Barriers`, `Client/BarrierView`, `Code/Tools/build_map.luau` and `Code/Tools/map_data.ps1`. Removed `Server/TestSites`.
- **Changed code:** `MatchState` (`IsFrozen` is now `IsBuying`), `Movement`, `Core`, `Abilities`, `Gunplay`, `Sites`, `MatchConfig`, `Match`, `Spawner`, `Shop`, `Agents`, `Main`, `TestRange`, `BuyMenu` and `Spectator`.
- **Tested** with three and two clients: barriers, walking times, water edge, cover, planting at B, starts and warmup. Results and what was not tested are in `Docs/technical-design.md`. The East Drain took 11.5 seconds, just over the limit of 11, so the playtest should look at it.

### Boardwalk in blocks checked by the main session (03:41)

- The Blender session delivered request 004. Measured the exported file and the collision list with a separate script: 0 of 22,966 squares differ from the plan, all buildings are 16 high, all 44 meshes are closed, and the map is not mirrored. The palette picture is the same as the one already on Roblox.
- Looked at the pictures from above, at eye height and of the landmarks. No changes needed.
- **To solve in Studio:** something has to stop players at the railings, because they are 3 high and a player jumps 4.5. The dark red-brown of the lighthouse should not look like enemy red.
- Nothing is uploaded or placed in Studio yet. That waits for the project owner.

### Blender: Boardwalk is built in plain blocks (03:40)

- Built the whole map for request 004 in `Blender/models/boardwalk_blocks/`: one GLB with 44 separate meshes and 7,534 triangles, and `boardwalk_blocks_collision.json` with 77 boxes in plan coordinates.
- **Compared with the plan:** all 22,966 squares have the right height, in the exported model and in the collision list, and all eight openings are exact. A second measurement without the map tools gave the same result. The view from above shows the plan, not a mirror image.
- The letters A and B can be seen from both attacker entrances of their site. The nine landmarks are 28 to 35 studs high.
- **Choices the request left open:** all roofs are Clay, and the lower floor of the Basin and drains has its own two tones, so the edge of the rim is easy to see. The palette has one darker tone per color, so the second floor tone comes from a neighboring color. The landmarks also use clothing and hair colors from the palette, to stand out against the sky.
- **Tools:** `Blender/tools/oc/plan.py` makes a map from its layout file and measures the result. When walls or cover move in the plan, running the script again gives the new map. Landmarks, letters and picture places may then need to move by hand. All parts of the selftest pass, and the crate still comes out exactly the same.
- **Not tested:** the map in Roblox Studio.

### Boardwalk requested in plain blocks (03:16)

- The project owner approved the harbor theme and the layout of Boardwalk. Recorded in the map plan, map design, game design and art direction.
- Wrote and sent the request `Blender/requests/004-boardwalk-blocks.md`: the whole map in plain blocks, exactly to the plan, with a list of collision boxes and cover that can be moved separately.
- Nothing changes in Studio until it is delivered.

### Map philosophy and the plan for the first map (03:14)

- Added `Docs/map-design.md`: six principles, the steps from idea to finished map, rules for time, openings, sight lines and height, and how each links to the art direction. It is a proposal.
- Added `Docs/maps/boardwalk.md`: the plan for the first map, a harbor town on a circuit board. Its middle is a sunken basin that leads to both sites. Nothing has been requested from the Blender session yet.
- **Measured instead of guessed:** the layout is data in `Docs/maps/boardwalk.json`. `Docs/maps/check_layout.py` measures walking times, widths and sight lines, and makes the drawing. The final layout meets every rule. Cover along routes was measured by hand.
- **Improved while measuring:** the first draft had sites that were too open and sight lines of up to 162 studs. Cover, bends and screens brought that down to 126.
- Linked both documents from the game design and the art direction.
- **Not tested:** nobody has played this layout. Real times and balance are checked in the block version.

### Extra characters while crouching: a Studio shortcut (02:59)

- The project owner saw characters appear when moving with Ctrl held in a playtest. No code changed.
- **Most likely cause:** Ctrl is our crouch key, but in Studio Ctrl+A selects everything and Ctrl+D duplicates it. The Studio setting "Respect Studio shortcuts when game has focus" is on, which gives those shortcuts priority over the game. Players outside Studio don't have these shortcuts.
- **Checked:** crouching and moving in all four directions with simulated keys, which skip Studio's shortcuts, added no characters on the server or the client. The saved place has no stray characters. The shortcut itself was not reproduced.

### The six weapons are in the game (02:52)

- The project owner approved the upload. Uploaded Knife, Bit, Kernel, Burst, Cipher and Longshot to the Overclocked Team group, and Roblox approved them. The IDs are in `Docs/assets.md`.
- **New in Studio:** all six are in `ReplicatedStorage.WeaponModels`, with the turning points of their moving parts. The Vector's turning points were added too.
- **New movements:** the Kernel's hammer, turning cylinder and swinging crane, the Longshot's bolt worked by the right hand, and a cut with the knife. The code now handles any part that slides or turns, set per weapon in `Shared/Config/WeaponModels`.
- **Holding:** each weapon has its own place, kick and stance. Pistols turn the upper body 8 degrees, the knife not at all, and long guns 38 as before. The hitboxes turn along.
- **Fixed:** the hands of other players missed their weapon by up to 0.3 studs, because the joint limits of the body held the arms back. Those limits are now off for the arms too, while a player is alive.
- **Changed:** weapons on the ground always show their model, so the plain blocks are gone. Our own Longshot is hidden while looking through the scope.
- **Tested** with three real clients, including real shots, reloads, a knife hit, dropping, picking up and spectating. No script errors. Results and what was not tested are in `Docs/technical-design.md`.

### Six weapons checked by the main session (02:32)

- Looked at the comparison sheets and the moving parts, and opened all six files in Blender. Sizes, triangles, part origins, colors and the palette picture match the reports.
- No changes needed from the Blender session. The weapons wait for the project owner's approval of the look and the upload.
- **To solve in the game:** the loose grip on the knife, the Bit's slide close to the right hand, Surge's thumb close to the bolt handle of Longshot, and the left arm that is slightly too short for Cipher and Longshot in the rough pose.

### Blender: six weapons are built and ready for import (02:31)

- Built Knife, Bit, Kernel, Burst, Cipher and Longshot for request 003, each in its own folder in `Blender/models/`. They use only the Vector's colors, and the palette picture did not change.

| Weapon | Size (studs) | Triangles |
|---|---|---|
| Knife | 0.20 × 1.35 × 0.35 | 516 |
| Bit | 0.26 × 0.97 × 0.73 | 1,176 |
| Kernel | 0.43 × 1.42 × 0.86 | 1,918 |
| Burst | 0.39 × 1.82 × 1.09 | 1,344 |
| Cipher | 0.41 × 2.80 × 0.95 | 1,726 |
| Longshot | 0.45 × 4.32 × 1.10 | 2,860 |

- Every `report.md` now has the numbers the game needs, measured on the model: muzzle, flat strip, left hand, and the origin and movement of every moving part.
- Added `Blender/models/weapons/` with all seven weapons side by side, their outlines (also as from 30 and 60 studs), and Surge and Haze holding the six new ones.
- **Close fit:** when the Bit's slide is fully back, it is only 0.007 studs above the right hand.
- **Tools:** new checks for weapons measure the grip, muzzle, flat strip and left hand, and warn when a moving part goes through another part. Parts can now move in several steps and carry another part. A new sheet shows an agent holding the weapon and a rough first-person view.
- **Tested** in Blender only: all model checks and the tools' own tests pass, and the Vector still comes out identical. The weapons have not been imported into Roblox Studio yet.

### Six weapons requested from the Blender session (02:07)

- The project owner asked for models of the six weapons that don't have one yet: Knife, Bit, Kernel, Burst, Cipher and Longshot.
- Wrote and sent the request `Blender/requests/003-weapons.md`, with the Vector as the standard. It describes sizes, moving parts and where the hands hold.
- **For later:** the code only knows magazines and bolts that slide. The Kernel's cylinder and the turning bolt of Longshot need new code once the models are here.

### Haze is in the game (02:06)

- The project owner approved Haze and the upload. Uploaded `haze.fbx` to the Overclocked Team group, and Roblox approved it. The updated palette came along inside that file, so it needed no upload of its own. The IDs are in `Docs/assets.md`.
- **New in Studio:** `ServerStorage.AgentModels.Haze`, prepared in the same way as Surge. Players who pick Haze now have her body. No code changed.
- **New palette:** compared with the old one, only the six empty cells for Pine and Plum are different. All 55 model parts in Overclocked DEV now use it.
- **Tested** with three real clients: choosing her, running, crouching, holding the Vector, first person, abilities, elimination and a new round. Her body fits the shared hitboxes. Results are in `Docs/technical-design.md`.

### Haze checked by the main session (01:52)

- Looked at the preview sheets of request 002 and opened the files separately. Haze has the same bones, bone positions and part names as Surge, and stands on the ground.
- Haze and the five earlier models contain exactly the same palette picture.
- Nothing is uploaded or placed in Studio yet. That waits for the project owner.

### Blender: Haze is built and ready for import (01:51)

- Built the agent Haze for request 002 in `Blender/models/haze/`: 2.00 × 1.22 × 5.15 studs, 9,026 triangles, 12 build rounds. After round 7 the hood, tank, body outline, skin, hair and hose were improved.
- The skeleton, mesh names and hold points are the same as Surge's. All size limits hold, except that the tank ends 0.001 stud too far back.
- **Below target:** purple covers 7% of the surface instead of 10 to 15%. More would make the socks, canisters and tank purple, while the request asks for Gunmetal with a band or stripe.
- Added Pine and Plum to the palette picture and exported the five earlier models again with it. The shapes and UVs in their GLB files are identical to what is on Roblox. `wall_doorway_collision.glb` was not compared.
- Added `Blender/models/agents/` with a sheet of Surge and Haze side by side, their outlines, both holding the Vector, and a rough first-person view.
- **Tools:** new checks for agents compare the skeleton with another agent, the largest sizes, the room for a turning head and the grip of the hands. There are also new pictures of the crouching pose and the turned head.
- **Tested** in Blender only: all model checks and the tools' own tests pass. Haze has not been imported into Roblox Studio yet.

### Haze requested from the Blender session (01:01)

- The project owner approved the look in `Docs/agent-haze.md`. It is now marked as approved there and in `Docs/art-direction.md`.
- Added the clothing colors Pine and Plum to the art direction.
- Wrote the request `Blender/requests/002-haze.md`. Haze gets exactly the same skeleton as Surge, so animations, weapon holding and hitboxes keep working.

### Proposal for Haze's look (00:59)

- Added `Docs/agent-haze.md`, with a sketch in `Docs/agent-haze-sketch.png` (source: `.svg`). It is a proposal, and no model has been requested.
- Updated Haze's column in `Docs/art-direction.md` to match.
- **Found:** Haze's purple looks close to the ally blue for people with deuteranopia. Noted in `Docs/art-direction.md`, to test when player outlines are built.

### Other players are drawn at an exact moment (00:50)

- **Fixed:** well-aimed shots could miss a running player, because Roblox drew some players later than the server assumed. Our own code now draws all other players and practice targets, so the server checks a shot against exactly what the shooter saw.
- Other players also move more evenly, instead of in small jumps.
- **Cost:** others are shown about 60 ms later than before. The server's limit for looking back went from 350 to 400 ms to make up for it.
- **New code:** `Client/PlayerView` and `Shared/Combat/PoseHistory`.
- **Changed code:** `Server/LagCompensation`, `Client/ViewLag`, `Client/HeldWeapons`, `Client/BodyPose`, `Client/OtherPlayers`, `Client/Main` and `Shared/Combat/BodyShape`.
- **Tested** with three real clients and 100 ms of added lag, and alone with the practice targets. Results are in `Docs/technical-design.md`.
- **Noticed:** bumping into another player causes rollbacks. This was already so before this change.

### Hitboxes follow the body (00:12)

- Hitboxes now move with the body part they belong to: crouching, looking up and down, turning with a rifle and jumping. Before, there were three fixed boxes for standing and three for crouching.
- **Ten smaller boxes** instead of three: head, chest, shoulders, hips, and a thigh, shin and foot for each leg. Sizes are the same for every agent. Forearms, hands and weapons still don't count.
- **New jump pose:** Roblox's jump and fall animations moved the head up to a stud out of its hitbox. A calmer pose with tucked feet replaces them.
- **New code:** `Shared/Combat/BodyShape`, one pose used by both the visible body and the hitboxes.
- **Changed code:** `Shared/Combat/Hitboxes`, `Client/BodyPose`, `Client/HeldWeapons`, `Server/LagCompensation`, `Server/ShotResolver`, `Server/Spawner` and `Server/TestRange`.
- **Tested** with three real clients and real shots, partly with 100 ms of added lag, and the practice targets in a solo playtest. Results are in `Docs/technical-design.md`.
- **Noticed:** Roblox draws some running players slightly later than the server assumes, so some well-aimed shots miss. This was already so before this change and is not fixed yet. Details are under the known limits in `Docs/technical-design.md`.

## 2026-12-23

### Crouch pose (23:45)

- Crouching players now kneel, and take small steps while moving. The pose fits the crouching hitboxes, which did not change.
- When looking up or down, the head turns and the body leans less. The leaning moved the head out of its hitbox, also while standing.
- **New code:** `Client/BodyPose`. The stance and aim pose moved there from `Client/HeldWeapons`.
- **Tested** with three real clients. Results and one known limit are in `Docs/technical-design.md`.

### Surge and the Vector are in the game (23:32)

- **Surge:** players who pick Surge now have Surge's body, with animations. Changing agent in warmup changes the body on the spot.
- **Vector:** visible in first person with the character's own arms, in the hands of other players, while spectating, and on the ground. It kicks, reloads and is raised when drawn. Bullet lines start at the muzzle.
- **Same height:** the plain avatar that Haze still uses stood 0.17 studs higher than Surge. Both now stand equally high, as the hitboxes expect.
- **New in Studio:** `ServerStorage.AgentModels.Surge` and `ReplicatedStorage.WeaponModels.Vector`, made from the style test models.
- **New code:** `Shared/Config/WeaponModels`, `Client/ViewModel`, `Client/HeldWeapons` and `Client/WeaponMotion`.
- **Changed code:** `Server/Spawner`, `Server/Agents`, `Server/Match`, `Server/Drops`, `Server/ShotResolver`, `Client/Tracers` and `Client/Main`.
- **Tested** alone and with three real clients. The results, and what is not tested yet, are in `Docs/technical-design.md`.
- **Noticed:** crouching has no pose yet, so the body keeps standing while its hitboxes get lower.
- Updated `Docs/technical-design.md` and `Docs/assets.md`.

### New lighting approved (23:21)

- The project owner approved the new lighting in Overclocked DEV. The values are in the entry below.
- Updated `Docs/art-direction.md`. No code or Studio changes.

### Style test in Overclocked DEV (23:18)

- Uploaded the five approved models to the Overclocked Team group. Roblox approved all five. The IDs are in the new `Docs/assets.md`, with what has to be done after inserting a model.
- Placed them side by side in Overclocked DEV, in `Workspace.StyleTest`, 180 studs from the center and behind the attacker spawn.
- **Checked in Studio:** sizes, directions and colors are right, and all 22 parts share one palette texture.
- **Moving parts:** the fan, magazine and bolt move correctly. Their turning points were lost in the import, so the main session set them again.
- **Collision:** the crate, wall and windmill have invisible boxes. Walking against them is not tested yet.
- **Surge's skeleton:** works. Tested in a playtest with Roblox's standard idle, walk, run, jump and hold animations. The joints bend without gaps.
- **Fixed on Surge:** replaced the `SurfaceAppearance` on all 15 parts with the plain palette texture, because Studio reached Roblox's upload limit for texture packs.
- **Lighting changed in Overclocked DEV**, waiting for the owner's approval:

  | Setting | Old | New |
  |---|---|---|
  | `LightingStyle` | Soft | Realistic |
  | `Brightness` | 3 | 2.4 |
  | `Ambient` | 70, 70, 70 | 112, 114, 128 |
  | `OutdoorAmbient` | 70, 70, 70 | 150, 152, 168 |
  | `ColorShift_Top` | 0, 0, 0 | 40, 26, 6 |
  | `EnvironmentDiffuseScale` | 1 | 0.1 |
  | `EnvironmentSpecularScale` | 1 | 0.2 |
  | `ExposureCompensation` | 0 | -0.4 |
  | `ClockTime` | 14.5 | 10.5 |
  | `GeographicLatitude` | 0 | -35 |
  | `ShadowSoftness` | 0.2 | 0.15 |
  | `ColorGradingEffect` | None | `Retro` |

- No code changes. The game still uses the old characters and has no weapon models.

### Style test, final files received (23:10)

- The Blender session delivered the final five models. Surge's hair is lowered: the model is now 5.14 studs high, so nothing is above the head hitbox.
- The main session looked at Surge's face and wall previews, and checked that all five GLB files contain exactly the same palette picture as `Blender/tools/palette.png`.
- Not uploaded yet: no upload folder is approved in Studio, and Overclocked DEV was closed.

### Blender: final exports of the style test (23:10)

- Lowered Surge's hair from 5.24 to 5.14 studs, so nothing is above the head hitbox. On the head, only hair and hair tips changed. The other 14 body parts are identical to round 2.
- Added the nine new skin and hair colors with their tones to `Blender/tools/palette.png`. They match the art direction, and no existing cell changed. Each new tone uses a quarter of a cell, which leaves room for 21 more.
- Exported all five models again. Every file contains exactly the same palette picture. The shapes of `crate`, `wall_doorway`, `fan_windmill` and `vector` are identical to round 2.
- Made the sheet in `Blender/models/style_test/` again.
- Changed in `Blender/tools/`:
  - Agents no longer have to be 60% dark. Every agent gets a preview in front of a Cream, a Sand and a Stone wall instead.
  - The export check now also compares the palette picture inside an FBX.
  - `SUBAGENT.md` describes agents from all over the world, how to build each hair type, and Surge and the Vector as the standard.
  - All four parts of the self-test pass.
- Not tested: importing into Roblox Studio.
- No code or Studio changes.

### Style test approved, agents from all over the world (23:04)

- The project owner approved the five models for upload, once Surge's hair is lowered. Surge sets the standard for agents and the Vector for guns.
- The project owner decided that every new agent has their own home region and ethnicity, that all common hairstyles and hair colors can be used, and that clothes and agents don't have to be dark.
- Added this to `Docs/art-direction.md`, with more skin tones and hair colors. The rule that clothing is dark is replaced: agents must stand out from the walls.
- Checked the new colors by calculation. Light skin and blonde, platinum, gray and white hair come close to the wall colors, so something around the head must contrast clearly.
- Proposed home regions: Brazil for Surge and Finland for Haze. Haze's proposed face and hair changed to match. Haze is not modelled yet.
- Updated the style sheet, and sent the last changes for request 001 to the Blender session.
- Nothing uploaded yet: the owner still has to approve the upload folder in Studio.

### Style test, round 2 received (22:58)

- The Blender session delivered the rebuilt Vector and Surge and a new group sheet. The crate, wall and windmill are unchanged.
- The main session looked at the group sheet, Surge's face and views, and the Vector's views. Both follow the owner's new direction.
- Small points: Surge's empty hands look like hooks from the front, and the hair reaches 0.09 studs above the head hitbox.
- Before importing, the crate, wall and windmill need a new export with the extended palette, so all models can share one texture.
- Waiting for the owner's opinion. Not imported into Studio, nothing uploaded.

### Blender: Vector and Surge rebuilt (22:57)

- Rebuilt both models from the main shapes for round 2 of request 001. Both pass the automatic checks, and the Blender session looked at every preview sheet itself.

  | Model | Size (studs) | Triangles | Build rounds |
  |---|---|---|---|
  | `vector` | 0.39 × 3.20 × 0.85 | 1,772 | 4 |
  | `surge` | 1.98 × 1.24 × 5.24 | 9,708 | 7 |

- `vector` is plain and dark, with an empty strip on top for the holographic sight. `surge` is a person with an open face, hair and bare forearms. After the first version, the Blender session sent Surge back for better hair, sleeves, boots and rev meter.
- `crate`, `wall_doorway` and `fan_windmill` were not touched. Their files are identical to round 1.
- Made the sheet in `Blender/models/style_test/` again, with four pictures of Surge holding the Vector.
- Changed in `Blender/tools/`:
  - `palette.png` has 19 new cells for skin, hair, leather and gunmetal. The old cells didn't move.
  - The checks measure accent, skin and dark clothing on the visible surface of an agent, and warn about light colors on a base weapon.
  - New: `oc/body.py` with building blocks for people, `oc/hold.py` for holding a weapon with both hands, a sheet that shows the face large, and notes for the code in every `report.md`.
  - `SUBAGENT.md` describes base weapons and how to build a person. It no longer mentions masks or weapon accents.
  - All four parts of the self-test pass.
- Not tested: importing into Roblox Studio.
- No code or Studio changes.

### Style test, round 2 (22:30)

- The project owner decided:
  - Base weapons are simple, mostly dark and don't stand out. Skins stand out more, depending on their tier, and are documented later.
  - Guns other than the sniper have no sight, so a holographic sight can appear when scoping.
  - Agents are much more human, show their human parts, and each have a style and vibe that fits their abilities.
- Rewrote the agent and weapon parts of `Docs/art-direction.md`, with new designs for Surge and Haze, and added skin, hair, leather and gunmetal colors. Agents no longer wear masks or visors.
- Checked the new colors by calculation. Lighter skin comes close to the Sand walls, so faces are always framed by dark hair or headwear and a dark collar.
- Updated the style sheet to match. Added the weapon decisions to `Docs/game-design.md`, with an open question about what scoping does for guns other than Longshot.
- Rewrote the Vector and Surge parts of `Blender/requests/001-style-test.md` and sent them to the Blender session. The crate, wall and windmill stay as they are.
- No code or Studio changes.

### Blender: style test models finished (22:21)

- Built the five models of request 001 in `Blender/models/`, each by its own subagent. All pass the automatic checks, and the Blender session looked at every preview sheet itself.

  | Model | Size (studs) | Triangles | Build rounds |
  |---|---|---|---|
  | `crate` | 4.00 × 4.00 × 4.00 | 1,756 | 3 |
  | `wall_doorway` | 16.00 × 2.00 × 12.00 | 2,340 | 3 |
  | `fan_windmill` | 15.99 × 11.16 × 30.00 | 5,820 | 4 |
  | `vector` | 0.42 × 3.20 × 1.00 | 5,044 | 4 |
  | `surge` | 2.00 × 1.21 × 5.14 | 8,110 | 5 |

- Added `Blender/models/style_test/` with a sheet that shows all five together at true size.
- Added to `Blender/tools/`:
  - `oc/rig.py`: Roblox's standard R15 skeleton, the triangle limit per body part, a check that elbows and knees stay closed, and a preview of the agent bent, aiming and running.
  - `oc/group.py`: the sheet with several models together.
  - A fourth part of `selftest.py` for the skeleton. All four parts pass.
- Fixed in the preview sheets: straight-on pictures came out too small after a perspective picture, and moving weapon parts were shown from the wrong side.
- Not tested: importing into Roblox Studio, including which way the models face and whether it accepts Surge's skeleton.
- No code or Studio changes.

### Blender: workflow built and tested (22:04)

- Added the workflow in `Blender/tools/`. `README.md` describes how a request is handled, and `SUBAGENT.md` holds the instructions every subagent gets.
- Added the shared palette `palette.png` with every color from the art direction. The lighter and darker wall tones come from the style sheet. It has no darker Sage, so that one was calculated: `#98A389`.
- Added shared scripts in `Blender/tools/oc/`: building blocks, automatic checks, preview sheets, GLB and FBX export, a check that opens the export again, and `report.md`.
- Added `selftest.py`, which feeds the checks good shapes and more than 30 deliberately broken meshes. All were judged right.
- Tried the whole chain with a subagent that built a throwaway toolbox outside the project in three rounds. It passed the checks and the look at its pictures.
- Fixed after the trial:
  - Panels also changed the inside of hollow boxes.
  - Flicker was only checked before parts move, not after.
  - Close-ups could not show the inside of something that opens.
  - The report left out how far a part turns.
  - Sizes in a request that are not written as width × depth × height were read wrong. They now give a warning to compare them by hand.
- Not built yet: the R15 skeleton with its body parts and bent pose, and the sheet with all five models together. Both are needed for request 001.
- Not tested: importing into Roblox Studio, including which way a model faces there.
- No game models made. No code or Studio changes.

### Style test received (22:22)

- The Blender session delivered the crate, wall with doorway, fan windmill, Vector and Surge.
- The main session looked at the group sheet and the close-ups of Vector and Surge, and read sizes and triangle counts straight from the GLB files. They match the delivery and stay within the request.
- Findings: Surge is slimmer and more realistic than the other models, and the crest looks like hair. The wall's visible surface lies 0.28 studs behind its collision box.
- Waiting for the owner's opinion. Not imported into Studio, nothing uploaded.

### Style test sent (22:04)

- The Blender session reported that its workflow works. The main session ran `Blender/tools/selftest.py` as well, and it passed.
- Sent request 001 to the Blender session.
- Added the exact lighter and darker wall colors to `Docs/art-direction.md`, corrected where white may be used, and added `Docs/art-style-sheet.png`, a copy of the style sheet that subagents can view.

### Style test prepared (21:47)

- The project owner approved sending the style test to the Blender session once its workflow is ready.
- Added `Blender/requests/001-style-test.md` with the crate, wall with doorway, fan windmill, Vector and Surge. The sizes that were not in `Docs/art-direction.md` are first guesses.
- Decided that agents use Roblox's standard R15 skeleton with stiff parts, and that weapon accents come from the environment colors. Both are in `Docs/art-direction.md`.

### Art direction clarified (21:46)

- The Blender session confirmed its address and asked about gaps in the art direction. Clarified the wall color tones, the light metal on weapons, and the bomb's stripes and light.

### Blender session and workflow agreement (21:45)

- The project owner asked for a separate session that does all Blender work. Started it as "Overclocked Blender".
- Added `Docs/blender-workflow.md`: the owner's instructions for that session word for word, both session addresses, who may write where, the message types, the request format, and the rules and checks for every model.
- Added a line to `CLAUDE.md` that sends both sessions to that document.
- Added the folders `Blender/requests`, `Blender/tools` and `Blender/models`.
- Checked that Blender 5.3.1 runs without a window, renders, and exports GLB and FBX.
- No models requested yet. No code or Studio changes.

### Art direction (21:38)

- The project owner chose the style: highly detailed low poly, a little cartoony and playful.
- Added `Docs/art-direction.md`: style rules, colors, light, agent and weapon ideas, map rules, triangle targets, and a five-model style test for the Blender session. Everything beyond the chosen style is a proposal.
- Added `Docs/art-style-sheet.svg`, a flat sketch of the colors and brightness. It is not a model.
- Checked the colors by calculation for normal vision and three types of color blindness. Changed the walls, enemy red, Ping and Patch because of it.
- Added the chosen style to `Docs/game-design.md`.
- No code or Studio changes.

### Agents: Surge and Haze (20:51)

- The project owner approved Surge and Haze as proposed.
- Added both agents in `Code/`, synced to Overclocked DEV: Dash, Strobe and Redline for Surge, and Vapor, Coolant and Blackout for Haze. Values not in `Docs/game-design.md` are first guesses.
- Added an agent menu (N), an ability bar, ability charges in the buy menu, and Overclock points for eliminations, being eliminated, plants and defuses.
- New modules: `Shared/Config/Agents`, `Shared/Config/AbilityConfig`, `Shared/Combat/Zones`, `Shared/Simulation/Abilities`, `Server/Agents`, `Server/AbilityEffects`, `Client/AbilityHud` and `Client/AbilityView`.
- Changed existing code:
  - Enemy names are no longer shown above their heads, because they could give players away behind smoke.
  - The countdown before a match is 20 seconds instead of 10, to leave time to choose an agent.
  - The bomb and spectator lines on screen moved up to make room for the ability bar.
- Fixed during testing: the new state went over Server Authority's limit of 1,024 bytes of attributes on one instance, which broke flashes and caused hundreds of rollbacks. Ability state moved to the Humanoid.
- **Temporary:** smoke, fields and flashes are plain shapes without sound.
- Not built yet: the two map orbs that give Overclock points, and sounds.
- Tested alone and with four clients. Results and gaps are in `Docs/technical-design.md`. No errors or warnings in the logs checked after the fix.
- Updated `Docs/technical-design.md` and `Docs/game-design.md`.

### Weapons and dropping (20:35)

- Added the knife, Kernel, Burst, Cipher and Longshot in `Code/`, synced to Overclocked DEV. Values not in `Docs/game-design.md` are first guesses.
- Added a scope for Longshot, on the right mouse button.
- Added dropping weapons (G), picking them up (F), and dropping a weapon on elimination.
- The buy menu now has columns for sidearms, primary weapons and shields. Everything in it is free during warmup.
- The screen lists the carried weapons and shows a prompt near a weapon on the ground.
- New modules: `Shared/Combat/Dropped`, `Server/Drops`, `Server/Ground`, `Client/Scope` and `Client/OtherPlayers`.
- **Temporary:** weapons on the ground are plain blocks, and held weapons are not visible yet.
- Fixed two bugs from the round system, found during testing:
  - After being eliminated, a player's camera and shots stayed where they fell for the whole next round.
  - While spectating, a player's client predicted the teammate they watched, which logged errors.
- Tested alone and with four clients. After the fixes there were no errors or warnings in the logs checked. Results and gaps are in `Docs/technical-design.md`.
- Updated `Docs/technical-design.md` and `Docs/game-design.md`.

### Bomb and economy (20:12)

- Added the bomb in `Code/`, synced to Overclocked DEV:
  - Carried by a random attacker, dropped on elimination or leaving, and picked up by attackers.
  - Hold E to plant (4 s) or defuse (7 s, with halfway progress saved).
  - A 45-second timer, a blast that eliminates everyone within 40 studs, and the new round results.
- Added the economy: credits, payouts, loss streaks, and resets at halftime and in overtime.
- Added a buy menu on B with the Vector and the light and heavy shield, including refunds.
- New modules: `Shared/Config/EconomyConfig`, `Shared/Config/ShopItems`, `Shared/Match/Sites`, `Shared/Combat/Loadout`, `Shared/Simulation/BombUse`, `Server/Remotes`, `Server/Economy`, `Server/Shop`, `Server/Bomb`, `Server/TestSites`, `Client/BombHud` and `Client/BuyMenu`.
- Changed existing code:
  - Players start each half with only the Bit. Weapons and shields are now given by `Server/Shop`.
  - `Shared/Config/Weapons` is keyed by weapon name.
  - `Server/Match` has a `Planted` phase.
- **Temporary:** two marked areas on the baseplate as bomb sites, and a plain block as the bomb. The project owner approved temporary sites.
- Tested with a real server and two to four clients. Results and gaps are in `Docs/technical-design.md`. No errors or warnings in the logs checked.
- Fixed during testing:
  - The bomb marker did not show in screen captures. It is now a label placed on screen, and shows through walls.
  - The buy menu covered the round message, so it moved down.
- Not built yet: buying for teammates, dropped weapons and dropping the bomb by choice.
- Updated `Docs/technical-design.md` and `Docs/game-design.md`.

### Round system (19:57)

- Added the round system in `Code/`, synced to Overclocked DEV:
  - Two teams, Alpha and Bravo, filled evenly.
  - Warmup, buy phase, live round, round end and match end, with the times from `Docs/game-design.md`.
  - First to 7, side swap after 6 rounds, and overtime at 6–6 with a two-round lead to win.
  - Rounds end by elimination or time. There is no bomb and nothing to buy yet.
  - Players are held in place during the buy phase.
  - Eliminated and late-joining players spectate living teammates.
  - Score, timer, players alive and round messages on screen.
- New modules: `Shared/Config/MatchConfig`, `Shared/Match/Rules`, `Shared/Match/MatchState`, `Server/Match`, `Client/MatchHud` and `Client/Spectator`.
- Changed existing code:
  - Teammates can no longer damage each other.
  - The practice targets only exist during warmup.
  - `Server/Match` now decides when players spawn. `Server/Spawner` only creates the character.
  - The crosshair, health and ammo are hidden after elimination.
- **Temporary:** a match starts with one player per team (`MinPerTeam`), and the spawn points are two lines on the empty baseplate.
- Tested with a real server and three to six clients. Results and gaps are in `Docs/technical-design.md`. No errors or warnings in the logs checked.
- Fixed during testing: late joiners saw an empty view, because no characters were streamed to them.
- Updated `Docs/technical-design.md` and `Docs/game-design.md`.
- Found: Overclocked DEV allows 60 players per server, while a match needs 10. Not changed.

### Movement and shooting prototype (19:44)

- The project owner set `Workspace.AuthorityMode` to `Server` in Overclocked DEV.
- Added `Docs/technical-design.md`: the server authority rules, code layout, hit registration, recoil and movement.
- Added the prototype code in `Code/`, synced to Overclocked DEV:
  - Movement: run, walk, crouch and jump.
  - Weapons: Vector (automatic rifle) and Bit (pistol), with ammo, reload, switching, recoil and spread. All values are first guesses, and reserve ammo is unlimited.
  - Hit registration on the server, which rewinds targets to what the shooter saw.
  - Health, shield, death and a 2-second respawn.
  - A basic HUD and bullet lines.
- Added `Server/TestRange`: four **temporary** targets made of plain blocks, created only while the game runs. Remove it once it is no longer needed.
- Changed after testing:
  - Clients now send the server time they are seeing instead of a lag value.
  - Raised the rewind cap from 250 to 350 ms, because view lag is already about 100 ms with no added ping.
- Tested in solo Studio playtests with up to 160 ms of added ping:
  - Hits on a strafing target: 16 of 16 with the rewind, 1 of 16 without it. Details are in `Docs/technical-design.md`.
  - Speeds measured 16 running, 9 walking and 6 crouching. No rollbacks in a 12-second movement and firing run at 80 ms.
  - Automatic fire, semi-automatic fire, reload, switching, shield and health damage, walls blocking shots, death and respawn all worked. No errors or warnings.
- Not tested: two real players, a moving shooter, packet loss and jitter.
- Removed the temporary test logging from the code, and set Studio's simulated network delay to 0. Its value before testing was not recorded.

### Match length decided (19:26)

- The project owner decided that matches are first to 7.
- Updated `Docs/game-design.md`: sides swap after 6 rounds, overtime starts at 6–6, and match length is no longer an open decision.
- Roblox Studio: nothing changed.

### Game design draft (19:25)

- The project owner decided that Overclocked has agents with unique abilities.
- Added `Docs/game-design.md`, a first draft covering rounds, economy, weapons, movement, agents, maps, build order and open decisions. Everything except the owner's decisions is a proposal.
- Checked the weapon, economy and match length numbers against each other by calculation. None are playtested.
- Roblox Studio: nothing changed.

### Script Sync switched on and tested (19:23)

- The project owner switched on Script Sync for the Server, Client and Shared folders.
- Tested all three with temporary modules: creating, editing and deleting scripts carried over in both directions. Removed every test script from Studio and from `Code/`.
- Script Sync created an inner folder in each directory, so the live paths are `Code/Server/Server`, `Code/Client/Client` and `Code/Shared/Shared`. Corrected `Docs/code-sync.md` to match.

### Code sync without Rojo (19:19)

- The project owner decided to sync without Rojo. Chose Studio's built-in Script Sync instead. It still has to be switched on in Studio.
- Overclocked DEV: created the empty folders `ServerScriptService.Server`, `ReplicatedStorage.Client` and `ReplicatedStorage.Shared`.
- Created the matching folders `Code/Server`, `Code/Client` and `Code/Shared`.
- Added `Docs/code-sync.md` with the folder mapping, setup steps, file names and rules, and linked it from `Docs/instructions.md`.

### Roblox experiences (19:18)

- The project owner created two experiences under the group Overclocked Team (`724451824`): Overclocked for official releases, and Overclocked DEV for development. An earlier attempt to create them through Open Cloud was refused by Roblox and created nothing.
- Confirmed that the group owns both, and that Studio has Overclocked DEV open. It holds only the default baseplate and spawn.
- Added the DEV-only rule and the place and universe IDs to `Docs/instructions.md`.
- Roblox Studio: nothing changed.

### Project setup (18:45)

- Created the `Code/` and `Docs/` folders. `Blender/` already existed and is empty.
- Added `Docs/instructions.md` with the project owner's rules.
- Added `CLAUDE.md` in the repo root, so every Claude session in this repo loads those rules.
- Started this changelog.
- Roblox Studio: nothing changed. The only open place was "[❄️] Socialize", which is not this project.
