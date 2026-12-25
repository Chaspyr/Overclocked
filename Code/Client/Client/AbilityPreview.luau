--!strict
-- While an ability is in hand, shows where it will be thrown or how it will look when it is placed. The server uses the
-- same functions (AbilityAim), so this is exactly what the player gets. Only the player who holds the ability sees it,
-- and whoever spectates them. Every projection is aqua and 50% transparent, decided by the project owner.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local AbilityAim = require(Shared:WaitForChild("Combat"):WaitForChild("AbilityAim"))
local Ground = require(Shared:WaitForChild("Combat"):WaitForChild("Ground"))
local Loadout = require(Shared:WaitForChild("Combat"):WaitForChild("Loadout"))
local FieldView = require(script.Parent:WaitForChild("FieldView"))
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
-- A disc on every surface the Strobe bounces off. Slower than this, it only rolls.
local MARK_SPEED = 8
local MARKS = 4
local MARK_SIZE = Vector3.new(0.06, 1.8, 1.8)

type Update = (eye: Vector3, look: Vector3) -> ()

local AbilityPreview = {}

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

-- Each of these makes the parts of one projection, and returns how to move them.
local create: { [string]: (parent: Instance) -> Update } = {}

function create.Strobe(parent)
	local dashes: { BasePart } = {}
	for _ = 1, AbilityAim.StrobeSteps / DASH_STEPS do
		table.insert(dashes, project(Instance.new("Part"), parent))
	end
	local marks: { BasePart } = {}
	for _ = 1, MARKS do
		local mark = Instance.new("Part")
		mark.Shape = Enum.PartType.Cylinder
		mark.Size = MARK_SIZE
		table.insert(marks, project(mark, parent))
	end
	-- Stands where it goes off.
	local canister = project((models:WaitForChild("Strobe"):WaitForChild("Body") :: BasePart):Clone(), parent)

	return function(eye, look)
		local flight = AbilityAim.ThrowStrobe(eye, look)
		local params = Ground.IgnorePlayers()
		local hand = CFrame.lookAlong(Vector3.zero, look):VectorToWorldSpace(HAND)
		local from = flight.Position + hand
		local marked = 0
		for index, dash in dashes do
			for _ = 1, DASH_STEPS do
				local speed, hit = AbilityAim.StepStrobe(flight, params)
				if speed and hit and speed >= MARK_SPEED and marked < MARKS then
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
		canister.Position = flight.Position
	end
end

function create.Vapor(parent)
	local cloud = project((models:WaitForChild("Vapor") :: BasePart):Clone(), parent)
	return function(eye, look)
		cloud.Position = AbilityAim.Vapor(eye, look)
	end
end

function create.Coolant(parent)
	local tiles = FieldView.Tiles()
	local parts: { BasePart } = {}
	for index, tile in tiles do
		local part = project((models:WaitForChild(tile.Shape) :: BasePart):Clone(), parent)
		part.Size *= Vector3.new(tile.Scale, 1, tile.Scale)
		parts[index] = part
	end
	local shownAt: Vector3? = nil
	return function(eye, look)
		local center = AbilityAim.Coolant(eye, look)
		-- Every piece looks for its own ground, so skip that while nothing moves.
		if shownAt and (shownAt - center).Magnitude < 0.01 then
			return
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
	end
end

function create.Blackout(parent)
	local wall = project(Instance.new("Part"), parent)
	wall.Size = AbilityAim.BlackoutSize
	return function(eye, look)
		wall.CFrame = AbilityAim.Blackout(eye, look)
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
			update(AbilityAim.Eye(root), Workspace.CurrentCamera.CFrame.LookVector)
			-- Only now, so it never shows for a moment in the wrong place.
			folder.Parent = Workspace
		end
	end)
end

return AbilityPreview
