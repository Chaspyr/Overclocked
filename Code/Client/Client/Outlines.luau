--!strict
-- A red outline around every enemy we can see, or yellow if chosen in the settings, a blue one around teammates, and
-- a glow on players who dash or redline. They share one Highlight, because the engine shows only one per character.
-- The color of an outline always means the team, so the glow has none.
-- Living teammates always show, also through walls and smoke. Everyone else is hidden by them.
-- Only for show: reads the simulation, never writes to it.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Abilities = require(Shared:WaitForChild("Simulation"):WaitForChild("Abilities"))
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local OtherPlayers = require(script.Parent:WaitForChild("OtherPlayers"))
local Settings = require(script.Parent:WaitForChild("Settings"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))
local ViewLag = require(script.Parent:WaitForChild("ViewLag"))

local NAME = "PlayerOutline"
-- The accent color of Surge, the only agent who glows. Orange is reserved for the bomb.
local GLOW_COLOR = Color3.fromHex("FFC21F")
local GLOW_TRANSPARENCY = 0.6

local Outlines = {}

-- When the last dash of each player ends. The simulation clears this before we have seen the whole dash.
local dashes: { [Humanoid]: number } = setmetatable({}, { __mode = "k" }) :: any

-- `shown` is the moment we see others at, a little in the past. A dash is so short that the current time would miss it.
local function isGlowing(state: Humanoid, shown: number): boolean
	local endsAt = state:GetAttribute("DashEndsAt") or 0
	if endsAt > 0 then
		dashes[state] = endsAt
	end
	local dashEnd = dashes[state] or 0
	return Abilities.IsRedlining(state, shown) or (shown < dashEnd and shown >= dashEnd - AbilityConfig.Dash.Time)
end

-- No color means no team, so no outline.
local function teamColor(player: Player): Color3?
	if OtherPlayers.IsEnemy(player) then
		return Settings.EnemyColors().Outline
	end
	return if OtherPlayers.IsTeammate(player) then OtherPlayers.AllyColor else nil
end

local function remove(character: Model)
	local highlight = character:FindFirstChild(NAME)
	if highlight then
		highlight:Destroy()
	end
end

local function update(character: Model, color: Color3?, throughWalls: boolean, shownTime: number)
	local root = character:FindFirstChild("HumanoidRootPart") :: BasePart?
	local alive = root ~= nil and (root:GetAttribute("Health") or 0) > 0
	local state = if root and alive then Abilities.State(root) else nil
	local glows = state ~= nil and isGlowing(state, shownTime)
	local outlined = color ~= nil and alive
	if not (outlined or glows) then
		remove(character)
		return
	end

	local highlight = character:FindFirstChild(NAME) :: Highlight?
	if highlight == nil then
		local new = Instance.new("Highlight")
		new.Name = NAME
		new.FillColor = GLOW_COLOR
		new.Parent = character
		highlight = new
	end
	local shown = highlight :: Highlight
	if color then
		shown.OutlineColor = color
	end
	shown.DepthMode = if throughWalls then Enum.HighlightDepthMode.AlwaysOnTop else Enum.HighlightDepthMode.Occluded
	shown.OutlineTransparency = if outlined then 0 else 1
	shown.FillTransparency = if glows then GLOW_TRANSPARENCY else 1
end

function Outlines.Start()
	RunService.RenderStepped:Connect(function()
		local shownTime = ViewLag.Time
		for _, player in Players:GetPlayers() do
			local character = player.Character
			if character == nil or player == Players.LocalPlayer then
				continue
			end
			-- We look through the eyes of the player we spectate.
			if player == Spectator.Target then
				remove(character)
			else
				update(character, teamColor(player), OtherPlayers.IsTeammate(player), shownTime)
			end
		end
		-- The practice targets of warmup.
		local range = Workspace:FindFirstChild("TestRange")
		for _, target in if range then range:GetChildren() else {} do
			update(target :: Model, Settings.EnemyColors().Outline, false, shownTime)
		end
	end)
end

return Outlines
