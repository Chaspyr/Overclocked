--!strict
-- Decides when the sounds of guns, the knife and hits play. Only reads the simulation.
-- Uses the same clocks as the weapon models (WeaponMotion), so every click belongs to a movement of the hands.
-- Our own shots come from Tracers, once per shot. Those of others follow from their attributes, like the kick of their
-- gun. That is also how we hear a silenced gun, whose bullet lines the server doesn't send to enemies.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Gunplay = require(Shared:WaitForChild("Simulation"):WaitForChild("Gunplay"))
local Loadout = require(Shared:WaitForChild("Combat"):WaitForChild("Loadout"))
local SoundConfig = require(Shared:WaitForChild("Config"):WaitForChild("SoundConfig"))
local WeaponModels = require(Shared:WaitForChild("Config"):WaitForChild("WeaponModels"))
local Weapons = require(Shared:WaitForChild("Config"):WaitForChild("Weapons"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))
local WeaponMotion = require(script.Parent:WaitForChild("WeaponMotion"))

-- The server can correct when our own reload ends. Closer together than this, it is the same one.
local SAME_RELOAD = 0.2
-- Two shots are always further apart than this.
local SAME_SHOT = 0.03
-- The server can also undo a weapon switch for a moment. The same weapon again within this time makes no sound.
local SAME_DRAW = 0.3
-- Pulling the trigger of an empty gun also starts the reload, so it may have started this long ago.
local JUST_STARTED = 0.1
local FADE = 0.1
-- The bolt in the sound file takes this long, like after a shot.
local BOLT_LENGTH = 1.03
-- The part of a reload in which the hand works the bolt of a Sniper.
local RELOAD_BOLT = 0.28

-- When something sounds during a reload, from 0 to 1. The click in the file comes `Early` seconds after its start.
type Cue = { Sound: string, At: number, Early: number }
local function magazineCues(kind: string, last: Cue): { Cue }
	return {
		{ Sound = kind .. "MagazineOut", At = 0.16, Early = 0 },
		{ Sound = kind .. "MagazineIn", At = 0.68, Early = 0.065 },
		last,
	}
end
local PISTOL_RELOAD = magazineCues("Pistol", { Sound = "PistolSlide", At = 0.82, Early = 0 })
local RIFLE_RELOAD = magazineCues("Rifle", { Sound = "RifleBolt", At = 0.82, Early = 0 })
local SNIPER_RELOAD = magazineCues("Rifle", { Sound = "SniperBolt", At = 0.7, Early = 0 })
local SHOTGUN_RELOAD: { Cue } = { { Sound = "ShotgunShell", At = 0.6, Early = 0.08 } }

-- What the hands do after a shot, and at which part of the time between two shots it starts.
local AFTER_SHOT: { [string]: { Sound: string, At: number } } = {
	PumpAction = { Sound = "ShotgunPump", At = 0.25 },
	BoltAction = { Sound = "SniperBolt", At = 0.2 },
}

type Armed = {
	Motion: WeaponMotion.Motion,
	LastShotAt: number,
	DrawnWeapon: string,
	DrawnAt: number,
	ReloadEndsAt: number,
	NextCue: number,
	Waiting: { Sound: string, Weapon: string, At: number }?, -- the pump or bolt after a shot
	Hands: Sounds.Playing?,
}

local GunSounds = {}

local armed: { [Player]: Armed } = {}
local mapParams: RaycastParams

local function rootOf(player: Player): BasePart?
	return player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
end

local function entryOf(player: Player, root: BasePart): Armed
	local entry = armed[player]
	if entry == nil or entry.Motion.Root ~= root then
		entry = {
			Motion = WeaponMotion.New(root),
			LastShotAt = root:GetAttribute("LastShotAt") or 0,
			DrawnWeapon = "",
			DrawnAt = 0,
			ReloadEndsAt = 0,
			NextCue = 1,
			Waiting = nil,
			Hands = nil,
		}
		armed[player] = entry
	end
	return entry
end

-- What we do ourselves doesn't come from a place, or it would move around while we turn.
local function placeOf(player: Player, root: BasePart): Sounds.Where?
	if player == (Spectator.Target or Players.LocalPlayer) then
		return nil
	end
	return function()
		return if root.Parent then root.Position else nil
	end
end

local function shotSound(weapon: Weapons.Weapon): string
	return "Shot" .. weapon.Name:gsub(" ", "")
end

local function shotOf(player: Player, root: BasePart, entry: Armed, weapon: Weapons.Weapon)
	local where = placeOf(player, root)
	if weapon.Melee then
		Sounds.PlayVersion("KnifeCut", where)
		return
	end
	-- A shot stays where it was fired.
	Sounds.PlayVersion(shotSound(weapon), if where then root.Position else nil)
	local after = AFTER_SHOT[WeaponModels[weapon.Name].Action]
	if after then
		entry.Waiting = { Sound = after.Sound, Weapon = weapon.Name, At = os.clock() + after.At / weapon.FireRate }
	end
end

-- The weapon of the last shot. Someone can fire and switch between two updates from the server.
local function firedWeapon(root: BasePart, previous: string, shotAt: number): Weapons.Weapon
	local held = Loadout.Held(root)
	local switchedAt = (root:GetAttribute("EquipReadyAt") or 0) - held.EquipTime
	return if shotAt < switchedAt and Weapons[previous] then Weapons[previous] else held
end

-- An ability is as small as a pistol, and sounds like one.
local function drawSound(weapon: string): string
	if weapon == "Bayonet" then
		return "DrawKnife"
	end
	return if weapon == "Pistol" or weapon == "Desert Eagle" or Weapons[weapon] == nil then "DrawPistol" else "DrawRifle"
end

local function reloadCues(weapon: string): { Cue }
	local action = WeaponModels[weapon].Action
	if action == "PumpAction" then
		return SHOTGUN_RELOAD
	elseif action == "BoltAction" then
		return SNIPER_RELOAD
	end
	return if weapon == "Pistol" or weapon == "Desert Eagle" then PISTOL_RELOAD else RIFLE_RELOAD
end

local function updateReload(player: Player, root: BasePart, entry: Armed, clock: number)
	local motion = entry.Motion
	local endsAt = root:GetAttribute("ReloadEndsAt") or 0
	if endsAt == 0 or Weapons[motion.Weapon] == nil or Weapons[motion.Weapon].Melee then
		return
	end
	if math.abs(endsAt - entry.ReloadEndsAt) > SAME_RELOAD then
		entry.NextCue = 1
	end
	entry.ReloadEndsAt = endsAt
	local cue = reloadCues(motion.Weapon)[entry.NextCue]
	if cue and clock - motion.ReloadClock >= cue.At * motion.ReloadTime - cue.Early then
		entry.NextCue += 1
		local speed = if cue.Sound == "SniperBolt" then BOLT_LENGTH / (RELOAD_BOLT * motion.ReloadTime) else 1
		entry.Hands = Sounds.Play(cue.Sound, placeOf(player, root), { Speed = speed })
	end
end

local function updatePlayer(player: Player, root: BasePart)
	local entry = entryOf(player, root)
	local motion = entry.Motion
	local clock = os.clock()
	local previous = motion.Weapon
	WeaponMotion.Update(motion)

	if motion.Weapon ~= previous then
		-- Whatever the hands were doing stops.
		entry.Waiting = nil
		Sounds.Stop(entry.Hands, FADE)
		entry.Hands = nil
		local again = motion.Weapon == entry.DrawnWeapon and clock - entry.DrawnAt < SAME_DRAW
		-- Without a previous weapon this is a new character, and a whole team would sound at once.
		if motion.Weapon ~= "" and previous ~= "" and not again then
			Sounds.Play(drawSound(motion.Weapon), placeOf(player, root))
		end
		if motion.Weapon ~= "" then
			entry.DrawnWeapon, entry.DrawnAt = motion.Weapon, clock
		end
	end

	local shotAt = root:GetAttribute("LastShotAt") or 0
	if player ~= Players.LocalPlayer and shotAt > entry.LastShotAt + SAME_SHOT then
		entry.LastShotAt = shotAt
		shotOf(player, root, entry, firedWeapon(root, previous, shotAt))
	end

	local waiting = entry.Waiting
	if waiting and clock >= waiting.At then
		entry.Waiting = nil
		if motion.Weapon == waiting.Weapon then
			entry.Hands = Sounds.Play(waiting.Sound, placeOf(player, root))
		end
	end
	updateReload(player, root, entry, clock)
end

-- A shot or cut of our own, at the moment we make it.
function GunSounds.OwnShot(shot: Gunplay.Shot)
	local player = Players.LocalPlayer
	local root = rootOf(player)
	if root then
		shotOf(player, root, entryOf(player, root), shot.Weapon)
	end
end

-- A shot of the speaker of Byte. It has to sound exactly like one of another player.
function GunSounds.Fake(weapon: Weapons.Weapon, position: Vector3)
	Sounds.PlayVersion(shotSound(weapon), position)
	local after = AFTER_SHOT[WeaponModels[weapon.Name].Action]
	if after then
		task.delay(after.At / weapon.FireRate, Sounds.Play, after.Sound, position)
	end
end

-- Bullets that end in a wall near us. All pellets of a Shotgun make one sound, at the closest one.
function GunSounds.Impact(origin: Vector3, targets: { Vector3 })
	local ears = Workspace.CurrentCamera.CFrame.Position
	local closest: Vector3? = nil
	local distance = SoundConfig.WallHit1.Range :: number
	for _, target in targets do
		if (target - ears).Magnitude < distance and (target - origin).Magnitude > 1 then
			local direction = (target - origin).Unit
			-- A bullet can also end in a player, or in the air.
			if Workspace:Raycast(target - direction * 0.5, direction, mapParams) then
				closest, distance = target - direction * 0.5, (target - ears).Magnitude
			end
		end
	end
	if closest then
		Sounds.PlayVersion("WallHit", closest)
	end
end

local function triggerPulled()
	local player = Players.LocalPlayer
	local root = rootOf(player)
	if root == nil or (root:GetAttribute("Health") or 0) <= 0 or Loadout.Held(root).Melee or Loadout.Ability(root) then
		return
	end
	local motion = entryOf(player, root).Motion
	local reloading = (root:GetAttribute("ReloadEndsAt") or 0) > 0 and os.clock() - motion.ReloadClock > JUST_STARTED
	if root:GetAttribute("Ammo" .. Loadout.HeldSlot(root)) == 0 and not reloading then
		Sounds.Play("EmptyClick")
	end
end

function GunSounds.Start()
	mapParams = RaycastParams.new()
	mapParams.FilterType = Enum.RaycastFilterType.Include
	mapParams.FilterDescendantsInstances = { Workspace:WaitForChild("Map") }

	local remotes = ReplicatedStorage:WaitForChild("Remotes")
	local function on(name: string, handler: (...any) -> ())
		(remotes:WaitForChild(name) :: RemoteEvent).OnClientEvent:Connect(handler)
	end
	on("HitConfirmed", function(zone: string, _damage: number, killed: boolean)
		Sounds.Play(if killed then "Eliminated" elseif zone == "Head" then "HitHead" else "Hit")
	end)
	on("WasHit", function()
		Sounds.Play("BeingHit")
	end)
	on("NearMiss", function(point: Vector3)
		Sounds.PlayVersion("NearMiss", point)
	end)
	on("KnifeHit", function(point: Vector3)
		Sounds.Play("KnifeHit", point)
	end)

	local context = Players.LocalPlayer:WaitForChild("GameplayContext")
	local fireAction = context:WaitForChild("FireAction") :: InputAction
	fireAction.Pressed:Connect(triggerPulled)

	Players.PlayerRemoving:Connect(function(player)
		armed[player] = nil
	end)
	RunService.PreRender:Connect(function()
		for _, player in Players:GetPlayers() do
			local root = rootOf(player)
			if root then
				updatePlayer(player, root)
			end
		end
	end)
end

return GunSounds
