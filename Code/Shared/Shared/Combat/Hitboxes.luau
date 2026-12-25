--!strict
-- Hitboxes that follow the pose of the body. Every agent has the same boxes, whatever their model looks like.
-- They are placed on a standard skeleton with the measurements of Surge, the standard for agents.

local BodyShape = require(script.Parent.BodyShape)

export type Zone = "Head" | "Body" | "Leg"
export type Box = { Zone: Zone, CFrame: CFrame, Size: Vector3 }

-- The joints of the standard skeleton. HIPS is from the center of the HumanoidRootPart, which stands 3.02 studs
-- above the ground, and the others are from the joint before them.
local HIPS = Vector3.new(0, -0.94, 0)
local WAIST = Vector3.new(0, 0.39, 0.02)
local NECK = Vector3.new(0, 1.34, 0)
local HEAD_CENTER = Vector3.new(0, 0.57, 0.02)
local HIP_JOINTS = { Left = Vector3.new(-0.27, -0.15, 0), Right = Vector3.new(0.27, -0.15, 0) }
local ANKLES = { Left = Vector3.new(-0.335, -2.52, 0.07), Right = Vector3.new(0.335, -2.52, 0.07) }
-- How the idle animation moves the ankles from there.
local IDLE_STANCE = { Left = Vector3.new(-0.225, 0.04, -0.1), Right = Vector3.new(0.205, 0.04, -0.34) }
local THIGH = 0.85
local SHIN = 0.672

local HEAD_SIZE = Vector3.new(1.1, 1.3, 1.2)
local CHEST_SIZE = Vector3.new(1.4, 1.4, 0.95)
local SHOULDER_SIZE = Vector3.new(1.95, 0.5, 0.6)
local HIPS_SIZE = Vector3.new(1, 0.75, 0.8)
local LEG_THICKNESS = 0.52
local FOOT_SIZE = Vector3.new(0.5, 0.6, 1.02)

-- Roblox's running animation leans the body forward and swings the legs forward and back, whichever way someone
-- runs. It is not at the same step on every screen, so the leg boxes get longer to cover most of the swing.
local FULL_RUN_SPEED = 16
local RUN_LEAN = math.rad(-12)
local SWING = { Thigh = 0.6, Shin = 1.1, Foot = 1.3 } -- extra length at full speed

local Hitboxes = {}

-- Makes a box longer along a direction, and keeps it a box.
local function stretch(frame: CFrame, size: Vector3, along: Vector3): Vector3
	return size + frame:VectorToObjectSpace(along):Abs()
end

-- The box around a bone between two points.
local function limb(from: Vector3, to: Vector3, swing: Vector3): Box
	local length = (to - from).Magnitude
	local frame = CFrame.lookAt((from + to) / 2, to, Vector3.zAxis)
	return {
		Zone = "Leg",
		CFrame = frame,
		Size = stretch(frame, Vector3.new(LEG_THICKNESS, LEG_THICKNESS, length + LEG_THICKNESS * 0.5), swing),
	}
end

local function kneeBetween(hip: Vector3, ankle: Vector3, pole: Vector3): Vector3
	local distance = math.clamp((ankle - hip).Magnitude, 0.2, THIGH + SHIN - 0.001)
	local direction = (ankle - hip).Unit
	local along = (THIGH * THIGH - SHIN * SHIN + distance * distance) / (2 * distance)
	local side = pole - hip
	local out = (side - direction * side:Dot(direction)).Unit
	return hip + direction * along + out * math.sqrt(math.max(THIGH * THIGH - along * along, 0))
end

-- All boxes of a body in this pose, from the center of the root.
function Hitboxes.Boxes(state: BodyShape.State): { Box }
	local moved, waistTurn, neckTurn = BodyShape.Joints(state)
	local hips = CFrame.new(HIPS + moved)
	local running = math.min(state.Velocity.Magnitude / FULL_RUN_SPEED, 1) * (1 - state.Air)
	local waist = hips * CFrame.new(WAIST) * CFrame.Angles(RUN_LEAN * running, 0, 0) * waistTurn
	local neck = waist * CFrame.new(NECK) * neckTurn

	local boxes: { Box } = {
		{ Zone = "Head", CFrame = neck * CFrame.new(HEAD_CENTER), Size = HEAD_SIZE },
		{ Zone = "Body", CFrame = waist * CFrame.new(0, 0.66, 0), Size = CHEST_SIZE },
		{ Zone = "Body", CFrame = waist * CFrame.new(0, 0.95, 0), Size = SHOULDER_SIZE },
		{ Zone = "Body", CFrame = hips * CFrame.new(0, 0.12, -0.05), Size = HIPS_SIZE },
	}
	local swing = Vector3.new(0, 0, running * (1 - state.Crouch))
	for _, side in { "Left", "Right" } do
		local offset, heel, weight = BodyShape.Foot(state, side)
		local idle = IDLE_STANCE[side] * (1 - BodyShape.Pace(state))
		local hip = hips * HIP_JOINTS[side]
		local ankle = ANKLES[side] + idle:Lerp(offset, weight)
		local knee = kneeBetween(hip, ankle, BodyShape.Knees[side])
		table.insert(boxes, limb(hip, knee, swing * SWING.Thigh))
		table.insert(boxes, limb(knee, ankle, swing * SWING.Shin))
		local foot = CFrame.new(ankle) * CFrame.Angles(heel * weight, 0, 0) * CFrame.new(0, -0.18, -0.145)
		table.insert(boxes, { Zone = "Leg", CFrame = foot, Size = stretch(foot, FOOT_SIZE, swing * SWING.Foot) })
	end
	return boxes
end

-- Distance along a unit-direction ray to a box centered on the origin, or nil on a miss.
local function rayBox(origin: Vector3, direction: Vector3, half: Vector3): number?
	local near, far = -math.huge, math.huge
	local o = { origin.X, origin.Y, origin.Z }
	local d = { direction.X, direction.Y, direction.Z }
	local h = { half.X, half.Y, half.Z }
	for axis = 1, 3 do
		if math.abs(d[axis]) < 1e-9 then
			if math.abs(o[axis]) > h[axis] then
				return nil
			end
		else
			local a = (-h[axis] - o[axis]) / d[axis]
			local b = (h[axis] - o[axis]) / d[axis]
			near = math.max(near, math.min(a, b))
			far = math.min(far, math.max(a, b))
		end
	end
	if near > far or far < 0 then
		return nil
	end
	return math.max(near, 0)
end

-- `direction` must be a unit vector.
function Hitboxes.Raycast(
	root: CFrame,
	state: BodyShape.State,
	origin: Vector3,
	direction: Vector3,
	maxDistance: number
): (number?, Zone?)
	local bestDistance: number? = nil
	local bestZone: Zone? = nil
	for _, box in Hitboxes.Boxes(state) do
		local frame = root * box.CFrame
		local distance = rayBox(frame:PointToObjectSpace(origin), frame:VectorToObjectSpace(direction), box.Size / 2)
		if distance and distance <= maxDistance and (bestDistance == nil or distance < bestDistance) then
			bestDistance = distance
			bestZone = box.Zone
		end
	end
	return bestDistance, bestZone
end

return Hitboxes
