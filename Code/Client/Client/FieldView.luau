--!strict
-- Draws fields on the ground as loose plates with a border: Coolant in ice, and Mute in felt.
-- The server only makes an invisible part per field. Every piece lies on the ground below it, also on lower floors.
-- The plates spread out until the field starts to work, and the border closes at that moment.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local Ground = require(Shared:WaitForChild("Combat"):WaitForChild("Ground"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))

export type Kind = "Coolant" | "Mute"

-- The pieces in EffectModels. Without colors, they keep the texture of their model.
type Look = { Plates: { string }, Edge: string, Colors: { Color3 }? }
local LOOKS: { [Kind]: Look } = {
	Coolant = {
		Plates = { "IcePlateA", "IcePlateB" },
		Edge = "IceEdge",
		Colors = { Color3.fromHex("35C4FF"), Color3.fromHex("45CBFF"), Color3.fromHex("2DB7F0") },
	},
	Mute = { Plates = { "FeltPlateA", "FeltPlateB" }, Edge = "FeltEdge" },
}

local GRID = 2.5 -- between the centers of two plates
local PLATE_INNER = 1.2 -- from the center of a plate to its flat sides
local PLATE_OUTER = PLATE_INNER / math.cos(math.pi / 6) -- to its corners
local PLATE_ROOM = 0.6 -- between the plates and the outside of the border
local SMALLEST_PLATE = 0.3 -- of the full size

-- The pieces of the border are made for a field of this size, and scale with others.
local EDGE_PIECES, EDGE_RADIUS = 24, 12
-- From the outside of the border to the middle of a piece.
local EDGE_INWARD = 0.2992

-- The simulation measures from a player's root, which is this high above their feet.
local ROOT_HEIGHT = 3
local GROUND_ABOVE = Zones.FieldHeight - ROOT_HEIGHT
local GROUND_BELOW = Zones.FieldHeight + ROOT_HEIGHT

local GROW_TIME = 0.12 -- per piece
local SHRINK_TIME = 0.25
-- Roblox doesn't allow a size of zero.
local SMALLEST = 0.05

type Place = { Offset: Vector3, Scale: number }
-- One plate or border piece. Offset is from the middle of the field, and Facing is relative to the ground.
export type Tile = { Shape: string, IsEdge: boolean, Offset: Vector3, Facing: CFrame, Scale: number }
type Piece = { Part: BasePart, Size: Vector3, AppearsAt: number }
type Field = { Zone: BasePart, Folder: Folder, Pieces: { Piece }, EndsAt: number, Settled: boolean }

local FieldView = {}

local models = ReplicatedStorage:WaitForChild("EffectModels")
local random = Random.new()
local places: { [Kind]: { Place } } = {}
local fields: { [Instance]: Field } = {}

-- The largest plate that fits both in its own cell of the grid and inside the border, moved towards the middle if needed.
local function fitPlate(center: Vector3, limit: number): Place?
	local distance = center.Magnitude
	local inward = if distance > 0 then -center / distance else Vector3.zero
	local best: Place? = nil
	for step = 0, 24 do
		local shift = step * 0.05
		local scale = 1
		for side = 0, 5 do
			local angle = math.rad(side * 60)
			-- The flat sides face along Z, so the first corner points along X.
			local normal = Vector3.new(math.sin(angle), 0, math.cos(angle))
			scale = math.min(scale, 1 - math.abs(shift * inward:Dot(normal)) / PLATE_INNER)
		end
		local offset = center + inward * shift
		while scale >= SMALLEST_PLATE do
			local furthest = 0
			for corner = 0, 5 do
				local angle = math.rad(corner * 60)
				local point = offset + Vector3.new(math.cos(angle), 0, math.sin(angle)) * PLATE_OUTER * scale
				furthest = math.max(furthest, point.Magnitude)
			end
			if furthest <= limit then
				break
			end
			scale -= 0.02
		end
		if scale >= SMALLEST_PLATE and (best == nil or scale > best.Scale) then
			best = { Offset = offset, Scale = scale }
		end
	end
	return best
end

local function planPlates(radius: number): { Place }
	local plan: { Place } = {}
	local columnWidth = GRID * math.cos(math.pi / 6)
	local columns = math.ceil(radius / columnWidth)
	local rows = math.ceil(radius / GRID) + 1
	for column = -columns, columns do
		for row = -rows, rows do
			local shift = if column % 2 == 0 then 0 else GRID / 2
			local place = fitPlate(Vector3.new(column * columnWidth, 0, row * GRID + shift), radius - PLATE_ROOM)
			if place then
				table.insert(plan, place)
			end
		end
	end
	return plan
end

-- The plates and the border of one field, turned and mixed at random.
function FieldView.Tiles(kind: Kind): { Tile }
	local look = LOOKS[kind]
	local tiles: { Tile } = {}
	for _, place in places[kind] do
		table.insert(tiles, {
			Shape = look.Plates[random:NextInteger(1, #look.Plates)],
			IsEdge = false,
			Offset = place.Offset,
			-- A sixth of a turn keeps the outline and moves the pattern.
			Facing = CFrame.Angles(0, math.rad(60 * random:NextInteger(0, 5)), 0),
			Scale = place.Scale,
		})
	end
	local radius = AbilityConfig[kind].Radius
	local scale = radius / EDGE_RADIUS
	for index = 1, EDGE_PIECES do
		local facing = CFrame.Angles(0, 2 * math.pi * index / EDGE_PIECES, 0)
		local offset = facing.LookVector * (radius - EDGE_INWARD * scale)
		table.insert(tiles, { Shape = look.Edge, IsEdge = true, Offset = offset, Facing = facing, Scale = scale })
	end
	return tiles
end

-- Where a tile of this height lies on the ground. Without ground there is nothing to stand on, so nothing to show.
function FieldView.Lay(center: Vector3, tile: Tile, height: number, params: RaycastParams): CFrame?
	local from = center + tile.Offset + Vector3.new(0, GROUND_ABOVE, 0)
	local hit = Workspace:Raycast(from, Vector3.new(0, -GROUND_ABOVE - GROUND_BELOW, 0), params)
	if hit == nil then
		return nil
	end
	return CFrame.new(hit.Position + hit.Normal * height / 2)
		* CFrame.fromRotationBetweenVectors(Vector3.yAxis, hit.Normal)
		* tile.Facing
end

local function createField(zone: BasePart, kind: Kind)
	local config, colors = AbilityConfig[kind], LOOKS[kind].Colors
	local startsAt = zone:GetAttribute("StartsAt")
	local params = Ground.IgnorePlayers()
	local folder = Instance.new("Folder")
	folder.Name = kind .. "Field"
	local pieces: { Piece } = {}
	for _, tile in FieldView.Tiles(kind) do
		local part = (models:WaitForChild(tile.Shape) :: BasePart):Clone()
		local size = part.Size * Vector3.new(tile.Scale, 1, tile.Scale)
		local place = FieldView.Lay(zone.Position, tile, size.Y, params)
		if place == nil then
			continue
		end
		local appearsAt = startsAt - GROW_TIME
		if not tile.IsEdge then
			if colors then
				part.Color = colors[random:NextInteger(1, #colors)]
			end
			appearsAt = startsAt - config.Delay + tile.Offset.Magnitude / config.Radius * (config.Delay - GROW_TIME)
		end
		part.Transparency = 1
		part.CFrame = place
		part.Parent = folder
		table.insert(pieces, { Part = part, Size = size, AppearsAt = appearsAt })
	end
	folder.Parent = Workspace
	fields[zone] =
		{ Zone = zone, Folder = folder, Pieces = pieces, EndsAt = zone:GetAttribute("EndsAt"), Settled = false }
end

local function updateField(field: Field, now: number)
	-- A new round removes a field before its time.
	local removed = field.Zone.Parent == nil and now < field.EndsAt
	if removed or now >= field.EndsAt + SHRINK_TIME then
		field.Folder:Destroy()
		fields[field.Zone] = nil
		return
	end
	local ending = now > field.EndsAt
	if field.Settled and not ending then
		return
	end
	local settled = true
	local left = 1 - math.clamp((now - field.EndsAt) / SHRINK_TIME, 0, 1)
	for _, piece in field.Pieces do
		local grown = math.clamp((now - piece.AppearsAt) / GROW_TIME, 0, 1)
		settled = settled and grown == 1
		local scale = grown * left
		piece.Part.Size = (piece.Size * Vector3.new(scale, 1, scale)):Max(Vector3.one * SMALLEST)
		piece.Part.Transparency = if scale > 0 then 0 else 1
	end
	field.Settled = settled
end

function FieldView.Start()
	places = { Coolant = planPlates(AbilityConfig.Coolant.Radius), Mute = planPlates(AbilityConfig.Mute.Radius) }
	local folder = Workspace:WaitForChild(Zones.FolderName)
	local function added(zone: Instance)
		local kind = zone:GetAttribute("Kind")
		if zone:IsA("BasePart") and (kind == "Coolant" or kind == "Mute") then
			createField(zone, kind)
		end
	end
	folder.ChildAdded:Connect(added)
	for _, zone in folder:GetChildren() do
		added(zone)
	end
	RunService.PreRender:Connect(function()
		local now = time()
		for _, field in fields do
			updateField(field, now)
		end
	end)
end

return FieldView
