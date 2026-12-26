--!strict
-- Which agent each player has, their ability charges and their Overclock points.
-- Attributes on the Player: Agent, AgentChosen (by the player), AgentLocked (the match has started), OverclockPoints,
-- and BoughtBasic (charges bought this round).
-- The attributes on the character are described in Shared/Simulation/Abilities.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local AbilityConfig = require(Shared.Config.AbilityConfig)
local AgentConfig = require(Shared.Config.Agents)
local AgentPicks = require(Shared.Match.AgentPicks)
local MatchState = require(Shared.Match.MatchState)
local AbilityEffects = require(script.Parent.AbilityEffects)
local Economy = require(script.Parent.Economy)
local Remotes = require(script.Parent.Remotes)
local Shop = require(script.Parent.Shop)

local Agents = {}

-- Set by Match. Called when a living player gets another agent during warmup, to give them that body.
Agents.OnAgentChanged = nil :: ((player: Player) -> ())?

-- Unused basic charges that survivors take to the next round.
local kept: { [Player]: number } = {}
-- Eliminations since the signature was last used up or regained.
local eliminations: { [Player]: number } = {}
-- Abilities used in the simulation, handled after the step.
local used: { Abilities.Use } = {}

-- The Humanoid holds the ability attributes. Returns nil for a player who is out.
local function livingState(player: Player): Humanoid?
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	return if root and (root:GetAttribute("Health") or 0) > 0 then Abilities.State(root) else nil
end

local function agentOf(player: Player): AgentConfig.Agent
	return AgentConfig[player:GetAttribute("Agent") or AbilityConfig.DefaultAgent]
end

local function refresh(player: Player, state: Humanoid)
	local ready = MatchState.Phase() == "Warmup"
		or (player:GetAttribute("OverclockPoints") or 0) >= agentOf(player).Overclock.Points
	state:SetAttribute("OverclockReady", ready)
end

local function equip(player: Player, state: Humanoid, basicCharges: number)
	eliminations[player] = 0
	state:SetAttribute("Agent", player:GetAttribute("Agent"))
	state:SetAttribute("Signature", agentOf(player).Signature.Charges)
	state:SetAttribute("SignatureBackAt", 0)
	state:SetAttribute("Basic", basicCharges)
	refresh(player, state)
end

local function equipCharacter(player: Player, character: Model, basicCharges: number)
	local state = character:FindFirstChildOfClass("Humanoid")
	if state then
		equip(player, state, basicCharges)
	end
end

function Agents.EquipForWarmup(player: Player, character: Model)
	equipCharacter(player, character, agentOf(player).Basic.Charges)
end

function Agents.EquipForRound(player: Player, character: Model)
	-- The agent stays the same for the rest of the match.
	player:SetAttribute("AgentLocked", true)
	equipCharacter(player, character, kept[player] or 0)
end

function Agents.StartWarmup()
	table.clear(kept)
	for _, player in Players:GetPlayers() do
		player:SetAttribute("AgentLocked", false)
		player:SetAttribute("OverclockPoints", 0)
		player:SetAttribute("BoughtBasic", 0)
	end
end

-- Call before everyone respawns. Survivors keep unused basic charges, unless `reset` is set.
function Agents.StartRound(survivors: { [Player]: true }, reset: boolean)
	table.clear(kept)
	for _, player in Players:GetPlayers() do
		player:SetAttribute("BoughtBasic", 0)
		local state = livingState(player)
		if state and survivors[player] and not reset then
			kept[player] = state:GetAttribute("Basic") or 0
		end
	end
end

function Agents.AddPoint(player: Player)
	local most = agentOf(player).Overclock.Points
	player:SetAttribute("OverclockPoints", math.min((player:GetAttribute("OverclockPoints") or 0) + 1, most))
	local state = livingState(player)
	if state then
		refresh(player, state)
	end
end

-- Eliminations earn back a used signature, extend Redline, and refresh Loop during his Refresh.
function Agents.OnElimination(player: Player)
	local state = livingState(player)
	if state == nil then
		return
	end
	if Abilities.IsRedlining(state, time()) then
		state:SetAttribute("RedlineEndsAt", state:GetAttribute("RedlineEndsAt") + AbilityConfig.Redline.PerElimination)
	end
	local root = state.Parent and state.Parent:FindFirstChild("HumanoidRootPart") :: BasePart?
	if root and Abilities.IsRefreshing(state, time()) then
		Shop.Refresh(root, AbilityConfig.Refresh.Health)
		-- For the sound, also when his health was already full.
		state:SetAttribute("RefreshedAt", time())
	end
	local signature = agentOf(player).Signature
	local charges = state:GetAttribute("Signature") or 0
	if signature.RegainEliminations and charges < signature.Charges then
		eliminations[player] = (eliminations[player] or 0) + 1
		if eliminations[player] >= signature.RegainEliminations then
			eliminations[player] = 0
			state:SetAttribute("Signature", charges + 1)
		end
	end
end

local function give(player: Player, id: string)
	if player:GetAttribute("Agent") == id then
		return
	end
	player:SetAttribute("Agent", id)
	if livingState(player) and MatchState.Phase() == "Warmup" and Agents.OnAgentChanged then
		Agents.OnAgentChanged(player)
	end
end

-- Teammates who have this player's agent without having chosen it get another one.
local function makeRoom(player: Player)
	for _, other in AgentPicks.TeammatesWith(player, player:GetAttribute("Agent")) do
		give(other, AgentPicks.FirstFree(other))
	end
end

local function choose(player: Player, id: unknown)
	if typeof(id) ~= "string" or AgentConfig[id] == nil then
		return
	end
	if player:GetAttribute("AgentLocked") or AgentPicks.TakenBy(player, id) then
		return
	end
	player:SetAttribute("AgentChosen", true)
	give(player, id)
	makeRoom(player)
end

-- Call right after a player gets a team or goes to the other one. Whoever chose an agent there first keeps it.
function Agents.JoinTeam(player: Player)
	local id = player:GetAttribute("Agent") or AbilityConfig.DefaultAgent
	if AgentPicks.IsKept(player) and AgentPicks.TakenBy(player, id) == nil then
		makeRoom(player)
	elseif #AgentPicks.TeammatesWith(player, id) > 0 then
		player:SetAttribute("AgentChosen", false)
		give(player, AgentPicks.FirstFree(player))
	else
		give(player, id)
	end
end

-- Buys one charge of the basic ability. With no room for more, it refunds the ones bought this round.
local function buyCharge(player: Player)
	local state = livingState(player)
	if state == nil or MatchState.Phase() == "Warmup" then
		return
	end
	if not (MatchState.IsBuying(time()) and Shop.IsEquipped(player)) then
		return
	end
	local basic = agentOf(player).Basic
	local charges = state:GetAttribute("Basic") or 0
	local bought = player:GetAttribute("BoughtBasic") or 0
	if charges >= basic.Charges then
		state:SetAttribute("Basic", charges - bought)
		player:SetAttribute("BoughtBasic", 0)
		Economy.Add(player, bought * basic.Price)
	elseif Economy.Get(player) >= basic.Price then
		state:SetAttribute("Basic", charges + 1)
		player:SetAttribute("BoughtBasic", bought + 1)
		Economy.Add(player, -basic.Price)
	end
end

-- Some signatures come back after a while. The next charge only starts once this one is back.
local function regainOverTime(now: number)
	for _, player in Players:GetPlayers() do
		local state = livingState(player)
		local signature = agentOf(player).Signature
		local charges = if state then state:GetAttribute("Signature") or signature.Charges else signature.Charges
		if state == nil or signature.RegainTime == nil or charges >= signature.Charges then
			continue
		end
		local backAt = state:GetAttribute("SignatureBackAt") or 0
		if backAt == 0 then
			state:SetAttribute("SignatureBackAt", now + signature.RegainTime)
		elseif now >= backAt then
			state:SetAttribute("Signature", charges + 1)
			state:SetAttribute("SignatureBackAt", 0)
		end
	end
end

-- During warmup, used abilities come back shortly after the last use.
local function refillForWarmup(now: number)
	for _, player in Players:GetPlayers() do
		local state = livingState(player)
		if state == nil or state:GetAttribute("Agent") == nil then
			continue
		end
		local agent = agentOf(player)
		local full = state:GetAttribute("Signature") == agent.Signature.Charges
			and state:GetAttribute("Basic") == agent.Basic.Charges
			and state:GetAttribute("OverclockReady") == true
		local lastUse = (state:GetAttribute("AbilityReadyAt") or 0) - AbilityConfig.UseDelay
		if not full and now >= lastUse + AbilityConfig.WarmupRefill then
			equip(player, state, agent.Basic.Charges)
		end
	end
end

-- Call once after every step.
function Agents.Update()
	for _, use in used do
		if use.Slot == "Overclock" then
			use.Player:SetAttribute("OverclockPoints", 0)
		end
		AbilityEffects.Create(use)
	end
	table.clear(used)
	regainOverTime(time())
	if MatchState.Phase() == "Warmup" then
		refillForWarmup(time())
	end
end

local function join(player: Player)
	-- Match may have given this player a team already, and with it an agent.
	player:SetAttribute("Agent", player:GetAttribute("Agent") or AbilityConfig.DefaultAgent)
	player:SetAttribute("OverclockPoints", 0)
	player:SetAttribute("BoughtBasic", 0)
end

function Agents.Start()
	Abilities.OnServerUse = function(use)
		table.insert(used, use)
	end
	Remotes.Create("ChooseAgent").OnServerEvent:Connect(choose)
	Remotes.Create("BuyCharge").OnServerEvent:Connect(buyCharge)
	Players.PlayerAdded:Connect(join)
	for _, player in Players:GetPlayers() do
		join(player)
	end
	Players.PlayerRemoving:Connect(function(player)
		kept[player] = nil
		eliminations[player] = nil
	end)
end

return Agents
