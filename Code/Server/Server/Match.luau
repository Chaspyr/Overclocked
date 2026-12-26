--!strict
-- Runs the match: teams, phases, scoring and who spawns where.
-- The attributes on Workspace.Match are the only copy of the match state. See Shared/Match/MatchState.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Teams = game:GetService("Teams")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage.Shared
local MapConfig = require(Shared.Config.MapConfig)
local MatchConfig = require(Shared.Config.MatchConfig)
local MatchState = require(Shared.Match.MatchState)
local Rules = require(Shared.Match.Rules)
local AbilityEffects = require(script.Parent.AbilityEffects)
local Agents = require(script.Parent.Agents)
local Bomb = require(script.Parent.Bomb)
local Drops = require(script.Parent.Drops)
local Economy = require(script.Parent.Economy)
local OrbCaptures = require(script.Parent.OrbCaptures)
local Scores = require(script.Parent.Scores)
local Shop = require(script.Parent.Shop)
local ShotResolver = require(script.Parent.ShotResolver)
local Spawner = require(script.Parent.Spawner)
local TestRange = require(script.Parent.TestRange)

local TEAM_COLORS = {
	Alpha = BrickColor.new("Bright blue"),
	Bravo = BrickColor.new("Bright orange"),
}

local Match = {}

local state = Instance.new("Folder")
local teams: { [Rules.TeamName]: Team } = {}

-- Players who spawned for the current round and have not been eliminated since. Clients read it as the attribute InRound,
-- because they don't receive characters that are far away.
local inRound: { [Player]: true } = {}
-- Changes whenever everyone respawns, so a slow spawn from an earlier round is not counted.
local spawnWave = 0
local warmupDownSince: { [Player]: number } = {}

local function isConnected(player: Player): boolean
	return player.Presence == Enum.PlayerPresence.Connected
end

local function isAlive(player: Player): boolean
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if root == nil or humanoid == nil or not root:IsDescendantOf(Workspace) then
		return false
	end
	return humanoid.Health > 0 and (root:GetAttribute("Health") or 1) > 0
end

local function setPhase(phase: MatchState.Phase, endsAt: number)
	state:SetAttribute("PhaseStartedAt", time())
	state:SetAttribute("PhaseEndsAt", endsAt)
	state:SetAttribute("Phase", phase)
end

-- Players without a team go to the smaller one. Anyone beyond two full teams stays without.
local function assignTeams()
	for _, player in Players:GetPlayers() do
		if player.Team == nil then
			local alpha, bravo = #teams.Alpha:GetPlayers(), #teams.Bravo:GetPlayers()
			if math.min(alpha, bravo) < MatchConfig.TeamSize then
				player.Team = if alpha <= bravo then teams.Alpha else teams.Bravo
				Economy.Join(player)
				Agents.JoinTeam(player)
			end
		end
	end
end

-- Only between matches, so nobody changes team while playing.
local function balanceTeams()
	local alpha, bravo = teams.Alpha:GetPlayers(), teams.Bravo:GetPlayers()
	if #alpha - #bravo >= 2 then
		alpha[#alpha].Team = teams.Bravo
		Agents.JoinTeam(alpha[#alpha])
	elseif #bravo - #alpha >= 2 then
		bravo[#bravo].Team = teams.Alpha
		Agents.JoinTeam(bravo[#bravo])
	end
end

local function canStart(): boolean
	for _, player in Players:GetPlayers() do
		if not isConnected(player) then
			return false
		end
	end
	for _, name in Rules.TeamNames do
		if #teams[name]:GetPlayers() < MatchConfig.MinPerTeam then
			return false
		end
	end
	return true
end

local function countAlive()
	for player in inRound do
		if player.Parent == nil or not isAlive(player) then
			inRound[player] = nil
			if player.Parent then
				player:SetAttribute("InRound", false)
				Agents.AddPoint(player)
				Scores.Out(player)
			end
			Drops.DropOnElimination(player)
		end
	end
	for _, name in Rules.TeamNames do
		local count = 0
		for _, player in teams[name]:GetPlayers() do
			if inRound[player] then
				count += 1
			end
		end
		state:SetAttribute(name .. "Alive", count)
	end
end

-- Clients only receive the world around their focus, normally their own character. Players who are out get
-- a living teammate as focus, or they would have nothing to spectate.
local function updateFocus()
	for _, player in Players:GetPlayers() do
		local focus: BasePart? = nil
		if not isAlive(player) then
			for other in inRound do
				if player.Team == nil or other.Team == player.Team then
					focus = other.Character and other.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
					break
				end
			end
		end
		if player.ReplicationFocus ~= focus then
			player.ReplicationFocus = focus
		end
	end
end

local function spawnPoint(side: Rules.Side, index: number, count: number): CFrame
	local spawn = MapConfig.Spawns[side]
	local steps = index - (count + 1) / 2
	return CFrame.lookAlong(spawn.Center + spawn.Step * steps, spawn.Facing)
end

-- A random place in the start line of the player's team, for warmup.
local function anySpawnPoint(player: Player): CFrame
	local team = player.Team
	local side: Rules.Side = if team then Rules.SideOf(team.Name :: Rules.TeamName, 1) else "Attack"
	return spawnPoint(side, math.random(MatchConfig.TeamSize), MatchConfig.TeamSize)
end

local function spawnForWarmup(player: Player, at: CFrame?)
	local character = Spawner.Spawn(player, at or anySpawnPoint(player))
	if character then
		Agents.EquipForWarmup(player, character)
		Shop.EquipForWarmup(player, character)
	end
end

local function startWarmup()
	spawnWave += 1
	table.clear(inRound)
	table.clear(warmupDownSince)
	for _, name in { "Round", "AlphaScore", "BravoScore", "AlphaAlive", "BravoAlive" } do
		state:SetAttribute(name, 0)
	end
	state:SetAttribute("Attacker", Rules.Attacker(1))
	state:SetAttribute("LastWinner", "")
	state:SetAttribute("LastReason", "")
	setPhase("Warmup", 0)
	Bomb.Reset()
	OrbCaptures.Reset()
	Drops.Reset()
	AbilityEffects.Reset()
	Scores.Reset()
	Agents.StartWarmup()
	TestRange.SetActive(true)
	for _, player in Players:GetPlayers() do
		player.ReplicationFocus = nil
		if isConnected(player) then
			task.spawn(spawnForWarmup, player)
		end
	end
end

local function startRound(now: number)
	local round = state:GetAttribute("Round") + 1
	spawnWave += 1
	local wave = spawnWave
	Economy.StartRound(round)
	local reset = Rules.IsFirstOfHalf(round) or Rules.IsOvertime(round)
	Shop.StartRound(inRound, reset)
	Agents.StartRound(inRound, reset)
	Scores.StartRound()
	table.clear(inRound)
	OrbCaptures.Reset()
	Drops.Reset()
	AbilityEffects.Reset()
	state:SetAttribute("Round", round)
	state:SetAttribute("Attacker", Rules.Attacker(round))
	setPhase("Buy", now + Rules.BuyTime(round))
	Bomb.StartRound(teams[Rules.Attacker(round)]:GetPlayers())

	for _, name in Rules.TeamNames do
		local side = Rules.SideOf(name, round)
		local members = teams[name]:GetPlayers()
		for index, player in members do
			task.spawn(function()
				local character = Spawner.Spawn(player, spawnPoint(side, index, #members))
				if character and wave == spawnWave then
					Agents.EquipForRound(player, character)
					Shop.EquipForRound(player, character)
					inRound[player] = true
					player:SetAttribute("InRound", true)
				end
			end)
		end
	end
end

local function endRound(winner: Rules.TeamName, reason: Rules.Reason, now: number)
	state:SetAttribute(winner .. "Score", state:GetAttribute(winner .. "Score") + 1)
	state:SetAttribute("LastWinner", winner)
	state:SetAttribute("LastReason", reason)
	Economy.PayRound(winner)
	if reason == "Detonated" then
		Bomb.Detonate()
	end
	setPhase("RoundEnd", now + MatchConfig.RoundEndTime)
end

local function updateWarmup(now: number)
	for _, player in Players:GetPlayers() do
		if not isConnected(player) or Spawner.IsLoading(player) then
			continue
		elseif isAlive(player) then
			warmupDownSince[player] = nil
		elseif player.Character == nil then
			task.spawn(spawnForWarmup, player)
		else
			local since = warmupDownSince[player] or now
			warmupDownSince[player] = since
			if now - since >= MatchConfig.WarmupRespawnTime then
				warmupDownSince[player] = nil
				task.spawn(spawnForWarmup, player)
			end
		end
	end

	balanceTeams()
	local endsAt = state:GetAttribute("PhaseEndsAt")
	if not canStart() then
		if endsAt ~= 0 then
			state:SetAttribute("PhaseEndsAt", 0)
		end
	elseif endsAt == 0 then
		state:SetAttribute("PhaseEndsAt", now + MatchConfig.StartCountdown)
	elseif now >= endsAt then
		TestRange.SetActive(false)
		startRound(now)
	end
end

-- Ends the match when a whole team has left. Returns true if it did.
local function endIfAbandoned(now: number): boolean
	local alpha, bravo = #teams.Alpha:GetPlayers(), #teams.Bravo:GetPlayers()
	if alpha > 0 and bravo > 0 then
		return false
	end
	if alpha == 0 and bravo == 0 then
		startWarmup()
	else
		state:SetAttribute("LastWinner", if alpha > 0 then "Alpha" else "Bravo")
		state:SetAttribute("LastReason", "Left")
		setPhase("MatchEnd", now + MatchConfig.MatchEndTime)
	end
	return true
end

local function update()
	local now = time()
	local phase = MatchState.Phase()
	assignTeams()
	Drops.Update()
	Agents.Update()
	OrbCaptures.Update()
	AbilityEffects.Update()
	Scores.Update()

	if phase == "Warmup" then
		updateWarmup(now)
		return
	end

	countAlive()
	updateFocus()
	local timeUp = now >= state:GetAttribute("PhaseEndsAt")
	if phase == "MatchEnd" then
		if timeUp then
			startWarmup()
		end
		return
	end
	if endIfAbandoned(now) then
		return
	end

	local attacker = state:GetAttribute("Attacker") :: Rules.TeamName
	local defender = Rules.Other(attacker)
	local bombEvent: Bomb.Event? = nil
	if phase ~= "RoundEnd" then
		local actor: Player? = nil
		bombEvent, actor = Bomb.Update(phase, inRound, teams[attacker]:GetPlayers())
		if bombEvent and actor then
			Agents.AddPoint(actor)
		end
	end

	if phase == "Buy" then
		if timeUp then
			setPhase("Live", state:GetAttribute("PhaseEndsAt") + MatchConfig.RoundTime)
		end
	elseif phase == "Live" or phase == "Planted" then
		if bombEvent == "Planted" then
			phase = "Planted"
			timeUp = false
			setPhase("Planted", now + MatchConfig.BombTime)
			Economy.PayPlant(attacker)
		end
		local side, reason = Rules.RoundResult({
			AttackersAlive = state:GetAttribute(attacker .. "Alive"),
			DefendersAlive = state:GetAttribute(defender .. "Alive"),
			TimeUp = timeUp,
			Planted = phase == "Planted",
			Defused = bombEvent == "Defused",
		})
		if side and reason then
			endRound(if side == "Attack" then attacker else defender, reason, now)
		end
	elseif phase == "RoundEnd" and timeUp then
		if Rules.MatchWinner(state:GetAttribute("AlphaScore"), state:GetAttribute("BravoScore")) then
			setPhase("MatchEnd", now + MatchConfig.MatchEndTime)
		else
			startRound(now)
		end
	end
end

function Match.Start()
	for _, name in Rules.TeamNames do
		local team = Instance.new("Team")
		team.Name = name
		team.TeamColor = TEAM_COLORS[name]
		team.AutoAssignable = false
		team.Parent = Teams
		teams[name] = team
	end
	state.Name = MatchState.FolderName
	state.Parent = Workspace
	Shop.Start()
	Agents.Start()
	Bomb.Start()
	OrbCaptures.Start()
	Scores.Start()
	startWarmup()

	ShotResolver.OnDamage = Scores.Damaged
	ShotResolver.OnElimination = function(player, victim, weapon, head)
		Scores.Eliminated(player, victim, weapon, head)
		if MatchState.Phase() ~= "Warmup" then
			Economy.PayElimination(player)
			Agents.AddPoint(player)
		end
		Agents.OnElimination(player)
	end
	Agents.OnAgentChanged = function(player)
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		task.spawn(spawnForWarmup, player, if root then root.CFrame else nil)
	end
	Players.PlayerRemoving:Connect(function(player)
		inRound[player] = nil
		warmupDownSince[player] = nil
	end)
	RunService.PostSimulation:Connect(update)
end

return Match
