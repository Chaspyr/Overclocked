--!strict
-- Strobe, Pulse, Jolt and Playback in the air, and what they do when they go off. The client's ThrownView draws them.
-- A blinded player's Humanoid gets the attributes FlashStartsAt and FlashEndsAt, which the client draws.
-- Attributes on the part: EndsAt, once that is known, and Bounces, which counts the hits that are hard enough to hear.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local AbilityAim = require(Shared.Combat.AbilityAim)
local AbilityConfig = require(Shared.Config.AbilityConfig)
local Ground = require(Shared.Combat.Ground)
local Loadout = require(Shared.Combat.Loadout)
local Zones = require(Shared.Combat.Zones)
local AbilityParts = require(script.Parent.AbilityParts)
local Speakers = require(script.Parent.Speakers)
local Targets = require(script.Parent.Targets)

-- Weapon is what the player carried when they threw it, for Playback.
type Thrown = { Part: Part, Owner: Player, Flight: AbilityAim.Flight, StartedAt: number, Weapon: string }

-- In studs per second, straight into the surface. A canister that comes to rest hits the ground every step.
local HEARD_BOUNCE = 8
-- The scanner looks from this far in front of the surface it sticks to.
local LENS = 0.4
-- A Jolt starts this far above the canister, so it reaches over a curb or a low ledge.
local JOLT_ABOVE = 2

local ThrownAbilities = {}

local flying: { Thrown } = {}

-- How long a flash at `position` blinds a player. Walls and smoke block it, and looking away avoids it.
local function blindTime(player: Player, root: BasePart, position: Vector3): number
	local config = AbilityConfig.Strobe
	local eye = AbilityAim.Eye(root)
	local offset = position - eye
	if offset.Magnitude > config.Range then
		return 0
	end
	if Workspace:Raycast(eye, offset, Ground.IgnorePlayers()) or Zones.SmokeBetween(eye, position) then
		return 0
	end
	local angle = math.deg(player:GetCameraState().CFrame.LookVector:Angle(offset))
	return if angle <= config.FullAngle
		then config.FullTime
		elseif angle <= config.PartialAngle then config.PartialTime
		else 0
end

local goOff: { [string]: (thrown: Thrown, now: number) -> () } = {}

function goOff.Strobe(thrown, now)
	for _, target in Targets.Living() do
		local player, state = target.Player, target.State
		if player == nil or state == nil then
			continue
		end
		local blind = blindTime(player, target.Root, thrown.Flight.Position)
		-- A weaker flash never shortens one that is still going.
		if now + blind > math.max(now, state:GetAttribute("FlashEndsAt") or 0) then
			state:SetAttribute("FlashStartsAt", now)
			state:SetAttribute("FlashEndsAt", now + blind)
		end
	end
end

-- Marks every enemy the scanner can see.
function goOff.Pulse(thrown, _now)
	local flight, config = thrown.Flight, AbilityConfig.Pulse
	if flight.Stuck == nil then
		return
	end
	local lens = flight.Position + flight.Stuck * LENS
	local params = Ground.IgnorePlayers()
	local seen = {}
	for _, target in Targets.Living() do
		local near = (target.Root.Position - lens).Magnitude <= config.Range
		if near and Targets.IsEnemy(thrown.Owner, target) and Targets.IsInSight(lens, target, params) then
			if not Zones.SmokeBetween(lens, target.Root.Position) then
				table.insert(seen, target)
			end
		end
	end
	Targets.Mark(thrown.Owner, seen, config.MarkTime, "Scanned")
end

-- Shakes everyone close to it, teammates too.
function goOff.Jolt(thrown, now)
	local position, config = thrown.Flight.Position, AbilityConfig.Jolt
	local params = Ground.IgnorePlayers()
	local roof = Workspace:Raycast(position, Vector3.new(0, JOLT_ABOVE + 0.2, 0), params)
	local from = position + Vector3.new(0, if roof then math.max(roof.Distance - 0.2, 0) else JOLT_ABOVE, 0)
	for _, target in Targets.Living() do
		if (target.Root.Position - position).Magnitude <= config.Range and Targets.IsInSight(from, target, params) then
			Targets.Extend(target, "JoltEndsAt", now + config.Time)
		end
	end
end

-- The speaker stays where it lies and starts to play. One that never landed is gone.
function goOff.Playback(thrown, now)
	if thrown.Flight.Landed then
		Speakers.Create(thrown.Owner, thrown.Flight.Position, thrown.Weapon, now)
	end
end

local function setEnd(thrown: Thrown)
	thrown.Part:SetAttribute("EndsAt", thrown.StartedAt + thrown.Flight.EndStep * AbilityAim.FlightStep)
end

function ThrownAbilities.Create(use: Abilities.Use)
	local config = (AbilityConfig :: any)[use.Id]
	local flight = AbilityAim.Throw(use.Id, use.Origin, use.Look)
	local part = AbilityParts.Invisible(Vector3.one * config.Radius * 2, CFrame.new(flight.Position))
	local root = use.Player.Character and use.Player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	local thrown: Thrown = {
		Part = part,
		Owner = use.Player,
		Flight = flight,
		StartedAt = use.Time,
		Weapon = if root then Loadout.Held(root).Name else "",
	}
	if config.Fuse then
		setEnd(thrown)
	end
	AbilityParts.AddObject(part, use.Id)
	table.insert(flying, thrown)
end

-- Fixed steps, so it follows exactly the line its player saw.
local function move(thrown: Thrown, now: number)
	local flight, part = thrown.Flight, thrown.Part
	local wasLoose, endStep = flight.Stuck == nil, flight.EndStep
	local due = math.round((now - thrown.StartedAt) / AbilityAim.FlightStep)
	local params = Ground.IgnorePlayers()
	local bounces = 0
	while flight.Step < due and not AbilityAim.IsOver(flight) do
		local speed = AbilityAim.StepFlight(flight, params)
		if speed and speed >= HEARD_BOUNCE then
			bounces += 1
		end
	end
	if bounces > 0 then
		part:SetAttribute("Bounces", (part:GetAttribute("Bounces") or 0) + bounces)
	end
	if flight.EndStep ~= endStep then
		setEnd(thrown)
	end
	if flight.Stuck == nil then
		part.Position = flight.Position
	elseif wasLoose then
		part.CFrame = CFrame.lookAlong(flight.Position, flight.Stuck)
		AbilityParts.MakeFragile(part, thrown.Owner)
	end
end

-- A Kick blows back what it reaches in the air. `from` is on the floor below Loop, and `eye` is where he looks from.
function ThrownAbilities.Push(from: CFrame, eye: Vector3)
	local config, params = AbilityConfig.Kick, Ground.IgnorePlayers()
	for _, thrown in flying do
		local flight = thrown.Flight
		local direction = AbilityAim.KickPush(from, flight.Position)
		if direction and not flight.Stuck and not Workspace:Raycast(eye, flight.Position - eye, params) then
			flight.Velocity = direction * config.ThrownSpeed + Vector3.new(0, config.ThrownLift, 0)
		end
	end
end

function ThrownAbilities.Update(now: number)
	for index = #flying, 1, -1 do
		local thrown = flying[index]
		local broken = AbilityParts.IsBroken(thrown.Part)
		if not broken then
			move(thrown, now)
		end
		local over = AbilityAim.IsOver(thrown.Flight)
		if over and not broken then
			goOff[thrown.Flight.Id](thrown, now)
		end
		if over or broken then
			thrown.Part:Destroy()
			table.remove(flying, index)
		end
	end
end

function ThrownAbilities.Reset()
	table.clear(flying)
end

return ThrownAbilities
