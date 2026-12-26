--!strict
-- The scoreboard: both teams with their eliminations, deaths and assists, and the credits of our own team.
-- A keyboard shows it while its key is held, so you can keep playing. Everything else opens it like a menu.
-- It opens by itself at the end of a match. The server's Scores counts, this only reads.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local StarterGui = game:GetService("StarterGui")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Agents = require(Shared:WaitForChild("Config"):WaitForChild("Agents"))
local MatchConfig = require(Shared:WaitForChild("Config"):WaitForChild("MatchConfig"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Rules = require(Shared:WaitForChild("Match"):WaitForChild("Rules"))
local OpenMenu = require(script.Parent:WaitForChild("OpenMenu"))
local OtherPlayers = require(script.Parent:WaitForChild("OtherPlayers"))
local Settings = require(script.Parent:WaitForChild("Settings"))
local Style = require(script.Parent:WaitForChild("Style"))

local PADDING = 16
local TEAM_WIDTH, TEAM_GAP = 330, 12
local ROW_HEIGHT, ROW_GAP = 34, 4
local HEADER_TOP, ROWS_TOP = 48, 70
local FOOTER = 30
local NAME_WIDTH = 126
-- The middle of each number, from the left of a row.
local COLUMNS: { { Title: string, Attribute: string, X: number, OwnTeam: boolean? } } = {
	{ Title = "Elims", Attribute = "Eliminations", X = 156 },
	{ Title = "Deaths", Attribute = "Deaths", X = 201 },
	{ Title = "Assists", Attribute = "Assists", X = 247 },
	{ Title = "Credits", Attribute = "Credits", X = 298, OwnTeam = true },
}
local COLUMN_WIDTH = 50
-- Players who are out are see-through, so it doesn't depend on a color.
local OUT_TRANSPARENCY = 0.7
-- First the message about who won.
local MATCH_END_DELAY = 2.5

type Row = {
	Frame: Frame,
	Border: Path2D,
	Name: TextLabel,
	Detail: TextLabel,
	Numbers: { TextLabel },
}

local Scoreboard = {}

local function text(parent: Instance, x: number, y: number, width: number, size: number, color: Color3): TextLabel
	local label = Instance.new("TextLabel")
	label.BackgroundTransparency = 1
	label.Font = Style.Font
	label.Position = UDim2.fromOffset(x, y)
	label.Size = UDim2.fromOffset(width, size + 6)
	label.Text = ""
	label.TextColor3 = color
	label.TextSize = size
	label.TextTruncate = Enum.TextTruncate.AtEnd
	label.TextXAlignment = Enum.TextXAlignment.Left
	label.Parent = parent
	return label
end

local function createTeam(panel: Frame, x: number, own: boolean)
	local title = text(panel, x + 10, HEADER_TOP, NAME_WIDTH, 13, Style.White)
	title.Text = if own then "YOUR TEAM" else "ENEMY TEAM"
	for _, column in COLUMNS do
		if own or not column.OwnTeam then
			local label = text(panel, x + column.X - COLUMN_WIDTH / 2, HEADER_TOP + 1, COLUMN_WIDTH, 11, Style.Grey)
			label.Text = column.Title
			label.TextXAlignment = Enum.TextXAlignment.Center
		end
	end

	local rows: { Row } = {}
	for index = 1, MatchConfig.TeamSize do
		local frame = Style.Card(panel, x, ROWS_TOP + (index - 1) * (ROW_HEIGHT + ROW_GAP), TEAM_WIDTH, ROW_HEIGHT)
		local row: Row = {
			Frame = frame,
			Border = Style.ChosenBorder(frame),
			Name = text(frame, 10, 1, NAME_WIDTH, 14, Style.White),
			Detail = text(frame, 10, 16, NAME_WIDTH, 11, Style.Grey),
			Numbers = {},
		}
		for _, column in COLUMNS do
			local number = text(frame, column.X - COLUMN_WIDTH / 2, 6, COLUMN_WIDTH, 15, Style.White)
			number.TextXAlignment = Enum.TextXAlignment.Center
			table.insert(row.Numbers, number)
		end
		rows[index] = row
	end

	return function(team: Rules.TeamName, color: Color3, playing: boolean)
		title.TextColor3 = color
		local members = {}
		for _, player in Players:GetPlayers() do
			if player.Team and player.Team.Name == team then
				table.insert(members, player)
			end
		end
		local function value(player: Player, name: string): number
			return player:GetAttribute(name) or 0
		end
		table.sort(members, function(a, b)
			for _, name in { "Eliminations", "Assists" } do
				if value(a, name) ~= value(b, name) then
					return value(a, name) > value(b, name)
				end
			end
			if value(a, "Deaths") ~= value(b, "Deaths") then
				return value(a, "Deaths") < value(b, "Deaths")
			end
			return a.UserId < b.UserId
		end)
		for index, row in rows do
			local player = members[index]
			row.Frame.Visible = player ~= nil
			if player == nil then
				continue
			end
			local out = playing and not player:GetAttribute("InRound")
			local agent = Agents[player:GetAttribute("Agent") or ""]
			local agentName = if agent then agent.Name else ""
			row.Frame.BackgroundTransparency = if out then OUT_TRANSPARENCY else 0
			row.Border.Visible = player == Players.LocalPlayer
			row.Name.Text = player.DisplayName
			row.Name.TextColor3 = if out then Style.Grey else Style.White
			row.Detail.Text = if not out then agentName elseif agentName == "" then "OUT" else `{agentName}  ·  OUT`
			for number, column in COLUMNS do
				local shown = own or not column.OwnTeam
				row.Numbers[number].Text = if shown then tostring(value(player, column.Attribute)) else ""
			end
		end
	end
end

function Scoreboard.Start()
	-- The list of Roblox uses the same key and the same corner as our feed.
	StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.PlayerList, false)

	local player = Players.LocalPlayer
	local gui, screen = Style.Screen("Scoreboard")
	gui.DisplayOrder = Style.MenuDisplayOrder
	gui.Enabled = false

	local width = 2 * PADDING + 2 * TEAM_WIDTH + TEAM_GAP
	local height = ROWS_TOP + MatchConfig.TeamSize * (ROW_HEIGHT + ROW_GAP) + FOOTER
	local panel = Style.Menu(screen, width, height, FOOTER - 6)
	local title = text(panel, PADDING + 8, 12, 300, 24, Style.White)
	title.Font = Style.HeadingFont
	local score = text(panel, width - PADDING - 310, 13, 300, 20, Style.White)
	score.RichText = true
	score.TextXAlignment = Enum.TextXAlignment.Right
	local hint = text(panel, PADDING, height - 25, width - 2 * PADDING, 13, Style.Grey)
	hint.TextXAlignment = Enum.TextXAlignment.Center
	local updateOwn = createTeam(panel, PADDING, true)
	local updateEnemy = createTeam(panel, PADDING + TEAM_WIDTH + TEAM_GAP, false)
	gui.Parent = player:WaitForChild("PlayerGui")

	OpenMenu.SetAvailable("Score", true)
	local action = player:WaitForChild("GameplayContext"):WaitForChild("ScoreMenuAction") :: InputAction
	action.Pressed:Connect(function()
		if OpenMenu.Any() then
			OpenMenu.Toggle("Score")
		else
			OpenMenu.Peek(true)
		end
	end)
	action.Released:Connect(function()
		OpenMenu.Peek(false)
	end)

	local endedAt: number? = nil
	local openedAtEnd = false
	RunService.RenderStepped:Connect(function()
		local phase = MatchState.Phase()
		if phase ~= "MatchEnd" then
			endedAt = nil
			if openedAtEnd then
				openedAtEnd = false
				OpenMenu.Close("Score")
			end
		elseif endedAt == nil then
			endedAt = os.clock()
		elseif not openedAtEnd and os.clock() - endedAt > MATCH_END_DELAY then
			openedAtEnd = true
			if not OpenMenu.Any() then
				OpenMenu.Open("Score")
			end
		end

		gui.Enabled = OpenMenu.Is("Score")
		local state = MatchState.Get()
		if not gui.Enabled or state == nil then
			return
		end
		local warmup = phase == "Warmup"
		local playing = not warmup and phase ~= "MatchEnd"
		-- Someone without a team watches from Alpha's side.
		local own: Rules.TeamName = if player.Team and player.Team.Name == "Bravo" then "Bravo" else "Alpha"
		local enemy = Rules.Other(own)
		local enemyColor = Settings.EnemyColors().Text
		updateOwn(own, OtherPlayers.AllyTextColor, playing)
		updateEnemy(enemy, enemyColor, playing)

		title.Text = if phase ~= "MatchEnd"
			then "SCOREBOARD"
			elseif state:GetAttribute("LastWinner") == own then "MATCH WON"
			else "MATCH LOST"
		if warmup then
			score.Text = "Warmup"
		else
			-- On a low screen this covers the timer and the score.
			local left = math.max(0, math.ceil(state:GetAttribute("PhaseEndsAt") - time()))
			local ownScore = `<font color="#{OtherPlayers.AllyTextColor:ToHex()}">{state:GetAttribute(own .. "Score")}</font>`
			local enemyScore = `<font color="#{enemyColor:ToHex()}">{state:GetAttribute(enemy .. "Score")}</font>`
			score.Text = string.format("%d:%02d  ·  %s – %s", left // 60, left % 60, ownScore, enemyScore)
		end
		hint.Text = if OpenMenu.IsPeeking() then "" else OpenMenu.CloseHint("ScoreMenuAction")
	end)
end

return Scoreboard
