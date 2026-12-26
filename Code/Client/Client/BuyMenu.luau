--!strict
-- The buy menu. It only asks the server to buy or refund; the server decides. Everything is free during warmup.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Agents = require(Shared:WaitForChild("Config"):WaitForChild("Agents"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Abilities = require(Shared:WaitForChild("Simulation"):WaitForChild("Abilities"))
local ShopItems = require(Shared:WaitForChild("Config"):WaitForChild("ShopItems"))
local OpenMenu = require(script.Parent:WaitForChild("OpenMenu"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local Style = require(script.Parent:WaitForChild("Style"))

local WHITE = Style.White
local GREY = Style.Grey
local GREEN = Style.Green
local ROW_HEIGHT = 42
local ROW_GAP = 4
local COLUMN_WIDTH = 236
local COLUMN_GAP = 12
local PADDING = 16
local ROWS_TOP = 78
local FOOTER = 32
local COLUMNS: { { Category: ShopItems.Category, Title: string } } = {
	{ Category = "Sidearm", Title = "SIDEARMS" },
	{ Category = "Primary", Title = "PRIMARY WEAPONS" },
	{ Category = "Shield", Title = "SHIELDS" },
}

local BuyMenu = {}

local function text(parent: Instance, position: UDim2, size: number, alignment: Enum.TextXAlignment): TextLabel
	local label = Instance.new("TextLabel")
	label.Position = position
	label.Size = UDim2.new(1, -32, 0, size + 6)
	label.BackgroundTransparency = 1
	label.Font = Style.Font
	label.Text = ""
	label.TextColor3 = WHITE
	label.TextSize = size
	label.TextXAlignment = alignment
	label.Parent = parent
	return label
end

-- What a row offers: the text on the right, and whether pressing it does anything.
local function offer(player: Player, root: BasePart, item: ShopItems.ShopItem): (string, Color3, boolean)
	if MatchState.Phase() == "Warmup" then
		if root:GetAttribute(item.Category) == item.Value then
			return "Owned", GREY, false
		end
		return "Free", WHITE, true
	end
	local boughtId = player:GetAttribute("Bought" .. item.Category)
	if boughtId == item.Id then
		return "Refund", GREEN, true
	end
	local refund = 0
	for _, other in ShopItems do
		if other.Id == boughtId then
			refund = other.Price
		end
	end
	local owned = root:GetAttribute(item.Category)
	if owned == item.Value then
		return "Owned", GREY, false
	elseif boughtId == nil and typeof(owned) == "number" and owned >= (item.Value :: number) then
		return "Have better", GREY, false
	end
	local affordable = (player:GetAttribute("Credits") or 0) + refund >= item.Price
	return tostring(item.Price), if affordable then WHITE else GREY, affordable
end

-- The same for a charge of the agent's basic ability.
local function chargeOffer(player: Player, state: Humanoid, basic: Agents.Basic): (string, Color3, boolean)
	if MatchState.Phase() == "Warmup" then
		return "Free", GREY, false
	end
	local bought = player:GetAttribute("BoughtBasic") or 0
	if (state:GetAttribute("Basic") or 0) >= basic.Charges then
		return if bought > 0 then "Refund" else "Owned", if bought > 0 then GREEN else GREY, bought > 0
	end
	local affordable = (player:GetAttribute("Credits") or 0) >= basic.Price
	return tostring(basic.Price), if affordable then WHITE else GREY, affordable
end

-- Follows what the row offers, so it doesn't wait for the server.
local function playPressed(label: string, active: boolean)
	Sounds.Play(if not active then "CantUse" elseif label == "Refund" then "MenuRefund" else "MenuBuy")
end

function BuyMenu.Start()
	local player = Players.LocalPlayer
	local buy = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("Buy") :: RemoteEvent
	local buyCharge = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("BuyCharge") :: RemoteEvent

	local gui, screen = Style.Screen("BuyMenu")
	gui.DisplayOrder = Style.MenuDisplayOrder
	gui.Enabled = false

	local mostRows = 0
	for _, column in COLUMNS do
		local count = 0
		for _, item in ShopItems do
			if item.Category == column.Category then
				count += 1
			end
		end
		mostRows = math.max(mostRows, count)
	end
	local panel = Style.Menu(
		screen,
		2 * PADDING + #COLUMNS * COLUMN_WIDTH + (#COLUMNS - 1) * COLUMN_GAP,
		ROWS_TOP + mostRows * (ROW_HEIGHT + ROW_GAP) + FOOTER,
		FOOTER - PADDING / 2
	)

	local title = text(panel, UDim2.fromOffset(20, 14), 26, Enum.TextXAlignment.Left)
	title.Font = Style.HeadingFont
	title.Text = "BUY"
	local credits = text(panel, UDim2.fromOffset(16, 14), 22, Enum.TextXAlignment.Right)
	local hint = text(panel, UDim2.new(0, 16, 1, -28), 14, Enum.TextXAlignment.Center)
	hint.TextColor3 = GREY

	local columnX: { [string]: number } = {}
	local columnRows: { [string]: number } = {}
	for index, column in COLUMNS do
		local x = PADDING + (index - 1) * (COLUMN_WIDTH + COLUMN_GAP)
		columnX[column.Category] = x
		columnRows[column.Category] = 0
		local columnTitle = text(panel, UDim2.fromOffset(x, 54), 13, Enum.TextXAlignment.Left)
		columnTitle.Text = column.Title
		columnTitle.TextColor3 = GREY
	end

	local function addRow(id: string, category: ShopItems.Category, row: number)
		local y = ROWS_TOP + row * (ROW_HEIGHT + ROW_GAP)
		local button = Style.Button(panel, columnX[category], y, COLUMN_WIDTH, ROW_HEIGHT)
		button.Name = id
		local name = text(button, UDim2.fromOffset(12, 2), 16, Enum.TextXAlignment.Left)
		local detail = text(button, UDim2.fromOffset(12, 21), 12, Enum.TextXAlignment.Left)
		detail.TextColor3 = GREY
		local price = text(button, UDim2.new(0, 16, 0.5, -11), 16, Enum.TextXAlignment.Right)
		return { Button = button, Name = name, Detail = detail, Price = price }
	end

	local rows = {}
	for _, item in ShopItems do
		local row = addRow(item.Id, item.Category, columnRows[item.Category])
		columnRows[item.Category] += 1
		row.Name.Text = item.Name
		row.Detail.Text = item.Detail
		row.Button.Activated:Connect(function()
			local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
			if root then
				local label, _, active = offer(player, root, item)
				playPressed(label, active)
			end
			buy:FireServer(item.Id)
		end)
		table.insert(rows, { Item = item, Row = row })
	end

	-- The ability goes in the space below the sidearms.
	local chargeIndex = columnRows.Sidearm + 1
	local chargeTitle = text(
		panel,
		UDim2.fromOffset(columnX.Sidearm, ROWS_TOP + chargeIndex * (ROW_HEIGHT + ROW_GAP) - 24),
		13,
		Enum.TextXAlignment.Left
	)
	chargeTitle.Text = "ABILITY"
	chargeTitle.TextColor3 = GREY
	local chargeRow = addRow("Charge", "Sidearm", chargeIndex)
	chargeRow.Button.Activated:Connect(function()
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local state = if root then Abilities.State(root) else nil
		local agent = state and Agents[state:GetAttribute("Agent") or ""]
		if state and agent then
			local label, _, active = chargeOffer(player, state, agent.Basic)
			playPressed(label, active)
		end
		buyCharge:FireServer()
	end)
	gui.Parent = player:WaitForChild("PlayerGui")

	OpenMenu.Bind("Buy", "BuyMenuAction", panel)
	RunService.RenderStepped:Connect(function()
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local shopOpen = MatchState.Phase() == "Warmup" or MatchState.IsBuying(time())
		local allowed = root ~= nil and (root:GetAttribute("Health") or 0) > 0 and shopOpen
		OpenMenu.SetAvailable("Buy", allowed)
		local open = OpenMenu.Is("Buy")
		gui.Enabled = open
		if not open or root == nil then
			return
		end
		hint.Text = OpenMenu.CloseHint("BuyMenuAction")
		credits.Text = if MatchState.Phase() == "Warmup"
			then "Warmup"
			else `{player:GetAttribute("Credits") or 0} credits`
		-- On a low screen the menu covers the timer.
		local match = MatchState.Get()
		if match and MatchState.Phase() == "Buy" then
			local left = math.max(0, math.ceil(match:GetAttribute("PhaseEndsAt") - time()))
			credits.Text = string.format("%d:%02d  ·  %s", left // 60, left % 60, credits.Text)
		end
		local function show(row: typeof(chargeRow), label: string, color: Color3, active: boolean)
			row.Price.Text = label
			row.Price.TextColor3 = color
			row.Name.TextColor3 = if active then WHITE else GREY
			row.Button.AutoButtonColor = active
			row.Button.BackgroundTransparency = if active then 0 else Style.InactiveTransparency
		end
		for _, entry in rows do
			show(entry.Row, offer(player, root, entry.Item))
		end
		local state = Abilities.State(root)
		local agent = state and Agents[state:GetAttribute("Agent") or ""]
		if state and agent then
			local basic = agent.Basic
			chargeRow.Name.Text = basic.Name
			chargeRow.Detail.Text = `{state:GetAttribute("Basic") or 0} of {basic.Charges} charges`
			show(chargeRow, chargeOffer(player, state, basic))
		end
	end)
end

return BuyMenu
