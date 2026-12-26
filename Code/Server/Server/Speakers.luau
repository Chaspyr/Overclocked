--!strict
-- The speakers of Byte, once they lie still. Only the clients play their fake sounds, see ByteView.
-- Attributes on the part: OwnerId, StartsAt, EndsAt, Weapon (whose shots it fakes, or a melee weapon for footsteps) and Seed,
-- so everyone hears the same. One that disappears earlier was shot.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local AbilityConfig = require(Shared.Config.AbilityConfig)
local Ground = require(Shared.Combat.Ground)
local AbilityParts = require(script.Parent.AbilityParts)

-- A little larger than it looks, so it can be hit on a small screen too.
local SIZE = Vector3.new(1.3, 1.3, 1.3)

local Speakers = {}

local speakers: { Part } = {}

function Speakers.Create(owner: Player, position: Vector3, weapon: string, now: number)
	local floor = Ground.Below(position) or position
	local part = AbilityParts.Invisible(SIZE, CFrame.new(floor + Vector3.new(0, SIZE.Y / 2, 0)))
	part:SetAttribute("OwnerId", owner.UserId)
	part:SetAttribute("Weapon", weapon)
	part:SetAttribute("Seed", math.random(1, 1e6))
	part:SetAttribute("StartsAt", now)
	part:SetAttribute("EndsAt", now + AbilityConfig.Playback.Time)
	AbilityParts.MakeFragile(part, owner)
	AbilityParts.AddObject(part, "Speaker")
	table.insert(speakers, part)
end

function Speakers.Update(now: number)
	for index = #speakers, 1, -1 do
		local part = speakers[index]
		if AbilityParts.IsBroken(part) or now >= part:GetAttribute("EndsAt") then
			part:Destroy()
			table.remove(speakers, index)
		end
	end
end

function Speakers.Reset()
	table.clear(speakers)
end

return Speakers
