--!strict
-- What abilities put into the world. Everything here is decided after the step. Most of them are made here.
-- ThrownAbilities, Tripwires, Tapes, Mice, Speakers, Plants and Tangles have the rest.
-- Vapor and Blackout are drawn here. The others are invisible parts, which the client draws: FieldView (Coolant and Mute),
-- WallView (Barrier and Firewall), WaveView (Packet Loss), LoopView (Kick) and BannerView (Pop-up and Incognito).

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local AbilityAim = require(Shared.Combat.AbilityAim)
local AbilityConfig = require(Shared.Config.AbilityConfig)
local Ground = require(Shared.Combat.Ground)
local AbilityParts = require(script.Parent.AbilityParts)
local Mice = require(script.Parent.Mice)
local Plants = require(script.Parent.Plants)
local Speakers = require(script.Parent.Speakers)
local Tangles = require(script.Parent.Tangles)
local Tapes = require(script.Parent.Tapes)
local Targets = require(script.Parent.Targets)
local ThrownAbilities = require(script.Parent.ThrownAbilities)
local Tripwires = require(script.Parent.Tripwires)

type Wave = { Part: Part, Owner: Player, StartedAt: number, Touched: { [BasePart]: true } }

-- Very light, so dark players stand out in front of it, with a little of Haze's purple.
local VAPOR_COLOR = Color3.fromHex("D6D0EA")
-- Just below the deepest groove of the cloud, which is 8.8 of its 10 studs from the center.
local VAPOR_CORE_SCALE = 0.87

local VOID_COLOR = Color3.new(0, 0, 0)
-- Haze's accent color, but darker, because the glow makes it lighter. Only thin lines: a larger glowing surface turns
-- pink and lights up the players in front of it.
local VOID_EDGE_COLOR = Color3.fromHex("5A3FD0")
local VOID_EDGE_WIDTH = 0.2
-- Just enough to lie on top of the wall instead of flickering with it.
local VOID_EDGE_OVERLAP = 0.02

-- Keeps players from climbing over a Barrier. Bullets and thrown things pass, because of the collision group.
local BARRIER_TOP_HEIGHT = 40
local PLAYERS_ONLY_GROUP = "Border"

-- The front of a wave touches everyone up to this far behind it, or someone who runs towards it could slip through.
local WAVE_DEPTH = 4

-- Bullets hit the cross of a sign a little in front of the sign and behind it.
local CROSS_DEPTH = 0.6
-- How long clients have to notice something that happens in one moment, such as a Kick.
local MOMENT = 0.5

local AbilityEffects = {}

local waves: { Wave } = {}
-- A part that disappears together with a zone. If it breaks, the zone goes too.
local companions: { [BasePart]: BasePart } = {}

-- A glowing line on a void wall. `size` and `offset` are relative to the wall.
local function addVoidEdge(wall: Part, size: Vector3, offset: Vector3)
	local edge = AbilityParts.New(VOID_EDGE_COLOR)
	edge.Name = "Edge"
	edge.Material = Enum.Material.Neon
	edge.Size = size + Vector3.one * VOID_EDGE_OVERLAP
	edge.CFrame = wall.CFrame * CFrame.new(offset)
	edge.Parent = wall
end

local create: { [string]: (use: Abilities.Use, place: CFrame, size: Vector3) -> () } = {
	Strobe = ThrownAbilities.Create,
	Pulse = ThrownAbilities.Create,
	Jolt = ThrownAbilities.Create,
	Tripwire = Tripwires.Create,
	Undo = Tapes.Create,
	Mouse = Mice.Create,
	Playback = ThrownAbilities.Create,
	Recovery = Plants.Create,
	Tangle = Tangles.Create,
}

-- Tells the clients that and where an ability was used. They play its sound, and draw a Kick.
local function addMoment(use: Abilities.Use, place: CFrame)
	AbilityParts.AddZone(AbilityParts.Invisible(Vector3.one, place), use.Id, use.Time, use.Time + MOMENT)
end

function create.Multitask(use)
	Mice.Create(use)
	addMoment(use, CFrame.new(use.Origin))
end

function create.Vapor(use, place, size)
	-- The area that counts as smoke. The cloud never sticks out of it, or a player could look out of a puff unseen.
	local part = AbilityParts.New(VAPOR_COLOR)
	part.Shape = Enum.PartType.Ball
	part.Size = size
	part.Transparency = 1
	part.CFrame = place

	-- Hidden inside the cloud. It blocks sight for a player whose game hasn't loaded the cloud yet.
	local core = AbilityParts.New(VAPOR_COLOR)
	core.Name = "Core"
	core.Shape = Enum.PartType.Ball
	core.Size = part.Size * VAPOR_CORE_SCALE
	core.Position = part.Position
	core.Parent = part

	local cloud = ReplicatedStorage.EffectModels.Vapor:Clone()
	cloud.Name = "Cloud"
	cloud.Color = VAPOR_COLOR
	-- Turned differently each time, so two clouds never look the same.
	cloud:PivotTo(CFrame.new(part.Position) * CFrame.Angles(0, math.random() * math.pi * 2, 0))
	cloud.Parent = part
	AbilityParts.AddZone(part, "Vapor", use.Time, use.Time + AbilityConfig.Vapor.Time)
end

function create.Coolant(use, place, size)
	local config = AbilityConfig.Coolant
	local startsAt = use.Time + config.Delay
	AbilityParts.AddZone(AbilityParts.Invisible(size, place), "Coolant", startsAt, startsAt + config.Time)
end

function create.Blackout(use, place, size)
	local part = AbilityParts.New(VOID_COLOR)
	-- Neon takes no light or shade, so the wall is one flat, empty color.
	part.Material = Enum.Material.Neon
	part.Size = size
	part.CFrame = place
	-- Lines along every edge, except on the ground.
	local width = VOID_EDGE_WIDTH
	local middle = (size - Vector3.one * width) / 2
	for _, side in { -1, 1 } do
		addVoidEdge(part, Vector3.new(width, width, size.Z), Vector3.new(side * middle.X, middle.Y, 0))
		addVoidEdge(part, Vector3.new(size.X, width, width), Vector3.new(0, middle.Y, side * middle.Z))
		for _, finish in { -1, 1 } do
			addVoidEdge(part, Vector3.new(width, size.Y, width), Vector3.new(side * middle.X, 0, finish * middle.Z))
		end
	end
	AbilityParts.AddZone(part, "Blackout", use.Time, use.Time + AbilityConfig.Blackout.Time)
end

-- Shared/Simulation/Barriers makes both parts solid once it has unfolded.
function create.Barrier(use, place, size)
	local config = AbilityConfig.Barrier
	local startsAt = use.Time + config.UnfoldTime
	local wall = AbilityParts.Invisible(size, place)
	wall:SetAttribute("Health", config.Health)
	AbilityParts.AddZone(wall, "Barrier", startsAt, math.huge)
	local top = AbilityParts.Invisible(
		Vector3.new(size.X, BARRIER_TOP_HEIGHT, size.Z),
		place * CFrame.new(0, (size.Y + BARRIER_TOP_HEIGHT) / 2, 0)
	)
	top.CollisionGroup = PLAYERS_ONLY_GROUP
	AbilityParts.AddZone(top, "BarrierTop", startsAt, math.huge)
	companions[wall] = top
end

-- ShotResolver stops bullets at it, see Zones.BulletStop.
function create.Firewall(use, place, size)
	AbilityParts.AddZone(AbilityParts.Invisible(size, place), "Firewall", use.Time, use.Time + AbilityConfig.Firewall.Time)
end

function create.PacketLoss(use, place, size)
	local config = AbilityConfig.PacketLoss
	local part = AbilityParts.Invisible(size, place)
	AbilityParts.AddZone(part, "PacketLoss", use.Time, use.Time + config.Length / config.Speed)
	table.insert(waves, { Part = part, Owner = use.Player, StartedAt = use.Time, Touched = {} })
end

-- Pushes everyone it reaches, teammates too. Movement does the pushing, also on their own screen.
function create.Kick(use, place, _size)
	local config = AbilityConfig.Kick
	local params = Ground.IgnorePlayers()
	for _, target in Targets.Living() do
		local direction = AbilityAim.KickPush(place, target.Root.Position - AbilityAim.FromFloor)
		local state = target.State
		if state and direction and target.Player ~= use.Player and Targets.IsInSight(use.Origin, target, params) then
			state:SetAttribute("PushVelocity", direction * config.Speed)
			state:SetAttribute("PushEndsAt", time() + config.PushTime)
		end
	end
	ThrownAbilities.Push(place, use.Origin)
	addMoment(use, place)
end

-- Whoever shoots the cross closes the sign, also teammates.
function create.PopUp(use, place, size)
	local config = AbilityConfig.PopUp
	local sign = AbilityParts.Invisible(size, place)
	local crossSize = Vector3.new(config.Cross, config.Cross, config.Thickness + CROSS_DEPTH)
	local offset = AbilityAim.Cross(place, size) or Vector3.zero
	sign:SetAttribute("Cross", offset)
	local cross = AbilityParts.Invisible(crossSize, place * CFrame.new(offset))
	AbilityParts.MakeFragile(cross)
	AbilityParts.AddObject(cross, "PopUpCross")
	AbilityParts.AddZone(sign, "PopUp", use.Time, use.Time + config.Time)
	companions[sign] = cross
end

-- The client's Sounds leaves out what happens on it, see Zones.IsMuted.
function create.Mute(use, place, size)
	local config = AbilityConfig.Mute
	local startsAt = use.Time + config.Delay
	AbilityParts.AddZone(AbilityParts.Invisible(size, place), "Mute", startsAt, startsAt + config.Time)
end

function create.Incognito(use, place, size)
	local dome = AbilityParts.Invisible(size, place)
	dome.Shape = Enum.PartType.Ball
	AbilityParts.AddZone(dome, "Incognito", use.Time, use.Time + AbilityConfig.Incognito.Time)
end

-- ShotResolver takes damage from it first. BranchView shows who has it.
function create.SafeMode(use)
	local config = AbilityConfig.SafeMode
	local center = use.Origin
	addMoment(use, CFrame.new(center))
	for _, target in Targets.Living() do
		local state = target.State
		local near = (target.Root.Position - center).Magnitude <= config.Radius
		if state and near and not Targets.IsEnemy(use.Player, target) then
			state:SetAttribute("ExtraShield", config.Shield)
			state:SetAttribute("ExtraEndsAt", use.Time + config.Time)
		end
	end
end

-- Switches off the abilities of every enemy the front reaches.
local function moveWave(wave: Wave, now: number)
	local config = AbilityConfig.PacketLoss
	local frame, half = wave.Part.CFrame, wave.Part.Size / 2
	local front = (now - wave.StartedAt) * config.Speed
	local function isTouched(position: Vector3): boolean
		local offset = frame:PointToObjectSpace(position)
		local along = half.Z - offset.Z
		return math.abs(offset.X) <= half.X
			and math.abs(offset.Y) <= half.Y
			and along >= math.max(front - WAVE_DEPTH, 0)
			and along <= math.min(front, config.Length)
	end
	for _, target in Targets.Living() do
		if not wave.Touched[target.Root] and Targets.IsEnemy(wave.Owner, target) and isTouched(target.Root.Position) then
			wave.Touched[target.Root] = true
			Targets.Extend(target, "SilencedEndsAt", now + config.Time)
		end
	end
	Tripwires.Sleep(wave.Owner, now + config.Time, isTouched)
end

function AbilityEffects.Create(use: Abilities.Use)
	local make = create[use.Id]
	if make then
		make(use, use.Place or CFrame.identity, use.Size or Vector3.one)
	end
end

function AbilityEffects.Reset()
	ThrownAbilities.Reset()
	Tripwires.Reset()
	Tapes.Reset()
	Mice.Reset()
	Speakers.Reset()
	Plants.Reset()
	Tangles.Reset()
	table.clear(waves)
	table.clear(companions)
	AbilityParts.Clear()
end

-- Call once after every step.
function AbilityEffects.Update()
	local now = time()
	for index = #waves, 1, -1 do
		moveWave(waves[index], now)
		if now >= waves[index].Part:GetAttribute("EndsAt") then
			table.remove(waves, index)
		end
	end
	Tripwires.Update(now)
	Tapes.Update(now)
	Mice.Update(now)
	Speakers.Update(now)
	Plants.Update(now)
	Tangles.Update(now)
	for _, part in AbilityParts.Zones() do
		local companion = companions[part]
		local isBroken = AbilityParts.IsBroken(part) or (companion ~= nil and AbilityParts.IsBroken(companion))
		if now >= part:GetAttribute("EndsAt") or isBroken then
			if companion then
				companion:Destroy()
				companions[part] = nil
			end
			part:Destroy()
		end
	end
	ThrownAbilities.Update(now)
end

function AbilityEffects.Start()
	AbilityParts.Start()
	Targets.Start()
end

return AbilityEffects
