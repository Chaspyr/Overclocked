--!strict
-- What controllers and touch need on top of the input actions of the simulation: crouch and silent walk that switch on
-- and off, one button to switch weapons, and the names of the buttons for texts on screen.
-- The keyboard keeps holding its keys. The simulation can't tell the difference.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local Loadout = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Combat"):WaitForChild("Loadout"))
local Device = require(script.Parent:WaitForChild("Device"))

export type Toggle = "Crouch" | "Walk" | "Scope"

-- Long enough for the simulation to see it.
local PRESS_TIME = 0.1
local TOGGLE_ACTIONS: { [Toggle]: string } = { Crouch = "CrouchAction", Walk = "WalkAction", Scope = "ScopeAction" }
-- Controllers hold their own button for the scope.
local TOGGLE_KEYS: { [Toggle]: Enum.KeyCode } = { Crouch = Enum.KeyCode.ButtonB, Walk = Enum.KeyCode.ButtonL3 }
local SWITCH_KEY = Enum.KeyCode.ButtonY

local XBOX_NAMES = { L1 = "LB", R1 = "RB", L2 = "LT", R2 = "RT", L3 = "LS", R3 = "RS", Select = "View" }
local DPAD_NAMES = { DPadUp = "Up", DPadDown = "Down", DPadLeft = "Left", DPadRight = "Right" }
-- Roblox has no text for these.
local OTHER_NAMES = { MouseLeftButton = "Left click", MouseRightButton = "Right click", Tab = "Tab" }

local Controls = {}

local toggles: { [Toggle]: boolean } = { Crouch = false, Walk = false, Scope = false }
local walked = false
local bindings: { [string]: InputBinding } = {}

local function gameplayAction(name: string): InputAction
	return Players.LocalPlayer:WaitForChild("GameplayContext"):WaitForChild(name) :: InputAction
end

-- Holds or releases an action of the simulation from here.
local function set(actionName: string, value: boolean)
	local binding = bindings[actionName]
	if binding == nil then
		binding = Instance.new("InputBinding")
		binding.Name = "ControlsBinding"
		binding.Type = Enum.InputBindingType.Scriptable
		binding.Parent = gameplayAction(actionName)
		bindings[actionName] = binding
	end
	binding:Fire(value)
end

function Controls.Press(actionName: string)
	set(actionName, true)
	task.delay(PRESS_TIME, set, actionName, false)
end

-- Lets a button on the screen work like a key.
function Controls.Attach(actionName: string, button: GuiButton)
	local binding = Instance.new("InputBinding")
	binding.UIButton = button
	binding.Parent = gameplayAction(actionName)
end

function Controls.IsOn(toggle: Toggle): boolean
	return toggles[toggle]
end

function Controls.Switch(toggle: Toggle, on: boolean?)
	local value = if on == nil then not toggles[toggle] else on
	if toggles[toggle] ~= value then
		toggles[toggle] = value
		walked = false
		set(TOGGLE_ACTIONS[toggle], value)
	end
end

-- The name of a key or button, short enough for a small box.
function Controls.KeyName(key: Enum.KeyCode): string
	local short = DPAD_NAMES[key.Name] or OTHER_NAMES[key.Name]
	if short then
		return short
	end
	-- Follows the keyboard layout, and the brand of the controller, such as "ButtonCross".
	local name = string.gsub(UserInputService:GetStringForKeyCode(key), "^Button", "")
	local isPlayStation = UserInputService:GetStringForKeyCode(Enum.KeyCode.ButtonA) == "ButtonCross"
	return if isPlayStation then name else XBOX_NAMES[name] or name
end

local function isGamepadKey(key: Enum.KeyCode): boolean
	return string.match(key.Name, "^Button") ~= nil or string.match(key.Name, "^DPad") ~= nil
end

-- The key or button for an action. Empty on touch, where the button itself is on screen.
function Controls.Name(actionName: string): string
	local kind = Device.Kind()
	if kind == "Touch" then
		return ""
	elseif kind == "Gamepad" and string.match(actionName, "MenuAction$") then
		-- A controller has one button for all menus.
		actionName = "MenuAction"
	end
	for _, binding in gameplayAction(actionName):GetChildren() do
		local key = (binding :: InputBinding).KeyCode
		if key ~= Enum.KeyCode.None and isGamepadKey(key) == (kind == "Gamepad") then
			return Controls.KeyName(key)
		end
	end
	return ""
end

-- The button that switches between the two guns. Only controllers have one.
function Controls.SwitchName(): string
	return if Device.Kind() == "Gamepad" then Controls.KeyName(SWITCH_KEY) else ""
end

-- A text for this device. "%s" in `text` becomes the key or button. `touchText` is the whole text on touch.
function Controls.Hint(text: string, actionName: string, touchText: string): string
	if Device.Kind() == "Touch" then
		return touchText
	end
	local name = Controls.Name(actionName)
	-- "Hold Down" would not be clear in a sentence.
	local isDirection = Device.Kind() == "Gamepad" and table.find({ "Up", "Down", "Left", "Right" }, name) ~= nil
	return string.format(text, if isDirection then `D-pad {string.lower(name)}` else name)
end

local function livingRoot(): BasePart?
	local character = Players.LocalPlayer.Character
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	return if root and (root:GetAttribute("Health") or 0) > 0 then root else nil
end

local function switchWeapon()
	local root = livingRoot()
	if root == nil then
		return
	end
	local held = Loadout.HeldSlot(root)
	local toSidearm = held == Loadout.Slots.Primary or Loadout.InSlot(root, Loadout.Slots.Primary) == nil
	-- With an ability in hand, this brings back the weapon behind it.
	if Loadout.Ability(root) then
		toSidearm = held == Loadout.Slots.Sidearm
	end
	Controls.Press(if toSidearm then "SidearmAction" else "PrimaryAction")
end

local function resetToggles()
	local root = livingRoot()
	if root == nil then
		for toggle in toggles do
			Controls.Switch(toggle, false)
		end
		return
	end
	if toggles.Scope and (Loadout.Held(root).Scope == nil or Loadout.Ability(root)) then
		Controls.Switch("Scope", false)
	end
	if toggles.Walk then
		local humanoid = (root.Parent :: Instance):FindFirstChildOfClass("Humanoid")
		local moving = humanoid ~= nil and humanoid.MoveDirection.Magnitude > 0.05
		if walked and not moving then
			Controls.Switch("Walk", false)
		end
		walked = moving
	end
end

function Controls.Start()
	-- Only here on the client: the simulation gets the result through its own actions.
	-- Never under the player: while a button of a context that only the client has is held there, the server receives no
	-- input of the player at all.
	local context = Instance.new("InputContext")
	context.Name = "DeviceContext"
	context.Priority = (gameplayAction("CrouchAction").Parent :: InputContext).Priority
	local function onPressed(name: string, key: Enum.KeyCode, callback: () -> ())
		local action = Instance.new("InputAction")
		action.Name = name
		local binding = Instance.new("InputBinding")
		binding.KeyCode = key
		binding.Parent = action
		action.Pressed:Connect(callback)
		action.Parent = context
	end
	for toggle, key in TOGGLE_KEYS do
		onPressed(toggle .. "Toggle", key, function()
			Controls.Switch(toggle)
		end)
	end
	onPressed("SwitchWeapon", SWITCH_KEY, switchWeapon)
	context.Parent = ReplicatedStorage
	RunService.RenderStepped:Connect(resetToggles)
end

return Controls
