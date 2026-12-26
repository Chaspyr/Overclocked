--!strict
-- The healing plants of Branch. A plant is gone when it has given all its health, when its time is over, or when enemies
-- shoot it. The client's BranchView draws it.
-- Attributes on the part: Left (the health it can still give) and EndsAt. One that disappears earlier was shot.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local AbilityAim = require(Shared.Combat.AbilityAim)
local AbilityConfig = require(Shared.Config.AbilityConfig)
local AgentConfig = require(Shared.Config.Agents)
local Ground = require(Shared.Combat.Ground)
local AbilityParts = require(script.Parent.AbilityParts)
local Shop = require(script.Parent.Shop)
local Targets = require(script.Parent.Targets)

type Plant = { Part: Part, Owner: Player, NextAt: number }

local SIZE = Vector3.new(1.6, 2.6, 1.6)
-- It gives one health at a time.
local INTERVAL = 1 / AbilityConfig.Recovery.PerSecond
-- An empty one, or one that makes room, stays this long, so every client knows why it disappears.
local EMPTY_TIME = 0.3

local Plants = {}

local plants: { Plant } = {}

local function remove(plant: Plant)
	plant.Part:Destroy()
	table.remove(plants, table.find(plants, plant))
end

function Plants.Create(use: Abilities.Use)
	-- In warmup the charge comes back, so the oldest plant makes room.
	local own = {}
	for _, plant in plants do
		if plant.Owner == use.Player then
			table.insert(own, plant)
		end
	end
	if #own >= AgentConfig.Branch.Signature.Charges then
		local part = own[1].Part
		part:SetAttribute("EndsAt", math.min(part:GetAttribute("EndsAt"), use.Time + EMPTY_TIME))
	end
	local config = AbilityConfig.Recovery
	local part = AbilityParts.Invisible(SIZE, (use.Place :: CFrame) * CFrame.new(0, SIZE.Y / 2, 0))
	part:SetAttribute("Left", config.Total)
	part:SetAttribute("EndsAt", use.Time + config.Time)
	AbilityParts.MakeFragile(part, use.Player, config.Health)
	AbilityParts.AddObject(part, "Recovery")
	table.insert(plants, { Part = part, Owner = use.Player, NextAt = use.Time + INTERVAL })
end

-- One health for every teammate near it that is hurt, as long as there is some left.
local function heal(plant: Plant, living: { Targets.Target }, params: RaycastParams)
	local part = plant.Part
	local floor = part.Position - Vector3.new(0, SIZE.Y / 2, 0)
	for _, target in living do
		local left = part:GetAttribute("Left")
		if left <= 0 then
			return
		elseif Targets.IsEnemy(plant.Owner, target) or not Shop.IsHurt(target.Root) then
			continue
		end
		local near = (target.Root.Position - AbilityAim.FromFloor - floor).Magnitude <= AbilityConfig.Recovery.Radius
		if near and Targets.IsInSight(part.Position, target, params) then
			Shop.Heal(target.Root, 1)
			part:SetAttribute("Left", left - 1)
			if left == 1 then
				part:SetAttribute("EndsAt", math.min(part:GetAttribute("EndsAt"), time() + EMPTY_TIME))
			end
		end
	end
end

function Plants.Update(now: number)
	if #plants == 0 then
		return
	end
	local living, params = Targets.Living(), Ground.IgnorePlayers()
	for index = #plants, 1, -1 do
		local plant = plants[index]
		local broken = AbilityParts.IsBroken(plant.Part)
		while not broken and plant.NextAt <= now do
			plant.NextAt += INTERVAL
			heal(plant, living, params)
		end
		if broken or now >= plant.Part:GetAttribute("EndsAt") then
			remove(plant)
		end
	end
end

function Plants.Reset()
	table.clear(plants)
end

return Plants
