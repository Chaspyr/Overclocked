--!strict
-- What abilities put into the world: smoke, void walls, slowing fields and flashes. Everything here is decided after the step.
-- A blinded player's Humanoid gets the attributes FlashStartsAt and FlashEndsAt, which the client draws.
-- Coolant and Strobe are invisible parts here. The client's FieldView and StrobeView draw them.
-- The attribute Bounces of a Strobe counts the hits that are hard enough to hear.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local AbilityAim = require(Shared.Combat.AbilityAim)
local AbilityConfig = require(Shared.Config.AbilityConfig)
local Ground = require(Shared.Combat.Ground)
local Zones = require(Shared.Combat.Zones)

type Strobe = { Part: BasePart, Flight: AbilityAim.Flight, StartedAt: number, Steps: number }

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

-- In studs per second, straight into the surface. A canister that comes to rest hits the ground every step.
local HEARD_BOUNCE = 8

local AbilityEffects = {}

-- Persistent, so nobody can look through smoke that is too far away to have streamed in.
local folder = Instance.new("Model")
folder.Name = Zones.FolderName
folder.ModelStreamingMode = Enum.ModelStreamingMode.Persistent

local strobes: { Strobe } = {}

local function newPart(color: Color3): Part
	local part = Instance.new("Part")
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.Material = Enum.Material.SmoothPlastic
	part.Color = color
	return part
end

local function addZone(part: Part, kind: string, startsAt: number, endsAt: number)
	part.Name = kind
	part:SetAttribute("Kind", kind)
	part:SetAttribute("StartsAt", startsAt)
	part:SetAttribute("EndsAt", endsAt)
	part.Parent = folder
end

-- A glowing line on a void wall. `size` and `offset` are relative to the wall.
local function addVoidEdge(wall: Part, size: Vector3, offset: Vector3)
	local edge = newPart(VOID_EDGE_COLOR)
	edge.Name = "Edge"
	edge.Material = Enum.Material.Neon
	edge.Size = size + Vector3.one * VOID_EDGE_OVERLAP
	edge.CFrame = wall.CFrame * CFrame.new(offset)
	edge.Parent = wall
end

local create: { [string]: (use: Abilities.Use) -> () } = {}

function create.Vapor(use)
	local config = AbilityConfig.Vapor
	-- The area that counts as smoke. The cloud never sticks out of it, or a player could look out of a puff unseen.
	local part = newPart(VAPOR_COLOR)
	part.Shape = Enum.PartType.Ball
	part.Size = Vector3.one * config.Radius * 2
	part.Transparency = 1
	part.Position = AbilityAim.Vapor(use.Origin, use.Look)

	-- Hidden inside the cloud. It blocks sight for a player whose game hasn't loaded the cloud yet.
	local core = newPart(VAPOR_COLOR)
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
	addZone(part, "Vapor", use.Time, use.Time + config.Time)
end

function create.Coolant(use)
	local config = AbilityConfig.Coolant
	local part = newPart(Color3.new(1, 1, 1))
	part.Transparency = 1
	part.Size = Vector3.one
	part.Position = AbilityAim.Coolant(use.Origin, use.Look)
	local startsAt = use.Time + config.Delay
	addZone(part, "Coolant", startsAt, startsAt + config.Time)
end

function create.Blackout(use)
	local config = AbilityConfig.Blackout
	local part = newPart(VOID_COLOR)
	-- Neon takes no light or shade, so the wall is one flat, empty color.
	part.Material = Enum.Material.Neon
	part.Size = AbilityAim.BlackoutSize
	part.CFrame = AbilityAim.Blackout(use.Origin, use.Look)
	-- Lines along every edge, except on the ground.
	local size, width = part.Size, VOID_EDGE_WIDTH
	local middle = (size - Vector3.one * width) / 2
	for _, side in { -1, 1 } do
		addVoidEdge(part, Vector3.new(width, width, size.Z), Vector3.new(side * middle.X, middle.Y, 0))
		addVoidEdge(part, Vector3.new(size.X, width, width), Vector3.new(0, middle.Y, side * middle.Z))
		for _, finish in { -1, 1 } do
			addVoidEdge(part, Vector3.new(width, size.Y, width), Vector3.new(side * middle.X, 0, finish * middle.Z))
		end
	end
	addZone(part, "Blackout", use.Time, use.Time + config.Time)
end

function create.Strobe(use)
	local config = AbilityConfig.Strobe
	local flight = AbilityAim.ThrowStrobe(use.Origin, use.Look)
	local part = newPart(Color3.new(1, 1, 1))
	part.Transparency = 1
	part.Name = "Strobe"
	part.Size = Vector3.one * config.Radius * 2
	part:SetAttribute("EndsAt", use.Time + config.Fuse)
	part.Position = flight.Position
	part.Parent = Workspace
	table.insert(strobes, {
		Part = part,
		Flight = flight,
		StartedAt = use.Time,
		Steps = 0,
	})
end

-- Fixed steps, so a Strobe follows exactly the line its player saw. Returns whether it goes off now.
local function moveStrobe(strobe: Strobe, now: number): boolean
	local due = math.min(math.round((now - strobe.StartedAt) / AbilityAim.FlightStep), AbilityAim.StrobeSteps)
	local params = Ground.IgnorePlayers()
	local bounces = 0
	while strobe.Steps < due do
		strobe.Steps += 1
		local speed = AbilityAim.StepStrobe(strobe.Flight, params)
		if speed and speed >= HEARD_BOUNCE then
			bounces += 1
		end
	end
	if bounces > 0 then
		strobe.Part:SetAttribute("Bounces", (strobe.Part:GetAttribute("Bounces") or 0) + bounces)
	end
	strobe.Part.Position = strobe.Flight.Position
	return strobe.Steps >= AbilityAim.StrobeSteps
end

-- How long a flash at `position` blinds a player. Walls and smoke block it, and looking away avoids it.
local function blindTime(player: Player, root: BasePart, position: Vector3): number
	local config = AbilityConfig.Strobe
	local eye = AbilityAim.Eye(root)
	local offset = position - eye
	if offset.Magnitude > config.Range then
		return 0
	end
	if Workspace:Raycast(eye, offset, Ground.IgnorePlayers()) or Zones.SmokeBetween(eye, position) then
		return 0
	end
	local angle = math.deg(player:GetCameraState().CFrame.LookVector:Angle(offset))
	return if angle <= config.FullAngle
		then config.FullTime
		elseif angle <= config.PartialAngle then config.PartialTime
		else 0
end

local function flash(position: Vector3, now: number)
	for _, player in Players:GetPlayers() do
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local state = if root then Abilities.State(root) else nil
		if root == nil or state == nil or (root:GetAttribute("Health") or 0) <= 0 then
			continue
		end
		local blind = blindTime(player, root, position)
		-- A weaker flash never shortens one that is still going.
		if now + blind > math.max(now, state:GetAttribute("FlashEndsAt") or 0) then
			state:SetAttribute("FlashStartsAt", now)
			state:SetAttribute("FlashEndsAt", now + blind)
		end
	end
end

function AbilityEffects.Create(use: Abilities.Use)
	local make = create[use.Id]
	if make then
		make(use)
	end
end

function AbilityEffects.Reset()
	for _, strobe in strobes do
		strobe.Part:Destroy()
	end
	table.clear(strobes)
	folder:ClearAllChildren()
end

-- Call once after every step.
function AbilityEffects.Update()
	local now = time()
	for _, part in folder:GetChildren() do
		if now >= part:GetAttribute("EndsAt") then
			part:Destroy()
		end
	end
	for index = #strobes, 1, -1 do
		local strobe = strobes[index]
		if moveStrobe(strobe, now) then
			flash(strobe.Part.Position, now)
			strobe.Part:Destroy()
			table.remove(strobes, index)
		end
	end
end

function AbilityEffects.Start()
	folder.Parent = Workspace
end

return AbilityEffects
