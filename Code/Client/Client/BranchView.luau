--!strict
-- Draws the plants and the cables of Branch, with their sounds, and the green edge at the feet of everyone with a Safe Mode,
-- enemies too. AbilitySounds plays the sounds of a Safe Mode.
-- Enemies see the cables only from close by. The server decides what they do, see Plants, Tangles and AbilityEffects.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Abilities = require(Shared:WaitForChild("Simulation"):WaitForChild("Abilities"))
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local Ground = require(Shared:WaitForChild("Combat"):WaitForChild("Ground"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local Effects = require(script.Parent:WaitForChild("Effects"))
local OtherPlayers = require(script.Parent:WaitForChild("OtherPlayers"))
local Shapes = require(script.Parent:WaitForChild("Shapes"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local ViewLag = require(script.Parent:WaitForChild("ViewLag"))

local GREEN = Color3.fromHex("62B811")
-- Darker, because the glow makes it lighter.
local GLOWING_GREEN = Color3.fromHex("4A8F0C")
-- Something that disappears this long before its end was shot.
local END_MARGIN = 0.15
-- Something that is there for longer, such as when we just joined, no longer gets its first sound.
local TOO_LATE = 1
-- A plant gives one health at a time. It sounds until none has followed for this long.
local HEAL_PAUSE = 0.4
local HEAL_FADE = 0.3
-- Just above the ground, or the floor would muffle it.
local ABOVE_GROUND = Vector3.new(0, 1, 0)

-- One long cable that lies in uneven circles, in straight pieces with round ends, and a plug at its outer end.
local CABLE_PIECES = 52
local CABLE_TURNS = 4.3
local CABLE_WIDTH = 0.26
-- One in this many pieces has leaves.
local LEAVES_EVERY = 6
-- From the end of the cable, which goes a little into the plug.
local PLUG_MIDDLE, PLUG_TIP = 0.39, 0.79
-- From the edge of the area that catches someone to the outside of the cable.
local CABLE_INWARD = 0.15
-- Looks for the ground from this far above the middle.
local CABLE_ABOVE = 1.5
-- Further below the middle than this is another floor.
local CABLE_DROP = 1.5
-- An enemy sees it appear over this many studs.
local FADE = 4

local EDGE_WIDTH, EDGE_HEIGHT = 3.4, 0.22

type Plant = {
	Part: BasePart,
	Model: Model,
	Folder: Folder,
	Dashes: { BasePart },
	Shown: number,
	Left: number,
	HealedAt: number,
	Heal: Sounds.Playing?,
}
type Tangle = { Part: BasePart, Folder: Folder }

local BranchView = {}

local models = ReplicatedStorage:WaitForChild("EffectModels")
local plants: { [Instance]: Plant } = {}
local tangles: { [Instance]: Tangle } = {}
local edges: { [Player]: BasePart } = {}

-- With the plug.
BranchView.CablePieces = CABLE_PIECES + 1

-- Where the cable goes, seen from its middle. Always the same, so the projection is what the player gets.
local cable: { Vector3 } = {}
for index = 0, CABLE_PIECES do
	-- The square root keeps the pieces about equally long.
	local part = math.sqrt((index + 1) / (CABLE_PIECES + 1))
	local angle = part * CABLE_TURNS * 2 * math.pi
	local most = AbilityConfig.Tangle.Radius - CABLE_INWARD
	local radius = most * part * (0.92 + 0.08 * math.sin(angle * 2.7))
	table.insert(cable, Vector3.new(math.cos(angle) * radius, 0, math.sin(angle) * radius))
end
local finish = cable[#cable]
table.insert(cable, finish + (finish - cable[#cable - 1]).Unit * PLUG_TIP)

local function cableShape(index: number): BasePart
	local name = if index > CABLE_PIECES then "CablePlug" elseif index % LEAVES_EVERY == 0 then "CableB" else "CableA"
	return models:WaitForChild(name) :: BasePart
end

-- One piece, still without a place. The last one is the plug.
function BranchView.CablePiece(index: number): BasePart
	return cableShape(index):Clone()
end

-- The size and place of every piece of cable on the ground around `at`, or false where a wall or a ledge is in the way.
function BranchView.LayCable(at: CFrame): { { Size: Vector3, At: CFrame } | false }
	local params = Ground.IgnorePlayers()
	local middle = at * Vector3.new(0, CABLE_ABOVE, 0)
	local points: { Vector3 | false } = {}
	for index, offset in cable do
		local over = at * (offset + Vector3.new(0, CABLE_ABOVE, 0))
		local hit = if Workspace:Raycast(middle, over - middle, params)
			then nil
			else Workspace:Raycast(over, Vector3.new(0, -CABLE_ABOVE - CABLE_DROP, 0), params)
		points[index] = if hit then hit.Position else false
	end
	local pieces: { { Size: Vector3, At: CFrame } | false } = {}
	for index = 1, BranchView.CablePieces do
		local from, to = points[index], points[index + 1]
		if not (from and to) then
			pieces[index] = false
			continue
		end
		local size, length = cableShape(index).Size, (to - from).Magnitude
		local forward = PLUG_MIDDLE
		if index <= CABLE_PIECES then
			-- The round ends of two pieces lie on top of each other, so there is no gap in a bend.
			size = Vector3.new(size.X, size.Y, length + CABLE_WIDTH)
			forward = length / 2
		end
		pieces[index] = { Size = size, At = CFrame.lookAt(from, to) * CFrame.new(0, size.Y / 2, -forward) }
	end
	return pieces
end

local function wasShot(part: BasePart): boolean
	return time() < (part:GetAttribute("EndsAt") or math.huge) - END_MARGIN and not MatchState.IsClearing(time())
end

local function added(part: Instance)
	local kind = part:GetAttribute("Kind")
	if not part:IsA("BasePart") or plants[part] or tangles[part] then
		return
	elseif kind == "Recovery" then
		local folder = Instance.new("Folder")
		folder.Name = "RecoveryDrawing"
		local floor = part.Position - Vector3.new(0, part.Size.Y / 2, 0)
		local model = (models:WaitForChild("Recovery") :: Model):Clone()
		model:PivotTo(CFrame.new(floor))
		model.Parent = folder
		local radius = AbilityConfig.Recovery.Radius
		local dashes: { BasePart } = {}
		for index = 1, Shapes.RingDashes do
			local at = Shapes.RingDashPlace(index, radius, floor)
			if at then
				table.insert(dashes, Shapes.Part(GREEN, Shapes.RingDashSize(radius), at, folder))
			end
		end
		folder.Parent = Workspace
		plants[part] = {
			Part = part,
			Model = model,
			Folder = folder,
			Dashes = dashes,
			Shown = #dashes,
			Left = part:GetAttribute("Left") or 0,
			HealedAt = -math.huge,
			Heal = nil,
		}
		if time() < part:GetAttribute("EndsAt") - AbilityConfig.Recovery.Time + TOO_LATE then
			Sounds.Play("Recovery", part.Position)
		end
	elseif kind == "Tangle" then
		local folder = Instance.new("Folder")
		folder.Name = "TangleDrawing"
		-- The part is a cylinder on its side, and its middle is a little above the ground.
		local at = part.CFrame * CFrame.Angles(0, 0, -math.pi / 2) * CFrame.new(0, -part.Size.X / 2, 0)
		for index, piece in BranchView.LayCable(at) do
			if piece then
				local shape = BranchView.CablePiece(index)
				shape.Size, shape.CFrame = piece.Size, piece.At
				shape.Parent = folder
			end
		end
		folder.Parent = Workspace
		tangles[part] = { Part = part, Folder = folder }
		if time() < part:GetAttribute("StartsAt") + TOO_LATE then
			Sounds.Play("Tangle", part.Position + ABOVE_GROUND)
		end
	end
end

local function updateHeal(plant: Plant)
	local part = plant.Part
	local left = part:GetAttribute("Left") or 0
	if left < plant.Left then
		plant.HealedAt = time()
	end
	plant.Left = left
	local heals = part.Parent ~= nil and time() < plant.HealedAt + HEAL_PAUSE
	if heals and plant.Heal == nil then
		plant.Heal = Sounds.Play("RecoveryHeal", part.Position, { Loop = true })
	elseif not heals and plant.Heal then
		Sounds.Stop(plant.Heal, HEAL_FADE)
		plant.Heal = nil
	end
end

-- The ring gets shorter with the health that is left.
local function updatePlant(plant: Plant)
	local part = plant.Part
	updateHeal(plant)
	if part.Parent == nil then
		plants[part] = nil
		plant.Folder:Destroy()
		if wasShot(part) then
			Effects.Sparks(part.Position, GLOWING_GREEN)
			Sounds.Play("RecoveryBroken", part.Position)
		end
		return
	end
	local left = (part:GetAttribute("Left") or 0) / AbilityConfig.Recovery.Total
	local shown = math.ceil(#plant.Dashes * left)
	if shown ~= plant.Shown then
		plant.Shown = shown
		for index, dash in plant.Dashes do
			dash.Transparency = if index <= shown then 0 else 1
		end
	end
end

local function updateTangle(tangle: Tangle)
	local part = tangle.Part
	if part.Parent == nil then
		tangles[part] = nil
		tangle.Folder:Destroy()
		if wasShot(part) then
			Effects.Sparks(part.Position, GLOWING_GREEN)
			Sounds.Play("TangleBroken", part.Position + ABOVE_GROUND)
		end
		return
	end
	local owner = Players:GetPlayerByUserId(part:GetAttribute("OwnerId"))
	local transparency = 0
	-- Once it has caught someone, everyone may see it.
	if owner and owner ~= Players.LocalPlayer and OtherPlayers.IsEnemy(owner) and not part:GetAttribute("EndsAt") then
		local config = AbilityConfig.Tangle
		local away = (part.Position - Workspace.CurrentCamera.CFrame.Position).Magnitude - config.Radius
		transparency = math.clamp((away - config.SeenFrom) / FADE, 0, 1)
	end
	for _, piece in tangle.Folder:GetChildren() do
		(piece :: BasePart).Transparency = transparency
	end
end

local function updateEdge(player: Player)
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local now = if player == Players.LocalPlayer then time() else ViewLag.Time
	local alive = root ~= nil and (root:GetAttribute("Health") or 0) > 0
	local edge = edges[player]
	if not (alive and root and humanoid and Abilities.ExtraShield(humanoid, now) > 0) then
		if edge then
			edge:Destroy()
			edges[player] = nil
		end
		return
	end
	if edge == nil then
		edge = (models:WaitForChild("Ring") :: BasePart):Clone()
		edge.Name = "SafeModeEdge"
		edge.Color = GLOWING_GREEN
		edge.Material = Enum.Material.Neon
		edge.Size = Vector3.new(EDGE_WIDTH, EDGE_HEIGHT, EDGE_WIDTH)
		edge.Parent = Workspace
		edges[player] = edge
	end
	local feet = humanoid.HipHeight + root.Size.Y / 2
	edge.CFrame = CFrame.new(root.Position + Vector3.new(0, EDGE_HEIGHT / 2 - feet, 0))
end

function BranchView.Start()
	local objects = Workspace:WaitForChild(Zones.ObjectsFolderName)
	objects.ChildAdded:Connect(added)
	for _, part in objects:GetChildren() do
		added(part)
	end
	Players.PlayerRemoving:Connect(function(player)
		if edges[player] then
			edges[player]:Destroy()
			edges[player] = nil
		end
	end)
	-- After PlayerView has placed everyone, and after the camera has moved.
	RunService:BindToRenderStep("BranchView", Enum.RenderPriority.Camera.Value + 10, function()
		for _, plant in plants do
			updatePlant(plant)
		end
		for _, tangle in tangles do
			updateTangle(tangle)
		end
		for _, player in Players:GetPlayers() do
			updateEdge(player)
		end
	end)
end

return BranchView
