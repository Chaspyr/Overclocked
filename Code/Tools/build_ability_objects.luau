--!strict
-- Makes what the agents after Surge and Haze hold, throw and place from the uploaded models in ServerStorage. Run it in
-- Edit, with execute_luau. It can run again at any time.
-- ReplicatedStorage.AbilityModels gets them as held in the hand. EffectModels gets what is on the map: the thrown ones, the
-- mouse and the tape, larger than in the hand, the standing Barrier (four panels in three steps of damage, named Whole1 to
-- Broken4), the sign with its cross, the pieces of felt, the dome, the grown plant and the pieces of cable.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerStorage = game:GetService("ServerStorage")

local AGENT_PALETTE = "rbxassetid://120694872268959"
local TAPE_SCALE = 1.6

-- The name in the game, and that of the uploaded model.
local IN_HAND = {
	Pulse = "pulse_scanner",
	Jolt = "jolt_charge",
	PacketLoss = "packet_loss_antenna",
	Tripwire = "tripwire_spool",
	Barrier = "barrier_panels",
	Firewall = "firewall_roll",
	Undo = "undo_tape",
	PopUp = "popup_folded",
	Mute = "mute_felt",
	Incognito = "incognito_small",
	Mouse = "tin_mouse",
	Playback = "playback_speaker",
	Multitask = "windup_key",
	Recovery = "recovery_pot",
	Tangle = "tangle_roll",
}
-- What is thrown or drives is this much larger on the map.
local ON_MAP = { Pulse = 1.6, Jolt = 1.6, Mouse = 2.4, Playback = 2.4 }

-- Only something to look at.
local function show(mesh: BasePart)
	if mesh:IsA("MeshPart") then
		mesh.TextureID = AGENT_PALETTE
	end
	mesh.Material = Enum.Material.SmoothPlastic
	mesh.Anchored = true
	mesh.CanCollide = false
	mesh.CanQuery = false
	mesh.CanTouch = false
	mesh.CastShadow = false
end

local function replace(model: Instance, parent: Instance)
	local old = parent:FindFirstChild(model.Name)
	if old then
		old:Destroy()
	end
	model.Parent = parent
end

-- The mesh with the name of the model becomes Body. Any other is named after its last word, so tin_mouse_key becomes Key.
local function build(name: string, modelName: string, scale: number, parent: Instance)
	local uploaded = ServerStorage:FindFirstChild(modelName) :: Model?
	assert(uploaded, modelName .. " is not in ServerStorage")
	local model = Instance.new("Model")
	model.Name = name
	for _, mesh in uploaded:GetDescendants() do
		if not mesh:IsA("MeshPart") then
			continue
		end
		-- The holds are measured from the origin of the file, which is not exactly the center of the mesh.
		local origin = uploaded:GetPivot():ToObjectSpace(mesh.CFrame)
		local part = mesh:Clone()
		part:ClearAllChildren()
		part.Size = mesh.Size * scale
		part.CFrame = CFrame.new(origin.Position * scale) * origin.Rotation
		show(part)
		if mesh.Name == modelName then
			part.Name = "Body"
			part.PivotOffset = part.CFrame:Inverse()
			model.PrimaryPart = part
		else
			part.Name = mesh.Name:sub(#modelName + 2):gsub("^%l", string.upper)
		end
		part.Parent = model
	end
	assert(model.PrimaryPart, `{modelName} has no mesh with its own name`)
	replace(model, parent)
end

-- One mesh of an uploaded model, in its place in the file. It always shows in full detail, because these hide players.
local function piece(modelName: string, meshName: string, name: string): MeshPart
	local uploaded = ServerStorage:FindFirstChild(modelName) :: Model?
	assert(uploaded, modelName .. " is not in ServerStorage")
	local mesh: MeshPart? = nil
	for _, child in uploaded:GetDescendants() do
		if child:IsA("MeshPart") and child.Name == meshName then
			mesh = child
		end
	end
	assert(mesh, `{modelName} has no {meshName}`)
	local part = mesh:Clone()
	part:ClearAllChildren()
	part.Name = name
	part.CFrame = uploaded:GetPivot():ToObjectSpace(mesh.CFrame)
	part.RenderFidelity = Enum.RenderFidelity.Precise
	show(part)
	return part
end

-- The pivot stays in the middle of the wall, at the height of the floor.
local function buildWall()
	local uploaded = ServerStorage:FindFirstChild("barrier_wall") :: Model?
	assert(uploaded, "barrier_wall is not in ServerStorage")
	local model = Instance.new("Model")
	model.Name = "Barrier"
	for _, step in { "Whole", "Damaged", "Broken" } do
		for number = 1, 4 do
			local mesh = uploaded:FindFirstChild(`barrier_wall_{step:lower()}_{number}`, true) :: MeshPart?
			assert(mesh, `{step} panel {number} is missing`)
			local panel = mesh:Clone()
			panel:ClearAllChildren()
			panel.Name = step .. number
			panel.CFrame = uploaded:GetPivot():ToObjectSpace(mesh.CFrame)
			show(panel)
			panel.Parent = model
		end
	end
	model.WorldPivot = CFrame.identity
	replace(model, ReplicatedStorage.EffectModels)
end

for name, modelName in IN_HAND do
	build(name, modelName, 1, ReplicatedStorage.AbilityModels)
end
for name, scale in ON_MAP do
	build(name, IN_HAND[name], scale, ReplicatedStorage.EffectModels)
end
-- Its pivot is on the ground.
build("Recovery", "recovery_plant", 1, ReplicatedStorage.EffectModels)
buildWall()

-- Loop points the piston on his arm, so there is nothing to hold.
local kick = Instance.new("Model")
kick.Name = "Kick"
local nothing = Instance.new("Part")
nothing.Name = "Body"
nothing.Size = Vector3.one * 0.1
nothing.Transparency = 1
show(nothing)
nothing.Parent = kick
kick.PrimaryPart = nothing
replace(kick, ReplicatedStorage.AbilityModels)

-- On its back, with the holes up. The pivot is in the middle on the ground.
local tape = piece("undo_tape", "undo_tape", "Tape")
tape.Size *= TAPE_SCALE
tape.CFrame = CFrame.new(0, tape.Size.Z / 2, 0) * CFrame.Angles(math.pi / 2, 0, 0)
tape.PivotOffset = tape.CFrame:Inverse()
replace(tape, ReplicatedStorage.EffectModels)

-- The pivot is in the middle, at the height of the floor.
local sign = Instance.new("Model")
sign.Name = "Sign"
piece("popup_sign", "popup_sign", "Body").Parent = sign
piece("popup_sign", "popup_sign_cross", "Cross").Parent = sign
sign.WorldPivot = CFrame.identity
replace(sign, ReplicatedStorage.EffectModels)

-- The pivot is the middle of the whole ball.
local dome = piece("incognito_dome", "incognito_dome", "Dome")
dome.PivotOffset = dome.CFrame:Inverse()
replace(dome, ReplicatedStorage.EffectModels)

for name, meshName in { FeltPlateA = "mute_field_plate_a", FeltPlateB = "mute_field_plate_b", FeltEdge = "mute_field_edge" } do
	replace(piece("mute_field", meshName, name), ReplicatedStorage.EffectModels)
end
-- They point along Z, and the prongs of the plug along -Z.
for name, meshName in { CableA = "tangle_cable_piece_a", CableB = "tangle_cable_piece_b", CablePlug = "tangle_cable_plug" } do
	replace(piece("tangle_cable", meshName, name), ReplicatedStorage.EffectModels)
end
return "built"
