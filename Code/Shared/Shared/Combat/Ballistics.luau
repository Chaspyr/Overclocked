--!strict
-- Recoil and spread. Pure functions, so client and server get the same answer from the same input.

local MovementConfig = require(script.Parent.Parent.Config.MovementConfig)
local Weapons = require(script.Parent.Parent.Config.Weapons)

type Weapon = Weapons.Weapon

local Ballistics = {}

-- Upward and sideways offset in degrees after `spray` points of continuous fire.
function Ballistics.Recoil(weapon: Weapon, spray: number): (number, number)
	local rise = weapon.RecoilRise * math.min(spray, weapon.RecoilRiseShots)
	local past = math.max(0, spray - weapon.RecoilRiseShots * 0.6)
	return rise, weapon.RecoilSway * math.sin(past * 0.6)
end

-- Radius of the random cone in degrees.
function Ballistics.Spread(weapon: Weapon, spray: number, speed: number, airborne: boolean): number
	local moving = (speed - MovementConfig.AccurateSpeed)
		/ (MovementConfig.FullSpreadSpeed - MovementConfig.AccurateSpeed)
	local spread = weapon.BaseSpread + weapon.SpraySpread * spray + weapon.MoveSpread * math.clamp(moving, 0, 1)
	if airborne then
		spread += weapon.AirSpread
	end
	return spread
end

-- Unit directions of the bullets of one shot along `aim`. Each pellet of a shotgun stays in its own slice of the cone,
-- so a shot is never all on one side.
function Ballistics.Directions(weapon: Weapon, aim: CFrame, spray: number, spread: number, random: Random): { Vector3 }
	local up, side = Ballistics.Recoil(weapon, spray)
	local count = weapon.Pellets or 1
	local directions = {}
	for index = 1, count do
		local radius = spread * math.sqrt(random:NextNumber())
		local angle = (index - 1 + random:NextNumber()) / count * 2 * math.pi
		local pitch = math.rad(up + radius * math.sin(angle))
		local yaw = math.rad(side + radius * math.cos(angle))
		directions[index] = (aim.Rotation * CFrame.fromOrientation(pitch, yaw, 0)).LookVector
	end
	return directions
end

-- Damage of one bullet that hit `zone` after `distance` studs.
function Ballistics.Damage(weapon: Weapon, zone: "Head" | "Body" | "Leg", distance: number): number
	local damage = weapon.Damage[zone]
	local falloff = weapon.Falloff
	if falloff then
		local past = math.clamp((distance - falloff.Start) / (falloff.End - falloff.Start), 0, 1)
		damage *= 1 + (falloff.Factor - 1) * past
	end
	return damage
end

return Ballistics
