--!strict
-- Everything an ability leaves on the map: smoke, void walls, signs, domes, slowing and silent fields, tripwires, barriers,
-- screens and waves. The server's AbilityParts creates them as parts with the attributes Kind (the id of the ability), StartsAt and EndsAt.

local Workspace = game:GetService("Workspace")

local AbilityConfig = require(script.Parent.Parent.Config.AbilityConfig)

local Zones = {}

Zones.FolderName = "AbilityZones"
-- Thrown abilities and the ends of tripwires. Rays for sight and placing ignore them, but bullets hit them, see Ground.
Zones.ObjectsFolderName = "AbilityObjects"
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

-- What hides `to` from someone at `from`: smoke, a void wall, a sign or the wall of a dome.
local function hiddenBy(from: Vector3, to: Vector3): string?
	for _, part in parts() do
		local kind = part:GetAttribute("Kind")
		if kind == "Vapor" and segmentTouchesSphere(from, to, part.Position, part.Size.X / 2) then
			return kind
		elseif kind == "Incognito" then
			local center, radius = part.Position, part.Size.X / 2
			local isInside = (from - center).Magnitude <= radius
			-- Inside, everyone sees everyone. Only its wall hides something.
			if isInside ~= ((to - center).Magnitude <= radius) then
				return kind
			elseif not isInside and segmentTouchesSphere(from, to, center, radius) then
				return kind
			end
		elseif kind == "Blackout" or kind == "PopUp" then
			local frame = part.CFrame
			if segmentTouchesBox(frame:PointToObjectSpace(from), frame:PointToObjectSpace(to), part.Size / 2) then
				return kind
			end
		end
	end
	return nil
end

-- Whether smoke, a void wall, a sign or a dome hides `to` from someone at `from`.
function Zones.SmokeBetween(from: Vector3, to: Vector3): boolean
	return hiddenBy(from, to) ~= nil
end

-- "Vapor", "Blackout" or "PopUp" if the position is inside one.
function Zones.SmokeAt(position: Vector3): string?
	return hiddenBy(position, position)
end

-- How far a bullet gets before a Firewall stops it, or nil if none does. Only bullets notice these screens.
function Zones.BulletStop(from: Vector3, direction: Vector3, distance: number): number?
	local nearest: number? = nil
	for _, part in parts() do
		if part:GetAttribute("Kind") ~= "Firewall" then
			continue
		end
		local start, along = part.CFrame:PointToObjectSpace(from), part.CFrame:VectorToObjectSpace(direction)
		local reach = if math.abs(along.Z) > 1e-6 then -start.Z / along.Z else -1
		local point = start + along * reach
		local half = part.Size / 2
		local hits = reach >= 0 and reach <= distance and math.abs(point.X) <= half.X and math.abs(point.Y) <= half.Y
		if hits and reach < (nearest or math.huge) then
			nearest = reach
		end
	end
	return nearest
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

-- Whether nobody can hear a sound that starts here, because of a Mute.
function Zones.IsMuted(position: Vector3, now: number): boolean
	local config = AbilityConfig.Mute
	for _, part in parts() do
		if part:GetAttribute("Kind") == "Mute" and now >= part:GetAttribute("StartsAt") and now < part:GetAttribute("EndsAt") then
			local offset = position - part.Position
			if Vector3.new(offset.X, 0, offset.Z).Magnitude <= config.Radius and math.abs(offset.Y) <= config.Height then
				return true
			end
		end
	end
	return false
end

return Zones
