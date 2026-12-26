--!strict
-- The settings menu. It shows a row for every setting in SettingsConfig, and can be opened at any time.

local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local SettingsConfig =
	require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"):WaitForChild("SettingsConfig"))
local OpenMenu = require(script.Parent:WaitForChild("OpenMenu"))
local Settings = require(script.Parent:WaitForChild("Settings"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local Style = require(script.Parent:WaitForChild("Style"))

local WHITE = Style.White
local GREY = Style.Grey

local WIDTH = 680
local PADDING = 16
local ROWS_TOP = 58
local ROW_HEIGHT = 72
local OPTION_WIDTH = 120
local OPTION_HEIGHT = 44
local OPTION_GAP = 8
local SWATCH = 16
local SLIDER_WIDTH = 2 * OPTION_WIDTH + OPTION_GAP
local SLIDER_VALUE = 52 -- room for the number next to the line
local LINE_HEIGHT = 4
local KNOB = 16
-- Holding left or right on a controller, in seconds.
local FIRST_REPEAT = 0.35
local NEXT_REPEAT = 0.07
local STICK_PRESSED = 0.6
local FOOTER = 36

local SettingsMenu = {}

local function text(parent: Instance, x: number, y: number, width: number, size: number, color: Color3): TextLabel
	local label = Instance.new("TextLabel")
	label.Position = UDim2.fromOffset(x, y)
	label.Size = UDim2.fromOffset(width, size + 6)
	label.BackgroundTransparency = 1
	label.Font = Style.Font
	label.TextColor3 = color
	label.TextSize = size
	label.TextXAlignment = Enum.TextXAlignment.Left
	label.Parent = parent
	return label
end

local function addOption(panel: Frame, setting: SettingsConfig.Setting, option: SettingsConfig.Option, x: number, y: number)
	local button = Style.Button(panel, x, y, OPTION_WIDTH, OPTION_HEIGHT)
	button.Name = `{setting.Id}_{option.Id}`
	local border = Style.ChosenBorder(button)

	local textX = 12
	if option.Color then
		local swatch = Instance.new("Frame")
		swatch.AnchorPoint = Vector2.new(0, 0.5)
		swatch.Position = UDim2.new(0, 12, 0.5, 0)
		swatch.Size = UDim2.fromOffset(SWATCH, SWATCH)
		swatch.BackgroundColor3 = option.Color
		swatch.BorderSizePixel = 0
		swatch.Parent = button
		textX += SWATCH + 8
	end
	local name = text(button, textX, 11, OPTION_WIDTH - textX, 16, WHITE)
	name.Text = option.Name

	button.Activated:Connect(function()
		Settings.Set(setting.Id, option.Id)
		Sounds.Play("MenuChoose")
	end)
	return function()
		local chosen = Settings.Get(setting.Id) == option.Id
		border.Visible = chosen
		name.TextColor3 = if chosen then WHITE else GREY
	end
end

local function bar(parent: Instance, height: number, color: Color3): Frame
	local frame = Instance.new("Frame")
	frame.AnchorPoint = Vector2.new(0, 0.5)
	frame.Position = UDim2.fromScale(0, 0.5)
	frame.Size = UDim2.new(1, 0, 0, height)
	frame.BackgroundColor3 = color
	frame.BorderSizePixel = 0
	frame.Parent = parent
	return frame
end

-- Which way the D-pad or the left stick of a controller is held: -1, 0 or 1.
local held = 0
local function followController()
	local dpad: { [Enum.KeyCode]: number } = { [Enum.KeyCode.DPadLeft] = -1, [Enum.KeyCode.DPadRight] = 1 }
	UserInputService.InputBegan:Connect(function(input)
		held = dpad[input.KeyCode] or held
	end)
	UserInputService.InputEnded:Connect(function(input)
		if dpad[input.KeyCode] == held then
			held = 0
		end
	end)
	UserInputService.InputChanged:Connect(function(input)
		if input.KeyCode == Enum.KeyCode.Thumbstick1 then
			local x = input.Position.X
			held = if math.abs(x) > STICK_PRESSED then math.sign(x) else 0
		end
	end)
end

-- Click or drag anywhere on the button, or select it with a controller and go left or right.
local function addSlider(panel: Frame, setting: SettingsConfig.Setting, x: number, y: number)
	local button = Style.Button(panel, x, y, SLIDER_WIDTH, OPTION_HEIGHT)
	button.Name = setting.Id
	button.NextSelectionLeft = button
	button.NextSelectionRight = button
	local value = text(button, SLIDER_WIDTH - SLIDER_VALUE, 11, SLIDER_VALUE - 12, 16, WHITE)
	value.TextXAlignment = Enum.TextXAlignment.Right
	local line = bar(button, LINE_HEIGHT, GREY)
	line.Position = UDim2.new(0, 16, 0.5, 0)
	line.Size = UDim2.fromOffset(SLIDER_WIDTH - SLIDER_VALUE - 28, LINE_HEIGHT)
	local filled = bar(line, LINE_HEIGHT, WHITE)
	local knob = bar(line, KNOB, WHITE)
	knob.AnchorPoint = Vector2.new(0.5, 0.5)
	knob.Size = UDim2.fromOffset(LINE_HEIGHT * 2, KNOB)

	local step = SettingsConfig.SliderStep
	local function set(new: number)
		Settings.Set(setting.Id, string.format("%d", math.clamp(math.round(new / step) * step, 0, 100)))
	end
	-- So you hear what you chose.
	local function playExample()
		if setting.Id == "Volume" then
			Sounds.Play("OverclockReady")
		end
	end

	local drag: InputObject? = nil
	local function moveTo(screenX: number)
		set((screenX - line.AbsolutePosition.X) / line.AbsoluteSize.X * 100)
	end
	button.InputBegan:Connect(function(input)
		if input.UserInputType == Enum.UserInputType.MouseButton1 or input.UserInputType == Enum.UserInputType.Touch then
			drag = input
			moveTo(input.Position.X)
		end
	end)
	UserInputService.InputChanged:Connect(function(input)
		local mouse = input.UserInputType == Enum.UserInputType.MouseMovement
		if drag and (input == drag or (mouse and drag.UserInputType == Enum.UserInputType.MouseButton1)) then
			moveTo(input.Position.X)
		end
	end)
	UserInputService.InputEnded:Connect(function(input)
		if drag and input.UserInputType == drag.UserInputType then
			drag = nil
			playExample()
		end
	end)

	local nextStepAt = 0
	local stepping = false
	return function()
		local direction = if GuiService.SelectedObject == button then held else 0
		if direction == 0 then
			if stepping then
				playExample()
			end
			stepping = false
		elseif not stepping or os.clock() >= nextStepAt then
			nextStepAt = os.clock() + if stepping then NEXT_REPEAT else FIRST_REPEAT
			stepping = true
			set((tonumber(Settings.Get(setting.Id)) or 0) + direction * step)
		end

		local chosen = tonumber(Settings.Get(setting.Id)) or 0
		value.Text = `{chosen}%`
		filled.Size = UDim2.new(chosen / 100, 0, 0, LINE_HEIGHT)
		knob.Position = UDim2.fromScale(chosen / 100, 0.5)
	end
end

function SettingsMenu.Start()
	followController()
	local gui, screen = Style.Screen("SettingsMenu")
	gui.DisplayOrder = Style.MenuDisplayOrder
	gui.Enabled = false

	local panel = Style.Menu(screen, WIDTH, ROWS_TOP + #SettingsConfig.List * ROW_HEIGHT + FOOTER, FOOTER)
	local title = text(panel, PADDING + 4, 12, 300, 26, WHITE)
	title.Font = Style.HeadingFont
	title.Text = "SETTINGS"
	local hint = text(panel, PADDING, ROWS_TOP + #SettingsConfig.List * ROW_HEIGHT + 8, WIDTH - 2 * PADDING, 14, GREY)
	hint.TextXAlignment = Enum.TextXAlignment.Center

	local updates: { () -> () } = {}
	for row, setting in SettingsConfig.List do
		local y = ROWS_TOP + (row - 1) * ROW_HEIGHT
		local options = setting.Options
		local optionsWidth = if options then #options * (OPTION_WIDTH + OPTION_GAP) - OPTION_GAP else SLIDER_WIDTH
		local optionsX = WIDTH - PADDING - optionsWidth
		local textWidth = optionsX - 2 * PADDING
		text(panel, PADDING, y, textWidth, 16, WHITE).Text = setting.Name
		local detail = text(panel, PADDING, y + 24, textWidth, 13, GREY)
		detail.Size = UDim2.fromOffset(textWidth, 44)
		detail.Text = setting.Detail
		detail.TextWrapped = true
		detail.TextYAlignment = Enum.TextYAlignment.Top
		if options == nil then
			table.insert(updates, addSlider(panel, setting, optionsX, y + 4))
			continue
		end
		for index, option in options do
			local x = optionsX + (index - 1) * (OPTION_WIDTH + OPTION_GAP)
			table.insert(updates, addOption(panel, setting, option, x, y + 4))
		end
	end
	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")

	OpenMenu.Bind("Settings", "SettingsMenuAction", panel)
	OpenMenu.SetAvailable("Settings", true)
	RunService.RenderStepped:Connect(function()
		gui.Enabled = OpenMenu.Is("Settings")
		if gui.Enabled then
			hint.Text = OpenMenu.CloseHint("SettingsMenuAction")
			for _, update in updates do
				update()
			end
		end
	end)
end

return SettingsMenu
