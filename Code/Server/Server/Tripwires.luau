--!strict
-- The wires of Patch. The first enemy who crosses one is slowed and marked, and uses it up. The client's WireView draws them.
-- Attributes on the wire: OwnerId, and AsleepUntil after a Packet Loss. Both ends can be shot.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local AbilityConfig = require(Shared.Config.AbilityConfig)
local Agents = require(Shared.Config.Agents)
local AbilityParts = require(script.Parent.AbilityParts)
local Targets = require(script.Parent.Targets)

type Wire = { Part: Part, Owner: Player, Ends: { Part } }

local LEVEL = Vector3.new(1, 0, 1)
-- How close the middle of a player comes to the wire when they touch it.
local TOUCH = 1
-- From the center of a player to their feet and the top of their head.
local FEET, HEAD = 3, 2
-- A little larger than they look, so they can be hit on a small screen too.
local END_SIZE = Vector3.one * 0.8

local Tripwires = {}

local wires: { Wire } = {}

local function remove(wire: Wire)
	wire.Part:Destroy()
	for _, part in wire.Ends do
		part:Destroy()
	end
	table.remove(wires, table.find(wires, wire))
end

local function ownedBy(player: Player): { Wire }
	local list = {}
	for _, wire in wires do
		if wire.Owner == player then
			table.insert(list, wire)
		end
	end
	return list
end

function Tripwires.Create(use: Abilities.Use)
	-- In warmup the charges come back, so the oldest wire makes room.
	local own = ownedBy(use.Player)
	if #own >= Agents.Patch.Signature.Charges then
		remove(own[1])
	end
	local place, size = use.Place :: CFrame, use.Size :: Vector3
	local part = AbilityParts.Invisible(size, place)
	part:SetAttribute("OwnerId", use.Player.UserId)
	local ends = {}
	for _, side in { -1, 1 } do
		local knob = AbilityParts.Invisible(END_SIZE, place * CFrame.new(0, 0, side * (size.Z / 2 - 0.1)))
		AbilityParts.MakeFragile(knob, use.Player)
		AbilityParts.AddObject(knob, "TripwireEnd")
		table.insert(ends, knob)
	end
	AbilityParts.AddZone(part, "Tripwire", use.Time, math.huge)
	table.insert(wires, { Part = part, Owner = use.Player, Ends = ends })
end

local function touches(wire: Wire, root: BasePart): boolean
	local height = wire.Part.Position.Y - root.Position.Y
	if height < -FEET or height > HEAD then
		return false -- jumped over it, or on another floor
	end
	local half = wire.Part.CFrame.LookVector * wire.Part.Size.Z / 2
	local along = math.clamp((root.Position - wire.Part.Position):Dot(half) / half:Dot(half), -1, 1)
	return ((wire.Part.Position + half * along - root.Position) * LEVEL).Magnitude <= TOUCH
end

-- Puts the wires of the owner's enemies to sleep that `isTouched` returns true for.
function Tripwires.Sleep(owner: Player, untilTime: number, isTouched: (position: Vector3) -> boolean)
	for _, wire in wires do
		if wire.Owner == owner or (wire.Owner.Team ~= nil and wire.Owner.Team == owner.Team) then
			continue
		end
		for _, part in { wire.Part, wire.Ends[1], wire.Ends[2] } do
			if isTouched(part.Position) then
				wire.Part:SetAttribute("AsleepUntil", math.max(wire.Part:GetAttribute("AsleepUntil") or 0, untilTime))
				break
			end
		end
	end
end


function Tripwires.Update(now: number)
	if #wires == 0 then
		return
	end
	local config = AbilityConfig.Tripwire
	local living = Targets.Living()
	for index = #wires, 1, -1 do
		local wire = wires[index]
		if Targets.IsOut(wire.Owner) or AbilityParts.IsBroken(wire.Ends[1]) or AbilityParts.IsBroken(wire.Ends[2]) then
			remove(wire)
			continue
		elseif now < (wire.Part:GetAttribute("AsleepUntil") or 0) then
			continue
		end
		for _, target in living do
			if Targets.IsEnemy(wire.Owner, target) and touches(wire, target.Root) then
				Targets.Extend(target, "SlowEndsAt", now + config.SlowTime)
				Targets.Mark(wire.Owner, { target }, config.MarkTime, "Tripped")
				remove(wire)
				break
			end
		end
	end
end

function Tripwires.Reset()
	table.clear(wires)
end

return Tripwires
