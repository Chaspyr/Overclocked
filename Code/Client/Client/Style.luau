--!strict
-- The look the whole interface shares: flat Ink panels with two cut corners, as described in Docs/art-direction.md.
-- Menus are almost solid. Everything on screen while playing is small and see-through, so it hardly blocks the view.
-- Sizes are in pixels, because the cut is worked out from them. Style.Screen makes them larger where that is needed.

local GuiService = game:GetService("GuiService")
local Workspace = game:GetService("Workspace")

local Device = require(script.Parent:WaitForChild("Device"))

local Style = {}

Style.Ink = Color3.fromHex("262B40")
Style.Graphite = Color3.fromHex("3B4152")
Style.White = Color3.new(1, 1, 1)
-- Less important text. Light enough to read on Graphite.
Style.Grey = Color3.fromHex("A6ADB5")
-- Something is ready, such as an Overclock. Also the orbs, which give a point for it.
Style.Green = Color3.fromRGB(120, 255, 170)
-- For parts that glow, because the glow makes a color much lighter. It then looks the same as Green.
Style.GlowingGreen = Color3.fromHex("5AA075")
-- Only for the bomb.
Style.Orange = Color3.fromRGB(255, 150, 80)
-- Where an ability will land, and the ability in hand. Decided by the project owner.
Style.Projection = Color3.fromHex("00FFFF")

Style.Font = Enum.Font.GothamBold
Style.HeadingFont = Enum.Font.FredokaOne

-- Set this on the ScreenGui of a menu, so the crosshair and messages stay behind it.
Style.MenuDisplayOrder = 1

-- A solid black edge around the letters. It keeps text readable on any background, with hardly any panel behind it.
Style.HudStroke = 0
-- Less important text while playing. The black edge makes small letters darker, so this is lighter than Grey.
Style.HudGrey = Color3.fromHex("C3C9CF")

-- Of the buttons above a menu, which lead to the other menus.
Style.TabHeight = 44
Style.AbilityBarHeight = 34
-- Where the text about planting and capturing is on touch, as a part of the height. The button is below it.
Style.TouchUseHeight = 0.55

-- Buttons in a menu that can't be used now are see-through, so they don't depend on a text color.
Style.InactiveTransparency = 0.6

local MENU_TOP = 224
-- With less height than this, a menu moves up to below the buttons of Roblox.
local LOW_SCREEN = 636
local LOW_MENU_TOP = 58
local MENU_EDGE = 8
local MENU_CUT = 20
local MENU_TRANSPARENCY = 0.08
local HUD_TRANSPARENCY = 0.7
local BUTTON_CUT = 10
local BORDER_THICKNESS = 2
-- Half the width of the step from invisible to visible, as a part of the whole gradient.
local EDGE = 0.0005

-- A screen for a part of the interface. Put everything in the frame, which keeps it readable and away from the edges on
-- every device.
function Style.Screen(name: string): (ScreenGui, Frame)
	local gui = Instance.new("ScreenGui")
	gui.Name = name
	gui.IgnoreGuiInset = true
	gui.ResetOnSpawn = false
	local scale = Instance.new("UIScale")
	scale.Parent = gui
	local screen = Instance.new("Frame")
	screen.Name = "Screen"
	screen.AnchorPoint = Vector2.new(0.5, 0.5)
	screen.Position = UDim2.fromScale(0.5, 0.5)
	screen.BackgroundTransparency = 1
	screen.Parent = gui
	Device.Watch(function()
		scale.Scale = Device.Scale()
		local used = 1 - 2 * Device.Margin()
		screen.Size = UDim2.fromScale(used, used)
	end)
	return gui, screen
end

-- The size of the frame of Style.Screen, in the pixels used inside it.
local function screenSize(): Vector2
	return Workspace.CurrentCamera.ViewportSize * (1 - 2 * Device.Margin()) / Device.Scale()
end

-- Where a point of the camera's viewport is inside the frame of Style.Screen.
function Style.FromViewport(point: Vector2): UDim2
	local inside = (point - Workspace.CurrentCamera.ViewportSize * Device.Margin()) / Device.Scale()
	return UDim2.fromOffset(inside.X, inside.Y)
end

-- There, an open menu covers the score and the round messages.
function Style.IsLowScreen(): boolean
	return screenSize().Y < LOW_SCREEN
end

-- The ability bar at the bottom. On touch its boxes are buttons, so they are larger.
function Style.AbilityBarScale(): number
	if Device.Kind() ~= "Touch" then
		return 1
	end
	return if Style.IsLowScreen() then 1.2 else 1.4
end

function Style.AbilityBarBottom(): number
	return if Device.Kind() == "Touch" then 6 else 14
end

-- For texts above the ability bar, counted from the bottom. Their anchor is at the bottom.
function Style.AboveAbilities(line: number): UDim2
	local top = Style.AbilityBarBottom() + Style.AbilityBarHeight * Style.AbilityBarScale() + 3
	-- On touch, the first line is the health in larger letters.
	if Device.Kind() == "Touch" and line > 0 then
		top += 6
	end
	return UDim2.new(0.5, 0, 1, -top - line * 18)
end

-- Where the buttons above a menu go.
function Style.TabsPosition(width: number): UDim2
	local centered = (screenSize().X - width) / 2
	if not Style.IsLowScreen() then
		return UDim2.fromOffset(centered, MENU_TOP - Style.TabHeight - 6)
	end
	-- Next to the buttons of Roblox.
	local free = (GuiService.TopbarInset.Min.X + MENU_EDGE) / Device.Scale()
	return UDim2.fromOffset(math.max(centered, free), MENU_EDGE)
end

-- Makes the top left and bottom right corners invisible, with a gradient that runs diagonally across.
function Style.Cut(gui: GuiObject, cut: number)
	local width, height = gui.Size.X.Offset, gui.Size.Y.Offset
	local at = cut / (width + height)
	local point = NumberSequenceKeypoint.new
	-- Call this again after changing the size.
	local gradient = gui:FindFirstChildOfClass("UIGradient") or Instance.new("UIGradient")
	gradient.Rotation = 45
	-- By default a diagonal gradient is only as long as the shortest side needs. This makes it reach both corners.
	gradient.Scale = (width + height) / (2 * math.min(width, height))
	gradient.Transparency = NumberSequence.new({
		point(0, 1),
		point(at - EDGE, 1),
		point(at + EDGE, 0),
		point(1 - at - EDGE, 0),
		point(1 - at + EDGE, 1),
		point(1, 1),
	})
	gradient.Parent = gui
end

local function createPanel(parent: Instance?, width: number, height: number, cut: number, transparency: number): Frame
	local frame = Instance.new("Frame")
	frame.Size = UDim2.fromOffset(width, height)
	frame.BackgroundColor3 = Style.Ink
	frame.BackgroundTransparency = transparency
	frame.BorderSizePixel = 0
	Style.Cut(frame, cut)
	frame.Parent = parent
	return frame
end

-- Text on screen while playing. White and empty at first.
function Style.HudLabel(parent: Instance?, size: number): TextLabel
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Font = Style.Font
	label.Text = ""
	label.TextColor3 = Style.White
	label.TextStrokeTransparency = Style.HudStroke
	label.TextSize = size
	label.Parent = parent
	return label
end

-- The background of something that is on screen while playing.
function Style.HudPanel(parent: Instance?, width: number, height: number, cut: number): Frame
	return createPanel(parent, width, height, cut, HUD_TRANSPARENCY)
end

-- The background of a menu. All menus use the same place, below the round messages of MatchHud. They shrink to fit.
-- `footer` is the height at the bottom for the text about closing it, which touch doesn't need.
function Style.Menu(parent: Instance, width: number, height: number, footer: number): Frame
	local frame = createPanel(parent, width, height, MENU_CUT, MENU_TRANSPARENCY)
	frame.AnchorPoint = Vector2.new(0.5, 0)
	local scale = Instance.new("UIScale")
	scale.Parent = frame
	Device.Watch(function()
		local top = if Style.IsLowScreen() then LOW_MENU_TOP else MENU_TOP
		local free = screenSize() - Vector2.new(2 * MENU_EDGE, top + MENU_EDGE)
		local used = if Device.Kind() == "Touch" then height - footer else height
		frame.Size = UDim2.fromOffset(width, used)
		Style.Cut(frame, MENU_CUT)
		scale.Scale = math.min(1, free.X / width, free.Y / used)
		frame.Position = UDim2.new(0.5, 0, 0, top)
	end)
	return frame
end

-- An invisible button over a part of the interface, so it can be tapped.
function Style.Overlay(parent: Instance): TextButton
	local button = Instance.new("TextButton")
	button.BackgroundTransparency = 1
	button.Selectable = false
	button.Size = UDim2.fromScale(1, 1)
	button.Text = ""
	button.Parent = parent
	return button
end

function Style.Button(parent: Instance, x: number, y: number, width: number, height: number): TextButton
	local button = Instance.new("TextButton")
	button.Position = UDim2.fromOffset(x, y)
	button.Size = UDim2.fromOffset(width, height)
	button.BackgroundColor3 = Style.Graphite
	button.BorderSizePixel = 0
	button.Text = ""
	-- A visible modal button frees the mouse, which is otherwise locked in first person.
	button.Modal = true
	Style.Cut(button, BUTTON_CUT)
	button.Parent = parent
	return button
end

-- A row in a menu that can't be pressed. It looks the same as a button.
function Style.Card(parent: Instance, x: number, y: number, width: number, height: number): Frame
	local card = Instance.new("Frame")
	card.Position = UDim2.fromOffset(x, y)
	card.Size = UDim2.fromOffset(width, height)
	card.BackgroundColor3 = Style.Graphite
	card.BorderSizePixel = 0
	Style.Cut(card, BUTTON_CUT)
	card.Parent = parent
	return card
end

-- A white line around a button, for the current choice, or around our own row. It doesn't depend on a color.
-- `cut` is that of the corners, if it isn't a button or a card.
function Style.ChosenBorder(gui: GuiObject, cut: number?): Path2D
	local corner = cut or BUTTON_CUT
	local point = Path2DControlPoint.new
	local border = Instance.new("Path2D")
	border.Closed = true
	border.Color3 = Style.White
	border.Thickness = BORDER_THICKNESS
	border.Visible = false
	border:SetControlPoints({
		point(UDim2.new(0, corner, 0, 0)),
		point(UDim2.new(1, 0, 0, 0)),
		point(UDim2.new(1, 0, 1, -corner)),
		point(UDim2.new(1, -corner, 1, 0)),
		point(UDim2.new(0, 0, 1, 0)),
		point(UDim2.new(0, 0, 0, corner)),
	})
	border.Parent = gui
	return border
end

return Style
