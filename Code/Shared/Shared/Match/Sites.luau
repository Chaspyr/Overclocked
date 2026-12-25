--!strict
-- Which bomb site a position is in.

local MapConfig = require(script.Parent.Parent.Config.MapConfig)

local MAX_HEIGHT = 10

local Sites = {}

function Sites.At(position: Vector3): string?
	for name, site in MapConfig.BombSites do
		local offset = position - site.Center
		local inside = math.abs(offset.X) <= site.Size.X / 2 and math.abs(offset.Z) <= site.Size.Y / 2
		if inside and offset.Y >= 0 and offset.Y <= MAX_HEIGHT then
			return name
		end
	end
	return nil
end

return Sites
