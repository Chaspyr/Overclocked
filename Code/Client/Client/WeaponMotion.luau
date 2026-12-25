--!strict
-- Turns the simulation's weapon attributes into movement for weapon models: kick, moving parts, reload, knife cuts,
-- drawing, and using the ability in hand. Everything is timed from when this client sees an attribute change, because the times inside the attributes
-- of other players are in the past for us.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Abilities = require(Shared:WaitForChild("Simulation"):WaitForChild("Abilities"))
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local HoldUse = require(Shared:WaitForChild("Simulation"):WaitForChild("HoldUse"))
local Loadout = require(Shared:WaitForChild("Combat"):WaitForChild("Loadout"))
local WeaponModels = require(Shared:WaitForChild("Config"):WaitForChild("WeaponModels"))

local KICK_TIME = 0.12
local BOLT_TIME = 0.07
-- How quickly the left hand follows, so it doesn't jump when a reload is cut short.
local REACH_SPEED = 25
local CUT_TIME = 0.09
local CUT_RETURN_TIME = 0.42
-- Working a bolt by hand after a shot, as a part of the time between two shots.
local HAND_BOLT_START = 0.2
local HAND_BOLT_END = 0.92
-- An ability stays in hand this long after it is used, for the movement of the arm.
local USE_TIME = 0.14

export type Motion = {
	Root: BasePart,
	Weapon: string, -- the weapon or ability in hand, or ""
	LastShotAt: number,
	ReloadEndsAt: number,
	ShotClock: number,
	ReloadClock: number,
	ReloadTime: number,
	Reach: number,
	UpdatedAt: number,
	DrawClock: number,
	DrawTime: number,
	AbilityReadyAt: number,
	UseClock: number,
}
export type Pose = {
	Kick: number, -- 0 to 1
	-- How far each moving part has gone: 0 in place, 1 as far as WeaponModels says, higher is further.
	Slides: { [string]: number },
	Turns: { [string]: number },
	Reach: number, -- 0 left hand on the weapon, 1 where it reloads
	BoltReach: number, -- 0 right hand on the grip, 1 on the bolt
	Swing: number, -- 0 knife or ability at rest, 1 at the end of a cut or once it is used
	Lowered: number, -- 0 ready, 1 out of view
}

local WeaponMotion = {}

function WeaponMotion.New(root: BasePart): Motion
	return {
		Root = root,
		Weapon = "",
		LastShotAt = root:GetAttribute("LastShotAt") or 0,
		ReloadEndsAt = 0,
		ShotClock = -math.huge,
		ReloadClock = 0,
		ReloadTime = 0,
		Reach = 0,
		UpdatedAt = os.clock(),
		DrawClock = 0,
		DrawTime = 0,
		AbilityReadyAt = 0,
		UseClock = -math.huge,
	}
end

-- 0 before `from`, 1 after `to`, and smooth in between.
local function ramp(value: number, from: number, to: number): number
	local x = math.clamp((value - from) / (to - from), 0, 1)
	return x * x * (3 - 2 * x)
end

-- The right hand goes to the bolt, turns it up, pulls it back, pushes it forward, turns it down and lets go.
local function workBolt(pose: Pose, progress: number)
	pose.BoltReach = math.max(pose.BoltReach, ramp(progress, 0, 0.18) - ramp(progress, 0.85, 1))
	pose.Turns.Bolt = math.max(pose.Turns.Bolt or 0, ramp(progress, 0.18, 0.32) - ramp(progress, 0.7, 0.84))
	pose.Slides.Bolt = math.max(pose.Slides.Bolt or 0, ramp(progress, 0.32, 0.48) - ramp(progress, 0.54, 0.7))
end

local function changeMagazine(pose: Pose, progress: number)
	pose.Slides.Magazine = 4 * (ramp(progress, 0.15, 0.35) - ramp(progress, 0.45, 0.68))
	pose.Reach = ramp(progress, 0, 0.14) - ramp(progress, 0.7, 0.82)
end

-- What each kind of weapon does. `sinceShot` is in seconds, and `progress` goes from 0 to 1 during a reload.
local ACTIONS: { [string]: { Shot: (Pose, number, number) -> (), Reload: (Pose, number) -> () } } = {
	Automatic = {
		Shot = function(pose, sinceShot)
			local back = if sinceShot < BOLT_TIME then math.sin(math.pi * sinceShot / BOLT_TIME) else 0
			pose.Slides.Bolt = back
			pose.Turns.Hammer = back
		end,
		Reload = function(pose, progress)
			changeMagazine(pose, progress)
			local back = ramp(progress, 0.82, 0.88) - ramp(progress, 0.9, 0.94)
			pose.Slides.Bolt = back
			pose.Slides.ChargingHandle = back
			pose.Turns.Hammer = back
		end,
	},
	PumpAction = {
		Shot = function(pose, sinceShot, shotTime)
			local progress = sinceShot / shotTime
			pose.Slides.Pump = ramp(progress, 0.25, 0.45) - ramp(progress, 0.55, 0.78)
			pose.Slides.Bolt = pose.Slides.Pump
		end,
		-- Plays once per shell. The hand stays near the opening and pushes the shell in.
		Reload = function(pose, progress)
			pose.Reach = 0.7 + 0.3 * (ramp(progress, 0.3, 0.6) - ramp(progress, 0.7, 1))
		end,
	},
	BoltAction = {
		Shot = function(pose, sinceShot, shotTime)
			workBolt(pose, (sinceShot / shotTime - HAND_BOLT_START) / (HAND_BOLT_END - HAND_BOLT_START))
		end,
		Reload = function(pose, progress)
			changeMagazine(pose, progress)
			workBolt(pose, (progress - 0.7) / 0.28)
		end,
	},
	Knife = {
		Shot = function(pose, sinceShot)
			pose.Swing = ramp(sinceShot, 0, CUT_TIME) - ramp(sinceShot, CUT_TIME, CUT_RETURN_TIME)
		end,
		Reload = function() end,
	},
	Ability = {
		Shot = function() end,
		Reload = function() end,
	},
}

-- What to show in hand. An ability that was just used stays there until the arm has moved.
local function inHand(motion: Motion, clock: number): string
	local root = motion.Root
	if (root:GetAttribute("Health") or 0) <= 0 then
		return ""
	end
	local wanted = Loadout.InHand(root)
	local state = Abilities.State(root)
	-- Using an ability always moves this time, and putting it away doesn't.
	local readyAt = if state then state:GetAttribute("AbilityReadyAt") or 0 else 0
	local shown = WeaponModels[motion.Weapon]
	if shown and shown.Action == "Ability" and wanted ~= motion.Weapon and readyAt ~= motion.AbilityReadyAt then
		motion.UseClock = clock
	end
	motion.AbilityReadyAt = readyAt
	if clock < motion.UseClock + USE_TIME then
		return motion.Weapon
	end
	return if WeaponModels[wanted] then wanted else ""
end

-- The model of a weapon or an ability.
function WeaponMotion.Model(name: string): Model?
	for _, folderName in { "WeaponModels", "AbilityModels" } do
		local folder = ReplicatedStorage:FindFirstChild(folderName)
		local model = folder and folder:FindFirstChild(name)
		if model then
			return model :: Model
		end
	end
	return nil
end

-- Call every frame. Afterwards `motion.Weapon` is the weapon or ability to show.
function WeaponMotion.Update(motion: Motion): Pose
	local root = motion.Root
	local clock = os.clock()
	local held = Loadout.Held(root)
	local weapon = inHand(motion, clock)
	if weapon ~= motion.Weapon then
		motion.Weapon = weapon
		motion.DrawClock = clock
		motion.DrawTime = if weapon == held.Name then held.EquipTime else AbilityConfig.DrawTime
		motion.ShotClock = -math.huge -- that shot was with the previous weapon
	end

	local lastShotAt = root:GetAttribute("LastShotAt") or 0
	if lastShotAt ~= motion.LastShotAt then
		motion.LastShotAt = lastShotAt
		motion.ShotClock = clock
	end

	local reloadEndsAt = root:GetAttribute("ReloadEndsAt") or 0
	if reloadEndsAt ~= motion.ReloadEndsAt then
		motion.ReloadEndsAt = reloadEndsAt
		motion.ReloadClock = clock
		local state = Abilities.State(root)
		local fast = state ~= nil and Abilities.IsRedlining(state, time())
		motion.ReloadTime = held.ReloadTime * (if fast then AbilityConfig.Redline.ReloadFactor else 1)
	end

	local sinceShot = clock - motion.ShotClock
	local pose: Pose = {
		Kick = (1 - math.clamp(sinceShot / KICK_TIME, 0, 1)) ^ 2,
		Slides = {},
		Turns = {},
		Reach = 0,
		BoltReach = 0,
		Swing = 0,
		Lowered = 1 - ramp(clock - motion.DrawClock, 0, math.max(motion.DrawTime * 0.7, 0.01)),
	}
	if weapon ~= "" then
		local action = ACTIONS[WeaponModels[weapon].Action]
		action.Shot(pose, sinceShot, 1 / held.FireRate)
		if reloadEndsAt > 0 then
			action.Reload(pose, (clock - motion.ReloadClock) / math.max(motion.ReloadTime, 0.01))
		end
	end
	if clock < motion.UseClock + USE_TIME then
		pose.Swing = ramp(clock - motion.UseClock, 0, USE_TIME)
	end
	motion.Reach += (pose.Reach - motion.Reach) * (1 - math.exp(-REACH_SPEED * (clock - motion.UpdatedAt)))
	motion.UpdatedAt = clock
	pose.Reach = motion.Reach
	if HoldUse.IsBusy(root) then
		pose.Lowered = 1
	end
	return pose
end

local function moved(move: WeaponModels.Move, slide: number, turn: number): CFrame
	local place = CFrame.new((move.Slide or Vector3.zero) * slide)
	if move.Turn and turn ~= 0 then
		local around = CFrame.new(move.Around or Vector3.zero)
		place *= around * CFrame.fromAxisAngle(move.Axis or Vector3.zAxis, move.Turn * turn) * around:Inverse()
	end
	return place
end

-- How far each moving part is from its place, seen from the grip.
function WeaponMotion.Parts(config: WeaponModels.WeaponModel, pose: Pose): { [string]: CFrame }
	local places: { [string]: CFrame } = {}
	for name, move in config.Moves do
		places[name] = moved(move, pose.Slides[name] or 0, pose.Turns[name] or 0)
	end
	return places
end

-- Where the hands hold, seen from the grip. `parts` comes from WeaponMotion.Parts.
function WeaponMotion.Hands(config: WeaponModels.WeaponModel, pose: Pose, parts: { [string]: CFrame }): { [string]: CFrame }
	local hands: { [string]: CFrame } = { Right = config.RightHold :: any }
	if config.BoltHold and config.RightHold then
		hands.Right = config.RightHold:Lerp(parts.Bolt * config.BoltHold, pose.BoltReach)
	end
	if config.LeftHold then
		local hold = (parts[config.LeftPart or ""] or CFrame.identity) * config.LeftHold
		if config.ReloadHold then
			local reload = (parts[config.ReloadPart or ""] or CFrame.identity) * config.ReloadHold
			hold = hold:Lerp(reload, pose.Reach)
		end
		hands.Left = hold
	end
	return hands
end

-- How a cut moves a knife, or using it moves an ability, from `place`. `swing` is how far it goes, or nil for a gun.
function WeaponMotion.Swung(swing: CFrame?, pose: Pose, place: CFrame): CFrame
	if swing == nil then
		return place
	end
	return place:Lerp(CFrame.new(swing.Position) * place * swing.Rotation, pose.Swing)
end

return WeaponMotion
