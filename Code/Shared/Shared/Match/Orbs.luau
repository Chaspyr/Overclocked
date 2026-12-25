--!strict
-- The two orbs on the map: where they are and whether they can still be captured this round.
-- Workspace.Match has one attribute for each, "Orb" and its name: the UserId of who captured it, or 0.

local MapConfig = require(script.Parent.Parent.Config.MapConfig)
local MatchConfig = require(script.Parent.Parent.Config.MatchConfig)
local MatchState = require(script.Parent.MatchState)

local Orbs = {}

-- From the ground to the middle of the floating part.
Orbs.Height = 3

function Orbs.Attribute(name: string): string
	return "Orb" .. name
end

-- Nobody captured it yet, and the round is being played.
function Orbs.IsFree(name: string): boolean
	local state = MatchState.Get()
	local phase = MatchState.Phase()
	return state ~= nil
		and (phase == "Live" or phase == "Planted")
		and state:GetAttribute(Orbs.Attribute(name)) == 0
end

-- The free orb that a player at this position can reach.
function Orbs.At(position: Vector3): string?
	for name, ground in MapConfig.Orbs do
		local near = (position - ground - Vector3.yAxis * Orbs.Height).Magnitude <= MatchConfig.OrbReach
		if near and Orbs.IsFree(name) then
			return name
		end
	end
	return nil
end

return Orbs
