--!strict
-- The weapon or ability and arms in front of our own camera, or those of the player we spectate. Only reads the simulation.
-- The arms are copies of the character's own arms, so this works for every agent.

local ContentProvider = game:GetService("ContentProvider")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local WeaponModels = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"):WaitForChild("WeaponModels"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))
local WeaponMotion = require(script.Parent:WaitForChild("WeaponMotion"))

-- Everything is drawn small and close to the camera. That looks the same, but keeps the barrel out of walls.
local SCALE = 0.35
-- Shoulders, seen from the camera. The left one is low and near the middle, so that forearm comes up from below.
local SHOULDERS = { Left = Vector3.new(-0.1, -1.6, 0.3), Right = Vector3.new(0.75, -0.95, 0.15) }
-- Which way the elbows point.
local ELBOWS = { Left = Vector3.new(-0.2, -1, 0), Right = Vector3.new(0.7, -1, 0.2) }
local LOWERED = CFrame.new(0, -1.1, 0.3) * CFrame.Angles(math.rad(-35), 0, 0)
local SWAY = 0.035 -- how far the weapon trails behind, per radian of turn per second
local MAX_SWAY = 0.12
local BOB = 0.025
-- TEMPORARY: arms thicker than this are made thinner, or the plain avatar of agents without a model fills the screen.
local MAX_THICKNESS = 0.5

type Segment = { Part: BasePart, From: CFrame, To: CFrame, Length: number }
type Arm = { Upper: Segment, Lower: Segment, Hand: BasePart, Wrist: CFrame, Hold: CFrame }
type View = {
	Character: Model,
	Weapon: string,
	Model: Model,
	Parts: { [string]: BasePart },
	Rest: { [string]: CFrame },
	Arms: { [string]: Arm },
}

local ViewModel = {}

local view: View? = nil
local motion: WeaponMotion.Motion? = nil
local muzzle: Vector3? = nil

local function slimness(part: BasePart): Vector3
	local factor = math.min(1, MAX_THICKNESS / part.Size.X)
	return Vector3.new(factor, 1, factor)
end

local function prepare(source: BasePart, parent: Instance, slim: Vector3?): BasePart
	local part = source:Clone()
	for _, child in part:GetChildren() do
		if not child:IsA("SurfaceAppearance") then
			child:Destroy()
		end
	end
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.LocalTransparencyModifier = 0
	part.Size = source.Size * SCALE * (slim or Vector3.one)
	part.Parent = parent
	return part
end

-- Where an attachment of an arm part sits on our copy.
local function attachment(part: BasePart, name: string): CFrame?
	local found = part:FindFirstChild(name)
	return if found and found:IsA("Attachment") then CFrame.new(found.Position * slimness(part)) else nil
end

local function buildArm(character: Model, side: string, parent: Instance): Arm?
	local upper = character:FindFirstChild(side .. "UpperArm") :: BasePart?
	local lower = character:FindFirstChild(side .. "LowerArm") :: BasePart?
	local hand = character:FindFirstChild(side .. "Hand") :: BasePart?
	if not (upper and lower and hand) then
		return nil
	end
	local shoulder = attachment(upper, side .. "ShoulderRigAttachment")
	local elbowAbove, elbowBelow = attachment(upper, side .. "ElbowRigAttachment"), attachment(lower, side .. "ElbowRigAttachment")
	local wristAbove, wristBelow = attachment(lower, side .. "WristRigAttachment"), attachment(hand, side .. "WristRigAttachment")
	local hold = attachment(hand, side .. "GripAttachment")
	if not (shoulder and elbowAbove and elbowBelow and wristAbove and wristBelow and hold) then
		return nil
	end
	local function segment(part: BasePart, from: CFrame, to: CFrame): Segment
		return { Part = prepare(part, parent, slimness(part)), From = from, To = to, Length = (to.Position - from.Position).Magnitude }
	end
	return {
		Upper = segment(upper, shoulder, elbowAbove),
		Lower = segment(lower, elbowBelow, wristAbove),
		Hand = prepare(hand, parent, slimness(hand)),
		Wrist = wristBelow,
		Hold = hold,
	}
end

local function clear()
	if view then
		view.Model:Destroy()
		view = nil
	end
	muzzle = nil
end

local function build(character: Model, weapon: string)
	clear()
	local template = WeaponMotion.Model(weapon)
	if template == nil then
		return
	end
	local model = Instance.new("Model")
	model.Name = "ViewModel"
	local new: View =
		{ Character = character, Weapon = weapon, Model = model, Parts = {}, Rest = {}, Arms = {} }
	local origin = template:GetPivot()
	for _, source in template:GetChildren() do
		if source:IsA("BasePart") then
			new.Parts[source.Name] = prepare(source, model)
			new.Rest[source.Name] = origin:ToObjectSpace(source.CFrame)
		end
	end
	local config = WeaponModels[weapon]
	for side, hold in { Left = config.LeftHold or false, Right = config.RightHold or false } do
		if not hold then
			continue
		end
		local arm = buildArm(character, side, model)
		if arm then
			new.Arms[side] = arm
		end
	end
	model.Parent = Workspace.CurrentCamera
	view = new
end

-- A frame at `from` whose Y axis points back from `to`, with its Z axis as close to `back` as possible.
local function frameAlong(from: Vector3, to: Vector3, back: Vector3): CFrame
	local y = (from - to).Unit
	local x = y:Cross(back).Unit
	return CFrame.fromMatrix(from, x, y, x:Cross(y))
end

local function placeSegment(segment: Segment, from: Vector3, to: Vector3, back: Vector3): CFrame
	local rest = frameAlong(segment.From.Position, segment.To.Position, Vector3.zAxis)
	return frameAlong(from, to, back) * rest:Inverse()
end

-- Bends an arm so its hand ends up at `hold`. All positions are seen from the camera.
local function poseArm(arm: Arm, hold: CFrame, shoulder: Vector3, elbowSide: Vector3, set: (BasePart, CFrame) -> ())
	local hand = hold * arm.Hold:Inverse()
	local wrist = (hand * arm.Wrist).Position
	local upper, lower = arm.Upper.Length, arm.Lower.Length
	local direction = (wrist - shoulder).Unit
	local distance = (wrist - shoulder).Magnitude
	-- The shoulders are out of view, so they come along when the arm is too short.
	local reach = math.clamp(distance, math.abs(upper - lower) + 0.01, (upper + lower) * 0.97)
	shoulder = wrist - direction * reach

	local along = (upper * upper - lower * lower + reach * reach) / (2 * reach)
	local out = (elbowSide - direction * elbowSide:Dot(direction)).Unit
	local elbow = shoulder + direction * along + out * math.sqrt(math.max(upper * upper - along * along, 0))
	set(arm.Upper.Part, placeSegment(arm.Upper, shoulder, elbow, out))
	set(arm.Lower.Part, placeSegment(arm.Lower, elbow, wrist, out))
	set(arm.Hand, hand)
end

local lastLook = CFrame.identity
local sway = Vector2.zero
local bobTime = 0
local bobAmount = 0

-- The slow trailing of the weapon when turning, and its bobbing when moving.
local function looseness(camera: CFrame, root: BasePart, deltaTime: number): CFrame
	local pitch, yaw = lastLook:ToObjectSpace(camera.Rotation):ToOrientation()
	lastLook = camera.Rotation
	local wanted = Vector2.new(yaw, pitch) / math.max(deltaTime, 1e-3) * SWAY
	if wanted.Magnitude > MAX_SWAY then
		wanted = wanted.Unit * MAX_SWAY
	end
	sway = sway:Lerp(wanted, 1 - math.exp(-12 * deltaTime))

	local velocity = root.AssemblyLinearVelocity
	local speed = Vector3.new(velocity.X, 0, velocity.Z).Magnitude
	local grounded = math.abs(velocity.Y) < 1
	bobAmount += ((if grounded then math.min(speed / 16, 1) else 0) - bobAmount) * (1 - math.exp(-10 * deltaTime))
	bobTime += deltaTime * (4 + speed * 0.45)
	local bob = Vector3.new(math.sin(bobTime), -math.abs(math.cos(bobTime)), 0) * BOB * bobAmount
	return CFrame.new(bob) * CFrame.Angles(-sway.Y, -sway.X, 0)
end

local function update(deltaTime: number)
	local watched = Spectator.Target or Players.LocalPlayer
	local character = watched.Character
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if character == nil or root == nil then
		motion = nil
		clear()
		return
	end
	if motion == nil or motion.Root ~= root then
		motion = WeaponMotion.New(root)
	end
	local current = motion :: WeaponMotion.Motion
	local pose = WeaponMotion.Update(current)
	-- Looking through our own scope, the weapon would only be in the way.
	local scoped = watched == Players.LocalPlayer and root:GetAttribute("Scoped") == true
	if current.Weapon == "" or scoped then
		clear()
		return
	end
	-- The arms of a new character can arrive after its root.
	if view == nil or view.Weapon ~= current.Weapon or view.Character ~= character or next(view.Arms) == nil then
		build(character, current.Weapon)
	end
	if view == nil then
		return
	end

	local config = WeaponModels[current.Weapon]
	local camera = Workspace.CurrentCamera.CFrame
	local strength = pose.Kick * config.Kick
	local kick = CFrame.new(0, 0, 0.09 * strength) * CFrame.Angles(math.rad(1.6 * strength), 0, 0)
	local tilt = CFrame.new(0, (config.ReloadLift or 0) * pose.Reach, 0)
		* CFrame.Angles(math.rad(14 * pose.Reach), 0, math.rad(-16 * pose.Reach))
	local weapon = CFrame.identity:Lerp(LOWERED, pose.Lowered)
		* looseness(camera, root, deltaTime)
		* WeaponMotion.Swung(config.Swing, pose, config.View)
		* kick
		* tilt

	local parts: { BasePart } = {}
	local places: { CFrame } = {}
	local function set(part: BasePart, place: CFrame)
		table.insert(parts, part)
		table.insert(places, camera * CFrame.new(place.Position * SCALE) * place.Rotation)
	end
	local moves = WeaponMotion.Parts(config, pose)
	for name, part in view.Parts do
		set(part, weapon * (moves[name] or CFrame.identity) * view.Rest[name])
	end
	local holds = WeaponMotion.Hands(config, pose, moves)
	for side, arm in view.Arms do
		poseArm(arm, weapon * holds[side], SHOULDERS[side], ELBOWS[side], set)
	end
	Workspace:BulkMoveTo(parts, places, Enum.BulkMoveMode.FireCFrameChanged)
	muzzle = if config.Muzzle then camera * ((weapon * config.Muzzle) * SCALE) else nil
end

-- Where bullets seem to leave the weapon in front of the camera, or nil if there is none.
function ViewModel.Muzzle(): Vector3?
	return muzzle
end

function ViewModel.Start()
	-- Without this, a weapon is plain gray for a moment the first time anyone holds it.
	task.spawn(function()
		ContentProvider:PreloadAsync({ ReplicatedStorage:WaitForChild("WeaponModels"), ReplicatedStorage:WaitForChild("AbilityModels") })
	end)
	-- After the camera and the spectator view have moved.
	RunService:BindToRenderStep("ViewModel", Enum.RenderPriority.Last.Value, update)
end

return ViewModel