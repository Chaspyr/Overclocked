--!strict
-- Score, timer, players alive and round messages. Only reads the match state.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local MatchConfig = require(Shared:WaitForChild("Config"):WaitForChild("MatchConfig"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Rules = require(Shared:WaitForChild("Match"):WaitForChild("Rules"))
local Controls = require(script.Parent:WaitForChild("Controls"))
local Device = require(script.Parent:WaitForChild("Device"))
local OpenMenu = require(script.Parent:WaitForChild("OpenMenu"))
local OtherPlayers = require(script.Parent:WaitForChild("OtherPlayers"))
local Settings = require(script.Parent:WaitForChild("Settings"))
local Style = require(script.Parent:WaitForChild("Style"))

local WHITE = Style.White
local WARNING_COLOR = Color3.fromRGB(255, 90, 80)
local OWN_COLOR = OtherPlayers.AllyColor
local WARNING_TIME = 10
local PLANTED_MESSAGE_TIME = 3

local MatchHud = {}

-- Whether a large message is on screen.
MatchHud.HasTitle = false

local function text(parent: Instance, x: number, y: number, width: number, size: number, color: Color3): TextLabel
	local label = Instance.new("TextLabel")
	label.AnchorPoint = Vector2.new(0.5, 0)
	label.Position = UDim2.new(0.5, x, 0, y)
	label.Size = UDim2.fromOffset(width, size + 6)
	label.BackgroundTransparency = 1
	label.Font = Style.Font
	label.Text = ""
	label.TextColor3 = color
	label.TextStrokeTransparency = Style.HudStroke
	label.TextSize = size
	label.Parent = parent
	return label
end

-- Why the round or match ended, from the viewer's side.
local function reasonText(reason: string, won: boolean): string
	if reason == "Eliminated" then
		return if won then "Enemy team eliminated" else "Your team was eliminated"
	elseif reason == "Time" then
		return "Time ran out"
	elseif reason == "Detonated" then
		return "The bomb detonated"
	elseif reason == "Defused" then
		return "The bomb was defused"
	elseif reason == "Left" then
		return if won then "The enemy team left" else "Your team left"
	end
	return ""
end

-- How to open the menus during warmup.
local function warmupHint(): string
	if Device.Kind() == "Keyboard" then
		return Controls.Hint("Press %s for your agent", "AgentMenuAction", "")
			.. Controls.Hint(", %s for free weapons", "BuyMenuAction", "")
			.. Controls.Hint(", %s for the scoreboard", "ScoreMenuAction", "")
			.. Controls.Hint(", %s for settings", "SettingsMenuAction", "")
	end
	return Controls.Hint("Press %s for your agent and free weapons", "MenuAction", "Tap BUY for your agent and free weapons")
end

function MatchHud.Start()
	local player = Players.LocalPlayer
	local gui, screen = Style.Screen("MatchHud")

	local panel = Style.HudPanel(screen, 250, 30, 8)
	panel.Name = "ScorePanel"
	panel.AnchorPoint = Vector2.new(0.5, 0)
	panel.Position = UDim2.new(0.5, 0, 0, 6)

	local timer = text(screen, 0, 8, 70, 20, WHITE)
	local ownScore = text(screen, -52, 8, 40, 20, OWN_COLOR)
	local enemyScore = text(screen, 52, 8, 40, 20, WHITE)
	local ownAlive = text(screen, -96, 12, 50, 12, WHITE)
	local enemyAlive = text(screen, 96, 12, 50, 12, WHITE)
	local info = text(screen, 0, 37, 400, 11, WHITE)
	local title = text(screen, 0, 58, 800, 26, WHITE)
	title.Font = Style.HeadingFont
	local subtitle = text(screen, 0, 88, 800, 14, WHITE)
	local credits = text(screen, 0, 0, 320, 14, WHITE)
	credits.AnchorPoint = Vector2.new(0, 1)
	credits.Position = UDim2.new(0, 24, 1, -48)
	credits.TextXAlignment = Enum.TextXAlignment.Left
	gui.Parent = player:WaitForChild("PlayerGui")

	local lastPhase = ""
	local phaseSince = 0

	RunService.RenderStepped:Connect(function()
		-- There, a menu lies on top of the score.
		gui.Enabled = not (OpenMenu.Any() and Style.IsLowScreen())
		MatchHud.HasTitle = title.Text ~= ""
		local state = MatchState.Get()
		if state == nil then
			return
		end
		local phase = MatchState.Phase()
		local playing = phase ~= "Warmup"
		local endsAt = state:GetAttribute("PhaseEndsAt")
		local left = math.max(0, math.ceil(endsAt - time()))

		if phase ~= lastPhase then
			lastPhase = phase
			phaseSince = os.clock()
		end

		for _, element in { panel, ownScore, enemyScore, ownAlive, enemyAlive, credits } :: { GuiObject } do
			element.Visible = playing
		end
		-- On touch they are on the button of the menu.
		credits.Visible = playing and Device.Kind() ~= "Touch"
		timer.Text = if endsAt > 0 then string.format("%d:%02d", left // 60, left % 60) else ""
		local urgent = phase == "Planted" or (phase == "Live" and left <= WARNING_TIME)
		timer.TextColor3 = if urgent then WARNING_COLOR else WHITE

		if not playing then
			info.Text = "WARMUP"
			title.Text = ""
			local waiting = if endsAt > 0 then `Match starts in {left}` else "Waiting for players"
			subtitle.Text = `{waiting}. {warmupHint()}`
			return
		end

		-- Someone without a team watches from Alpha's side.
		local own: Rules.TeamName = if player.Team and player.Team.Name == "Bravo" then "Bravo" else "Alpha"
		local enemy = Rules.Other(own)
		local round = state:GetAttribute("Round")
		local attacking = state:GetAttribute("Attacker") == own
		local won = state:GetAttribute("LastWinner") == own
		local enemyColor = Settings.EnemyColors().Text
		enemyScore.TextColor3 = enemyColor
		ownScore.Text = tostring(state:GetAttribute(own .. "Score"))
		enemyScore.Text = tostring(state:GetAttribute(enemy .. "Score"))
		ownAlive.Text = `{state:GetAttribute(own .. "Alive")} alive`
		enemyAlive.Text = `{state:GetAttribute(enemy .. "Alive")} alive`
		credits.Text = `{player:GetAttribute("Credits") or 0} credits`
		info.Text = `ROUND {round}  ·  {if attacking then "ATTACKING" else "DEFENDING"}`
		if phase == "Planted" then
			info.Text ..= `  ·  BOMB ON {state:GetAttribute("BombSite")}`
		end

		title.TextColor3 = WHITE
		if phase == "Buy" then
			title.Text = "BUY PHASE"
			local toBuy = Controls.Hint("Press %s to buy", "BuyMenuAction", "Tap BUY to buy")
			subtitle.Text = if Rules.IsOvertime(round)
				-- On touch, this has to fit next to the minimap, and the button already says it.
				then `Overtime: lead by {MatchConfig.WinBy} to win{if Device.Kind() == "Touch" then "" else `. {toBuy}`}`
				elseif round == MatchConfig.RoundsPerHalf + 1 then `Sides swapped. {toBuy}`
				else toBuy
		elseif phase == "Planted" and os.clock() - phaseSince < PLANTED_MESSAGE_TIME then
			title.Text = "BOMB PLANTED"
			title.TextColor3 = if attacking then OWN_COLOR else enemyColor
			subtitle.Text = if attacking then "Protect it until it detonates" else "Defuse it"
		elseif phase == "RoundEnd" or phase == "MatchEnd" then
			local result = if won then "WON" else "LOST"
			title.Text = if phase == "MatchEnd" then `MATCH {result}` else `ROUND {result}`
			title.TextColor3 = if won then OWN_COLOR else enemyColor
			subtitle.Text = if phase == "MatchEnd" and state:GetAttribute("LastReason") ~= "Left"
				then `{ownScore.Text} – {enemyScore.Text}`
				else reasonText(state:GetAttribute("LastReason"), won)
		else
			title.Text = ""
			subtitle.Text = ""
		end
	end)
end

return MatchHud
