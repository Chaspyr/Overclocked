--!strict
-- Decides which moment of server time this client shows other players at, and reports it as an input.
-- The server rewinds to that moment when it checks this client's shots.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Gunplay = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Simulation"):WaitForChild("Gunplay"))

-- Server state arrives in bursts, often 2 or 3 steps at once. Showing a slightly older moment keeps movement smooth.
local DELAY = 0.04
local CORRECTION_SPEED = 3
local MAX_ERROR = 0.25

local ViewLag = {}

-- The server time we show others at.
ViewLag.Time = 0
-- Seconds between that and our own predicted time. Only for display.
ViewLag.Current = 0

local clock: Instance
local binding: InputBinding

function ViewLag.Start()
	clock = Workspace:WaitForChild("ServerClock")
	local context = Players.LocalPlayer:WaitForChild("GameplayContext")
	binding = context:WaitForChild("ViewTimeAction"):WaitForChild("ScriptBinding") :: InputBinding
end

-- Call every frame, before drawing others.
function ViewLag.Update(deltaTime: number)
	local newest = clock:GetAttribute("Time")
	local goal = newest - DELAY
	local shown = ViewLag.Time + deltaTime
	if math.abs(goal - shown) > MAX_ERROR then
		ViewLag.Time = math.max(goal, 0)
	else
		shown += (goal - shown) * (1 - math.exp(-CORRECTION_SPEED * deltaTime))
		-- Never show a moment that has not arrived yet, and never go back in time.
		ViewLag.Time = math.max(math.min(shown, newest), ViewLag.Time)
	end
	ViewLag.Current = math.max(0, time() - ViewLag.Time)
	binding:Fire(ViewLag.Time % Gunplay.ViewTimeWrap)
end

return ViewLag
