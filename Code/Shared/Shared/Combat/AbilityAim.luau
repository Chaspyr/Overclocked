--!strict
-- Where abilities end up when they are used. The server places them with these functions, and the client's
-- AbilityPreview shows them with the same ones, so the projection is exactly what the player gets.

local Workspace = game:GetService("Workspace")

local AbilityConfig = require(script.Parent.Parent.Config.AbilityConfig)
local Ground = require(script.Parent.Ground)
local MovementConfig = require(script.Parent.Parent.Config.MovementConfig)

-- Something in the air.
export type Flight = { Position: Vector3, Velocity: Vector3 }

local THROW_AHEAD = 1.5 -- a thrown ability starts this far in front of the eyes

local AbilityAim = {}

-- A flight moves in steps of this many seconds, so it is the same for everyone.
AbilityAim.FlightStep = 1 / 60
AbilityAim.StrobeSteps = math.round(AbilityConfig.Strobe.Fuse / AbilityAim.FlightStep)
AbilityAim.BlackoutSize =
	Vector3.new(AbilityConfig.Blackout.Thickness, AbilityConfig.Blackout.Height, AbilityConfig.Blackout.Length)

-- Where the player looks from.
function AbilityAim.Eye(root: BasePart): Vector3
	local height = if root:GetAttribute("Crouching") then MovementConfig.CrouchEye else MovementConfig.StandEye
	return root.Position + Vector3.new(0, height, 0)
end

-- The ground under the point the player aims at, up to `range` away.
local function aimedGround(eye: Vector3, look: Vector3, range: number): Vector3
	local point = Ground.Ahead(eye, look, range)
	return Ground.Below(point) or point
end

-- The center of the smoke. Low enough to leave no gap along the ground.
function AbilityAim.Vapor(eye: Vector3, look: Vector3): Vector3
	local config = AbilityConfig.Vapor
	return aimedGround(eye, look, config.Range) + Vector3.new(0, config.Radius * 0.4, 0)
end

-- The center of the field, on the ground.
function AbilityAim.Coolant(eye: Vector3, look: Vector3): Vector3
	return aimedGround(eye, look, AbilityConfig.Coolant.Range)
end

-- The center of the wall. A third of it is below the ground, for lower floors.
function AbilityAim.Blackout(eye: Vector3, look: Vector3): CFrame
	local config = AbilityConfig.Blackout
	local flat = Vector3.new(look.X, 0, look.Z)
	local direction = if flat.Magnitude > 0.01 then flat.Unit else Vector3.zAxis
	local ground = Ground.Below(eye) or eye
	local center = ground + direction * (config.Start + config.Length / 2)
	return CFrame.lookAlong(center + Vector3.new(0, config.Height / 6, 0), direction)
end

function AbilityAim.ThrowStrobe(eye: Vector3, look: Vector3): Flight
	local config = AbilityConfig.Strobe
	return {
		Position = Ground.Ahead(eye, look, THROW_AHEAD),
		Velocity = look * config.ThrowSpeed + Vector3.new(0, config.ThrowLift, 0),
	}
end

-- Moves a thrown Strobe one step. After a bounce, it returns how fast the Strobe hit the surface, and that surface.
function AbilityAim.StepStrobe(flight: Flight, params: RaycastParams): (number?, RaycastResult?)
	local config = AbilityConfig.Strobe
	flight.Velocity -= Vector3.new(0, config.Gravity * AbilityAim.FlightStep, 0)
	local move = flight.Velocity * AbilityAim.FlightStep
	if move.Magnitude < 1e-4 then
		return nil
	end
	local hit = Workspace:Raycast(flight.Position, move + move.Unit * config.Radius, params)
	if hit == nil then
		flight.Position += move
		return nil
	end
	local speed = -flight.Velocity:Dot(hit.Normal)
	flight.Velocity = (flight.Velocity + 2 * speed * hit.Normal) * config.Bounce
	flight.Position = hit.Position + hit.Normal * config.Radius
	return speed, hit
end

return AbilityAim
