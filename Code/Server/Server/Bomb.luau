--!strict
-- The bomb: who carries it, where it lies, planting, defusing and detonating.
-- Match owns the round and asks this module every step what happened to the bomb. The client's BombView shows it.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local HoldUse = require(Shared.Simulation.HoldUse)
local MatchConfig = require(Shared.Config.MatchConfig)
local MatchState = require(Shared.Match.MatchState)
local Sites = require(Shared.Match.Sites)
local Ground = require(Shared.Combat.Ground)

export type Event = "Planted" | "Defused"

local Bomb = {}

local random = Random.new()
-- Finished holds from the simulation, handled after the step.
local completed: { { Player: Player, Kind: HoldUse.Kind } } = {}
-- Where the carrier last stood on the ground. Kept off the attributes, because those reach every client.
local lastPosition: Vector3? = nil

local function get(name: string): any
	return (MatchState.Get() :: Folder):GetAttribute(name)
end

local function set(name: string, value: any)
	(MatchState.Get() :: Folder):SetAttribute(name, value)
end

local function rootOf(player: Player): BasePart?
	return player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
end

local function groundBelow(root: BasePart): Vector3
	return Ground.Below(root.Position) or root.Position - Vector3.new(0, 3, 0)
end

local function give(player: Player)
	set("BombState", "Carried")
	set("BombHolder", player.UserId)
	lastPosition = nil
end

function Bomb.Reset()
	table.clear(completed)
	lastPosition = nil
	set("BombState", "None")
	set("BombHolder", 0)
	set("BombPosition", Vector3.zero)
	set("BombSite", "")
	set("DefuseCheckpoint", 0)
end

function Bomb.StartRound(attackers: { Player })
	Bomb.Reset()
	if #attackers > 0 then
		give(attackers[random:NextInteger(1, #attackers)])
	end
end

local function handleCompleted(phase: MatchState.Phase): (Event?, Player?)
	local event: Event? = nil
	local actor: Player? = nil
	for _, done in completed do
		local root = rootOf(done.Player)
		if done.Kind == "Plant" then
			local carrying = get("BombState") == "Carried" and get("BombHolder") == done.Player.UserId
			if phase == "Live" and carrying and root then
				set("BombState", "Planted")
				set("BombHolder", 0)
				set("BombSite", Sites.At(root.Position) or "")
				set("BombPosition", groundBelow(root))
				event, actor = "Planted", done.Player
			end
		elseif phase == "Planted" and get("BombState") == "Planted" then
			set("BombState", "Defused")
			event, actor = "Defused", done.Player
		end
	end
	table.clear(completed)
	return event, actor
end

local function updateCarried(phase: MatchState.Phase, inRound: { [Player]: true }, attackers: { Player })
	local holder = Players:GetPlayerByUserId(get("BombHolder"))
	if holder and inRound[holder] then
		local root = rootOf(holder)
		local humanoid = holder.Character and holder.Character:FindFirstChildOfClass("Humanoid")
		if root and (lastPosition == nil or (humanoid and humanoid.FloorMaterial ~= Enum.Material.Air)) then
			lastPosition = groundBelow(root)
		end
		return
	end
	-- The carrier may still be spawning during the buy phase.
	if phase == "Buy" and holder then
		return
	end
	if phase ~= "Buy" and lastPosition then
		set("BombState", "Dropped")
		set("BombHolder", 0)
		set("BombPosition", lastPosition)
		return
	end
	-- The carrier left or never spawned, so someone else gets it.
	for _, player in attackers do
		if player ~= holder and inRound[player] then
			give(player)
			return
		end
	end
end

local function updateDropped(inRound: { [Player]: true }, attackers: { Player })
	for _, player in attackers do
		local root = inRound[player] and rootOf(player)
		if root and (root.Position - get("BombPosition")).Magnitude <= MatchConfig.PickupReach then
			give(player)
			return
		end
	end
end

local function updateCheckpoint(inRound: { [Player]: true })
	local half = MatchConfig.DefuseTime / 2
	if get("DefuseCheckpoint") >= half then
		return
	end
	for player in inRound do
		local root = rootOf(player)
		if root and root:GetAttribute("UseKind") == "Defuse" and time() - root:GetAttribute("UseStartedAt") >= half then
			set("DefuseCheckpoint", half)
			return
		end
	end
end

-- Call once after every step of a round. Returns what just happened to the bomb, if anything, and who did it.
function Bomb.Update(phase: MatchState.Phase, inRound: { [Player]: true }, attackers: { Player }): (Event?, Player?)
	local event, actor = handleCompleted(phase)
	local bomb = get("BombState")
	if bomb == "Carried" then
		updateCarried(phase, inRound, attackers)
	elseif bomb == "Dropped" then
		updateDropped(inRound, attackers)
	elseif bomb == "Planted" then
		updateCheckpoint(inRound)
	end
	return event, actor
end

function Bomb.Detonate()
	set("BombState", "Detonated")
	for _, player in Players:GetPlayers() do
		local root = rootOf(player)
		if root and (root.Position - get("BombPosition")).Magnitude <= MatchConfig.BlastRadius then
			root:SetAttribute("Health", 0)
		end
	end
end

function Bomb.Start()
	for _, kind: HoldUse.Kind in { "Plant" :: HoldUse.Kind, "Defuse" } do
		HoldUse.OnServerComplete[kind] = function(player)
			table.insert(completed, { Player = player, Kind = kind })
		end
	end
end

return Bomb
