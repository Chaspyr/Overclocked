--!strict
-- Everyone an ability can affect: living players, and the practice targets of warmup, which count as enemies.
-- Also tells a team where an enemy stood (the client's Marks draws it), and a player what happened to them.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local AbilityAim = require(Shared.Combat.AbilityAim)
local LagCompensation = require(script.Parent.LagCompensation)
local Remotes = require(script.Parent.Remotes)

-- State holds the ability attributes. A practice target has no player and no state.
export type Target = { Root: BasePart, Player: Player?, State: Humanoid? }
export type Event = "Scanned" | "Tripped" | "Found" | "Grabbed" | "Tangled"

local Targets = {}

local marked: RemoteEvent
local affected: RemoteEvent

function Targets.IsAlive(root: BasePart): boolean
	return root:IsDescendantOf(Workspace) and (root:GetAttribute("Health") or 0) > 0
end

-- Whether a player was eliminated or left.
function Targets.IsOut(player: Player): boolean
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	return player.Parent == nil or root == nil or not Targets.IsAlive(root)
end

function Targets.Living(): { Target }
	local living = {}
	for root in LagCompensation.Targets() do
		if Targets.IsAlive(root) then
			table.insert(living, {
				Root = root,
				Player = Players:GetPlayerFromCharacter(root.Parent),
				State = Abilities.State(root),
			})
		end
	end
	return living
end

function Targets.IsEnemy(owner: Player, target: Target): boolean
	local player = target.Player
	return player == nil or (player ~= owner and (player.Team == nil or player.Team ~= owner.Team))
end

-- Whether no wall stands between a point and the head or the middle of someone.
function Targets.IsInSight(from: Vector3, target: Target, params: RaycastParams): boolean
	for _, point in { target.Root.Position, AbilityAim.Eye(target.Root) } do
		if not Workspace:Raycast(from, point - from, params) then
			return true
		end
	end
	return false
end

-- An effect that is still going never gets shorter.
function Targets.Extend(target: Target, attribute: string, endsAt: number)
	local state = target.State
	if state and endsAt > (state:GetAttribute(attribute) or 0) then
		state:SetAttribute(attribute, endsAt)
	end
end

-- Tells a player what happened to them. The client's Marks has the texts.
function Targets.Tell(target: Target, event: Event)
	if target.Player then
		affected:FireClient(target.Player, event)
	end
end

-- Shows the owner's team, also those who are out, where enemies stand now. The marks don't follow them.
function Targets.Mark(owner: Player, enemies: { Target }, seconds: number, event: Event)
	local positions = {}
	for _, enemy in enemies do
		table.insert(positions, enemy.Root.Position)
		Targets.Tell(enemy, event)

	end
	if #positions == 0 then
		return
	end
	for _, player in Players:GetPlayers() do
		if player == owner or (player.Team ~= nil and player.Team == owner.Team) then
			marked:FireClient(player, positions, seconds, event)
		end
	end
end

function Targets.Start()
	marked = Remotes.Create("Marked")
	affected = Remotes.Create("Affected")
end

return Targets
