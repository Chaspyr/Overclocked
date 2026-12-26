--!strict
-- The buttons for touch. They press the same input actions as the keys, so the simulation doesn't know the difference.
-- Roblox makes the stick and the jump button, and ours are placed around that jump button. AbilityHud has the buttons
-- for the abilities.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Dropped = require(Shared:WaitForChild("Combat"):WaitForChild("Dropped"))
local HoldUse = require(Shared:WaitForChild("Simulation"):WaitForChild("HoldUse"))
local Loadout = require(Shared:WaitForChild("Combat"):WaitForChild("Loadout"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Controls = require(script.Parent:WaitForChild("Controls"))
local Device = require(script.Parent:WaitForChild("Device"))
local OpenMenu = require(script.Parent:WaitForChild("OpenMenu"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))
local Style = require(script.Parent:WaitForChild("Style"))

-- Roblox's jump button on a phone. It is larger on a tablet, and our buttons grow with it.
local PHONE_JUMP_SIZE = 70
local MAX_GROWTH = 1.4
local SLOT_WIDTH, SLOT_HEIGHT, SLOT_GAP = 88, 42, 3
-- Below the buttons of Roblox at the top left.
local MENU_TOP = 62
local DROP_TIME = 0.5

local FIRE_TEXT, LEFT_FIRE_TEXT, CIRCLE_TEXT = 15, 12, 10
local CIRCLE_TRANSPARENCY = 0.55
local PRESSED_TRANSPARENCY = 0.2

local SLOT_ACTIONS = { "PrimaryAction", "SidearmAction", "KnifeAction" }
local USE_TEXTS: { [HoldUse.Kind]: string } = {
	Plant = "HOLD TO PLANT",
	Defuse = "HOLD TO DEFUSE",
	Orb = "HOLD TO CAPTURE",
}

local TouchControls = {}

-- How much of the right side the weapons take, for what has to stay next to them.
TouchControls.SlotsWidth = SLOT_WIDTH + 8
-- The same for the buttons on the left.
TouchControls.LeftWidth = 133
-- How much larger the buttons are than on a phone.
TouchControls.Growth = 1

local function createButton(parent: Instance, name: string, textSize: number): TextButton
	local button = Instance.new("TextButton")
	button.Name = name
	button.AutoButtonColor = false
	button.BackgroundColor3 = Style.Ink
	button.BorderSizePixel = 0
	button.Font = Style.Font
	button.Selectable = false
	button.Text = name
	button.TextColor3 = Style.White
	button.TextSize = textSize
	button.TextStrokeTransparency = Style.HudStroke
	button.Parent = parent
	return button
end

local function createCircle(parent: Instance, name: string, textSize: number): TextButton
	local button = createButton(parent, name, textSize)
	button.AnchorPoint = Vector2.new(0.5, 0.5)
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(1, 0)
	corner.Parent = button
	local line = Instance.new("UIStroke")
	line.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	line.Color = Style.White
	line.Thickness = 1.5
	line.Transparency = 0.4
	line.Parent = button
	return button
end

local function isPressed(button: GuiButton): boolean
	return button.GuiState == Enum.GuiState.Press
end

-- White with dark letters while it is switched on.
local function showCircle(button: TextButton, on: boolean)
	button.BackgroundColor3 = if on then Style.White else Style.Ink
	button.TextColor3 = if on then Style.Ink else Style.White
	button.TextStrokeTransparency = if on then 1 else Style.HudStroke
	button.BackgroundTransparency = if on or isPressed(button) then PRESSED_TRANSPARENCY else CIRCLE_TRANSPARENCY
end

-- The weapons at the top right. Tapping takes one in hand, and holding the one in hand drops it.
local function createSlots(screen: Frame)
	local slots = {}
	local heldBefore = 0
	for index, action in SLOT_ACTIONS do
		local box = Style.HudPanel(screen, SLOT_WIDTH, SLOT_HEIGHT, 7)
		box.Name = action
		box.AnchorPoint = Vector2.new(1, 0)
		local scale = Instance.new("UIScale")
		scale.Parent = box
		local label = Style.HudLabel(box, 12)
		label.Size = UDim2.fromScale(1, 1)
		local button = Style.Overlay(box)
		Controls.Attach(action, button)
		slots[index] = { Box = box, Scale = scale, Label = label, Button = button, PressedAt = nil :: number? }
	end

	local function update(root: BasePart?, growth: number)
		local held = if root then Loadout.HeldSlot(root) else 0
		local ability = if root then Loadout.Ability(root) else nil
		for index, slot in slots do
			local weapon = if root then Loadout.InSlot(root, index) else nil
			slot.Box.Visible = weapon ~= nil
			slot.Box.Position = UDim2.new(1, -8, 0, 8 + (index - 1) * (SLOT_HEIGHT + SLOT_GAP) * growth)
			slot.Scale.Scale = growth
			slot.Label.Text = if weapon then weapon.Name else ""
			local inHand = index == held and ability == nil
			slot.Label.TextColor3 = if inHand then Style.White else Style.HudGrey
			slot.Box.BackgroundTransparency = if inHand then 0.4 else 0.7

			if not isPressed(slot.Button) then
				slot.PressedAt = nil
			elseif slot.PressedAt == nil then
				-- The press itself may have just taken this weapon in hand, and then holding on must not drop it.
				slot.PressedAt = if index == heldBefore then os.clock() else math.huge
			elseif os.clock() - slot.PressedAt > DROP_TIME then
				slot.PressedAt = math.huge
				Controls.Press("DropAction")
			end
		end
		heldBefore = if ability then 0 else held
	end
	return update
end

function TouchControls.Start()
	local player = Players.LocalPlayer
	local playerGui = player:WaitForChild("PlayerGui")
	local gui, screen = Style.Screen("TouchControls")
	-- Above the area of the stick.
	gui.DisplayOrder = Style.MenuDisplayOrder
	gui.Enabled = false

	local fire = createCircle(screen, "FIRE", FIRE_TEXT)
	-- Lets the touch through to the camera, so dragging this button also aims.
	fire.Active = false
	Controls.Attach("FireAction", fire)
	local leftFire = createCircle(screen, "FIRE", LEFT_FIRE_TEXT)
	Controls.Attach("FireAction", leftFire)
	local reload = createCircle(screen, "RELOAD", CIRCLE_TEXT)
	Controls.Attach("ReloadAction", reload)
	local crouch = createCircle(screen, "CROUCH", CIRCLE_TEXT)
	local walk = createCircle(screen, "WALK", CIRCLE_TEXT)
	local scope = createCircle(screen, "SCOPE", CIRCLE_TEXT)
	for toggle, button in { Crouch = crouch, Walk = walk, Scope = scope } :: { [Controls.Toggle]: TextButton } do
		-- When the finger comes down. "Activated" would wait until it is lifted.
		button.InputBegan:Connect(function(input)
			if input.UserInputType == Enum.UserInputType.Touch then
				Controls.Switch(toggle)
			end
		end)
	end
	local updateSlots = createSlots(screen)

	local menuBox = Style.HudPanel(screen, 84, 42, 7)
	menuBox.Name = "Menu"
	menuBox.Position = UDim2.fromOffset(14, MENU_TOP)
	local menuLabel = Style.HudLabel(menuBox, 13)
	menuLabel.Size = UDim2.fromScale(1, 1)
	Controls.Attach("MenuAction", Style.Overlay(menuBox))

	-- Plant, defuse, capture or pick up. Only there while one of them is possible.
	local use = createButton(screen, "USE", 15)
	use.AnchorPoint = Vector2.new(0.5, 0)
	use.Position = UDim2.new(0.5, 0, Style.TouchUseHeight, 28)
	use.Size = UDim2.fromOffset(210, 42)
	use.TextStrokeTransparency = 1
	Style.Cut(use, 8)
	Controls.Attach("UseAction", use)
	Controls.Attach("PickupAction", use)
	gui.Parent = playerGui

	-- The middle and the size of Roblox's jump button.
	local function jumpButton(): (Vector2, number)
		local touchGui = playerGui:FindFirstChild("TouchGui")
		local jump = touchGui and touchGui:FindFirstChild("JumpButton", true) :: GuiObject?
		if jump and jump.AbsoluteSize.X > 0 then
			return jump.AbsolutePosition + jump.AbsoluteSize / 2 - screen.AbsolutePosition, jump.AbsoluteSize.X
		end
		return screen.AbsoluteSize - Vector2.new(60, 55), PHONE_JUMP_SIZE
	end

	-- What the use button does now.
	local function useText(humanoid: Humanoid, root: BasePart): string
		local busy = root:GetAttribute("UseKind") or ""
		local kind = if busy ~= "" then busy else HoldUse.Available(player, humanoid, root)
		if kind and not root:GetAttribute("UseLocked") then
			return USE_TEXTS[kind]
		end
		local near = Dropped.Nearest(root.Position)
		return if near then `PICK UP {string.upper(near:GetAttribute("Weapon"))}` else ""
	end

	RunService.RenderStepped:Connect(function()
		gui.Enabled = Device.Kind() == "Touch" and not OpenMenu.Any()
		if not gui.Enabled then
			return
		end
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		local alive = root ~= nil and humanoid ~= nil and (root:GetAttribute("Health") or 0) > 0

		local jump, size = jumpButton()
		-- Places a circle around the jump button. All in sizes of that button.
		local function place(button: TextButton, x: number, y: number, diameter: number)
			button.Position = UDim2.fromOffset(jump.X + x * size, jump.Y + y * size)
			button.Size = UDim2.fromOffset(diameter * size, diameter * size)
		end
		place(fire, -1.28, -0.85, 1.15)
		place(crouch, -1.1, 0.2, 0.75)
		place(scope, 0, -1.08, 0.78)
		place(reload, -0.62, -1.75, 0.7)
		local growth = math.min(size / PHONE_JUMP_SIZE, MAX_GROWTH)
		TouchControls.Growth = growth
		TouchControls.SlotsWidth = SLOT_WIDTH * growth + 8
		fire.TextSize = FIRE_TEXT * growth
		leftFire.TextSize = LEFT_FIRE_TEXT * growth
		for _, button in { reload, crouch, walk, scope } do
			button.TextSize = CIRCLE_TEXT * growth
		end
		leftFire.Position = UDim2.fromOffset(14 + 30 * growth, MENU_TOP + 50 + 30 * growth)
		leftFire.Size = UDim2.fromOffset(60 * growth, 60 * growth)
		walk.Position = UDim2.fromOffset(14 + 94 * growth, MENU_TOP + 50 + 30 * growth)
		walk.Size = UDim2.fromOffset(50 * growth, 50 * growth)
		TouchControls.LeftWidth = 14 + 119 * growth

		local weapon = if root and alive then Loadout.Held(root) else nil
		local ability = if root and alive then Loadout.Ability(root) else nil
		local spectating = Spectator.Target ~= nil
		local fireText = if spectating then "NEXT" elseif ability then string.upper(ability.Verb or ability.Aim or "") else "FIRE"
		fire.Visible = alive or spectating
		fire.Text = fireText
		leftFire.Visible = alive
		leftFire.Text = fireText
		crouch.Visible = alive
		walk.Visible = alive
		reload.Visible = weapon ~= nil and not weapon.Melee and ability == nil
		scope.Visible = weapon ~= nil and weapon.Scope ~= nil and ability == nil
		showCircle(fire, false)
		showCircle(leftFire, false)
		showCircle(reload, false)
		showCircle(crouch, Controls.IsOn("Crouch"))
		showCircle(walk, Controls.IsOn("Walk"))
		showCircle(scope, Controls.IsOn("Scope"))
		updateSlots(if alive then root else nil, growth)

		-- The shop is what matters while it is open, so the button says so.
		if not OpenMenu.IsAvailable("Buy") then
			menuLabel.Text = "MENU"
		else
			menuLabel.Text = "BUY"
		end
		if MatchState.Phase() ~= "Warmup" then
			menuLabel.Text ..= `\n{player:GetAttribute("Credits") or 0}`
		end

		use.Text = if alive then useText(humanoid :: Humanoid, root :: BasePart) else ""
		use.Visible = use.Text ~= ""
		use.BackgroundTransparency = if isPressed(use) then PRESSED_TRANSPARENCY else 0.35
	end)
end

return TouchControls
