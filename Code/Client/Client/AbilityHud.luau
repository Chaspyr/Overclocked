--!strict
-- The bar with our three abilities, and the menu to choose an agent. The server decides whether a choice is allowed.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Abilities = require(Shared:WaitForChild("Simulation"):WaitForChild("Abilities"))
local Agents = require(Shared:WaitForChild("Config"):WaitForChild("Agents"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Controls = require(script.Parent:WaitForChild("Controls"))
local Device = require(script.Parent:WaitForChild("Device"))
local OpenMenu = require(script.Parent:WaitForChild("OpenMenu"))
local Style = require(script.Parent:WaitForChild("Style"))

local WHITE = Style.White
local GREY = Style.Grey
local GREEN = Style.Green
-- The same yellow as the glow others see.
local REDLINE_COLOR = Color3.fromHex("FFC21F")

local BOX_WIDTH = 84
local BOX_HEIGHT = Style.AbilityBarHeight
local BOX_CUT = 7
local BOX_GAP = 4
local CARD_WIDTH = 340
local CARD_HEIGHT = 250

-- In display order.
local AGENT_ORDER = { "Surge", "Haze" }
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
		table.insert(boxes, { Slot = entry.Slot, Action = entry.Action, Name = name, Status = status, Button = button })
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

local function createMenu(screen: Frame, choose: RemoteEvent)
	local panel = Style.Menu(screen, #AGENT_ORDER * (CARD_WIDTH + 12) + 20, CARD_HEIGHT + 86, 0)
	panel.Name = "AgentMenu"
	panel.Visible = false
	local title = text(panel, 12, 26, WHITE)
	title.Font = Style.HeadingFont
	title.Text = "CHOOSE YOUR AGENT"
	local hint = text(panel, CARD_HEIGHT + 60, 13, GREY)

	local borders: { [string]: Path2D } = {}
	local names: { { Label: TextLabel, Action: string, Name: string } } = {}
	for index, id in AGENT_ORDER do
		local agent = Agents[id]
		local card = Style.Button(panel, 16 + (index - 1) * (CARD_WIDTH + 12), 50, CARD_WIDTH, CARD_HEIGHT)
		card.Name = id
		local name = text(card, 8, 24, WHITE)
		name.Font = Style.HeadingFont
		name.Text = agent.Name
		text(card, 36, 13, GREY).Text = string.upper(agent.Role)
		for row, entry in SLOTS do
			local ability = (agent :: any)[entry.Slot]
			local y = 60 + (row - 1) * 62
			local abilityName = text(card, y, 14, WHITE)
			table.insert(names, { Label = abilityName, Action = entry.Action, Name = ability.Name })
			abilityName.TextXAlignment = Enum.TextXAlignment.Left
			local detail = text(card, y + 18, 12, GREY)
			detail.Size = UDim2.new(1, -16, 0, 32)
			detail.Text = ability.Detail
			detail.TextWrapped = true
			detail.TextXAlignment = Enum.TextXAlignment.Left
			detail.TextYAlignment = Enum.TextYAlignment.Top
		end
		card.Activated:Connect(function()
			choose:FireServer(id)
		end)
		borders[id] = Style.ChosenBorder(card)
	end
	Device.Watch(function()
		for _, entry in names do
			entry.Label.Text = label(entry.Action, entry.Name, "  ·  ")
		end
	end)
	return panel, borders, hint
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
	local charges = state:GetAttribute(slot) or 0
	return `{charges} left`, if charges > 0 then WHITE else Style.HudGrey
end

function AbilityHud.Start()
	local player = Players.LocalPlayer
	local choose = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("ChooseAgent") :: RemoteEvent

	local gui, screen = Style.Screen("AbilityHud")
	gui.DisplayOrder = Style.MenuDisplayOrder
	local bar, boxes = createBar(screen)
	local panel, borders, hint = createMenu(screen, choose)
	gui.Parent = player:WaitForChild("PlayerGui")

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
			hint.Text = `The choice is final once the match starts. {OpenMenu.CloseHint("AgentMenuAction")}`
			for id, border in borders do
				border.Visible = player:GetAttribute("Agent") == id
			end
		end

		-- The agent menu reaches the bar in a small window. On a phone every menu does.
		local covered = open or (OpenMenu.Any() and Style.IsLowScreen())
		bar.Visible = alive and agent ~= nil and not covered
		if state == nil or agent == nil or not alive then
			return
		end
		for _, box in boxes do
			box.Name.Text = label(box.Action, (agent :: any)[box.Slot].Name, "  ")
			box.Status.Text, box.Status.TextColor3 = status(player, state, agent, box.Slot)
		end
		local redlineLeft = (state:GetAttribute("RedlineEndsAt") or 0) - time()
		if redlineLeft > 0 then
			local overclock = boxes[#boxes]
			overclock.Status.Text = string.format("%.1f s", redlineLeft)
			overclock.Status.TextColor3 = REDLINE_COLOR
		end
	end)
end

return AbilityHud
