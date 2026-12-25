--!strict
-- Bends the visible body of another player into the pose of Shared/Combat/BodyShape, on top of Roblox's animations.
-- Only for show: the server places the hitboxes with the same pose.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local BodyShape = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Combat"):WaitForChild("BodyShape"))

type Joint = { Attachment: Attachment, Rest: CFrame }
type Leg = { Control: IKControl, Target: Attachment, Ankle: Vector3 }
type Limit = { Joint: BallSocketConstraint, Bend: boolean, Twist: boolean }
export type Body = {
	Root: BasePart,
	Joints: { [string]: Joint },
	Legs: { [string]: Leg },
	Instances: { Instance },
	Limits: { Limit },
}

local BodyPose = {}

local function attachment(character: Model, partName: string, name: string): Attachment?
	local part = character:FindFirstChild(partName)
	local found = part and part:FindFirstChild(name)
	return if found and found:IsA("Attachment") then found else nil
end

-- Where the ankle is when standing still, from the center of the root, added up along the joints of the leg.
local function standingAnkle(character: Model, side: string): Vector3?
	local steps = {
		{ "HumanoidRootPart", "LowerTorso", "RootRigAttachment" },
		{ "LowerTorso", side .. "UpperLeg", side .. "HipRigAttachment" },
		{ side .. "UpperLeg", side .. "LowerLeg", side .. "KneeRigAttachment" },
	}
	local position = Vector3.zero
	for _, step in steps do
		local from, to = attachment(character, step[1], step[3]), attachment(character, step[2], step[3])
		if from == nil or to == nil then
			return nil
		end
		position += from.Position - to.Position
	end
	local ankle = attachment(character, side .. "LowerLeg", side .. "AnkleRigAttachment")
	return if ankle then position + ankle.Position else nil
end

-- Returns nil while parts of the character have not arrived yet.
function BodyPose.New(character: Model, humanoid: Humanoid, root: BasePart): Body?
	local body: Body = {
		Root = root,
		Joints = {},
		Legs = {},
		Instances = {},
		Limits = {},
	}
	local joints = {
		Hips = attachment(character, "HumanoidRootPart", "RootRigAttachment"),
		Waist = attachment(character, "LowerTorso", "WaistRigAttachment"),
		Neck = attachment(character, "UpperTorso", "NeckRigAttachment"),
	}
	if not (joints.Hips and joints.Waist and joints.Neck) then
		return nil
	end
	local ankles: { [string]: Vector3 } = {}
	for _, side in { "Left", "Right" } do
		local ankle = standingAnkle(character, side)
		if ankle == nil or attachment(character, side .. "Foot", side .. "AnkleRigAttachment") == nil then
			return nil
		end
		ankles[side] = ankle
	end

	for name, found in joints :: { [string]: Attachment } do
		body.Joints[name] = { Attachment = found, Rest = found.CFrame }
	end
	-- The joints have limits for when a body falls over. IKControl obeys them too, and then the legs can't fold and the
	-- hands can't reach a weapon.
	for _, side in { "Left", "Right" } do
		for _, name in { "UpperLeg", "LowerLeg", "Foot", "UpperArm", "LowerArm", "Hand" } do
			local part = character:FindFirstChild(side .. name)
			local limit = part and part:FindFirstChildOfClass("BallSocketConstraint")
			if limit then
				table.insert(body.Limits, { Joint = limit, Bend = limit.LimitsEnabled, Twist = limit.TwistLimitsEnabled })
				limit.LimitsEnabled = false
				limit.TwistLimitsEnabled = false
			end
		end
	end
	for side, ankle in ankles do
		local target = Instance.new("Attachment")
		target.Parent = root
		local knee = Instance.new("Attachment")
		knee.Position = BodyShape.Knees[side]
		knee.Parent = root
		local control = Instance.new("IKControl")
		control.Type = Enum.IKControlType.Transform
		control.ChainRoot = character:FindFirstChild(side .. "UpperLeg")
		control.EndEffector = attachment(character, side .. "Foot", side .. "AnkleRigAttachment")
		control.Target = target
		control.Pole = knee
		control.SmoothTime = 0
		control.Enabled = false
		control.Parent = humanoid
		body.Legs[side] = { Control = control, Target = target, Ankle = ankle }
		for _, instance in { target, knee, control } :: { Instance } do
			table.insert(body.Instances, instance)
		end
	end
	return body
end

-- Call every frame.
function BodyPose.Update(body: Body, state: BodyShape.State)
	local moved, waistTurn, neckTurn = BodyShape.Joints(state)
	local hips, waist, neck = body.Joints.Hips, body.Joints.Waist, body.Joints.Neck
	hips.Attachment.CFrame = CFrame.new(moved) * hips.Rest
	waist.Attachment.CFrame = waist.Rest * waistTurn
	neck.Attachment.CFrame = neck.Rest * neckTurn

	for side, leg in body.Legs do
		local offset, heel, weight = BodyShape.Foot(state, side)
		leg.Control.Enabled = weight > 0
		leg.Control.Weight = weight
		leg.Target.CFrame = CFrame.new(leg.Ankle + offset) * CFrame.Angles(heel, 0, 0)
	end
end

function BodyPose.Remove(body: Body)
	for _, instance in body.Instances do
		instance:Destroy()
	end
	for _, joint in body.Joints do
		joint.Attachment.CFrame = joint.Rest
	end
	for _, limit in body.Limits do
		limit.Joint.LimitsEnabled = limit.Bend
		limit.Joint.TwistLimitsEnabled = limit.Twist
	end
end

return BodyPose