--!strict
-- Where abilities end up when they are used. The server places them with these functions, and the client's
-- AbilityPreview shows them with the same ones, so the projection is exactly what the player gets.
-- An ability with Aim "Throw" (see Config/Agents) flies: Throw and StepFlight. One with "Place" goes to a spot: Place.

local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")

local AbilityConfig = require(script.Parent.Parent.Config.AbilityConfig)
local Driving = require(script.Parent.Driving)
local Ground = require(script.Parent.Ground)
local MapConfig = require(script.Parent.Parent.Config.MapConfig)
local MatchState = require(script.Parent.Parent.Match.MatchState)
local MovementConfig = require(script.Parent.Parent.Config.MovementConfig)

-- Something in the air. Step counts the steps so far, and at EndStep it goes off.
export type Flight = {
	Id: string,
	Position: Vector3,
	Velocity: Vector3,
	Step: number,
	EndStep: number,
	Landed: boolean, -- has touched a floor
	Stuck: Vector3?, -- the direction away from the surface it sticks to
}

local THROW_AHEAD = 1.5 -- a thrown ability starts this far in front of the eyes
-- From the surface to the center of something that sticks to it: half the depth of the thrown scanner.
local STICK_OUT = 0.21
-- Steeper than this is a wall, flatter is a floor. The upward part of the direction away from the surface.
local WALL_SLOPE, FLOOR_SLOPE = 0.3, 0.5

-- A tripwire can't hang from a point on the wall that is higher than this above the floor.
local WIRE_MAX_AIM = 12
local WIRE_SHORTEST = 2
-- The wall can stand a little further back at the height of the wire.
local WIRE_WALL_REACH = 1.5
-- Barriers and screens go this far into the floor, so no gap stays open on a slope. The model of the Barrier has this too.
local SINK = 2
-- The floor under both ends of a Barrier may differ this much.
local UNEVEN = 1.5
-- Room between a Barrier and the center of a player or the bomb.
local FREE_AROUND = 1.6
local PLAYER_HALF_HEIGHT = 3
-- A tape or a mouse goes on the floor at most this far below the eyes, so not during a deep fall.
local FEET_REACH = 9
-- Cables don't fall further than this.
local MAX_FLOOR_DROP = 200
local LEVEL = Vector3.new(1, 0, 1)

-- The cross of a Pop-up tries this many spots across the sign, and this many heights.
local CROSS_COLUMNS, CROSS_ROWS = 7, 5
-- From the edge of the sign and from the ground to the cross.
local CROSS_EDGE, CROSS_ABOVE = 0.4, 1
-- From the middle of the sign to just in front of the cross.
local CROSS_FRONT = 0.5
-- With this much room in front of it, the cross is easy to shoot. With enough, it doesn't have to go
-- lower. With less than the least, it counts as covered.
local CROSS_ROOM, CROSS_ENOUGH_ROOM, CROSS_LEAST_ROOM = 3, 1, 0.2

local AbilityAim = {}

-- A flight moves in steps of this many seconds, so it is the same for everyone.
AbilityAim.FlightStep = 1 / 60
-- From the floor to the middle of a player who stands on it.
AbilityAim.FromFloor = Vector3.new(0, PLAYER_HALF_HEIGHT, 0)

local function steps(seconds: number): number
	return math.round(seconds / AbilityAim.FlightStep)
end

-- Where the player looks from.
function AbilityAim.Eye(root: BasePart): Vector3
	local height = if root:GetAttribute("Crouching") then MovementConfig.CrouchEye else MovementConfig.StandEye
	return root.Position + Vector3.new(0, height, 0)
end

-- The horizontal direction of a look or a surface.
local function flat(direction: Vector3): Vector3
	local level = Vector3.new(direction.X, 0, direction.Z)
	return if level.Magnitude > 0.01 then level.Unit else Vector3.zAxis
end

-- The ground under the point the player aims at, up to `range` away.
local function aimedGround(eye: Vector3, look: Vector3, range: number): Vector3
	local point = Ground.Ahead(eye, look, range)
	return Ground.Below(point) or point
end

-- Whether a ray hit a wall of the map itself, and not something that can disappear.
local function isMapWall(hit: RaycastResult?): boolean
	local map = Workspace:FindFirstChild("Map")
	return hit ~= nil and map ~= nil and hit.Instance:IsDescendantOf(map) and math.abs(hit.Normal.Y) <= WALL_SLOPE
end

local function inStartArea(position: Vector3): boolean
	for _, area in MapConfig.StartAreas do
		if position.X >= area[1] and position.Z >= area[2] and position.X <= area[3] and position.Z <= area[4] then
			return true
		end
	end
	return false
end

-- Whether a player or the bomb is in the way of a wall.
local function isOccupied(wall: CFrame, size: Vector3): boolean
	local half = size / 2 + Vector3.new(FREE_AROUND, 0, FREE_AROUND)
	local function inside(position: Vector3, height: number): boolean
		local offset = wall:PointToObjectSpace(position)
		return math.abs(offset.X) < half.X and math.abs(offset.Z) < half.Z and math.abs(offset.Y) < half.Y + height
	end
	for _, player in Players:GetPlayers() do
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		if root and (root:GetAttribute("Health") or 0) > 0 and inside(root.Position, PLAYER_HALF_HEIGHT) then
			return true
		end
	end
	local state = MatchState.Get()
	local bomb = if state then state:GetAttribute("BombState") else nil
	return state ~= nil and (bomb == "Planted" or bomb == "Dropped") and inside(state:GetAttribute("BombPosition"), 0)
end

-- A wall across the look, standing on `ground`.
local function across(ground: Vector3, look: Vector3, config: { Width: number, Height: number, Thickness: number }): (CFrame, Vector3)
	local size = Vector3.new(config.Width, config.Height + SINK, config.Thickness)
	return CFrame.lookAlong(ground + Vector3.new(0, (config.Height - SINK) / 2, 0), flat(look)), size
end

-- Each of these returns the middle and the size, or nil if the ability can't be placed there. Pop-up also returns where
-- its cross goes, see AbilityAim.Cross.
local place: { [string]: (eye: Vector3, look: Vector3) -> (CFrame?, Vector3?, Vector3?) } = {}

-- Low enough to leave no gap along the ground.
function place.Vapor(eye, look)
	local config = AbilityConfig.Vapor
	local center = aimedGround(eye, look, config.Range) + Vector3.new(0, config.Radius * 0.4, 0)
	return CFrame.new(center), Vector3.one * config.Radius * 2
end

-- On the ground.
function place.Coolant(eye, look)
	return CFrame.new(aimedGround(eye, look, AbilityConfig.Coolant.Range)), Vector3.one
end

-- A third of it is below the ground, for lower floors.
function place.Blackout(eye, look)
	local config = AbilityConfig.Blackout
	local direction = flat(look)
	local center = (Ground.Below(eye) or eye) + direction * (config.Start + config.Length / 2)
	return CFrame.lookAlong(center + Vector3.new(0, config.Height / 6, 0), direction),
		Vector3.new(config.Thickness, config.Height, config.Length)
end

-- The whole path. It starts at +Z, under Ping, and its middle is at the height of her floor.
function place.PacketLoss(eye, look)
	local config = AbilityConfig.PacketLoss
	local direction = flat(look)
	local center = (Ground.Below(eye) or eye) + direction * config.Length / 2
	return CFrame.lookAlong(center, direction), Vector3.new(config.Width, config.Height * 2, config.Length)
end

-- From the wall the player aims at straight to the wall across, along Z.
function place.Tripwire(eye, look)
	local config = AbilityConfig.Tripwire
	local params = Ground.IgnorePlayers()
	local aimed = Workspace:Raycast(eye, look * config.Range, params)
	if aimed == nil or not isMapWall(aimed) then
		return nil, nil
	end
	local out = flat(aimed.Normal)
	local floor = Ground.Below(aimed.Position + out * 0.5)
	if floor == nil or aimed.Position.Y - floor.Y > WIRE_MAX_AIM then
		return nil, nil
	end
	local start = floor + Vector3.new(0, config.Height, 0)
	local near = Workspace:Raycast(start, -out * WIRE_WALL_REACH, params)
	local far = Workspace:Raycast(start, out * config.Length, params)
	if near == nil or far == nil or not (isMapWall(near) and isMapWall(far)) then
		return nil, nil
	end
	local length = (far.Position - near.Position).Magnitude
	if length < WIRE_SHORTEST or length > config.Length then
		return nil, nil
	end
	return CFrame.lookAt((near.Position + far.Position) / 2, far.Position), Vector3.new(0.06, 0.06, length)
end

function place.Barrier(eye, look)
	local config = AbilityConfig.Barrier
	local ground = aimedGround(eye, look, config.Range)
	local wall, size = across(ground, look, config)
	for _, side in { -1, 1 } do
		local below = Ground.Below(ground + wall.RightVector * side * config.Width / 2 + Vector3.new(0, 2, 0))
		if below == nil or math.abs(below.Y - ground.Y) > UNEVEN then
			return nil, nil
		end
	end
	if inStartArea(ground) or isOccupied(wall, size) then
		return nil, nil
	end
	return wall, size
end

function place.Firewall(eye, look)
	local config = AbilityConfig.Firewall
	return across(aimedGround(eye, look, config.Range), look, config)
end

-- At the feet of the player, facing the way they look.
local function atFeet(eye: Vector3, look: Vector3): (CFrame?, Vector3?)
	local floor = Ground.Below(eye)
	if floor == nil or eye.Y - floor.Y > FEET_REACH then
		return nil, nil
	end
	return CFrame.lookAlong(floor, flat(look)), Vector3.one
end
place.Undo = atFeet
-- Where the mice start. AbilityAim.Drives tells where they go.
place.Mouse = atFeet
place.Multitask = atFeet

-- From the floor below Loop, along -Z. What it reaches is in AbilityAim.KickHalfWidth.
function place.Kick(eye, look)
	local config = AbilityConfig.Kick
	local floor = Ground.Below(eye) or eye
	return CFrame.lookAlong(floor, flat(look)), Vector3.new(config.FarWidth, config.Height * 2, config.Length)
end

function place.PopUp(eye, look)
	local config = AbilityConfig.PopUp
	local sign, size = across(aimedGround(eye, look, config.Range), look, config)
	local cross = AbilityAim.Cross(sign, size)
	if cross == nil then
		return nil, nil
	end
	return sign, size, cross
end

-- On the ground.
function place.Mute(eye, look)
	return CFrame.new(aimedGround(eye, look, AbilityConfig.Mute.Range)), Vector3.one
end

-- The middle of the dome is on the ground, so half of it is below, for lower floors.
function place.Incognito(eye, look)
	local config = AbilityConfig.Incognito
	return CFrame.new(aimedGround(eye, look, config.Range)), Vector3.one * config.Radius * 2
end

function place.Recovery(eye, look)
	local ground = Ground.Below(Ground.Ahead(eye, look, AbilityConfig.Recovery.Range))
	return if ground then CFrame.new(ground) else nil, Vector3.one
end

-- The up direction of it is away from the floor, so on a ramp the cables lie at an angle.
function place.Tangle(eye, look)
	local point = Ground.Ahead(eye, look, AbilityConfig.Tangle.Range)
	local floor = Workspace:Raycast(point, Vector3.new(0, -MAX_FLOOR_DROP, 0), Ground.IgnorePlayers())
	if floor == nil then
		return nil, nil
	end
	return CFrame.fromRotationBetweenVectors(Vector3.yAxis, floor.Normal) + floor.Position, Vector3.one
end

-- The way each mouse starts, from what AbilityAim.Place tells.
function AbilityAim.Drives(id: string, from: CFrame): { Driving.Drive }
	local config = (AbilityConfig :: any)[id]
	local count, angle = config.Mice or 1, math.rad(config.Angle or 0)
	local drives = {}
	for index = 1, count do
		local turn = CFrame.Angles(0, (index - (count + 1) / 2) * angle, 0)
		table.insert(drives, Driving.New(from.Position, turn * from.LookVector, config.Range))
	end
	return drives
end

-- How far a Kick reaches to the left and right, this many studs in front of Loop.
function AbilityAim.KickHalfWidth(ahead: number): number
	local config = AbilityConfig.Kick
	return (config.NearWidth + (config.FarWidth - config.NearWidth) * ahead / config.Length) / 2
end

-- Whether a Kick at `from` reaches a point. The direction away from it is level, or nil if it doesn't.
function AbilityAim.KickPush(from: CFrame, position: Vector3): Vector3?
	local config = AbilityConfig.Kick
	local offset = from:PointToObjectSpace(position)
	local ahead = -offset.Z
	if ahead < 0 or ahead > config.Length or math.abs(offset.X) > AbilityAim.KickHalfWidth(ahead) then
		return nil
	elseif math.abs(offset.Y) > config.Height then
		return nil
	end
	-- As if the blast starts a little behind Loop, so nobody close to him flies off to the side.
	local start = config.NearWidth / (config.FarWidth - config.NearWidth) * config.Length
	return ((position - from * Vector3.new(0, 0, start)) * LEVEL).Unit
end

-- Where the cross of a Pop-up goes, seen from the middle of the sign, or nil if there is no room for it. Usually that is
-- the top corner on the right of Banner. If something is in the way there, it goes to the left and then lower, to the
-- first spot with enough room on both sides to shoot it. Without such a spot, it is the one with the most room.
function AbilityAim.Cross(sign: CFrame, size: Vector3): Vector3?
	local config = AbilityConfig.PopUp
	local params = Ground.IgnorePlayers()
	-- How far it is free from one point of the sign to another.
	local function free(from: Vector3, move: Vector3): number
		local hit = Workspace:Raycast(sign * from, sign:VectorToWorldSpace(move), params)
		return if hit then hit.Distance else move.Magnitude
	end
	local function isFree(from: Vector3, to: Vector3): boolean
		return free(from, to - from) >= (to - from).Magnitude
	end

	local half = config.Cross / 2
	local right, top = size.X / 2 - CROSS_EDGE - half, size.Y / 2 - CROSS_EDGE - half
	local ground = size.Y / 2 - config.Height
	local bottom = ground + CROSS_ABOVE + half

	-- The room in front of a spot on one side, or 0 if something covers it.
	local function room(spot: Vector3, side: number): number
		local front = Vector3.new(spot.X, spot.Y, side * CROSS_FRONT)
		local out = Vector3.new(0, 0, side * CROSS_ROOM)
		local least = free(front, out)
		for _, x in { -half, half } do
			for _, y in { -half, half } do
				local corner = front + Vector3.new(x, y, 0)
				if least < CROSS_LEAST_ROOM or not isFree(front, corner) then
					return 0
				end
				least = math.min(least, free(corner, out))
			end
		end
		return if least < CROSS_LEAST_ROOM then 0 else least
	end

	-- How far a side is free from the middle of the sign to its right and left end, at this height. Where a line from the
	-- middle doesn't get, the cross would be inside a wall or behind it.
	local function reach(middle: Vector3, side: number): (number, number)
		local front = Vector3.new(0, 0, side * CROSS_FRONT)
		if not isFree(middle, middle + front) then
			return -1, -1
		end
		-- To the edge of the sign, which is a little past the cross.
		local toEnd = Vector3.new(size.X / 2, 0, 0)
		return free(middle + front, toEnd) - half, free(middle + front, -toEnd) - half
	end

	local best: Vector3?, bestRoom, bestSide = nil, 0, 0
	for row = 0, CROSS_ROWS - 1 do
		local middle = Vector3.new(0, top + (bottom - top) * row / (CROSS_ROWS - 1), 0)
		if not isFree(Vector3.new(0, ground + 0.1, 0), middle) then
			continue -- a ceiling is in between
		end
		-- -1 is the side away from Banner.
		local farRight, farLeft = reach(middle, -1)
		local nearRight, nearLeft = reach(middle, 1)
		for column = 0, CROSS_COLUMNS - 1 do
			local x = right * (1 - 2 * column / (CROSS_COLUMNS - 1))
			local spot = Vector3.new(x, middle.Y, 0)
			local farRoom = if x <= farRight and -x <= farLeft then room(spot, -1) else 0
			if farRoom <= bestRoom and bestRoom > 0 then
				continue
			end
			local nearRoom = if x <= nearRight and -x <= nearLeft then room(spot, 1) else 0
			local both, side = math.min(farRoom, nearRoom), math.max(farRoom, nearRoom)
			if both >= CROSS_ROOM then
				return spot
			elseif both > bestRoom or (both == bestRoom and side > bestSide) then
				best, bestRoom, bestSide = spot, both, side
			end
		end
		if bestRoom >= CROSS_ENOUGH_ROOM then
			break -- high up is easier to hit than a little more room
		end
	end
	return best
end

-- The middle and the size of what the player would place, or nil if that isn't possible here. Of a Pop-up also the cross.
function AbilityAim.Place(id: string, eye: Vector3, look: Vector3): (CFrame?, Vector3?, Vector3?)
	return place[id](eye, look)
end

function AbilityAim.Throw(id: string, eye: Vector3, look: Vector3): Flight
	local config = (AbilityConfig :: any)[id]
	return {
		Id = id,
		Position = Ground.Ahead(eye, look, THROW_AHEAD),
		Velocity = look * config.ThrowSpeed + Vector3.new(0, config.ThrowLift, 0),
		Step = 0,
		EndStep = steps(config.Fuse or config.MaxFlight),
		Landed = false,
		Stuck = nil,
	}
end

-- The most steps a flight can take.
function AbilityAim.LongestFlight(id: string): number
	local config = (AbilityConfig :: any)[id]
	return if config.Fuse then steps(config.Fuse) else steps(config.MaxFlight) + steps(config.StickDelay or config.LandDelay)
end

function AbilityAim.IsOver(flight: Flight): boolean
	return flight.Step >= flight.EndStep
end

-- Moves something thrown one step. After it touched something, returns how fast it hit the surface, and that surface.
function AbilityAim.StepFlight(flight: Flight, params: RaycastParams): (number?, RaycastResult?)
	if AbilityAim.IsOver(flight) then
		return nil, nil
	end
	flight.Step += 1
	if flight.Stuck then
		return nil, nil
	end
	local config = (AbilityConfig :: any)[flight.Id]
	flight.Velocity -= Vector3.new(0, config.Gravity * AbilityAim.FlightStep, 0)
	local move = flight.Velocity * AbilityAim.FlightStep
	if move.Magnitude < 1e-4 then
		return nil, nil
	end
	local hit = Workspace:Raycast(flight.Position, move + move.Unit * config.Radius, params)
	if hit == nil then
		flight.Position += move
		return nil, nil
	end
	local speed = -flight.Velocity:Dot(hit.Normal)
	if config.StickDelay then
		flight.Stuck = hit.Normal
		flight.Position = hit.Position + hit.Normal * STICK_OUT
		flight.EndStep = flight.Step + steps(config.StickDelay)
		return speed, hit
	end
	flight.Velocity = (flight.Velocity + 2 * speed * hit.Normal) * config.Bounce
	flight.Position = hit.Position + hit.Normal * config.Radius
	if config.LandDelay and not flight.Landed and hit.Normal.Y >= FLOOR_SLOPE then
		flight.Landed = true
		flight.EndStep = flight.Step + steps(config.LandDelay)
	end
	return speed, hit
end

return AbilityAim
