--!strict
-- The cables of Branch on the ground. The first enemy who steps on them can't walk or jump for a moment, see Movement.
-- The client's BranchView draws them. The part is flat, so a shot at the cables breaks them.
-- Attributes on the part: OwnerId, StartsAt, and EndsAt once someone is in it or Branch is out. One that disappears earlier was shot.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local AbilityAim = require(Shared.Combat.AbilityAim)
local AbilityConfig = require(Shared.Config.AbilityConfig)
local AgentConfig = require(Shared.Config.Agents)
local Ground = require(Shared.Combat.Ground)
local AbilityParts = require(script.Parent.AbilityParts)
local Targets = require(script.Parent.Targets)

type Tangle = { Part: Part, Owner: Player, Place: CFrame, RemoveAt: number? }

local THICKNESS = 0.3
-- How far the feet can be above the cables or below them. Someone who jumps gets over them.
local TOUCH = 1
-- From the ground, to look over a curb whether a wall is in between.
local ABOVE = 1.5
-- Those of an eliminated Branch, or that make room, stay this long, so every client knows why they disappear.
local OUT_TIME = 0.3

local Tangles = {}

local tangles: { Tangle } = {}

local function remove(tangle: Tangle)
	tangle.Part:Destroy()
	table.remove(tangles, table.find(tangles, tangle))
end

-- From now on it can't catch anyone or be shot.
local function finish(tangle: Tangle, at: number)
	tangle.RemoveAt = at
	tangle.Part.CanQuery = false
	tangle.Part:SetAttribute("EndsAt", at)
end

function Tangles.Create(use: Abilities.Use)
	-- In warmup the charges come back, so the oldest one makes room.
	local own = {}
	for _, tangle in tangles do
		if tangle.Owner == use.Player and tangle.RemoveAt == nil then
			table.insert(own, tangle)
		end
	end
	if #own >= AgentConfig.Branch.Basic.Charges then
		finish(own[1], use.Time + OUT_TIME)
	end
	local place, width = use.Place :: CFrame, AbilityConfig.Tangle.Radius * 2
	local lying = place * CFrame.new(0, THICKNESS / 2, 0) * CFrame.Angles(0, 0, math.pi / 2)
	local part = AbilityParts.Invisible(Vector3.new(THICKNESS, width, width), lying)
	part.Shape = Enum.PartType.Cylinder
	part:SetAttribute("OwnerId", use.Player.UserId)
	part:SetAttribute("StartsAt", use.Time)
	AbilityParts.MakeFragile(part, use.Player)
	AbilityParts.AddObject(part, "Tangle")
	table.insert(tangles, { Part = part, Owner = use.Player, Place = place, RemoveAt = nil })
end

local function touches(tangle: Tangle, target: Targets.Target, params: RaycastParams): boolean
	local feet = tangle.Place:PointToObjectSpace(target.Root.Position - AbilityAim.FromFloor)
	if math.abs(feet.Y) > TOUCH or Vector3.new(feet.X, 0, feet.Z).Magnitude > AbilityConfig.Tangle.Radius then
		return false
	end
	return Targets.IsInSight(tangle.Place * Vector3.new(0, ABOVE, 0), target, params)
end

function Tangles.Update(now: number)
	if #tangles == 0 then
		return
	end
	local holdTime = AbilityConfig.Tangle.HoldTime
	local living, params = Targets.Living(), Ground.IgnorePlayers()
	for index = #tangles, 1, -1 do
		local tangle = tangles[index]
		if tangle.RemoveAt then
			if now >= tangle.RemoveAt then
				remove(tangle)
			end
			continue
		end
		if AbilityParts.IsBroken(tangle.Part) then
			remove(tangle)
			continue
		elseif Targets.IsOut(tangle.Owner) then
			finish(tangle, now + OUT_TIME)
			continue
		end
		for _, target in living do
			if Targets.IsEnemy(tangle.Owner, target) and touches(tangle, target, params) then
				Targets.Extend(target, "HeldEndsAt", now + holdTime)
				Targets.Tell(target, "Tangled")
				finish(tangle, now + holdTime)

				break
			end
		end
	end
end

function Tangles.Reset()
	table.clear(tangles)
end

return Tangles
