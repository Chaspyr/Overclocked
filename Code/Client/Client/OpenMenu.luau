--!strict
-- Which menu is open, and the row of buttons above it to go to another one. All menus use the same place on the screen,
-- so there is one at most. A controller chooses with the engine's own selection.
-- The scoreboard can also be shown for as long as a key is held. Then nothing else changes and the player keeps playing.

local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Controls = require(script.Parent:WaitForChild("Controls"))
local Device = require(script.Parent:WaitForChild("Device"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local Style = require(script.Parent:WaitForChild("Style"))

export type Name = "Agent" | "Buy" | "Score" | "Settings"

-- In display order. The first one that is available opens with the button for all menus. That is the scoreboard for most
-- of a round.
local ORDER: { Name } = { "Buy", "Agent", "Score", "Settings" }
local TAB_WIDTH = 92
local TAB_GAP = 4
-- Above everything of the game, so a controller doesn't also shoot, jump or switch weapons while a menu is open.
local CONTEXT_PRIORITY = 2000
local BLOCKED_KEYS = {
	Enum.KeyCode.ButtonA,
	Enum.KeyCode.ButtonX,
	Enum.KeyCode.ButtonY,
	Enum.KeyCode.ButtonL2,
	Enum.KeyCode.ButtonR2,
	Enum.KeyCode.ButtonL3,
	Enum.KeyCode.DPadUp,
	Enum.KeyCode.DPadDown,
	Enum.KeyCode.DPadLeft,
	Enum.KeyCode.DPadRight,
}

local OpenMenu = {}

local current: Name? = nil
local peeking = false
local available: { [Name]: boolean } = {}
local panels: { [Name]: GuiObject } = {}

-- To another menu, or to none, because the player chose that. Only then there is a sound: not when a menu opens or
-- closes by itself, and not when the scoreboard is shown for a moment, which players also do in a fight.
local function go(name: Name?)
	if name ~= current then
		Sounds.Play(if current == nil then "MenuOpen" elseif name == nil then "MenuClose" else "MenuChoose")
		current = name
	end
end

function OpenMenu.Is(name: Name): boolean
	return current == name or (peeking and name == "Score")
end

function OpenMenu.Any(): boolean
	return current ~= nil or peeking
end

-- Opens a menu, or closes it if it is open.
function OpenMenu.Toggle(name: Name)
	peeking = false
	go(if current == name or not available[name] then nil else name)
end

-- Opens a menu without the player asking for it.
function OpenMenu.Open(name: Name)
	peeking = false
	current = name
end

function OpenMenu.Close(name: Name)
	if current == name then
		current = nil
	end
end

-- Shows the scoreboard without opening it.
function OpenMenu.Peek(on: boolean)
	peeking = on and current == nil
end

function OpenMenu.IsPeeking(): boolean
	return peeking
end

-- A menu that isn't available closes, and its button is gone.
function OpenMenu.SetAvailable(name: Name, value: boolean)
	available[name] = value
	if current == name and not value then
		current = nil
	end
end

function OpenMenu.IsAvailable(name: Name): boolean
	return available[name] == true
end

-- Opens the menu that is most useful now, or closes the open one.
local function toggleAny()
	peeking = false
	if current then
		go(nil)
		return
	end
	for _, name in ORDER do
		if available[name] then
			go(name)
			return
		end
	end
end

-- To the next or previous menu.
local function step(direction: number)
	local index = table.find(ORDER, current :: Name)
	if index == nil then
		return
	end
	for _ = 1, #ORDER do
		index = (index - 1 + direction) % #ORDER + 1
		if available[ORDER[index]] then
			go(ORDER[index])
			return
		end
	end
end

-- Lets an input action of the GameplayContext open and close the menu in `panel`.
function OpenMenu.Bind(name: Name, actionName: string, panel: GuiObject)
	panels[name] = panel
	-- The stick and D-pad of a controller stay inside the menu.
	panel.SelectionGroup = true
	panel.SelectionBehaviorUp = Enum.SelectionBehavior.Stop
	panel.SelectionBehaviorDown = Enum.SelectionBehavior.Stop
	panel.SelectionBehaviorLeft = Enum.SelectionBehavior.Stop
	panel.SelectionBehaviorRight = Enum.SelectionBehavior.Stop
	local action = Players.LocalPlayer:WaitForChild("GameplayContext"):WaitForChild(actionName) :: InputAction
	action.Pressed:Connect(function()
		OpenMenu.Toggle(name)
	end)
end

-- The text at the bottom of a menu. Touch has a button to close it.
function OpenMenu.CloseHint(actionName: string): string
	if Device.Kind() == "Gamepad" then
		local previous = Controls.KeyName(Enum.KeyCode.ButtonL1)
		local next = Controls.KeyName(Enum.KeyCode.ButtonR1)
		local close = Controls.KeyName(Enum.KeyCode.ButtonB)
		return `{previous} and {next} for the other menus  ·  {close} to close`
	end
	return Controls.Hint("Press %s to close", actionName, "")
end

-- Lies behind the open menu and takes every click that misses a button, which would otherwise fire our weapon.
local function createShield(): ScreenGui
	local gui = Instance.new("ScreenGui")
	gui.Name = "MenuShield"
	gui.DisplayOrder = -1
	gui.ScreenInsets = Enum.ScreenInsets.None
	gui.ResetOnSpawn = false
	gui.Enabled = false
	local shield = Instance.new("Frame")
	shield.Active = true
	shield.BackgroundTransparency = 1
	shield.Size = UDim2.fromScale(1, 1)
	shield.Parent = gui
	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
	return gui
end

local function createTabs()
	local gui, screen = Style.Screen("MenuTabs")
	gui.DisplayOrder = Style.MenuDisplayOrder
	gui.Enabled = false
	local width = (#ORDER + 1) * (TAB_WIDTH + TAB_GAP) - TAB_GAP
	local row = Instance.new("Frame")
	row.BackgroundTransparency = 1
	row.Size = UDim2.fromOffset(width, Style.TabHeight)
	row.Parent = screen
	local layout = Instance.new("UIListLayout")
	layout.FillDirection = Enum.FillDirection.Horizontal
	layout.HorizontalAlignment = Enum.HorizontalAlignment.Center
	layout.SortOrder = Enum.SortOrder.LayoutOrder
	layout.Padding = UDim.new(0, TAB_GAP)
	layout.Parent = row
	Device.Watch(function()
		row.Position = Style.TabsPosition(width)
	end)

	local function add(text: string, callback: () -> ()): TextButton
		local button = Style.Button(row, 0, 0, TAB_WIDTH, Style.TabHeight)
		button.Name = text
		button.Font = Style.Font
		button.Text = text
		button.TextColor3 = Style.White
		button.TextSize = 14
		button.LayoutOrder = #row:GetChildren()
		-- A controller has its own buttons for this.
		button.Selectable = false
		button.Activated:Connect(callback)
		return button
	end
	local tabs: { [Name]: TextButton } = {}
	for _, name in ORDER do
		tabs[name] = add(string.upper(name), function()
			go(name)
		end)
	end
	add("CLOSE", function()
		go(nil)
	end)
	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
	return gui, tabs
end

-- While a menu is open, a controller only controls the menu. Also returns what keeps the player from walking.
local function createContext(): (InputContext, InputAction)
	local context = Instance.new("InputContext")
	context.Name = "MenuContext"
	context.Priority = CONTEXT_PRIORITY
	context.Sink = true
	context.Enabled = false
	local function add(name: string, kind: Enum.InputActionType, keys: { Enum.KeyCode }): InputAction
		local action = Instance.new("InputAction")
		action.Name = name
		action.Type = kind
		for _, key in keys do
			local binding = Instance.new("InputBinding")
			binding.KeyCode = key
			binding.Parent = action
		end
		action.Parent = context
		return action
	end
	add("Close", Enum.InputActionType.Bool, { Enum.KeyCode.ButtonB }).Pressed:Connect(function()
		go(nil)
	end)
	add("Previous", Enum.InputActionType.Bool, { Enum.KeyCode.ButtonL1 }).Pressed:Connect(function()
		step(-1)
	end)
	add("Next", Enum.InputActionType.Bool, { Enum.KeyCode.ButtonR1 }).Pressed:Connect(function()
		step(1)
	end)
	add("Blocked", Enum.InputActionType.Bool, BLOCKED_KEYS)
	local blockedStick = add("BlockedStick", Enum.InputActionType.Direction2D, { Enum.KeyCode.Thumbstick1 })
	-- Not under the player, see Controls.Start.
	context.Parent = ReplicatedStorage
	return context, blockedStick
end

local function updateSelection()
	local selected = GuiService.SelectedObject
	local panel = if current then panels[current] else nil
	if panel == nil then
		for _, other in panels do
			if selected and selected:IsDescendantOf(other) then
				GuiService.SelectedObject = nil
			end
		end
	elseif Device.Kind() == "Gamepad" and (selected == nil or not selected:IsDescendantOf(panel)) then
		GuiService:Select(panel)
	end
end

function OpenMenu.Start()
	-- Otherwise the button for our menus also starts the engine's own selection.
	GuiService.AutoSelectGuiEnabled = false
	local shield = createShield()
	local tabsGui, tabs = createTabs()
	local context, blockedStick = createContext()
	local menuAction = Players.LocalPlayer:WaitForChild("GameplayContext"):WaitForChild("MenuAction") :: InputAction
	menuAction.Pressed:Connect(toggleAny)

	local wasOpen = false
	RunService.RenderStepped:Connect(function()
		local open = current ~= nil
		shield.Enabled = open
		tabsGui.Enabled = open
		context.Enabled = open
		-- The scoreboard has nothing to choose, so the player can keep walking.
		blockedStick.Enabled = current ~= "Score"
		if open ~= wasOpen then
			wasOpen = open
			-- The stick and the jump button would lie on top of the menu.
			GuiService.TouchControlsEnabled = not open
		end
		for name, tab in tabs do
			tab.Visible = available[name] == true
			tab.TextColor3 = if name == current then Style.White else Style.Grey
		end
		updateSelection()
	end)
end

return OpenMenu
