--!strict
-- Firing, ammo, reload and weapon switching. Runs inside the simulation. Does nothing while an ability is in hand.
-- The client predicts everything here except hits and damage, which only the server decides.
-- Attributes on the root: WeaponSlot, Ammo1, Ammo2, FireWasHeld, NextShotAt, EquipReadyAt, ReloadEndsAt,
-- LastShotAt, Spray, Scoped. The server's Shop sets Health, Shield and the weapons when a character spawns.

local RunService = game:GetService("RunService")

local Abilities = require(script.Parent.Abilities)
local AbilityConfig = require(script.Parent.Parent.Config.AbilityConfig)
local Ballistics = require(script.Parent.Parent.Combat.Ballistics)
local HoldUse = require(script.Parent.HoldUse)
local Loadout = require(script.Parent.Parent.Combat.Loadout)
local MatchState = require(script.Parent.Parent.Match.MatchState)
local MovementConfig = require(script.Parent.Parent.Config.MovementConfig)
local Weapons = require(script.Parent.Parent.Config.Weapons)

-- A camera further than this from the character's real eye position is not trusted.
local MAX_EYE_ERROR = 2.5

export type Shot = {
	Player: Player,
	Weapon: Weapons.Weapon,
	Origin: Vector3,
	Directions: { Vector3 }, -- one per bullet
	ViewLag: number,
	Time: number,
}

local Gunplay = {}

-- Set by the server's ShotResolver and the client's Tracers before the simulation starts.
Gunplay.OnServerShot = nil :: ((shot: Shot) -> ())?
Gunplay.OnClientShot = nil :: ((shot: Shot) -> ())?

-- A controller has one button to switch between the primary weapon and the sidearm. See the client's Controls.
Gunplay.Actions = {
	{ Name = "FireAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.MouseLeftButton, Enum.KeyCode.ButtonR2 } },
	{ Name = "ReloadAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.R, Enum.KeyCode.ButtonX } },
	{ Name = "PrimaryAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.One } },
	{ Name = "SidearmAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.Two } },
	{ Name = "KnifeAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.Three, Enum.KeyCode.DPadRight } },
	{ Name = "ScopeAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.MouseRightButton, Enum.KeyCode.ButtonL2 } },
	{ Name = "ViewTimeAction", Type = Enum.InputActionType.Direction1D, Scriptable = true },
}

-- The view time is sent wrapped to this many seconds, so it stays precise on servers that run for days.
Gunplay.ViewTimeWrap = 64

local function isHeld(context: Instance, name: string): boolean
	local action = context:FindFirstChild(name) :: InputAction?
	return action ~= nil and action:GetState() == true
end

-- How far behind `now` the player's view of others is. The client sends the server time it was seeing
-- rather than the lag itself, because several steps can run between drawing a frame and firing.
local function readViewLag(context: Instance, now: number): number
	local action = context:FindFirstChild("ViewTimeAction") :: InputAction?
	local value = if action then action:GetState() else nil
	if typeof(value) ~= "number" or value ~= value or math.abs(value) > Gunplay.ViewTimeWrap then
		return 0
	end
	return (now - value) % Gunplay.ViewTimeWrap
end

-- Spray left at `now`. It starts to recover once the trigger has rested a little longer than one shot.
function Gunplay.CurrentSpray(root: BasePart, weapon: Weapons.Weapon, now: number): number
	local spray = root:GetAttribute("Spray") or 0
	local rested = now - (root:GetAttribute("LastShotAt") or 0) - 1.25 / weapon.FireRate
	return math.max(0, spray - math.max(0, rested) * weapon.RecoilRecovery)
end

function Gunplay.CurrentSpread(humanoid: Humanoid, root: BasePart, weapon: Weapons.Weapon, spray: number): number
	local velocity = root.AssemblyLinearVelocity
	local speed = Vector3.new(velocity.X, 0, velocity.Z).Magnitude
	-- A Jolt makes shots as inaccurate as while running, also for someone who stands still.
	if Abilities.IsJolted(humanoid, time()) then
		speed = math.max(speed, MovementConfig.FullSpreadSpeed)
	end
	local spread = Ballistics.Spread(weapon, spray, speed, humanoid.FloorMaterial == Enum.Material.Air)
	if weapon.Scope and root:GetAttribute("Scoped") ~= true then
		spread += weapon.Scope.HipSpread
	end
	return spread
end

local function fire(player: Player, humanoid: Humanoid, root: BasePart, context: Instance, weapon: Weapons.Weapon, now: number)
	local spray = Gunplay.CurrentSpray(root, weapon, now)
	local spread = Gunplay.CurrentSpread(humanoid, root, weapon, spray)
	root:SetAttribute("Spray", spray + 1)
	root:SetAttribute("LastShotAt", now)

	-- Hits and effects never touch predicted state, so a replayed step must not repeat them.
	if RunService:IsClient() and RunService:IsResimulating() then
		return
	end

	local aim = player:GetCameraState().CFrame
	local eyeHeight = if root:GetAttribute("Crouching") then MovementConfig.CrouchEye else MovementConfig.StandEye
	local eye = root.Position + Vector3.new(0, eyeHeight, 0)
	local origin = if (aim.Position - eye).Magnitude <= MAX_EYE_ERROR then aim.Position else eye
	local random = Random.new(math.floor(now * 60 + 0.5) * 1000003 + player.UserId)
	local shot: Shot = {
		Player = player,
		Weapon = weapon,
		Origin = origin,
		Directions = Ballistics.Directions(weapon, aim, spray, spread, random),
		ViewLag = readViewLag(context, now),
		Time = now,
	}
	if RunService:IsServer() then
		if Gunplay.OnServerShot then
			Gunplay.OnServerShot(shot)
		end
	elseif Gunplay.OnClientShot then
		task.defer(Gunplay.OnClientShot, shot)
	end
end

local function reloadTime(humanoid: Humanoid, weapon: Weapons.Weapon, now: number): number
	return weapon.ReloadTime * (if Abilities.IsRedlining(humanoid, now) then AbilityConfig.Redline.ReloadFactor else 1)
end

function Gunplay.SimulatePlayer(player: Player, humanoid: Humanoid, root: BasePart, context: Instance, dt: number)
	local now = time()

	-- Planting and defusing take both hands. A character without health has not been equipped yet.
	if (root:GetAttribute("Health") or 0) <= 0 or HoldUse.IsBusy(root) or Abilities.Readied(humanoid) then
		root:SetAttribute("Scoped", false)
		return
	end

	local slot = Loadout.HeldSlot(root)
	local equipReadyAt = root:GetAttribute("EquipReadyAt") or 0
	local reloadEndsAt = root:GetAttribute("ReloadEndsAt") or 0 -- 0 means not reloading
	local nextShotAt = root:GetAttribute("NextShotAt") or 0

	-- Switch weapon. This cancels a reload.
	local slots = Loadout.Slots
	local wanted = if isHeld(context, "PrimaryAction")
		then slots.Primary
		elseif isHeld(context, "SidearmAction") then slots.Sidearm
		elseif isHeld(context, "KnifeAction") then slots.Knife
		else slot
	local wantedWeapon = Loadout.InSlot(root, wanted)
	if wanted ~= slot and wantedWeapon then
		slot = wanted
		equipReadyAt = now + wantedWeapon.EquipTime
		reloadEndsAt = 0
		nextShotAt = 0
		root:SetAttribute("Spray", 0)
	end

	local weapon = Loadout.InSlot(root, slot)
	if weapon == nil then
		return
	end
	local ammoName = "Ammo" .. slot
	local ammo: number = root:GetAttribute(ammoName) or 0

	if reloadEndsAt > 0 and now >= reloadEndsAt then
		ammo = if weapon.SingleReload then ammo + 1 else weapon.Magazine
		reloadEndsAt = if ammo < weapon.Magazine then now + reloadTime(humanoid, weapon, now) else 0
	end

	local held = isHeld(context, "FireAction") and not humanoid:GetAttribute("TriggerLocked")
	local pressed = held and root:GetAttribute("FireWasHeld") ~= true
	if weapon.SingleReload and pressed and ammo > 0 then
		reloadEndsAt = 0
	end
	local ready = now >= equipReadyAt and reloadEndsAt == 0

	root:SetAttribute("Scoped", ready and weapon.Scope ~= nil and isHeld(context, "ScopeAction"))

	local loaded = weapon.Melee or ammo > 0
	local canFire = ready
		and loaded
		and now >= nextShotAt
		and Abilities.CanShoot(humanoid, now)
		and not MatchState.IsBuying(now)

	if canFire and (pressed or (held and weapon.Automatic)) then
		-- Counting from the planned time, not from now, keeps the average rate exact on 60 Hz steps.
		nextShotAt = math.max(nextShotAt, now - dt) + 1 / weapon.FireRate
		if not weapon.Melee then
			ammo -= 1
		end
		fire(player, humanoid, root, context, weapon, now)
	elseif ready and ammo < weapon.Magazine and (isHeld(context, "ReloadAction") or (pressed and ammo == 0)) then
		reloadEndsAt = now + reloadTime(humanoid, weapon, now)
	end

	root:SetAttribute("WeaponSlot", slot)
	root:SetAttribute("EquipReadyAt", equipReadyAt)
	root:SetAttribute("ReloadEndsAt", reloadEndsAt)
	root:SetAttribute("NextShotAt", nextShotAt)
	root:SetAttribute("FireWasHeld", held)
	if not weapon.Melee then
		root:SetAttribute(ammoName, ammo)
	end
end

return Gunplay
