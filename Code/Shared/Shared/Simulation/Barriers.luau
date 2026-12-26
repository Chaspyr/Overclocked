--!strict
-- Walls that become solid or open at an exact moment: those that hold both teams during the buy phase, and the Barriers
-- of Patch, which are solid once they have unfolded. Runs inside the simulation, before the players move.
-- The client predicts the walls too, so they change on the same step for the player and the server.
-- One set of walls is enough: a team can only reach its own.

local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local MatchState = require(script.Parent.Parent.Match.MatchState)
local Zones = require(script.Parent.Parent.Combat.Zones)

-- The wall of Patch, and the invisible part above it that keeps players from climbing over.
local PLACED: { [string]: true } = { Barrier = true, BarrierTop = true }

local Barriers = {}

function Barriers.Walls(): { BasePart }
	local map = Workspace:FindFirstChild("Map")
	local folder = map and map:FindFirstChild("Barriers")
	return if folder then folder:GetChildren() :: { any } else {}
end

function Barriers.Start()
	if RunService:IsServer() then
		return
	end
	local function predict(wall: Instance)
		-- Anchored parts are never predicted by themselves.
		RunService:SetPredictionMode(wall, Enum.PredictionMode.On)
	end
	task.spawn(function()
		local zones = Workspace:WaitForChild(Zones.FolderName)
		local function added(part: Instance)
			if PLACED[part:GetAttribute("Kind") or ""] then
				predict(part)
			end
		end
		zones.ChildAdded:Connect(added)
		for _, part in zones:GetChildren() do
			added(part)
		end
	end)
	task.spawn(function()
		local folder = Workspace:WaitForChild("Map"):WaitForChild("Barriers")
		folder.ChildAdded:Connect(predict)
		for _, wall in folder:GetChildren() do
			predict(wall)
		end
	end)
end

local function setSolid(wall: BasePart, solid: boolean)
	if wall.CanCollide ~= solid and RunService:GetPredictionStatus(wall) ~= Enum.PredictionStatus.None then
		wall.CanCollide = solid
	end
end

function Barriers.Simulate(_dt: number)
	local now = time()
	local closed = MatchState.IsBuying(now)
	for _, wall in Barriers.Walls() do
		setSolid(wall, closed)
	end
	local zones = Workspace:FindFirstChild(Zones.FolderName)
	for _, part in if zones then zones:GetChildren() else {} do
		if PLACED[part:GetAttribute("Kind") or ""] then
			setSolid(part :: BasePart, now >= part:GetAttribute("StartsAt"))
		end
	end
end

return Barriers
