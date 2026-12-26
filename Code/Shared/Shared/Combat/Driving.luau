--!strict
-- How the wind-up mice of Byte drive over the floor. The server moves them with this, and the client's AbilityPreview
-- draws the line with the same steps, so a mouse goes exactly where the line was.
-- A mouse climbs ramps and low edges, rolls off a ledge, and stops at a wall or where there is no floor.

local Workspace = game:GetService("Workspace")

export type Drive = {
	Position: Vector3, -- on the floor, or beside a ledge just before it falls
	Direction: Vector3, -- level
	Left: number, -- studs it can still go. Falling doesn't count
	Stopped: boolean,
}

-- The highest edge it drives over.
local CLIMB = 1.2
-- From its middle to its nose.
local NOSE = 0.6
-- Steeper than this is a wall. The upward part of the direction away from the surface.
local FLOOR_SLOPE = 0.7
local MAX_DROP = 30

local Driving = {}

-- In studs. Longer steps cut the corners of curbs.
Driving.Step = 2

function Driving.New(position: Vector3, direction: Vector3, range: number): Drive
	return { Position = position, Direction = direction, Left = range, Stopped = false }
end

-- Moves it at most `distance` studs ahead, or down to the floor below a ledge.
function Driving.Advance(drive: Drive, distance: number, params: RaycastParams)
	if drive.Stopped then
		return
	end
	local above = drive.Position + Vector3.new(0, CLIMB, 0)
	local down = Vector3.new(0, -CLIMB - MAX_DROP, 0)
	local below = Workspace:Raycast(above, down, params)
	if below and drive.Position.Y - below.Position.Y > CLIMB then
		drive.Position = below.Position
		return
	end

	local step = math.min(distance, drive.Left)
	if step <= 0 then
		drive.Stopped = true
		return
	end
	local ahead = Workspace:Raycast(above, drive.Direction * (step + NOSE), params)
	if ahead and ahead.Normal.Y < FLOOR_SLOPE then
		step = math.min(step, math.max(ahead.Distance - NOSE, 0))
		drive.Stopped = true
	end
	local over = above + drive.Direction * step
	-- On a steep ramp, this point can be inside it.
	local floor = if ahead and not drive.Stopped and ahead.Distance <= step
		then ahead
		else Workspace:Raycast(over, down, params)
	if floor == nil then
		drive.Stopped = true
		return
	end
	drive.Left -= step
	local isLedge = drive.Position.Y - floor.Position.Y > CLIMB
	drive.Position = if isLedge then over - Vector3.new(0, CLIMB, 0) else floor.Position
	if isLedge then
		-- It still has to fall, also at the end of its range.
		drive.Stopped = false
	end
end

return Driving
