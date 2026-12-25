--!strict
-- Poses the bodies of other players and puts the weapon or ability they hold in their hands.
-- Only for show: hits are decided on the server. Only reads the simulation.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local BodyShape = require(Shared:WaitForChild("Combat"):WaitForChild("BodyShape"))
local WeaponModels = require(Shared:WaitForChild("Config"):WaitForChild("WeaponModels"))
local BodyPose = require(script.Parent:WaitForChild("BodyPose"))
local WeaponMotion = require(script.Parent:WaitForChild("WeaponMotion"))

-- The point between the shoulders around which the weapon turns up and down, from the center of the root.
local SHOULDER_HEIGHT = Vector3.new(0, 0.6, 0)
-- A gun moves along with the aim, or its stock goes through the back when aiming down, and the left hand can't reach it
-- when aiming up. Down it goes forward. Up it goes down and back. In studs, times the sine of the angle.
local AIM_DOWN = Vector3.new(0, -0.1, -0.6)
local AIM_UP = Vector3.new(0, -0.4, 0.3)
local AIM_UP_DROP = 0.4 -- further down the steeper it gets
-- The left hand of a long gun also slides back over it when aiming down.
local AIM_SLIDE = 0.45
local MAX_AIM_SLIDE = 0.25
local LONG_GUN_REACH = -0.5 -- a left hand further forward than this holds the front of a long gun
local LOWERED = CFrame.new(0, -0.5, 0.1) * CFrame.Angles(math.rad(-40), math.rad(25), 0)
-- How far a magazine goes, where 1 is just free of the weapon. The arm can't follow it as far down as in first person.
local MAX_MAGAZINE = 1.2
local ELBOWS = { Left = Vector3.new(-1.2, -1.6, -0.6), Right = Vector3.new(1.8, -1.4, 0.4) }

type Held = {
	Character: Model,
	Motion: WeaponMotion.Motion,
	Weapon: string,
	Instances: { Instance },
	Welds: { [string]: Weld },
	Rest: { [string]: CFrame }, -- where the parts are, seen from the grip
	Holds: { [string]: Attachment },
	Elbows: { [string]: Attachment },
	Body: BodyPose.Body?,
}

local HeldWeapons = {}

local held: { [Player]: Held } = {}

local function removeWeapon(entry: Held)
	for _, instance in entry.Instances do
		instance:Destroy()
	end
	table.clear(entry.Instances)
	table.clear(entry.Welds)
	table.clear(entry.Holds)
	table.clear(entry.Elbows)
	entry.Weapon = ""
end

local function removeBody(entry: Held)
	if entry.Body then
		BodyPose.Remove(entry.Body)
		entry.Body = nil
	end
end

local function weld(entry: Held, name: string, base: BasePart, part: BasePart, place: CFrame)
	local new = Instance.new("Weld")
	new.Part0 = base
	new.Part1 = part
	new.C0 = place
	new.Parent = part
	entry.Welds[name] = new
end

local function addArm(entry: Held, side: string, humanoid: Humanoid, root: BasePart, body: BasePart)
	local hand = entry.Character:FindFirstChild(side .. "Hand")
	local upperArm = entry.Character:FindFirstChild(side .. "UpperArm")
	local grip = hand and hand:FindFirstChild(side .. "GripAttachment")
	if not (hand and upperArm and grip and grip:IsA("Attachment")) then
		return
	end
	local palm = Instance.new("Attachment")
	palm.Position = grip.Position
	palm.Parent = hand
	local target = Instance.new("Attachment")
	target.Parent = body
	local elbow = Instance.new("Attachment")
	elbow.Position = ELBOWS[side]
	elbow.Parent = root

	local control = Instance.new("IKControl")
	control.Type = Enum.IKControlType.Transform
	control.ChainRoot = upperArm
	control.EndEffector = palm
	control.Target = target
	control.Pole = elbow
	control.SmoothTime = 0
	control.Parent = humanoid
	entry.Holds[side] = target
	entry.Elbows[side] = elbow
	for _, instance in { palm, target, elbow, control } :: { Instance } do
		table.insert(entry.Instances, instance)
	end
end

local function build(entry: Held, humanoid: Humanoid, root: BasePart)
	local weapon = entry.Motion.Weapon
	local template = WeaponMotion.Model(weapon)
	-- Parts of a character can stream in after its root.
	if template == nil or entry.Character:FindFirstChild("LeftHand") == nil or entry.Character:FindFirstChild("RightHand") == nil then
		return
	end
	local model = template:Clone() :: Model
	model.Name = "HeldWeapon"
	local body = model:FindFirstChild("Body") :: BasePart
	local origin = model:GetPivot()
	entry.Weapon = weapon
	table.insert(entry.Instances, model)
	for _, part in model:GetChildren() do
		if part:IsA("BasePart") then
			entry.Rest[part.Name] = origin:ToObjectSpace(part.CFrame)
			-- Parts that never move stay where they are welded here.
			local place = if part == body then CFrame.identity else body.CFrame:ToObjectSpace(part.CFrame)
			part.Anchored = false
			part.Massless = true
			weld(entry, part.Name, if part == body then root else body, part, place)
		end
	end
	model.Parent = entry.Character
	if WeaponModels[weapon].LeftHold then
		addArm(entry, "Left", humanoid, root, body)
	end
	if WeaponModels[weapon].RightHold then
		addArm(entry, "Right", humanoid, root, body)
	end
end

-- How far a gun moves with the vertical aim, and how far the left hand slides back over it.
local function followAim(config: WeaponModels.WeaponModel, pitch: number): (Vector3, number)
	local leftHold = config.LeftHold
	if leftHold == nil or config.Action == "Ability" then
		return Vector3.zero, 0
	end
	local steepness = math.abs(math.sin(pitch))
	if pitch > 0 then
		return AIM_UP * steepness - Vector3.new(0, AIM_UP_DROP * (1 - math.cos(pitch)), 0), 0
	end
	local slide = if leftHold.Z < LONG_GUN_REACH then math.min(AIM_SLIDE * steepness, MAX_AIM_SLIDE) else 0
	return (config.AimDown or AIM_DOWN) * steepness, slide
end

local function poseWeapon(entry: Held, shape: BodyShape.State, state: WeaponMotion.Pose)
	local config = WeaponModels[entry.Weapon]
	local drop = CFrame.new(BodyShape.Shoulders(shape))

	local kick = CFrame.new(0, 0, 0.12 * state.Kick * config.Kick)
	local lowered = CFrame.identity:Lerp(LOWERED, state.Lowered)
	local shift, slide = followAim(config, shape.Pitch)
	local shoulders = drop * CFrame.new(SHOULDER_HEIGHT + shift)
	local carried = WeaponMotion.Swung(config.CarrySwing, state, config.Carry)
	local weapon = shoulders * CFrame.Angles(shape.Pitch, 0, 0) * carried * lowered * kick
	entry.Welds.Body.C0 = weapon * entry.Rest.Body

	-- The other parts and the hands hang on the body part, and are measured from its center.
	local fromBody = entry.Rest.Body:Inverse()
	state.Slides.Magazine = math.min(state.Slides.Magazine or 0, MAX_MAGAZINE)
	local moves = WeaponMotion.Parts(config, state)
	for name, place in moves do
		entry.Welds[name].C0 = fromBody * place * entry.Rest[name]
	end
	local hands = WeaponMotion.Hands(config, state, moves)
	if hands.Left then
		hands.Left = CFrame.new(0, 0, slide * (1 - state.Reach)) * hands.Left
	end
	for side, hold in entry.Holds do
		hold.CFrame = fromBody * hands[side]
	end
	for side, elbow in entry.Elbows do
		elbow.Position = drop * ELBOWS[side]
	end
end

-- Called by PlayerView every frame, after it has placed everyone. `shapes` has the pose of each root.
function HeldWeapons.Update(shapes: { [BasePart]: BodyShape.State })
	for player, entry in held do
		if player.Character ~= entry.Character or not entry.Motion.Root:IsDescendantOf(workspace) then
			removeWeapon(entry)
			removeBody(entry)
			held[player] = nil
		end
	end
	for _, player in Players:GetPlayers() do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if player == Players.LocalPlayer or character == nil or root == nil or humanoid == nil then
			continue
		end
		local entry: Held = held[player]
			or {
				Character = character,
				Motion = WeaponMotion.New(root),
				Weapon = "",
				Instances = {},
				Welds = {},
				Rest = {},
				Holds = {},
				Elbows = {},
			}
		held[player] = entry
		local state = WeaponMotion.Update(entry.Motion)
		if entry.Weapon ~= entry.Motion.Weapon then
			removeWeapon(entry)
			if entry.Motion.Weapon ~= "" then
				build(entry, humanoid, root)
			end
		end

		-- An eliminated player falls over, so nothing may hold the body up.
		if (root:GetAttribute("Health") or 0) <= 0 then
			removeBody(entry)
			continue
		end
		local body = entry.Body or BodyPose.New(character, humanoid, root)
		entry.Body = body
		local shape = shapes[root]
		if body and shape then
			BodyPose.Update(body, shape)
			if entry.Weapon ~= "" then
				poseWeapon(entry, shape, state)
			end
		end
	end
end

-- Where bullets leave the weapon of another player, or nil if no model is shown.
function HeldWeapons.Muzzle(player: Player): Vector3?
	local entry = held[player]
	local body = entry and entry.Welds.Body and entry.Welds.Body.Part1
	local muzzle = entry and body and WeaponModels[entry.Weapon].Muzzle
	if body == nil or muzzle == nil then
		return nil
	end
	return (body.CFrame * entry.Rest.Body:Inverse()) * muzzle
end

return HeldWeapons