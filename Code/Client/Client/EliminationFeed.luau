--!strict
-- The list at the top right of who eliminated whom, and with what. The server's Scores sends each one.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TextService = game:GetService("TextService")

local Device = require(script.Parent:WaitForChild("Device"))
local MatchHud = require(script.Parent:WaitForChild("MatchHud"))
local OpenMenu = require(script.Parent:WaitForChild("OpenMenu"))
local OtherPlayers = require(script.Parent:WaitForChild("OtherPlayers"))
local Settings = require(script.Parent:WaitForChild("Settings"))
local Style = require(script.Parent:WaitForChild("Style"))
local TouchControls = require(script.Parent:WaitForChild("TouchControls"))

local SHOW_TIME = 6
local MAX_ROWS, MAX_ROWS_LOW = 5, 3
local ROW_HEIGHT, ROW_GAP, ROW_CUT = 22, 3, 6
local PADDING, GAP = 9, 6
local TEXT_SIZE = 12
local NAME_WIDTH, NAME_WIDTH_TOUCH = 130, 84
local ICON_HEIGHT, ICON_MAX_WIDTH = 15, 44
local HEAD_SIZE = 11
local TRANSPARENCY, OWN_TRANSPARENCY = 0.55, 0.3
-- Below the number at the top right on PC, and below the score on touch, where there is no room next to it.
local TOP, TOUCH_TOP = 70, 56
-- On a narrow screen, the messages about the round would touch the list.
-- There, it also has to stay clear of the reload button.
local NARROW, NARROW_TOP, NARROW_RIGHT = 800, 112, 28
-- Seen from so far away, a weapon has no perspective.
local ICON_VIEW = 4

local EliminationFeed = {}

type Row = { Frame: Frame, Until: number }

local rows: { Row } = {}
local icons: { [string]: ViewportFrame } = {}

-- The weapon as a white shape seen from the side, pointing at who was eliminated. Made from the model in the game.
local function createIcon(weapon: string): ViewportFrame?
	if icons[weapon] then
		return icons[weapon]
	end
	local source = ReplicatedStorage:WaitForChild("WeaponModels"):FindFirstChild(weapon) :: Model?
	if source == nil then
		return nil
	end
	local place, size = source:GetBoundingBox()
	local width = math.min(ICON_MAX_WIDTH, ICON_HEIGHT * size.Z / size.Y)
	local height = width * size.Y / size.Z

	local view = Instance.new("ViewportFrame")
	view.AnchorPoint = Vector2.new(0, 0.5)
	view.BackgroundTransparency = 1
	view.Size = UDim2.fromOffset(width, height)
	view.Ambient = Color3.new(1, 1, 1)
	view.LightColor = Color3.new(0, 0, 0)
	for _, part in source:GetDescendants() do
		if part:IsA("MeshPart") then
			local copy = part:Clone()
			copy:ClearAllChildren()
			copy.Color = Style.White
			copy.Material = Enum.Material.SmoothPlastic
			copy.TextureID = ""
			copy.Parent = view
		end
	end
	local camera = Instance.new("Camera")
	camera.FieldOfView = ICON_VIEW
	local distance = size.Y / 2 / math.tan(math.rad(ICON_VIEW / 2))
	local middle = place.Position
	camera.CFrame = CFrame.lookAt(middle + place.RightVector * distance, middle, place.UpVector)
	camera.Parent = view
	view.CurrentCamera = camera
	icons[weapon] = view
	return view
end

-- A target: a ring with a dot, for a hit on the head.
local function createHead(): Frame
	local ring = Instance.new("Frame")
	ring.AnchorPoint = Vector2.new(0, 0.5)
	ring.BackgroundTransparency = 1
	ring.Size = UDim2.fromOffset(HEAD_SIZE, HEAD_SIZE)
	local stroke = Instance.new("UIStroke")
	stroke.Color = Style.White
	stroke.Thickness = 1.5
	stroke.Parent = ring
	local dot = Instance.new("Frame")
	dot.AnchorPoint = Vector2.new(0.5, 0.5)
	dot.BackgroundColor3 = Style.White
	dot.BorderSizePixel = 0
	dot.Position = UDim2.fromScale(0.5, 0.5)
	dot.Size = UDim2.fromOffset(4, 4)
	dot.Parent = ring
	for _, part in { ring, dot } do
		local corner = Instance.new("UICorner")
		corner.CornerRadius = UDim.new(1, 0)
		corner.Parent = part
	end
	return ring
end

local function nameColor(player: Player): Color3
	return if OtherPlayers.IsEnemy(player) then Settings.EnemyColors().Text else OtherPlayers.AllyTextColor
end

local function createRow(victim: Player, attacker: Player?, cause: string, head: boolean, assists: { Player }): Frame
	local own = Players.LocalPlayer
	local x = PADDING
	local contents: { GuiObject } = {}
	local function add(item: GuiObject, width: number)
		item.Position = UDim2.new(0, x, 0.5, 0)
		x += width + GAP
		table.insert(contents, item)
	end
	local function addText(text: string, color: Color3, maxWidth: number)
		local label = Style.HudLabel(nil, TEXT_SIZE)
		label.AnchorPoint = Vector2.new(0, 0.5)
		label.Text = text
		label.TextColor3 = color
		label.TextTruncate = Enum.TextTruncate.AtEnd
		local needed = TextService:GetTextSize(text, TEXT_SIZE, Style.Font, Vector2.new(math.huge, ROW_HEIGHT)).X + 1
		local width = math.min(maxWidth, math.ceil(needed))
		label.Size = UDim2.new(0, width, 1, 0)
		add(label, width)
	end
	local nameWidth = if Device.Kind() == "Touch" then NAME_WIDTH_TOUCH else NAME_WIDTH

	if attacker then
		addText(attacker.DisplayName, nameColor(attacker), nameWidth)
		if #assists > 0 then
			addText(`+{#assists}`, Style.HudGrey, nameWidth)
		end
		local icon = createIcon(cause)
		if icon then
			add(icon:Clone(), icon.Size.X.Offset)
		else
			addText(cause, Style.White, nameWidth)
		end
		if head then
			add(createHead(), HEAD_SIZE)
		end
	elseif cause == "Bomb" then
		addText("BOMB", Style.Orange, nameWidth)
	else
		addText("OUT", Style.HudGrey, nameWidth)
	end
	addText(victim.DisplayName, nameColor(victim), nameWidth)

	local row = Style.HudPanel(nil, x - GAP + PADDING, ROW_HEIGHT, ROW_CUT)
	row.Name = "Elimination"
	row.AnchorPoint = Vector2.new(1, 0)
	-- Ours are easier to find.
	local ours = victim == own or attacker == own or table.find(assists, own) ~= nil
	row.BackgroundTransparency = if ours then OWN_TRANSPARENCY else TRANSPARENCY
	Style.ChosenBorder(row, ROW_CUT).Visible = ours
	for _, item in contents do
		item.Parent = row
	end
	return row
end

function EliminationFeed.Start()
	local gui, screen = Style.Screen("EliminationFeed")
	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")

	local eliminated = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("Eliminated") :: RemoteEvent
	eliminated.OnClientEvent:Connect(
		function(victim: Player?, attacker: Player?, cause: string, head: boolean, assists: { Player })
			-- Someone who already left arrives as nil.
			if victim == nil or (attacker == nil and cause ~= "Bomb" and cause ~= "") then
				return
			end
			local frame = createRow(victim, attacker, cause, head, assists)
			frame.Parent = screen
			table.insert(rows, { Frame = frame, Until = os.clock() + SHOW_TIME })
		end
	)

	RunService.RenderStepped:Connect(function()
		local low = Style.IsLowScreen()
		-- There, a menu lies on top of it.
		gui.Enabled = not (low and OpenMenu.Any())
		local most = if low then MAX_ROWS_LOW else MAX_ROWS
		while rows[1] and (#rows > most or os.clock() > rows[1].Until) do
			table.remove(rows, 1).Frame:Destroy()
		end
		local touch = Device.Kind() == "Touch"
		local right = if touch then TouchControls.SlotsWidth + 8 else 24
		local top = if touch then TOUCH_TOP else TOP
		if touch and MatchHud.HasTitle and screen.AbsoluteSize.X < NARROW then
			top = NARROW_TOP
			right += NARROW_RIGHT
		end
		for index, row in rows do
			row.Frame.Position = UDim2.new(1, -right, 0, top + (index - 1) * (ROW_HEIGHT + ROW_GAP))
		end
	end)
end

return EliminationFeed
