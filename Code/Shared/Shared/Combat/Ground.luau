--!strict
-- Raycasts against the world, ignoring players. For placing things on the ground. The client uses the same ones to
-- show beforehand where an ability lands.

local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")

local MAX_DROP = 200
-- Small things that nothing should land on: thrown abilities, the ends of tripwires, and the practice targets.
local IGNORED = { "AbilityObjects", "TestRange" }

local Ground = {}

function Ground.IgnorePlayers(): RaycastParams
	local characters: { Instance } = {}
	for _, player in Players:GetPlayers() do
		if player.Character then
			table.insert(characters, player.Character)
		end
	end
	for _, name in IGNORED do
		local folder = Workspace:FindFirstChild(name)
		if folder then
			table.insert(characters, folder)
		end
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = characters
	return params
end

-- The ground under a point, or nil over a bottomless drop.
function Ground.Below(position: Vector3): Vector3?
	local result = Workspace:Raycast(position, Vector3.new(0, -MAX_DROP, 0), Ground.IgnorePlayers())
	return if result then result.Position else nil
end

-- A point up to `distance` from `position` along `direction`, stopping short of walls.
function Ground.Ahead(position: Vector3, direction: Vector3, distance: number): Vector3
	local result = Workspace:Raycast(position, direction * (distance + 1), Ground.IgnorePlayers())
	return position + direction * (if result then math.max(0, result.Distance - 1) else distance)
end

return Ground
