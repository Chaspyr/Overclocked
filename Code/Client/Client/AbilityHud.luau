--!strict
-- The bar with our three abilities, and the menu to choose an agent. The server decides whether a choice is allowed.
-- Each agent can be in a team once, see AgentPicks.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Abilities = require(Shared:WaitForChild("Simulation"):WaitForChild("Abilities"))
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local Agents = require(Shared:WaitForChild("Config"):WaitForChild("Agents"))
local AgentPicks = require(Shared:WaitForChild("Match"):WaitForChild("AgentPicks"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Controls = require(script.Parent:WaitForChild("Controls"))
local Device = require(script.Parent:WaitForChild("Device"))
local OpenMenu = require(script.Parent:WaitForChild("OpenMenu"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local Style = require(script.Parent:WaitForChild("Style"))
local UseHud = require(script.Parent:WaitForChild("UseHud"))

local WHITE = Style.White
local GREY = Style.Grey
local GREEN = Style.Green
-- The same yellow as the glow others see.
local REDLINE_COLOR = Color3.fromHex("FFC21F")

local BOX_WIDTH = 84
local BOX_HEIGHT = Style.AbilityBarHeight
local BOX_CUT = 7
local BOX_GAP = 4
local CROSS_WIDTH = 3
-- So the texts behind it stay readable.
local CROSS_TRANSPARENCY = 0.55

local MENU_WIDTH = 740
local MENU_PADDING, MENU_GAP = 16, 8
local AGENTS_PER_ROW, AGENTS_TOP, AGENT_HEIGHT = 4, 50, 52
local CARD_HEIGHT = 108
-- To read that a teammate has our agent now.
local LOST_AGENT_TIME = 5

local AGENT_ORDER = AbilityConfig.AgentOrder
local SLOTS: { { Slot: Abilities.Slot, Action: string } } = {
	{ Slot = "Basic", Action = "BasicAction" },
	{ Slot = "Signature", Action = "SignatureAction" },
	{ Slot = "Overclock", Action = "OverclockAction" },
}

local AbilityHud = {}

local function text(parent: Instance, y: number, size: number, color: Color3): TextLabel
	local label = Instance.new("TextLabel")
	label.Position = UDim2.fromOffset(8, y)
	label.Size = UDim2.new(1, -16, 0, size + 4)
	label.BackgroundTransparency = 1
	label.Font = Style.Font
	label.Text = ""
	label.TextColor3 = color
	label.TextSize = size
	label.Parent = parent
	return label
end

-- The key and the name of an ability. On touch only the name.
local function label(action: string, name: string, separator: string): string
	local key = Controls.Name(action)
	return if key == "" then name else key .. separator .. name
end

-- From corner to corner of an ability box, for while a Packet Loss switches it off.
local function createCross(box: Frame): Frame
	local cross = Instance.new("Frame")
	cross.Name = "Cross"
	cross.BackgroundTransparency = 1
	cross.Size = UDim2.fromScale(1, 1)
	cross.Visible = false
	for _, side in { -1, 1 } do
		local line = Instance.new("Frame")
		line.AnchorPoint = Vector2.new(0.5, 0.5)
		line.BackgroundColor3 = WHITE
		line.BackgroundTransparency = CROSS_TRANSPARENCY
		line.BorderSizePixel = 0
		line.Position = UDim2.fromScale(0.5, 0.5)
		line.Size = UDim2.fromOffset(Vector2.new(BOX_WIDTH, BOX_HEIGHT).Magnitude - 2 * BOX_CUT, CROSS_WIDTH)
		line.Rotation = side * math.deg(math.atan2(BOX_HEIGHT, BOX_WIDTH))
		local edge = Instance.new("UIStroke")
		edge.Color = Color3.new(0, 0, 0)
		edge.Transparency = CROSS_TRANSPARENCY
		edge.Parent = line
		line.Parent = cross
	end
	cross.Parent = box
	return cross
end

local function createBar(screen: Frame)
	local bar = Instance.new("Frame")
	bar.Name = "Abilities"
	bar.AnchorPoint = Vector2.new(0.5, 1)
	bar.Size = UDim2.fromOffset(#SLOTS * BOX_WIDTH + (#SLOTS - 1) * BOX_GAP, BOX_HEIGHT)
	bar.BackgroundTransparency = 1
	bar.Parent = screen
	local scale = Instance.new("UIScale")
	scale.Parent = bar

	local boxes = {}
	for index, entry in SLOTS do
		local box = Style.HudPanel(bar, BOX_WIDTH, BOX_HEIGHT, BOX_CUT)
		box.Name = entry.Slot
		box.Position = UDim2.fromOffset((index - 1) * (BOX_WIDTH + BOX_GAP), 0)
		local name = text(box, 2, 12, WHITE)
		local status = text(box, 16, 11, Style.HudGrey)
		name.TextStrokeTransparency = Style.HudStroke
		status.TextStrokeTransparency = Style.HudStroke
		local button = Style.Overlay(box)
		Controls.Attach(entry.Action, button)
		local cross = createCross(box)
		table.insert(boxes, {
			Slot = entry.Slot,
			Action = entry.Action,
			Name = name,
			Status = status,
			Button = button,
			Cross = cross,
		})
	end
	Device.Watch(function()
		scale.Scale = Style.AbilityBarScale()
		bar.Position = UDim2.new(0.5, 0, 1, -Style.AbilityBarBottom())
		for _, box in boxes do
			box.Button.Visible = Device.Kind() == "Touch"
		end
	end)
	return bar, boxes
end

-- A button per agent, and below them what the abilities of one agent do: the one below the mouse or the selection of a
-- controller, or else our own. An agent that a teammate has chosen shows their name and can't be chosen.
local function createMenu(screen: Frame, player: Player, choose: RemoteEvent)
	local rows = math.ceil(#AGENT_ORDER / AGENTS_PER_ROW)
	local cardTop = AGENTS_TOP + rows * (AGENT_HEIGHT + MENU_GAP)
	local panel = Style.Menu(screen, MENU_WIDTH, cardTop + CARD_HEIGHT + 32, 0)
	panel.Name = "AgentMenu"
	panel.Visible = false
	local title = text(panel, 12, 26, WHITE)
	title.Font = Style.HeadingFont
	title.Text = "CHOOSE YOUR AGENT"
	local hint = text(panel, cardTop + CARD_HEIGHT + 8, 13, GREY)

	local inside = MENU_WIDTH - 2 * MENU_PADDING
	local agentWidth = (inside - (AGENTS_PER_ROW - 1) * MENU_GAP) / AGENTS_PER_ROW
	local buttons: { [string]: { Button: TextButton, Name: TextLabel, Detail: TextLabel, Border: Path2D } } = {}
	local pointedAt: string? = nil
	for index, id in AGENT_ORDER do
		local column, row = (index - 1) % AGENTS_PER_ROW, (index - 1) // AGENTS_PER_ROW
		local x = MENU_PADDING + column * (agentWidth + MENU_GAP)
		local button = Style.Button(panel, x, AGENTS_TOP + row * (AGENT_HEIGHT + MENU_GAP), agentWidth, AGENT_HEIGHT)
		button.Name = id
		local name = text(button, 5, 22, WHITE)
		name.Font = Style.HeadingFont
		name.Text = Agents[id].Name
		local detail = text(button, 31, 12, GREY)
		detail.TextTruncate = Enum.TextTruncate.AtEnd
		button.Activated:Connect(function()
			if AgentPicks.TakenBy(player, id) then
				Sounds.Play("CantUse")
				return
			end
			choose:FireServer(id)
			Sounds.Play("MenuChoose")
		end)
		local function enter()
			pointedAt = id
		end
		local function leave()
			if pointedAt == id then
				pointedAt = nil
			end
		end
		button.MouseEnter:Connect(enter)
		button.MouseLeave:Connect(leave)
		button.SelectionGained:Connect(enter)
		button.SelectionLost:Connect(leave)
		buttons[id] = { Button = button, Name = name, Detail = detail, Border = Style.ChosenBorder(button) }
	end
	-- A menu that closes below the mouse doesn't always say that the mouse left.
	panel:GetPropertyChangedSignal("Visible"):Connect(function()
		pointedAt = nil
	end)

	local card = Style.Card(panel, MENU_PADDING, cardTop, inside, CARD_HEIGHT)
	card.Name = "Abilities"
	local columns: { { Slot: Abilities.Slot, Action: string, Name: TextLabel, Detail: TextLabel } } = {}
	for index, entry in SLOTS do
		local column = Instance.new("Frame")
		column.BackgroundTransparency = 1
		column.Position = UDim2.fromScale((index - 1) / #SLOTS, 0)
		column.Size = UDim2.fromScale(1 / #SLOTS, 1)
		column.Parent = card
		local name = text(column, 10, 15, WHITE)
		local detail = text(column, 34, 13, GREY)
		detail.Size = UDim2.new(1, -16, 1, -40)
		detail.TextWrapped = true
		detail.TextYAlignment = Enum.TextYAlignment.Top
		for _, item in { name, detail } do
			item.TextXAlignment = Enum.TextXAlignment.Left
		end
		table.insert(columns, { Slot = entry.Slot, Action = entry.Action, Name = name, Detail = detail })
	end

	return panel, function()
		local own = player:GetAttribute("Agent") or AbilityConfig.DefaultAgent
		local first = if AgentPicks.IsKept(player)
			then "The choice is final once the match starts."
			else `Choose {Agents[own].Name} to keep it, or a teammate can take it.`
		hint.Text = `{first} {OpenMenu.CloseHint("AgentMenuAction")}`
		for id, entry in buttons do
			local other = AgentPicks.TakenBy(player, id)
			entry.Border.Visible = id == own
			entry.Button.AutoButtonColor = other == nil
			entry.Button.BackgroundTransparency = if other then Style.InactiveTransparency else 0
			entry.Name.TextColor3 = if other then GREY else WHITE
			entry.Detail.Text = if other then `Taken by {other.DisplayName}` else string.upper(Agents[id].Role)
		end
		for _, column in columns do
			local ability = (Agents[pointedAt or own] :: any)[column.Slot]
			column.Name.Text = label(column.Action, ability.Name, "  ·  ")
			column.Detail.Text = ability.Detail
		end
	end
end

-- The second line of an ability box, and its color.
local function status(player: Player, state: Humanoid, agent: Agents.Agent, slot: Abilities.Slot): (string, Color3)
	if Abilities.Readied(state) == slot then
		return "IN HAND", Style.Projection
	end
	if slot == "Overclock" then
		if state:GetAttribute("OverclockReady") then
			return "READY", GREEN
		end
		return `{player:GetAttribute("OverclockPoints") or 0} / {agent.Overclock.Points}`, Style.HudGrey
	end
	local undoLeft = if slot == "Signature" then Abilities.UndoLeft(state, time()) else 0
	if undoLeft > 0 then
		return `RETURN {math.ceil(undoLeft)} s`, GREEN
	end
	local charges = state:GetAttribute(slot) or 0
	local backIn = if slot == "Signature" then (state:GetAttribute("SignatureBackAt") or 0) - time() else 0
	if charges == 0 and backIn > 0 then
		return `back in {math.ceil(backIn)} s`, Style.HudGrey
	end
	return `{charges} left`, if charges > 0 then WHITE else Style.HudGrey
end

-- Tells us when a teammate has our agent, so the server gave us another one.
local function watchLostAgent(player: Player)
	local own = player:GetAttribute("Agent")
	player:GetAttributeChangedSignal("Agent"):Connect(function()
		local before = own
		own = player:GetAttribute("Agent")
		if before == nil or own == nil or AgentPicks.IsKept(player) then
			return
		end
		local other = AgentPicks.TakenBy(player, before)
		if other then
			local text = `{other.DisplayName} has {Agents[before].Name}. You are {Agents[own].Name} now`
			UseHud.Show(text, true, LOST_AGENT_TIME)
		end
	end)
end

function AbilityHud.Start()
	local player = Players.LocalPlayer
	local choose = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("ChooseAgent") :: RemoteEvent

	local gui, screen = Style.Screen("AbilityHud")
	gui.DisplayOrder = Style.MenuDisplayOrder
	local bar, boxes = createBar(screen)
	local panel, showAgent = createMenu(screen, player, choose)
	gui.Parent = player:WaitForChild("PlayerGui")
	watchLostAgent(player)

	OpenMenu.Bind("Agent", "AgentMenuAction", panel)
	RunService.RenderStepped:Connect(function()
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local alive = root ~= nil and (root:GetAttribute("Health") or 0) > 0
		local state = if root then Abilities.State(root) else nil
		local agent = if state then Agents[state:GetAttribute("Agent") or ""] else nil

		OpenMenu.SetAvailable("Agent", MatchState.Phase() == "Warmup" or not player:GetAttribute("AgentLocked"))
		local open = OpenMenu.Is("Agent")
		panel.Visible = open
		if open then
			showAgent()
		end

		-- The agent menu reaches the bar in a small window. On a phone every menu does.
		local covered = open or (OpenMenu.Any() and Style.IsLowScreen())
		bar.Visible = alive and agent ~= nil and not covered
		if state == nil or agent == nil or not alive then
			return
		end
		local silencedFor = (state:GetAttribute("SilencedEndsAt") or 0) - time()
		for _, box in boxes do
			box.Cross.Visible = silencedFor > 0
			box.Name.Text = label(box.Action, (agent :: any)[box.Slot].Name, "  ")
			box.Status.Text, box.Status.TextColor3 = status(player, state, agent, box.Slot)
		end
		if silencedFor > 0 then
			for _, box in boxes do
				box.Status.Text, box.Status.TextColor3 = `off {math.ceil(silencedFor)} s`, WHITE
			end
		end
		local redlineLeft = (state:GetAttribute("RedlineEndsAt") or 0) - time()
		if redlineLeft > 0 then
			local overclock = boxes[#boxes]
			overclock.Status.Text = string.format("%.1f s", redlineLeft)
			overclock.Status.TextColor3 = REDLINE_COLOR
		end
		local refreshLeft = (state:GetAttribute("RefreshEndsAt") or 0) - time()
		if refreshLeft > 0 then
			local overclock = boxes[#boxes]
			overclock.Status.Text, overclock.Status.TextColor3 = string.format("%.1f s", refreshLeft), GREEN
		end
		local safeLeft = (state:GetAttribute("ExtraEndsAt") or 0) - time()
		if safeLeft > 0 and agent.Overclock.Id == "SafeMode" and not state:GetAttribute("OverclockReady") then
			local overclock = boxes[#boxes]
			overclock.Status.Text, overclock.Status.TextColor3 = string.format("%.1f s", safeLeft), GREEN
		end
	end)
end

return AbilityHud
