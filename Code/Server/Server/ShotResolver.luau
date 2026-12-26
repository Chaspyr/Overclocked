--!strict
-- Decides what each shot hit and applies the damage. Server only.
-- Barriers, stuck scanners, mice, plants and other things that can break have the attribute Health, see AbilityParts.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local Ballistics = require(Shared.Combat.Ballistics)
local Gunplay = require(Shared.Simulation.Gunplay)
local Hitboxes = require(Shared.Combat.Hitboxes)
local LagCompensation = require(script.Parent.LagCompensation)
local Remotes = require(script.Parent.Remotes)
local Zones = require(Shared.Combat.Zones)

type HitReport = {
	Player: Player,
	Victim: Player?,
	Weapon: string,
	Zone: Hitboxes.Zone,
	Damage: number,
	Killed: boolean,
}
type NearMiss = { Victim: Player, Point: Vector3 }
type ShotReport = { Player: Player, Silenced: boolean, Origin: Vector3, Ends: { Vector3 } }

-- A bullet that passes an enemy's upper body within this many studs makes a sound for that enemy.
local MISS_DISTANCE = 5
local UPPER_BODY = Vector3.new(0, 1, 0)

local ShotResolver = {}

-- Set by Match. Called after the step in which a player eliminated another player.
ShotResolver.OnElimination = nil :: ((player: Player, victim: Player, weapon: string, head: boolean) -> ())?
-- The same for a hit that someone survived.
ShotResolver.OnDamage = nil :: ((player: Player, victim: Player, damage: number) -> ())?

-- Remotes cannot fire inside the simulation, so reports wait here until the step is over.
local hitReports: { HitReport } = {}
local shotReports: { ShotReport } = {}
local nearMisses: { NearMiss } = {}
local knifeHits: { Vector3 } = {}

-- First the extra protection of a Safe Mode, then the shield, then health. Returns whether nothing is left.
local function applyDamage(root: BasePart, amount: number): boolean
	local state = Abilities.State(root)
	local extra = if state then math.min(Abilities.ExtraShield(state, time()), amount) else 0
	if state and extra > 0 then
		state:SetAttribute("ExtraShield", state:GetAttribute("ExtraShield") - extra)
		amount -= extra
	end
	local health = root:GetAttribute("Health") or 0
	local shield = root:GetAttribute("Shield") or 0
	local absorbed = math.min(shield, amount)
	health = math.max(0, health - (amount - absorbed))
	root:SetAttribute("Shield", shield - absorbed)
	root:SetAttribute("Health", health)
	return health <= 0
end

-- Clients hide the body and show it breaking up. Here it stops, or it would fall over and stand in the way unseen.
local function stopBody(character: Model, humanoid: Humanoid)
	-- Otherwise the Humanoid turns the collisions back on.
	humanoid.EvaluateStateMachine = false
	for _, part in character:GetDescendants() do
		if part:IsA("BasePart") then
			part.Anchored = true
			part.CanCollide = false
			part.CanQuery = false
		end
	end
end

local function wallParams(): RaycastParams
	local ignore: { Instance } = {}
	for root in LagCompensation.Targets() do
		if root.Parent then
			table.insert(ignore, root.Parent)
		end
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = ignore
	return params
end

local function areTeammates(player: Player, other: Player?): boolean
	return other ~= nil and other.Team ~= nil and other.Team == player.Team
end

-- Only takes the health away. AbilityEffects removes what is broken after the step.
local function damageObject(player: Player, object: Instance, amount: number)
	local health = object:GetAttribute("Health")
	if health == nil then
		return
	end
	local owner = Players:GetPlayerByUserId(object:GetAttribute("EnemiesOnly") or 0)
	if owner == nil or (owner ~= player and not areTeammates(player, owner)) then
		object:SetAttribute("Health", math.max(0, health - math.round(amount)))
	end
end

-- The point where a bullet passes closest to `target`, or nil if it stays too far away, or starts or ends there.
local function passes(from: Vector3, to: Vector3, target: Vector3): Vector3?
	local along = to - from
	local part = (target - from):Dot(along) / math.max(along:Dot(along), 1e-6)
	if part <= 0 or part >= 1 then
		return nil
	end
	local point = from + along * part
	return if (point - target).Magnitude <= MISS_DISTANCE then point else nil
end

-- Also for silenced guns: whoever is shot at should know, but this doesn't tell where the shooter is.
local function reportNearMisses(shot: Gunplay.Shot, ends: { Vector3 }, poses: { [BasePart]: any }, hits: { [BasePart]: any })
	for root, pose in poses do
		local victim = Players:GetPlayerFromCharacter(root.Parent)
		if victim == nil or hits[root] then
			continue
		end
		for _, target in ends do
			local point = passes(shot.Origin, target, pose.CFrame.Position + UPPER_BODY)
			if point then
				table.insert(nearMisses, { Victim = victim, Point = point })
				break
			end
		end
	end
end

local function resolve(shot: Gunplay.Shot)
	local rewind = math.clamp(shot.ViewLag, 0, LagCompensation.MaxRewind)
	local character = shot.Player.Character
	local poses = {}
	for root in LagCompensation.Targets() do
		if root.Parent == character or (root:GetAttribute("Health") or 0) <= 0 then
			continue
		end
		if areTeammates(shot.Player, Players:GetPlayerFromCharacter(root.Parent)) then
			continue
		end
		local pose = LagCompensation.PoseAt(root, shot.Time - rewind)
		if pose then
			poses[root] = pose
		end
	end

	-- All pellets count as one hit per target, with the best zone any of them reached.
	local hits: { [BasePart]: { Zone: Hitboxes.Zone, Damage: number } } = {}
	local ends = {}
	local params = wallParams()
	for _, direction in shot.Directions do
		local wall = Workspace:Raycast(shot.Origin, direction * shot.Weapon.Range, params)
		local distance = if wall then wall.Distance else shot.Weapon.Range
		-- A knife is no bullet.
		local stopped = if shot.Weapon.Melee then nil else Zones.BulletStop(shot.Origin, direction, distance)
		if stopped then
			distance, wall = stopped, nil
		end
		local hitRoot: BasePart? = nil
		local hitZone: Hitboxes.Zone? = nil
		for root, pose in poses do
			local hit, zone = Hitboxes.Raycast(pose.CFrame, pose.Shape, shot.Origin, direction, distance)
			if hit and zone then
				distance, hitRoot, hitZone = hit, root, zone
			end
		end
		table.insert(ends, shot.Origin + direction * distance)
		if wall and not hitRoot then
			damageObject(shot.Player, wall.Instance, Ballistics.Damage(shot.Weapon, "Body", distance))
		end
		if hitRoot and hitZone then
			local damage = Ballistics.Damage(shot.Weapon, hitZone, distance)
			local hit = hits[hitRoot]
			if hit == nil then
				hits[hitRoot] = { Zone = hitZone, Damage = damage }
			else
				hit.Damage += damage
				if shot.Weapon.Damage[hitZone] > shot.Weapon.Damage[hit.Zone] then
					hit.Zone = hitZone
				end
			end
		end
	end

	if shot.Weapon.Melee then
		if next(hits) then
			table.insert(knifeHits, ends[1])
		end
	else
		reportNearMisses(shot, ends, poses, hits)
		table.insert(shotReports, {
			Player = shot.Player,
			Silenced = shot.Weapon.Silenced == true,
			Origin = shot.Origin,
			Ends = ends,
		})
	end
	for root, hit in hits do
		local damage = math.round(hit.Damage)
		table.insert(hitReports, {
			Player = shot.Player,
			Victim = Players:GetPlayerFromCharacter(root.Parent),
			Weapon = shot.Weapon.Name,
			Zone = hit.Zone,
			Damage = damage,
			Killed = applyDamage(root, damage),
		})
	end
end

function ShotResolver.Start()
	local hitConfirmed = Remotes.Create("HitConfirmed")
	local shotFired = Remotes.Create("ShotFired")
	-- These three are only for sounds.
	local wasHit = Remotes.Create("WasHit")
	local nearMiss = Remotes.Create("NearMiss")
	local knifeHit = Remotes.Create("KnifeHit")

	Gunplay.OnServerShot = resolve

	RunService.PostSimulation:Connect(function()
		for _, report in hitReports do
			hitConfirmed:FireClient(report.Player, report.Zone, report.Damage, report.Killed)
			if report.Victim then
				wasHit:FireClient(report.Victim)
			end
			if report.Victim == nil then
				continue
			elseif report.Killed and ShotResolver.OnElimination then
				ShotResolver.OnElimination(report.Player, report.Victim, report.Weapon, report.Zone == "Head")
			elseif not report.Killed and ShotResolver.OnDamage then
				ShotResolver.OnDamage(report.Player, report.Victim, report.Damage)
			end
		end
		table.clear(hitReports)
		for _, report in shotReports do
			for _, player in Players:GetPlayers() do
				-- The shooter already drew this shot from its own prediction. Not sending a silenced one to enemies
				-- also hides it from cheats.
				if player ~= report.Player and (not report.Silenced or areTeammates(report.Player, player)) then
					shotFired:FireClient(player, report.Player, report.Origin, report.Ends)
				end
			end
		end
		table.clear(shotReports)
		for _, miss in nearMisses do
			nearMiss:FireClient(miss.Victim, miss.Point)
		end
		table.clear(nearMisses)
		for _, point in knifeHits do
			knifeHit:FireAllClients(point)
		end
		table.clear(knifeHits)

		-- The Health attribute is the truth. The Humanoid only follows it.
		for _, player in Players:GetPlayers() do
			local character = player.Character
			local root = character and character:FindFirstChild("HumanoidRootPart")
			local humanoid = character and character:FindFirstChildOfClass("Humanoid")
			local health = root and root:GetAttribute("Health")
			if humanoid and health and humanoid.Health > 0 and humanoid.Health ~= health then
				humanoid.Health = health
			end
			if humanoid and root and humanoid.Health <= 0 and not root.Anchored then
				stopBody(character :: Model, humanoid)
			end
		end
	end)
end

return ShotResolver
