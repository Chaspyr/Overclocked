--!strict
-- While an ability is in hand, shows where it will be thrown or how it will look when it is placed. The server uses the
-- same functions (AbilityAim), so this is exactly what the player gets. Only the player who holds the ability sees it,
-- and whoever spectates them. Every projection is aqua and 50% transparent, decided by the project owner.
-- Where an ability can't be placed, there is no projection.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local AbilityAim = require(Shared:WaitForChild("Combat"):WaitForChild("AbilityAim"))
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local Driving = require(Shared:WaitForChild("Combat"):WaitForChild("Driving"))
local Ground = require(Shared:WaitForChild("Combat"):WaitForChild("Ground"))
local Loadout = require(Shared:WaitForChild("Combat"):WaitForChild("Loadout"))
local BannerView = require(script.Parent:WaitForChild("BannerView"))
local BranchView = require(script.Parent:WaitForChild("BranchView"))
local FieldView = require(script.Parent:WaitForChild("FieldView"))
local LoopView = require(script.Parent:WaitForChild("LoopView"))
local Shapes = require(script.Parent:WaitForChild("Shapes"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))
local Style = require(script.Parent:WaitForChild("Style"))

local TRANSPARENCY = 0.5

-- The line of a throw is made of dashes, so it hides little and no two parts overlap.
local DASH_STEPS = 2 -- steps of the flight per dash
local DASH_PART = 0.6 -- of the distance between two dashes
-- Per stud of distance, so the line is as thin close by as far away.
local DASH_WIDTH = 0.008
local MIN_DASH_WIDTH = 0.03
local MAX_DASH_WIDTH = 0.2
-- Closer to the eyes than this, a dash would cover too much.
local DASHES_FROM = 2.5
-- The line starts at the hand instead of the middle of the screen, and joins the real flight after this many steps.
local HAND = Vector3.new(0.9, -0.9, 0)
local HAND_STEPS = 14
-- A disc on every surface it bounces off. Slower than this, it only rolls.
local MARK_SPEED = 8
local MARKS = 4
local MARK_SIZE = Vector3.new(0.06, 1.8, 1.8)
-- Looks for the ground from this much higher, to lie on top of a curb.
local STRIP_ABOVE = 5
-- The path of a wave on the ground, in this many strips with a gap between them.
local STRIPS = 12
local STRIP_PART = 0.75
-- A tripwire is too thin to see how it lies, so its projection is thicker. A ball shows both ends.
local WIRE_WIDTH = 0.12
local WIRE_END = 0.6
-- Strips on the ground that show how far a Kick reaches, each in a few pieces to follow the ground.
local KICK_PIECES = 6
-- More difference in height than this within one piece is a ledge and not a slope.
local KICK_LEDGE = 2
local KICK_PART = 0.45 -- of the room between two strips
local CROSS_LINE = 0.3
-- The line of a mouse, per stud of distance.
local DRIVE_WIDTH = 0.012
local MIN_DRIVE_WIDTH = 0.12
local MAX_DRIVE_WIDTH = 0.5

-- False means that the ability can't be placed here.
type Update = (eye: Vector3, look: Vector3) -> boolean?

local AbilityPreview = {}

-- Whether the ability in hand can be used where we aim now. The interface shows it too.
AbilityPreview.Possible = true

local models = ReplicatedStorage:WaitForChild("EffectModels")

local function project(part: BasePart, parent: Instance): BasePart
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.Color = Style.Projection
	-- A glowing material looks solid, even when it is 50% transparent.
	part.Material = Enum.Material.SmoothPlastic
	part.Transparency = TRANSPARENCY
	if part:IsA("MeshPart") then
		part.TextureID = ""
	end
	part:ClearAllChildren()
	part.Parent = parent
	return part
end

local function show(part: BasePart, visible: boolean)
	part.Transparency = if visible then TRANSPARENCY else 1
end

-- The line of a throw, the places it bounces off, and `object` where it ends up. `finish` can show more there.
local function throw(id: string, parent: Instance, object: BasePart, finish: ((flight: AbilityAim.Flight) -> ())?): Update
	local dashes: { BasePart } = {}
	for _ = 1, math.ceil(AbilityAim.LongestFlight(id) / DASH_STEPS) do
		table.insert(dashes, project(Instance.new("Part"), parent))
	end
	local marks: { BasePart } = {}
	for _ = 1, MARKS do
		local mark = Instance.new("Part")
		mark.Shape = Enum.PartType.Cylinder
		mark.Size = MARK_SIZE
		table.insert(marks, project(mark, parent))
	end
	project(object, parent)
	local turn = object.CFrame.Rotation

	return function(eye, look)
		local flight = AbilityAim.Throw(id, eye, look)
		local params = Ground.IgnorePlayers()
		local hand = CFrame.lookAlong(Vector3.zero, look):VectorToWorldSpace(HAND)
		local from = flight.Position + hand
		local marked = 0
		for index, dash in dashes do
			for _ = 1, DASH_STEPS do
				local speed, hit = AbilityAim.StepFlight(flight, params)
				if speed and hit and not flight.Stuck and speed >= MARK_SPEED and marked < MARKS then
					marked += 1
					show(marks[marked], true)
					marks[marked].CFrame = CFrame.new(hit.Position + hit.Normal * MARK_SIZE.X / 2)
						* CFrame.fromRotationBetweenVectors(Vector3.xAxis, hit.Normal)
				end
			end
			local to = flight.Position + hand * math.max(1 - index * DASH_STEPS / HAND_STEPS, 0)
			local middle, length = (from + to) / 2, (to - from).Magnitude
			local distance = (middle - eye).Magnitude
			local width = math.clamp(distance * DASH_WIDTH, MIN_DASH_WIDTH, MAX_DASH_WIDTH)
			local visible = length > width and distance > DASHES_FROM
			show(dash, visible)
			if visible then
				dash.Size = Vector3.new(width, width, length * DASH_PART)
				dash.CFrame = CFrame.lookAt(middle, to)
			end
			from = to
		end
		for index = marked + 1, MARKS do
			show(marks[index], false)
		end
		object.CFrame = (if flight.Stuck
			then CFrame.lookAlong(flight.Position, flight.Stuck)
			else CFrame.new(flight.Position)) * turn
		if finish then
			finish(flight)
		end
		return true
	end
end

-- One block of the size that AbilityAim tells.
local function block(id: string, parent: Instance): Update
	local part = project(Instance.new("Part"), parent)
	return function(eye, look)
		local place, size = AbilityAim.Place(id, eye, look)
		if place == nil or size == nil then
			return false
		end
		part.Size = size
		part.CFrame = place
		return true
	end
end

local function model(name: string): BasePart
	local found = models:WaitForChild(name)
	return (if found:IsA("Model") then found:WaitForChild("Body") else found):Clone() :: BasePart
end

-- With all its parts.
local function whole(name: string, parent: Instance): Model
	local new = (models:WaitForChild(name) :: Model):Clone()
	for _, part in new:GetChildren() do
		project(part :: BasePart, new)
	end
	new.Parent = parent
	return new
end

-- A ring of dashes on the ground. Without a center it is hidden.
local function ring(radius: number, parent: Instance): (center: Vector3?) -> ()
	local dashes: { BasePart } = {}
	for _ = 1, Shapes.RingDashes do
		local dash = Instance.new("Part")
		dash.Size = Shapes.RingDashSize(radius)
		table.insert(dashes, project(dash, parent))
	end
	return function(center)
		for index, dash in dashes do
			local place = if center then Shapes.RingDashPlace(index, radius, center) else nil
			show(dash, place ~= nil)
			if place then
				dash.CFrame = place
			end
		end
	end
end

-- The plates of a field, where they will lie.
local function field(kind: FieldView.Kind, parent: Instance): Update
	local tiles = FieldView.Tiles(kind)
	local parts: { BasePart } = {}
	for index, tile in tiles do
		local part = project(model(tile.Shape), parent)
		part.Size *= Vector3.new(tile.Scale, 1, tile.Scale)
		parts[index] = part
	end
	local shownAt: Vector3? = nil
	return function(eye, look)
		local center = (AbilityAim.Place(kind, eye, look) :: CFrame).Position
		-- Every piece looks for its own ground, so skip that while nothing moves.
		if shownAt and (shownAt - center).Magnitude < 0.01 then
			return true
		end
		shownAt = center
		local params = Ground.IgnorePlayers()
		for index, tile in tiles do
			local place = FieldView.Lay(center, tile, parts[index].Size.Y, params)
			show(parts[index], place ~= nil)
			if place then
				parts[index].CFrame = place
			end
		end
		return true
	end
end

-- The lines that mice will drive over the floor, up to the first wall, with a mouse at the end of each.
local function drive(id: string, parent: Instance): Update
	local dashes: { BasePart } = {}
	local ends: { Model } = {}
	local lastFrom: CFrame? = nil
	return function(eye, look)
		local from = AbilityAim.Place(id, eye, look)
		if from == nil then
			return false
		elseif lastFrom and lastFrom:FuzzyEq(from, 1e-3) then
			return true -- every step looks for the floor, so skip that while nothing moves
		end
		lastFrom = from
		local params = Ground.IgnorePlayers()
		local index = 0
		for number, mouse in AbilityAim.Drives(id, from) do
			local at = mouse.Position
			while not mouse.Stopped do
				Driving.Advance(mouse, Driving.Step, params)
				local to = mouse.Position
				local length = (to - at).Magnitude
				if length > 0.1 and (to - eye).Magnitude > DASHES_FROM then
					index += 1
					local dash = dashes[index] or project(Instance.new("Part"), parent)
					dashes[index] = dash
					local width = math.clamp((to - eye).Magnitude * DRIVE_WIDTH, MIN_DRIVE_WIDTH, MAX_DRIVE_WIDTH)
					dash.Size = Vector3.new(width, 0.06, length * DASH_PART)
					dash.CFrame = CFrame.lookAt((at + to) / 2, to) * CFrame.new(0, 0.06, 0)
					show(dash, true)
				end
				at = to
			end
			local finish = ends[number] or whole("Mouse", parent)
			ends[number] = finish
			finish:PivotTo(CFrame.lookAlong(at + Vector3.new(0, finish:GetExtentsSize().Y / 2, 0), mouse.Direction))
			-- One that a wall stops at once would be large in view.
			for _, part in finish:GetChildren() do
				show(part :: BasePart, (at - from.Position).Magnitude > DASHES_FROM)
			end
		end
		for unused = index + 1, #dashes do
			show(dashes[unused], false)
		end
		return true
	end
end

-- Each of these makes the parts of one projection, and returns how to move them.
local create: { [string]: (parent: Instance) -> Update } = {}

function create.Strobe(parent)
	return throw("Strobe", parent, model("Strobe"))
end

function create.Pulse(parent)
	return throw("Pulse", parent, model("Pulse"))
end

-- Also a ring on the ground that shows how far it reaches.
function create.Jolt(parent)
	local showRange = ring(AbilityConfig.Jolt.Range, parent)
	return throw("Jolt", parent, model("Jolt"), function(flight)
		showRange(if flight.Landed then flight.Position else nil)
	end)
end

function create.Vapor(parent)
	local cloud = project(model("Vapor"), parent)
	return function(eye, look)
		local place = AbilityAim.Place("Vapor", eye, look) :: CFrame
		cloud.Position = place.Position
		return true
	end
end

function create.Coolant(parent)
	return field("Coolant", parent)
end

function create.Mute(parent)
	return field("Mute", parent)
end

function create.Undo(parent)
	local tape = project(model("Tape"), parent)
	return function(eye, look)
		local place = AbilityAim.Place("Undo", eye, look)
		if place then
			tape:PivotTo(place)
		end
		return place ~= nil
	end
end

-- Where the blast goes, up to the first wall.
function create.Kick(parent)
	local strips: { BasePart } = {}
	return function(eye, look)
		local index = 0
		for _, line in LoopView.KickLines(AbilityAim.Place("Kick", eye, look) :: CFrame) do
			local from = Ground.Below(line.From + Vector3.yAxis) or line.From
			for piece = 1, KICK_PIECES do
				local over = line.From:Lerp(line.To, piece / KICK_PIECES)
				local to = Ground.Below(over + Vector3.new(0, STRIP_ABOVE, 0)) or over
				index += 1
				local strip = strips[index] or project(Instance.new("Part"), parent)
				strips[index] = strip
				local start, finish = from, to
				if math.abs(to.Y - from.Y) > KICK_LEDGE then
					-- Over a ledge it lies on the lower floor and ends inside the ledge, instead of standing up against it.
					local height = math.min(from.Y, to.Y)
					start, finish = Vector3.new(from.X, height, from.Z), Vector3.new(to.X, height, to.Z)
				end
				local length = (finish - start).Magnitude
				show(strip, length > 0.1)
				if length > 0.1 then
					strip.Size = Vector3.new(line.Room * KICK_PART * (0.4 + 0.6 * piece / KICK_PIECES), 0.06, length)
					strip.CFrame = CFrame.lookAt((start + finish) / 2 + Vector3.new(0, 0.06, 0), finish + Vector3.new(0, 0.06, 0))
				end
				from = to
			end
		end
		return true
	end
end

-- With the cross, because that is where it can be closed.
function create.PopUp(parent)
	local config = AbilityConfig.PopUp
	local sign = project(Instance.new("Part"), parent)
	local lines: { BasePart } = {}
	for side = 1, 2 do
		local line = Instance.new("Part")
		line.Size = Vector3.new(CROSS_LINE, config.Cross, config.Thickness + 0.2)
		lines[side] = project(line, parent)
	end
	return function(eye, look)
		local place, size, cross = AbilityAim.Place("PopUp", eye, look)
		if place == nil or size == nil or cross == nil then
			return false
		end
		sign.Size = size
		sign.CFrame = place
		for side, line in lines do
			line.CFrame = place * CFrame.new(cross) * CFrame.Angles(0, 0, math.rad(if side == 1 then 45 else -45))
		end
		return true
	end
end

-- Nothing shows of a ball around us, so from the inside we see the dome itself. From the outside, a ball hides less than
-- the dome, because its inside doesn't show through.
function create.Incognito(parent)
	local radius = AbilityConfig.Incognito.Radius
	local ball = Instance.new("Part")
	ball.Shape = Enum.PartType.Ball
	ball.Size = Vector3.one * radius * 2
	project(ball, parent)
	local dome = project(BannerView.Dome(radius), parent)
	local wasInside: boolean? = nil
	return function(eye, look)
		local place = AbilityAim.Place("Incognito", eye, look) :: CFrame
		local isInside = (eye - place.Position).Magnitude < radius
		if isInside ~= wasInside then
			wasInside = isInside
			show(ball, not isInside)
			show(dome, isInside)
		end
		ball.CFrame = place
		dome:PivotTo(place)
		return true
	end
end

function create.Blackout(parent)
	return block("Blackout", parent)
end

function create.Barrier(parent)
	return block("Barrier", parent)
end

function create.Firewall(parent)
	return block("Firewall", parent)
end

function create.PacketLoss(parent)
	local config = AbilityConfig.PacketLoss
	local length = config.Length / STRIPS
	local strips: { BasePart } = {}
	for _ = 1, STRIPS do
		local strip = Instance.new("Part")
		strip.Size = Vector3.new(config.Width, 0.06, length * STRIP_PART)
		table.insert(strips, project(strip, parent))
	end
	return function(eye, look)
		local path = AbilityAim.Place("PacketLoss", eye, look) :: CFrame
		for index, strip in strips do
			local center = path * Vector3.new(0, 0, config.Length / 2 - (index - 0.5) * length)
			-- Inside a building this finds the floor below it.
			local ground = Ground.Below(center + Vector3.new(0, 1, 0)) or center
			strip.CFrame = CFrame.new(ground + Vector3.new(0, 0.06, 0)) * path.Rotation
		end
		return true
	end
end

function create.Tripwire(parent)
	local wire = project(Instance.new("Part"), parent)
	local ends: { BasePart } = {}
	for side = 1, 2 do
		local ball = Instance.new("Part")
		ball.Shape = Enum.PartType.Ball
		ball.Size = Vector3.one * WIRE_END
		ends[side] = project(ball, parent)
	end
	return function(eye, look)
		local place, size = AbilityAim.Place("Tripwire", eye, look)
		if place == nil or size == nil then
			return false
		end
		wire.Size = Vector3.new(WIRE_WIDTH, WIRE_WIDTH, size.Z)
		wire.CFrame = place
		for side, ball in ends do
			ball.CFrame = place * CFrame.new(0, 0, (side - 1.5) * size.Z)
		end
		return true
	end
end

function create.Mouse(parent)
	return drive("Mouse", parent)
end

function create.Multitask(parent)
	return drive("Multitask", parent)
end

function create.Playback(parent)
	return throw("Playback", parent, model("Playback"))
end

-- The plant, and the circle in which it heals.
function create.Recovery(parent)
	local plant = project(model("Recovery"), parent)
	local showRange = ring(AbilityConfig.Recovery.Radius, parent)
	return function(eye, look)
		local place = AbilityAim.Place("Recovery", eye, look)
		if place then
			plant:PivotTo(place)
			showRange(place.Position)
		end
		return place ~= nil
	end
end

function create.Tangle(parent)
	local pieces: { BasePart } = {}
	for index = 1, BranchView.CablePieces do
		pieces[index] = project(BranchView.CablePiece(index), parent)
	end
	local lastPlace: CFrame? = nil
	return function(eye, look)
		local place = AbilityAim.Place("Tangle", eye, look)
		if place == nil then
			return false
		elseif lastPlace and lastPlace:FuzzyEq(place, 1e-3) then
			return true
		end
		lastPlace = place
		for index, piece in BranchView.LayCable(place) do
			show(pieces[index], piece ~= false)
			if piece then
				pieces[index].Size, pieces[index].CFrame = piece.Size, piece.At
			end
		end
		return true
	end
end

local shown = ""
local folder: Folder? = nil
local update: Update? = nil

local function choose(id: string)
	if id == shown then
		return
	end
	shown = id
	if folder then
		folder:Destroy()
	end
	folder, update = nil, nil
	AbilityPreview.Possible = true
	if create[id] then
		local new = Instance.new("Folder")
		new.Name = "AbilityPreview"
		update = create[id](new)
		folder = new
	end
end

function AbilityPreview.Start()
	-- After the camera has moved, or it would trail behind.
	RunService:BindToRenderStep("AbilityPreview", Enum.RenderPriority.Last.Value, function()
		local character = (Spectator.Target or Players.LocalPlayer).Character
		local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local alive = root ~= nil and (root:GetAttribute("Health") or 0) > 0
		local ability = if root and alive then Loadout.Ability(root) else nil
		choose(if ability then ability.Id else "")
		if root and update and folder then
			AbilityPreview.Possible = update(AbilityAim.Eye(root), Workspace.CurrentCamera.CFrame.LookVector) ~= false
			-- Only now, so it never shows for a moment in the wrong place.
			folder.Parent = if AbilityPreview.Possible then Workspace else nil
		end
	end)
end

return AbilityPreview
