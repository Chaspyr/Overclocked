--!strict
-- Gives an Overclock point to whoever captures an orb. Each orb can be captured once per round.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local HoldUse = require(Shared.Simulation.HoldUse)
local MapConfig = require(Shared.Config.MapConfig)
local MatchState = require(Shared.Match.MatchState)
local Orbs = require(Shared.Match.Orbs)
local Agents = require(script.Parent.Agents)

local OrbCaptures = {}

-- Finished holds from the simulation, handled after the step.
local completed: { Player } = {}

function OrbCaptures.Reset()
	table.clear(completed)
	for name in MapConfig.Orbs do
		(MatchState.Get() :: Folder):SetAttribute(Orbs.Attribute(name), 0)
	end
end

-- Call once after every step. If two players finish in the same step, only the first gets the orb.
function OrbCaptures.Update()
	for _, player in completed do
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local name = if root then Orbs.At(root.Position) else nil
		if name then
			(MatchState.Get() :: Folder):SetAttribute(Orbs.Attribute(name), player.UserId)
			Agents.AddPoint(player)
		end
	end
	table.clear(completed)
end

function OrbCaptures.Start()
	HoldUse.OnServerComplete.Orb = function(player)
		table.insert(completed, player)
	end
end

return OrbCaptures
