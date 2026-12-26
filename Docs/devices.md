# Devices

Decided by the project owner on 2026-12-25: everything in the game must be properly usable on every type of device, and every test from now on includes them.

The game follows what the player uses at that moment, not what the device is. A phone with a controller shows the controller buttons, and a PC player who picks up a controller sees them too.

## Controls

| Action | Mouse and keyboard | Controller (Xbox / PlayStation) | Touch |
|---|---|---|---|
| Move | W A S D | Left stick | Stick on the left |
| Look | Mouse | Right stick | Drag on the right half |
| Jump | Space | A / Cross | Jump button |
| Fire, or confirm an ability | Left click | RT / R2 | FIRE on the right (drag it to aim while firing), or the small one on the left |
| Scope | Hold right click | Hold LT / L2 | SCOPE, on and off. Only shown with a scoped weapon |
| Reload | R | X / Square | RELOAD |
| Crouch | Hold Ctrl | B / Circle, on and off | CROUCH, on and off |
| Silent walk | Hold Shift | Press the left stick, until you stop | WALK, until you stop |
| Primary, sidearm | 1, 2 | Y / Triangle switches between them | Tap the weapon at the top right |
| Knife | 3 | D-pad right | Tap the knife at the top right |
| Basic ability | C | RB / R1 | Tap the ability |
| Signature ability | Q | LB / L1 | Tap the ability |
| Overclock | X | D-pad up | Tap the ability |
| Cancel an ability | Its own key again | Its own button again | Tap it again |
| Plant, defuse, capture an orb | Hold E | Hold D-pad down | Hold the button that appears |
| Pick up a weapon | F | D-pad down | Tap the button that appears |
| Drop the weapon | G | D-pad left | Hold the weapon in hand at the top right |
| Menus | B, N and P | View / Touchpad, then LB and RB | MENU, or BUY while the shop is open |
| Scoreboard | Hold Tab | View / Touchpad during a round | MENU during a round, or SCORE in the menu |
| Choose in a menu | Mouse | D-pad or left stick, then A | Tap |
| Close a menu | Its own key | B / Circle | CLOSE |
| Next teammate while spectating | Left click | RT / R2 | NEXT |

Crouch and silent walk switch on and off on a controller and on touch, because holding them would take the thumb that aims or moves. The keyboard keeps holding.

## Screens

- **Phones and tablets** are always held sideways. Jumping by itself at an edge is off, because a jump can be heard.
- **Everything stays inside the safe area,** away from the camera notch and the Roblox buttons.
- **TVs:** everything is 1.5 times larger and 4% away from the edges, because the player sits far away and some TVs cut off the edges.
- **Handhelds** such as the Steam Deck: 1.4 times larger, because the screen is small with many pixels.
- **Menus** shrink until they fit. On a low screen they move up, and hide the score. The buy menu shows the time that is left.
- **Look speed:** a setting for controllers and touch. The mouse follows the setting in the Roblox menu. All of them slow down in a scope.

## Rules for everything we build from now on

1. **Every action has three ways to do it:** a key, a controller button and a touch button. New ones go in the table above.
2. **Never name a key in a text directly.** `Controls.Hint` and `Controls.Name` give the right one for the device.
3. **Every interface screen is made with `Style.Screen`,** which takes care of the size and the safe area. Menus also use `Style.Menu`.
4. **Touch buttons are at least 40 pixels high** on a phone, or 34 in a menu, and don't cover the middle of the screen, the stick or each other.
5. **An `InputContext` that only the client makes never goes under the player.** While one of its buttons is held there, the server receives no input of that player at all: no walking, shooting or anything else. Put it in `ReplicatedStorage`, like `DeviceContext` and `MenuContext`.
6. **Every test covers the devices** in the list below. Something is only finished when it works on all of them.

## Device test

With the Device Simulator and the Controller Emulator in Studio:

| Device | Why this one |
|---|---|
| PC, 1920 x 1080 | The normal case |
| iPhone 17 Pro | A phone with a notch |
| Samsung Galaxy A06 | The lowest screen, and a cheap phone |
| iPad 10th generation | A tablet, with larger touch buttons |
| Xbox One | A TV and a controller |
| Generic Handheld HD 720 | A small screen with a controller |

On each one: take a picture while playing and of every menu, check that nothing overlaps or falls off the screen, and use every new action with that device's own input.

**How to give the input:**

- Choose the device before starting the test. Touches don't arrive after switching during a test.
- With a phone or tablet selected, `user_mouse_input` gives real touches. On a phone with a notch, the position has to be shifted. Measure it with `UserInputService.InputBegan` first. The positions count from below the Roblox bar, so the buttons above a menu have a negative height.
- If a controller was connected before, tap once first. Only then does the game switch to touch.
- In the windows of a test with several players, every touch lands in the middle of the screen. Move the button there for the test.
- For a controller, open the Controller Emulator and click its buttons with `user_mouse_input` and its `plugin_gui_id`. Button codes from `user_keyboard_input` arrive as a keyboard and do nothing. The buttons are in other places for Xbox, PlayStation and handheld, so look at a picture of the window first.
- **Close the emulator before stopping the test.** Otherwise a controller that does not exist stays connected until Studio restarts, and the actions only listen to the first controller.
- Test controllers in a separate Studio with a copy of the place, so this can never disturb the main one. A test with several players leaves such a copy in `%LOCALAPPDATA%\Roblox\server.rbxl`.
- Check on the server that an input arrived, not only on the client. The client can show something that the server then takes back.
- After the test, stop the simulation, so that Studio is back to normal.

**What Studio can't show:** two or more fingers at once, how it feels in the hand, and how fast a real phone runs. That needs a real phone and a real controller.

## Test results (2026-12-25)

| Device | Tested |
|---|---|
| PC | Weapons, walking, silent walk, crouch, an ability in hand and back, dropping, and the three menus with their keys |
| iPhone 17 Pro | Every touch button, all menus, buying, the look speed slider. With three players: a whole defuse by touch and spectating |
| Samsung Galaxy A06 | Playing, all menus, the bomb text |
| iPhone 7 | Playing, the buy and agent menus |
| iPad and Galaxy Tab A8 | Playing and the buy menu, on the Tab A8 also the settings |
| Xbox | Every button, all menus, buying, the slider. With three players: the buy phase, the plant prompt and spectating |
| PlayStation 5 | The button names, buying and closing, abilities, scope and silent walk |
| Generic Handheld HD 720 | Playing, the agent and settings menus |

**Elimination feed and scoreboard:** on the same day on PC, iPhone 17 Pro, Galaxy A06, iPad, Xbox and the handheld. Opened by key, controller and touch.

**Minimap:** on the same day on PC, iPhone 7, Galaxy A06, Galaxy Tab A8, Xbox and the handheld. It needs no buttons. On touch it is to the right of the buttons on the left, and grows with them. On phones, tablets and handhelds it is hidden in warmup.

**Menu sounds:** on the same day on PC, iPhone 17 Pro and Xbox: opening, buying, switching and closing. The sounds of the bomb and the rounds don't depend on the device.

**Ping and Patch:** on the same day on PC (all six abilities), iPhone 17 Pro (Barrier, the agent menu and a mark), Galaxy A06 (Tripwire, a silenced ability and the agent menu), iPad (Packet Loss) and Xbox (Barrier placed, Firewall in hand, the agent menu). In the agent menu the explanation follows the mouse, the selection of a controller or a tap. Tripwire on a controller was not pressed.

**Bodies of Ping and Patch:** on the same day on PC with three players, Galaxy A06 (chosen by tap), iPad, Xbox and the handheld: the arms in first person, and that they have their colors at once. The screens of the Xbox and the handheld were tested without a controller, because no control changed.

**Ability objects of Ping and Patch:** on 2026-12-26 on PC with three players (all six), Galaxy A06 (Pulse taken out and thrown by tapping, and Firewall), iPhone 17 Pro (Jolt and Firewall), iPad (Packet Loss and Barrier), Xbox (Pulse and Firewall) and the handheld (Tripwire). On touch, the fire and crouch buttons lie over the object, as with the guns, and stay readable. The screens of the Xbox and the handheld were tested without a controller, because no control changed.

**Ability sounds of Ping and Patch:** on 2026-12-26 on PC with three players (all 12), Galaxy A06 (Pulse, Jolt and Packet Loss by tapping), iPad (Tripwire, Barrier and Firewall by tapping), Xbox (Barrier and Firewall) and the handheld (Pulse), the last two without a controller. No real speaker was heard.

**Standing Barrier:** on 2026-12-26 on PC with three players (placed, shot, broken, walked against), Galaxy A06 and iPad (taken out and placed by tapping), Xbox and the handheld (without a controller, because no control changed).

**Loop and Banner:** on 2026-12-26 on PC with three players (all six), Galaxy A06 (Loop chosen by tapping, all three of his abilities and Pop-up by tapping), iPad (Mute and Incognito by tapping), iPhone 17 Pro (Kick in hand), Xbox with an emulated controller (Loop chosen in the second row of the agent menu, and all three of his abilities), Xbox without one (Pop-up and Incognito in hand) and the handheld (Incognito). Banner's abilities use the same three buttons and were not pressed on a controller. Hitting the cross with a thumb or a stick was not tried.

**Ability models of Loop and Banner:** on 2026-12-26 on PC with three players, Galaxy A06 and iPad by tapping, and Xbox and the handheld with an emulated controller. On each of the four, Undo, Pop-up, Mute and Incognito were taken in the hand and placed. That includes Banner's abilities on a controller, which were not pressed before. In the hand, the buttons on a phone and tablet cover a part of the objects, as they do with guns. The cross was shot on PC only. Later that day it was also shot with the fire button of each of these four devices, at walls where it had moved, but a script did the aiming.

**Ability sounds of Loop and Banner:** on 2026-12-26 on PC with three players (all 13), Galaxy A06 (Undo, going back, Kick and Refresh by tapping), iPad (Mute, Incognito and Pop-up by tapping), Xbox (Loop's three abilities) and the handheld (Banner's three abilities), the last two with an emulated controller. No real speaker was heard.

**Byte and Branch:** on 2026-12-26 on PC with three players, Galaxy A06 and iPad by tapping, and Xbox and the handheld with an emulated controller. On each of these four, all six abilities were taken in the hand and used with their own buttons. A script chose the agent and aimed. Shooting a driving mouse with a thumb or a stick was not tried.

**Ability models of Byte and Branch:** on 2026-12-26 on PC with three players, Galaxy A06 and iPad by tapping, and Xbox and the handheld with an emulated controller. On each of these four, all five objects were taken in the hand, and at least three of them were used. Every one was used on two of the four or more. In the hand, the buttons on a phone and tablet cover a part of the objects, as they do with guns.

**Ability sounds of Byte and Branch:** on 2026-12-26 on PC with three players (all 15), and on Galaxy A06 and iPad by tapping, and Xbox and the handheld with an emulated controller. On each of these four, all six abilities were used and played their sounds. No real speaker was heard.

**Unique agents:** on 2026-12-26 on PC with three players, Galaxy A06 and iPad by tapping, and Xbox and the handheld with an emulated controller. On these four a stand-in played the teammate. On each, a taken agent showed the name and couldn't be chosen, and a free one could. With a controller, the abilities of a taken agent can still be read.

**Found and fixed:** while Y, B or the left stick was pressed on a controller, or a button in a menu, the server ignored all input of that player. Switching weapons mostly failed because of it. The cause is rule 5 above.

**Not tested:** a real phone, tablet, console or controller, and planting and capturing an orb by touch. They use the same button as defusing. VR is not supported.
