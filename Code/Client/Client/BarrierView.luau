--!strict
-- Shows the walls of the buy phase while they are closed.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Barriers = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Simulation"):WaitForChild("Barriers"))

local BarrierView = {}

function BarrierView.Start()
	RunService.RenderStepped:Connect(function()
		for _, wall in Barriers.Walls() do
			wall.LocalTransparencyModifier = if wall.CanCollide then 0 else 1
		end
	end)
end

return BarrierView
