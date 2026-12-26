--!strict
-- The wind-up mice of Byte. One of Mouse stops when it finds an enemy, and marks where they stand. One of Multitask drives
-- up to them first and holds on. The client's ByteView draws them.
-- Attributes on the part: Ability (Mouse or Multitask), Found once it has found someone, HolderId (the UserId of whoever it holds on to), and EndsAt once
-- that is known. One that disappears earlier was shot.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local AbilityAim = require(Shared.Combat.AbilityAim)
local AbilityConfig = require(Shared.Config.AbilityConfig)
local Driving = require(Shared.Combat.Driving)
local Ground = require(Shared.Combat.Ground)
local Zones = require(Shared.Combat.Zones)
local AbilityParts = require(script.Parent.AbilityParts)
local Targets = require(script.Parent.Targets)

type Mouse = {
	Part: Part,
	Owner: Player,
	Id: string,
	Drive: Driving.Drive,
	At: Vector3, -- on its way to the position of Drive
	MovedAt: number,
	Prey: Targets.Target?,
	ChaseEndsAt: number,
	Holding: boolean,
	RemoveAt: number?,
}

local LEVEL = Vector3.new(1, 0, 1)
-- A little larger than it looks, so it can be hit on a small screen too.
local SIZE = Vector3.new(1.3, 1.1, 1.7)
-- It looks from this far above the floor, so over a curb.
local EYES = Vector3.new(0, 1.2, 0)
-- While it chases someone, it looks where they are after every stud.
local CHASE_STEP = 1
-- It holds on from this close to the feet: beside them, and above or below.
local CATCH, CATCH_HEIGHT = 1.6, 1.8
-- One that gives up stays this long, so every client knows why it disappears.
local GIVE_UP = 0.3

local Mice = {}

local mice: { Mouse } = {}

function Mice.Create(use: Abilities.Use)
	local place = use.Place :: CFrame
	for _, drive in AbilityAim.Drives(use.Id, place) do
		local at = CFrame.lookAlong(place.Position + Vector3.new(0, SIZE.Y / 2, 0), drive.Direction)
		local part = AbilityParts.Invisible(SIZE, at)
		part:SetAttribute("Ability", use.Id)
		AbilityParts.MakeFragile(part, use.Player)
		AbilityParts.AddObject(part, "Mouse")
		table.insert(mice, {
			Part = part,
			Owner = use.Player,
			Id = use.Id,
			Drive = drive,
			At = place.Position,
			MovedAt = use.Time,
			Prey = nil,
			ChaseEndsAt = 0,
			Holding = false,
			RemoveAt = nil,
		})
	end
end

local function feetOf(target: Targets.Target): Vector3
	return target.Root.Position - AbilityAim.FromFloor
end

local function setEnd(mouse: Mouse, at: number)
	mouse.RemoveAt = at
	mouse.Part:SetAttribute("EndsAt", at)
end

-- From now on nobody can shoot it, or it would stop bullets that are aimed at a leg.
local function finish(mouse: Mouse, at: number)
	setEnd(mouse, at)
	mouse.Part.CanQuery = false
end

-- One enemy can have only one mouse.
local function isTaken(target: Targets.Target): boolean
	for _, mouse in mice do
		if mouse.Prey and mouse.Prey.Root == target.Root then
			return true
		end
	end
	return false
end

-- The closest enemy it can see.
local function find(mouse: Mouse, living: { Targets.Target }, params: RaycastParams): Targets.Target?
	local eyes = mouse.At + EYES
	local closest: Targets.Target?, distance = nil, (AbilityConfig :: any)[mouse.Id].Sense
	for _, target in living do
		local away = (feetOf(target) - mouse.At).Magnitude
		if away > distance or not Targets.IsEnemy(mouse.Owner, target) then
			continue
		elseif not Targets.IsInSight(eyes, target, params) or Zones.SmokeBetween(eyes, target.Root.Position) then
			continue
		elseif mouse.Id == "Multitask" and isTaken(target) then
			continue
		end
		closest, distance = target, away
	end
	return closest
end

local function move(mouse: Mouse, now: number, params: RaycastParams)
	local drive = mouse.Drive
	local left = (now - mouse.MovedAt) * (AbilityConfig :: any)[mouse.Id].Speed
	mouse.MovedAt = now
	while left > 1e-3 do
		local way = drive.Position - mouse.At
		if way.Magnitude > left then
			mouse.At += way.Unit * left
			break
		end
		left -= way.Magnitude
		mouse.At = drive.Position
		local prey = mouse.Prey
		if prey then
			local toPrey = (feetOf(prey) - mouse.At) * LEVEL
			if toPrey.Magnitude < CATCH / 2 then
				break
			end
			-- They may have moved out of its way since the last wall.
			drive.Direction, drive.Left, drive.Stopped = toPrey.Unit, CHASE_STEP, false
			Driving.Advance(drive, math.min(CHASE_STEP, toPrey.Magnitude), params)
		else
			Driving.Advance(drive, Driving.Step, params)
		end
		if (drive.Position - mouse.At).Magnitude < 1e-3 then
			break
		end
	end
	local way = drive.Position - mouse.At
	-- Straight up or down it keeps facing forward.
	local facing = if (way * LEVEL).Magnitude > 0.05 then way.Unit else drive.Direction
	mouse.Part.CFrame = CFrame.lookAlong(mouse.At + Vector3.new(0, SIZE.Y / 2, 0), facing)
end

local function hold(mouse: Mouse, prey: Targets.Target, now: number)
	local config = AbilityConfig.Multitask
	mouse.Holding = true
	finish(mouse, now + config.HoldTime)
	mouse.Part:SetAttribute("HolderId", if prey.Player then prey.Player.UserId else nil)
	Targets.Extend(prey, "GrabbedEndsAt", now + config.HoldTime)
	Targets.Mark(mouse.Owner, { prey }, config.MarkTime, "Grabbed")
end

local function chase(mouse: Mouse, prey: Targets.Target, now: number)
	local away = feetOf(prey) - mouse.At
	if (away * LEVEL).Magnitude <= CATCH and math.abs(away.Y) <= CATCH_HEIGHT then
		hold(mouse, prey, now)
	elseif now >= mouse.ChaseEndsAt then
		-- They stand somewhere higher, or are too fast.
		finish(mouse, now + GIVE_UP)
	end
end

local function update(mouse: Mouse, now: number, living: { Targets.Target }, params: RaycastParams)
	local prey = mouse.Prey
	if prey and not Targets.IsAlive(prey.Root) then
		mouse.Prey = nil
		finish(mouse, now + GIVE_UP)
	elseif prey and mouse.Holding then
		mouse.Part.Position = feetOf(prey) + Vector3.new(0, SIZE.Y / 2, 0)
	elseif prey and mouse.Part.CanQuery then
		move(mouse, now, params)
		chase(mouse, prey, now)
	elseif not mouse.Part:GetAttribute("Found") then
		move(mouse, now, params)
		local config = (AbilityConfig :: any)[mouse.Id]
		local found = find(mouse, living, params)
		if found then
			mouse.Part:SetAttribute("Found", true)
			if mouse.Id == "Multitask" then
				mouse.Prey, mouse.ChaseEndsAt, mouse.RemoveAt = found, now + AbilityConfig.Multitask.ChaseTime, nil
				mouse.Part:SetAttribute("EndsAt", nil)
			else
				finish(mouse, now + config.Linger)
				Targets.Mark(mouse.Owner, { found }, config.MarkTime, "Found")
			end
		elseif mouse.Drive.Stopped and mouse.RemoveAt == nil then
			-- It still looks around for a moment, and can still be shot.
			setEnd(mouse, now + config.Linger)
		end
	end
end

function Mice.Update(now: number)
	if #mice == 0 then
		return
	end
	local living, params = Targets.Living(), Ground.IgnorePlayers()
	for index = #mice, 1, -1 do
		local mouse = mice[index]
		local broken = AbilityParts.IsBroken(mouse.Part)
		if not broken then
			update(mouse, now, living, params)
		end
		if broken or now >= (mouse.RemoveAt or math.huge) then
			mouse.Part:Destroy()
			table.remove(mice, index)
		end
	end
end

function Mice.Reset()
	table.clear(mice)
end

return Mice
