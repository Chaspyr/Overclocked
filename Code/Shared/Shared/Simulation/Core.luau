--!strict
-- The one entry point for gameplay simulation, started on both the client and the server.
-- Mechanics live in group modules. A group may have:
--   Actions         input actions it needs, added to every player's GameplayContext
--   Start()         one-time setup, outside the simulation
--   Simulate(dt)    once per step, before the players
--   SimulatePlayer(player, humanoid, root, context, dt)   per step, for each predicted player

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local CONTEXT_NAME = "GameplayContext"

local GROUPS: { any } = {
	-- Keys that only the interface listens to.
	{
		Actions = {
			-- Any menu, for devices without a key for each one.
			{ Name = "MenuAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.ButtonSelect } },
			{ Name = "BuyMenuAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.B } },
			{ Name = "AgentMenuAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.N } },
			-- Held to look at the scoreboard while playing.
			{ Name = "ScoreMenuAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.Tab } },
			{ Name = "SettingsMenuAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.P } },
		},
	},
	require(script.Parent.Barriers),
	require(script.Parent.HoldUse),
	require(script.Parent.Abilities),
	require(script.Parent.Movement),
	require(script.Parent.Gunplay),
}

local Core = {}

local function ensureInputContext(player: Player)
	if player:FindFirstChild(CONTEXT_NAME) then
		return
	end
	local context = Instance.new("InputContext")
	context.Name = CONTEXT_NAME
	for _, group in GROUPS do
		for _, spec in group.Actions or {} do
			local action = Instance.new("InputAction")
			action.Name = spec.Name
			action.Type = spec.Type
			for _, key in spec.Keys or {} do
				local binding = Instance.new("InputBinding")
				binding.KeyCode = key
				binding.Parent = action
			end
			if spec.Scriptable then
				local binding = Instance.new("InputBinding")
				binding.Name = "ScriptBinding"
				binding.Type = Enum.InputBindingType.Scriptable
				binding.Parent = action
			end
			action.Parent = context
		end
	end
	context.Parent = player
end

local function simulate(deltaTime: number)
	for _, group in GROUPS do
		if group.Simulate then
			group.Simulate(deltaTime)
		end
	end
	-- A client only has input for its own player, so it simulates nobody else.
	for _, player in if RunService:IsServer() then Players:GetPlayers() else { Players.LocalPlayer } do
		local character = player.Character
		if character == nil then
			continue
		end
		local root = character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local humanoid = character:FindFirstChildOfClass("Humanoid")
		local context = player:FindFirstChild(CONTEXT_NAME)
		if root == nil or humanoid == nil or context == nil then
			continue
		end
		if RunService:GetPredictionStatus(root) == Enum.PredictionStatus.None then
			continue
		end
		for _, group in GROUPS do
			if group.SimulatePlayer then
				group.SimulatePlayer(player, humanoid, root, context, deltaTime)
			end
		end
	end
end

-- `sideGroups` are groups that exist on one side only, such as the server's lag compensation.
function Core.Start(sideGroups: { any }?)
	for _, group in sideGroups or {} do
		table.insert(GROUPS, group)
	end
	for _, group in GROUPS do
		if group.Start then
			group.Start()
		end
	end
	if RunService:IsServer() then
		Players.PlayerAdded:Connect(ensureInputContext)
		for _, player in Players:GetPlayers() do
			ensureInputContext(player)
		end
	end
	RunService:BindToSimulation(simulate, Enum.StepFrequency.Hz60)
end

return Core
