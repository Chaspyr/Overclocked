--!strict
-- The walls that hold both teams during the buy phase. Runs inside the simulation, before the players move.
-- The client predicts the walls too, so they open on the same step for the player and the server.
-- One set of walls is enough: a team can only reach its own.

local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local MatchState = require(script.Parent.Parent.Match.MatchState)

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
	task.spawn(function()
		local folder = Workspace:WaitForChild("Map"):WaitForChild("Barriers")
		local function predict(wall: Instance)
			-- Anchored parts are never predicted by themselves.
			RunService:SetPredictionMode(wall, Enum.PredictionMode.On)
		end
		folder.ChildAdded:Connect(predict)
		for _, wall in folder:GetChildren() do
			predict(wall)
		end
	end)
end

function Barriers.Simulate(_dt: number)
	local closed = MatchState.IsBuying(time())
	for _, wall in Barriers.Walls() do
		if wall.CanCollide ~= closed and RunService:GetPredictionStatus(wall) ~= Enum.PredictionStatus.None then
			wall.CanCollide = closed
		end
	end
end

return Barriers
