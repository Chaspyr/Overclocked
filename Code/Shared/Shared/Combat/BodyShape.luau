--!strict
-- The pose of a player's body: crouching, jumping, leaning with the aim, the turn of a weapon stance and crouched steps.
-- The client bends the visible body with it, and the server places the hitboxes with it. Both run the same steps on
-- the same positions and attributes, so what you see is what you can hit. Change the pose only here.

local Loadout = require(script.Parent.Loadout)
local WeaponModels = require(script.Parent.Parent.Config.WeaponModels)

local PITCH_SPEED = 18
local CROUCH_SPEED = 20
local AIR_SPEED = 20
-- How much of the vertical aim the body and the neck follow.
local AIM_LEAN = 0.1
local AIM_NECK = 0.5

local CROUCH_HIPS = Vector3.new(0, -1.16, 0.2) -- how far the hips move
local CROUCH_LEAN = math.rad(-14) -- the body leans forward a little
-- Where the ankles go in a crouch, from where they stand, and how far the heel comes up.
local CROUCH_FEET = {
	Left = { Offset = Vector3.new(-0.08, 0, -0.45), Heel = 0 },
	Right = { Offset = Vector3.new(0.1, 0.2, 0.35), Heel = math.rad(-38) },
}

-- The same for the legs in the air.
local AIR_FEET = {
	Left = { Offset = Vector3.new(-0.05, 0.22, -0.25), Heel = math.rad(-10) },
	Right = { Offset = Vector3.new(0.05, 0.3, 0.3), Heel = math.rad(-30) },
}

-- Steps while moving in a crouch.
local STEP_LENGTH = 0.5
local STEP_HEIGHT = 0.22
local FULL_STEP_SPEED = 4
local VELOCITY_SPEED = 15
local TELEPORT_SPEED = 100 -- faster than this is a respawn, not a step
local STILL_TIME = 0.2 -- after standing still this long, the next step starts from the beginning

export type State = {
	Crouch: number, -- 0 standing, 1 crouching
	Air: number, -- 0 on the ground, 1 in the air
	Pitch: number, -- vertical aim in radians
	Turn: number, -- how far the upper body turns for the weapon in hand, in radians
	Velocity: Vector3, -- over the ground, in the direction of the root, smoothed
	Steps: number, -- how far along the steps are, in radians
}
-- A state that is being followed over time.
export type Tracker = { State: State, Position: Vector3, StillFor: number }

local BodyShape = {}

-- Which way the knees point, from the center of the root.
BodyShape.Knees = { Left = Vector3.new(-0.7, -1.2, -3), Right = Vector3.new(0.8, -2.2, -3) }

function BodyShape.Rest(): State
	return { Crouch = 0, Air = 0, Pitch = 0, Turn = 0, Velocity = Vector3.zero, Steps = 0 }
end

function BodyShape.Track(at: CFrame): Tracker
	return { State = BodyShape.Rest(), Position = at.Position, StillFor = 0 }
end

-- AssemblyLinearVelocity of other players can't be trusted on a client, so both sides measure the movement.
local function measure(tracker: Tracker, at: CFrame, deltaTime: number)
	local state = tracker.State
	local moved = (at.Position - tracker.Position) * Vector3.new(1, 0, 1)
	tracker.Position = at.Position
	local velocity = moved / math.max(deltaTime, 1e-3)
	if velocity.Magnitude > TELEPORT_SPEED then
		return
	end
	local alongRoot = at:VectorToObjectSpace(velocity)
	state.Velocity = state.Velocity:Lerp(alongRoot, 1 - math.exp(-VELOCITY_SPEED * deltaTime))

	tracker.StillFor = if moved.Magnitude < 1e-3 then tracker.StillFor + deltaTime else 0
	if tracker.StillFor > STILL_TIME or state.Crouch == 0 then
		state.Steps = 0
	else
		-- At this pace, a foot on the ground stays in place while the body moves over it.
		state.Steps += moved.Magnitude * math.pi / (2 * STEP_LENGTH)
	end
end

local function inAir(root: BasePart): boolean
	local humanoid = root.Parent and root.Parent:FindFirstChildOfClass("Humanoid")
	local humanoidState = humanoid and humanoid:GetState()
	return humanoidState == Enum.HumanoidStateType.Freefall or humanoidState == Enum.HumanoidStateType.Jumping
end

-- Moves a value from 0 to 1 or back, fast at first.
local function approach(value: number, target: number, speed: number, deltaTime: number): number
	value += (target - value) * (1 - math.exp(-speed * deltaTime))
	return if math.abs(target - value) < 0.005 then target else value
end

-- Moves the pose of `root` forward in time. `at` is where the server has it, which on a client is not where it is drawn.
function BodyShape.Update(tracker: Tracker, root: BasePart, at: CFrame, deltaTime: number)
	local state = tracker.State
	state.Crouch = approach(state.Crouch, if root:GetAttribute("Crouching") then 1 else 0, CROUCH_SPEED, deltaTime)
	state.Air = approach(state.Air, if inAir(root) then 1 else 0, AIR_SPEED, deltaTime)
	local pitch = math.rad(root:GetAttribute("AimPitch") or 0)
	state.Pitch += (pitch - state.Pitch) * (1 - math.exp(-PITCH_SPEED * deltaTime))
	local model = WeaponModels[Loadout.InHand(root)]
	state.Turn = if model then model.Stance else 0
	measure(tracker, at, deltaTime)
end

-- The state between two moments. `alpha` is 0 at `before` and 1 at `after`.
function BodyShape.Blend(before: State, after: State, alpha: number): State
	return {
		Crouch = before.Crouch + (after.Crouch - before.Crouch) * alpha,
		Air = before.Air + (after.Air - before.Air) * alpha,
		Pitch = before.Pitch + (after.Pitch - before.Pitch) * alpha,
		Turn = before.Turn,
		Velocity = before.Velocity:Lerp(after.Velocity, alpha),
		Steps = if after.Steps > before.Steps then before.Steps + (after.Steps - before.Steps) * alpha else before.Steps,
	}
end

-- 0 standing still or in the air, 1 moving over the ground.
function BodyShape.Pace(state: State): number
	return math.min(state.Velocity.Magnitude / FULL_STEP_SPEED, 1) * (1 - state.Air)
end

-- How far the hips move, and how far the waist and the neck turn, on top of a body that stands up straight.
function BodyShape.Joints(state: State): (Vector3, CFrame, CFrame)
	-- The walking animation leans forward by itself.
	local crouchLean = CROUCH_LEAN * state.Crouch * (1 - BodyShape.Pace(state) * 0.6)
	local turn = state.Turn
	-- The body leans a little with the aim, and the head keeps looking along it.
	local waist = CFrame.Angles(crouchLean + state.Pitch * AIM_LEAN, 0, 0) * CFrame.Angles(0, turn, 0)
	local neck = CFrame.Angles(0, -turn, 0) * CFrame.Angles(state.Pitch * AIM_NECK - crouchLean, 0, 0)
	return CROUCH_HIPS * state.Crouch, waist, neck
end

-- How far the shoulders move with the crouch. Held weapons follow this.
function BodyShape.Shoulders(state: State): Vector3
	local crouchLean = CROUCH_LEAN * state.Crouch * (1 - BodyShape.Pace(state) * 0.6)
	return CROUCH_HIPS * state.Crouch + Vector3.new(0, 0, math.sin(crouchLean) * 0.8)
end

local function crouchedFoot(state: State, side: string): (Vector3, number)
	local speed = state.Velocity.Magnitude
	local direction = if speed > 0.1 then state.Velocity / speed else Vector3.zero
	local pace = BodyShape.Pace(state)
	local phase = state.Steps + (if side == "Left" then 0 else math.pi)
	local step = direction * -math.cos(phase) * STEP_LENGTH + Vector3.new(0, math.max(math.sin(phase), 0) * STEP_HEIGHT, 0)
	local still = CROUCH_FEET[side]
	-- While moving, both feet step from below the body.
	return still.Offset * Vector3.new(1, 1 - pace, 1 - pace * 0.8) + step * pace, still.Heel * (1 - pace)
end

-- Where a foot goes when crouching or in the air: from where the ankle stands, how far the heel comes up, and how
-- much this counts (0 to 1). The animation decides the rest.
function BodyShape.Foot(state: State, side: string): (Vector3, number, number)
	local crouched, air = state.Crouch, state.Air * (1 - state.Crouch)
	local weight = crouched + air
	if weight < 0.01 then
		return Vector3.zero, 0, 0
	end
	local offset, heel = crouchedFoot(state, side)
	local tuck = AIR_FEET[side]
	return (offset * crouched + tuck.Offset * air) / weight, (heel * crouched + tuck.Heel * air) / weight, weight
end

return BodyShape
