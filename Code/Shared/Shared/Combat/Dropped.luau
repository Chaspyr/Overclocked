--!strict
-- Finds weapons lying on the ground. The server's Drops module creates them, as parts with the attributes
-- Weapon (weapon id) and Ammo. The client uses this for the pickup prompt and the server for the pickup itself.

local Workspace = game:GetService("Workspace")

local MatchConfig = require(script.Parent.Parent.Config.MatchConfig)

local Dropped = {}

Dropped.FolderName = "DroppedWeapons"

-- The closest dropped weapon within reach of a character at `position`.
function Dropped.Nearest(position: Vector3): BasePart?
	local folder = Workspace:FindFirstChild(Dropped.FolderName)
	local best: BasePart? = nil
	local bestDistance = MatchConfig.PickupReach
	for _, part in if folder then folder:GetChildren() else {} do
		if part:IsA("BasePart") then
			local distance = (part.Position - position).Magnitude
			if distance <= bestDistance then
				best, bestDistance = part, distance
			end
		end
	end
	return best
end

return Dropped
