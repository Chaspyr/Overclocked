--!strict
-- Smoke, void walls and slowing fields. The server's AbilityEffects creates them as parts with the attributes
-- Kind ("Vapor", "Blackout" or "Coolant"), StartsAt and EndsAt.

local Workspace = game:GetService("Workspace")

local AbilityConfig = require(script.Parent.Parent.Config.AbilityConfig)

local Zones = {}

Zones.FolderName = "AbilityZones"
-- A field slows players whose root is at most this far above or below its center.
Zones.FieldHeight = 5

local function parts(): { BasePart }
	local folder = Workspace:FindFirstChild(Zones.FolderName)
	return if folder then folder:GetChildren() :: any else {}
end

-- The part of a segment inside a box or sphere around the origin decides whether they touch.
local function segmentTouchesSphere(from: Vector3, to: Vector3, center: Vector3, radius: number): boolean
	local along = to - from
	local length = along:Dot(along)
	local t = if length > 0 then math.clamp((center - from):Dot(along) / length, 0, 1) else 0
	return (from + along * t - center).Magnitude <= radius
end

local function segmentTouchesBox(from: Vector3, to: Vector3, half: Vector3): boolean
	local near, far = 0, 1
	local along = to - from
	for _, axis in { "X", "Y", "Z" } do
		local origin, direction, limit = (from :: any)[axis], (along :: any)[axis], (half :: any)[axis]
		if math.abs(direction) < 1e-6 then
			if math.abs(origin) > limit then
				return false
			end
		else
			local a, b = (-limit - origin) / direction, (limit - origin) / direction
			near = math.max(near, math.min(a, b))
			far = math.min(far, math.max(a, b))
		end
	end
	return near <= far
end

-- The kind of smoke or void that hides `to` from someone at `from`.
local function hiddenBy(from: Vector3, to: Vector3): string?
	for _, part in parts() do
		local kind = part:GetAttribute("Kind")
		if kind == "Vapor" and segmentTouchesSphere(from, to, part.Position, part.Size.X / 2) then
			return kind
		elseif kind == "Blackout" then
			local frame = part.CFrame
			if segmentTouchesBox(frame:PointToObjectSpace(from), frame:PointToObjectSpace(to), part.Size / 2) then
				return kind
			end
		end
	end
	return nil
end

-- Whether smoke or a void wall hides `to` from someone at `from`.
function Zones.SmokeBetween(from: Vector3, to: Vector3): boolean
	return hiddenBy(from, to) ~= nil
end

-- "Vapor" or "Blackout" if the position is inside one.
function Zones.SmokeAt(position: Vector3): string?
	return hiddenBy(position, position)
end

-- Runs inside the simulation. Comparing with the start and end times, instead of waiting for the part to come
-- and go, slows players on the same step on the client and the server.
function Zones.SpeedFactor(position: Vector3, now: number): number
	for _, part in parts() do
		if part:GetAttribute("Kind") == "Coolant" then
			local offset = position - part.Position
			local active = now >= part:GetAttribute("StartsAt") and now < part:GetAttribute("EndsAt")
			local inside = Vector3.new(offset.X, 0, offset.Z).Magnitude <= AbilityConfig.Coolant.Radius
			if active and inside and math.abs(offset.Y) <= Zones.FieldHeight then
				return AbilityConfig.Coolant.SpeedFactor
			end
		end
	end
	return 1
end

return Zones
