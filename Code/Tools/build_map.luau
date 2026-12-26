-- Builds Workspace.Map in Studio, in Edit mode. Not part of the game and not synced.
--
-- 1. Insert the uploaded map model into ServerStorage, and the model with recolored cover next to it. The loose pieces
--    of finished areas are in ServerStorage.MapPieces, as uploaded. The crate is in ServerStorage.StyleTest.
-- 2. Run Code/Tools/map_data.ps1. It puts this file, the plan and the collision list in Studio, in Shared.
-- 3. Run `return require(game.ReplicatedStorage.Shared.MapBuild:Clone())` in Studio.
-- 4. Run Code/Tools/map_data.ps1 -Remove.
--
-- Everything it makes is replaced on the next run, so change the plan and not the parts.

local HttpService = game:GetService("HttpService")
local PhysicsService = game:GetService("PhysicsService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")

local SKY = 60 -- top of the walls that only players feel
-- Roblox lifts a player over edges up to 2 studs higher than a jump, so everything from this height is closed off.
local CLIMB_HEIGHT = 8
local BORDER_DEPTH = 4 -- thick enough that a dash can't pass through
local BARRIER_COLOR = Color3.fromHex("86A19E")
local BARRIER_HEIGHT = 20 -- roofs are 16 high
local MARK_COLOR = Color3.fromHex("F5EDDC")
local MARK_WIDTH = 0.5
-- Finished areas, with the plain meshes they replace. Their collision stays that of the plain blocks.
local FINISHED: { [string]: { string } } = {
	bakery_area = {
		"bakery",
		"landmark_bakery",
		"cover_bakery_shop",
		"cover_oven",
		"cover_bread_van",
		"cover_flour_silo",
		"cover_flour_sacks",
		"cover_bread_racks",
		"cover_crates",
	},
	basin_area = {
		"basin",
		"cover_pipe_valve_west",
		"cover_pipe_valve_east",
		"cover_ice_boxes",
	},
	cold_hall_area = {
		"cold_hall",
		"landmark_cold_hall",
		"cover_ice_machine",
		"cover_freezer_row",
		"cover_stacked_freezers",
		"cover_shelf",
		"cover_cold_store",
		"cover_cool_boxes",
		"cover_counter",
	},
	quay_area = {
		"quay",
		"landmark_quay",
		"cover_fish_stall",
		"cover_bollard_crates",
	},
	nets_area = {
		"nets",
		"landmark_nets",
		"cover_cable_spools",
		"steps",
		"landmark_steps",
	},
	laundry_area = {
		"laundry",
		"landmark_laundry",
		"cover_washing_machines",
		"alley",
		"landmark_alley",
		"cover_laundry_cart",
	},
	ferry_area = {
		"ferry",
		"landmark_ferry",
		"cover_ticket_booth",
	},
	post_area = {
		"post_office",
		"landmark_post_office",
		"cover_sorting_kiosk",
	},
}

-- Cloned, so a second run in the same session doesn't get the old data.
local data = require(ReplicatedStorage.Shared.MapBuildData:Clone())
local MapConfig = require(ReplicatedStorage.Shared.Config.MapConfig:Clone())
local MapPlan = require(ReplicatedStorage.Shared.Config.MapPlan:Clone())
local plan = HttpService:JSONDecode(data.Plan)
local boxes = HttpService:JSONDecode(data.Collision)
local prefix = data.Model .. "_"

local map = Instance.new("Model")
map.Name = "Map"
-- Sent to every player as a whole, so nobody falls through a floor that has not arrived.
map.ModelStreamingMode = Enum.ModelStreamingMode.Persistent

local function group(name: string): Folder
	local folder = Instance.new("Folder")
	folder.Name = name
	folder.Parent = map
	return folder
end

local function box(parent: Instance, name: string, cframe: CFrame, size: Vector3): Part
	local part = Instance.new("Part")
	part.Name = name
	part.Size = size
	part.CFrame = cframe
	part.Anchored = true
	part.CanTouch = false
	part.CastShadow = false
	part.Transparency = 1
	part.TopSurface = Enum.SurfaceType.Smooth
	part.BottomSurface = Enum.SurfaceType.Smooth
	part.Parent = parent
	return part
end

-- What you see. The model arrives turned at random, so the water shows how to put it back.
local visual = group("Visual")
local source = ServerStorage[data.Model]
local water = source:FindFirstChild(prefix .. "water", true)
while water and not water:IsA("BasePart") do
	water = water:FindFirstChildWhichIsA("BasePart", true)
end
local move = CFrame.new(0, -6.5, 0) * water.CFrame:Inverse()

-- Cover that was uploaded again in other colors. Same names, shapes and places as in the whole map.
local recolored: { [string]: MeshPart } = {}
for _, instance in ServerStorage[data.Model .. "_cover"]:GetDescendants() do
	if instance:IsA("MeshPart") then
		recolored[instance.Name] = instance
	end
end

local function show(original: MeshPart, name: string, cframe: CFrame, parent: Instance)
	local part = original:Clone()
	part.Name = name
	part.CFrame = cframe
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.RenderFidelity = Enum.RenderFidelity.Precise
	part.Parent = parent
end

local replaced: { [string]: boolean } = {}
for _, names in FINISHED do
	for _, name in names do
		assert(source:FindFirstChild(prefix .. name, true), `the map has no {name}`)
		replaced[prefix .. name] = true
	end
end

for _, original in source:GetDescendants() do
	if original:IsA("MeshPart") and not replaced[original.Name] then
		local newer = recolored[original.Name]
		assert(newer == nil or newer.Size:FuzzyEq(original.Size, 0.001), `{original.Name} has another size`)
		show(newer or original, string.sub(original.Name, #prefix + 1), move * original.CFrame, visual)
	end
end

-- The finished areas, from loose pieces. A mesh is placed by the middle of the box around it.
local loose: { [string]: MeshPart } = {}
for _, folder in { ServerStorage.MapPieces, ServerStorage.StyleTest.crate } do
	for _, instance in folder:GetDescendants() do
		if instance:IsA("MeshPart") then
			loose[instance.Name] = instance
		end
	end
end
for area in FINISHED do
	local folder = Instance.new("Folder")
	folder.Name = area
	folder.Parent = visual
	local pieces = {}
	for _, piece in HttpService:JSONDecode(data.Areas[area].Pieces) do
		pieces[piece.piece] = piece
	end
	for _, placed in HttpService:JSONDecode(data.Areas[area].Layout) do
		local original = loose[placed.piece]
		local piece = pieces[placed.piece]
		assert(original and piece, `{placed.piece} is missing`)
		assert(original.Size:FuzzyEq(Vector3.new(table.unpack(piece.size)), 0.02), `{placed.piece} has another size`)
		local turn =
			CFrame.Angles(math.rad(placed.rotation[1]), math.rad(placed.rotation[2]), math.rad(placed.rotation[3]))
		local origin = CFrame.new(table.unpack(placed.position)) * turn
		show(original, placed.piece, origin * CFrame.new(table.unpack(piece.center)), folder)
	end
end

-- CanQuery does nothing on parts that collide, so shots only pass through the border because of these groups.
-- Server/Spawner puts characters in "Players". Everything else is in "Default".
for _, name in { "Players", "Border" } do
	if not PhysicsService:IsCollisionGroupRegistered(name) then
		PhysicsService:RegisterCollisionGroup(name)
	end
end
PhysicsService:CollisionGroupSetCollidable("Border", "Default", false)
PhysicsService:CollisionGroupSetCollidable("Border", "Players", true)

-- What stops players and bullets.
local collision = group("Collision")
local border = group("Border")

-- What stops only players.
local function wall(name: string, cframe: CFrame, size: Vector3)
	box(border, name, cframe, size).CollisionGroup = "Border"
end

local function wallAbove(name: string, center: Vector3, size: Vector3)
	local top = center.Y + size.Y / 2
	local height = SKY - top
	wall(name, CFrame.new(center.X, top + height / 2, center.Z), Vector3.new(size.X, height, size.Z))
end

local function insidePlan(x: number, z: number): boolean
	for _, area in plan.areas do
		local r = area.rect
		if x > r[1] and x < r[3] and z > r[2] and z < r[4] then
			return true
		end
	end
	return false
end

for _, b in boxes do
	local center, size = Vector3.new(table.unpack(b.center)), Vector3.new(table.unpack(b.size))
	local turn = CFrame.Angles(math.rad(b.rotation[1]), math.rad(b.rotation[2]), math.rad(b.rotation[3]))
	box(collision, b.name, CFrame.new(center) * turn, size)

	-- Players can't stand on buildings and high cover, or cross the railings to the water.
	local top = center.Y + size.Y / 2
	if string.find(b.name, "^building") or (string.find(b.name, "^cover") and top >= CLIMB_HEIGHT) then
		wallAbove(b.name, center, size)
	elseif string.find(b.name, "^railing") then
		local along = if size.X < size.Z then Vector3.xAxis else Vector3.zAxis
		local thin = math.min(size.X, size.Z)
		local ahead = center + along * (thin / 2 + 0.5)
		local out = if insidePlan(ahead.X, ahead.Z) then -along else along
		local bottom = center.Y - size.Y / 2
		local middle = center + out * (BORDER_DEPTH - thin) / 2
		wall(
			b.name,
			CFrame.new(middle.X, (bottom + SKY) / 2, middle.Z),
			size + along * (BORDER_DEPTH - thin) + Vector3.yAxis * (SKY - bottom - size.Y)
		)
	end
end

-- The windmill, on the floor of the basin.
local windmill = ServerStorage.StyleTest.fan_windmill:Clone()
windmill:PivotTo(CFrame.new(0, -4, -4))
windmill.Parent = map
local base = windmill.Collision.Base
wallAbove("windmill", base.Position, base.Size)

-- The walls of the buy phase. Shared/Simulation/Barriers switches them on.
local barriers = group("Barriers")
for team, list in plan.barriers do
	for _, barrier in list do
		local l = barrier.line
		local size = Vector3.new(math.max(l[3] - l[1], 1), BARRIER_HEIGHT, math.max(l[4] - l[2], 1))
		local part = box(
			barriers,
			team .. "_" .. barrier.name,
			CFrame.new((l[1] + l[3]) / 2, BARRIER_HEIGHT / 2, (l[2] + l[4]) / 2),
			size
		)
		part.Color = BARRIER_COLOR
		part.Material = Enum.Material.SmoothPlastic
		part.Transparency = 0.4
		part.CanCollide = false
		part.CanQuery = false

		-- An invisible part on top, so nobody gets over by standing on teammates.
		local above = part:Clone()
		above.Size = Vector3.new(size.X, SKY - BARRIER_HEIGHT, size.Z)
		above.CFrame = part.CFrame + Vector3.yAxis * SKY / 2
		above.Transparency = 1
		above.Parent = barriers
	end
end

-- Lines on the floor around the places where the bomb can be planted.
local marks = group("SiteMarks")
for name, site in plan.sites do
	local r = site.rect
	local w, d = r[3] - r[1], r[4] - r[2]
	for _, line in
		{
			{ (r[1] + r[3]) / 2, r[2] + MARK_WIDTH / 2, w, MARK_WIDTH },
			{ (r[1] + r[3]) / 2, r[4] - MARK_WIDTH / 2, w, MARK_WIDTH },
			{ r[1] + MARK_WIDTH / 2, (r[2] + r[4]) / 2, MARK_WIDTH, d },
			{ r[3] - MARK_WIDTH / 2, (r[2] + r[4]) / 2, MARK_WIDTH, d },
		}
	do
		local part = box(marks, name, CFrame.new(line[1], 0, line[2]), Vector3.new(line[3], 0.1, line[4]))
		part.Color = MARK_COLOR
		part.Material = Enum.Material.SmoothPlastic
		part.Transparency = 0
		part.CanCollide = false
		part.CanQuery = false
	end
	local config = MapConfig.BombSites[name]
	assert(
		config.Center == Vector3.new((r[1] + r[3]) / 2, 0, (r[2] + r[4]) / 2) and config.Size == Vector2.new(w, d),
		`MapConfig has other values for site {name}`
	)
end
for kind, list in { Floors = plan.areas, Cover = plan.cover } do
	assert(#MapPlan[kind] == #list, `MapPlan has another number of {kind}`)
	for index, item in list do
		assert(table.concat(MapPlan[kind][index], " ") == table.concat(item.rect, " "), `MapPlan has other {kind} at {index}`)
	end
end
for _, orb in plan.orbs do
	assert(MapConfig.Orbs[orb.name] == Vector3.new(orb.at[1], 0, orb.at[2]), `MapConfig has another place for orb {orb.name}`)
end
for team, side in { attack = "Attack", defense = "Defense" } do
	local center = MapConfig.Spawns[side].Center
	assert(
		center.X == plan.spawns[team][1] and center.Z == plan.spawns[team][2],
		`MapConfig has another start for {side}`
	)
end

local old = workspace:FindFirstChild("Map")
if old then
	old:Destroy()
end
map.Parent = workspace
local meshes = 0
for _, instance in visual:GetDescendants() do
	if instance:IsA("MeshPart") then
		meshes += 1
	end
end
return `{meshes} meshes, {#collision:GetChildren()} boxes, {#border:GetChildren()} border walls, {#barriers:GetChildren()} barriers`
