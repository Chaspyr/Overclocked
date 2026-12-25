--!strict
-- TEMPORARY practice targets for warmup, built from plain blocks that match the hitboxes.
-- Delete this module once warmup always has opponents.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local BodyShape = require(ReplicatedStorage.Shared.Combat.BodyShape)
local Hitboxes = require(ReplicatedStorage.Shared.Combat.Hitboxes)
local LagCompensation = require(script.Parent.LagCompensation)

local RESET_TIME = 2
local STRAFE_SPEED = 16
local STRAFE_HALF_WIDTH = 12
local COLORS = {
	Head = Color3.fromRGB(235, 90, 80),
	Body = Color3.fromRGB(90, 140, 220),
	Leg = Color3.fromRGB(80, 90, 110),
}

type Target = { Root: BasePart, Label: TextLabel, Home: Vector3, Shield: number, Strafes: boolean }

local TestRange = {}
local targets: { Target } = {}
local folder = Instance.new("Folder")
folder.Name = "TestRange"

local function build(name: string, home: Vector3, shield: number, strafes: boolean)
	local model = Instance.new("Model")
	model.Name = name

	local root = Instance.new("Part")
	root.Name = "HumanoidRootPart"
	root.Size = Vector3.new(1, 1, 1)
	root.Transparency = 1
	root.Anchored = true
	root.CanCollide = false
	root.CFrame = CFrame.new(home)
	root:SetAttribute("Health", 100)
	root:SetAttribute("Shield", shield)
	root:SetAttribute("ResetAt", 0)
	root.Parent = model

	for _, box in Hitboxes.Boxes(BodyShape.Rest()) do
		local part = Instance.new("Part")
		part.Name = box.Zone
		part.Size = box.Size
		part.Color = COLORS[box.Zone]
		part.CanCollide = false
		part.Massless = true
		part.CFrame = root.CFrame * box.CFrame
		local weld = Instance.new("WeldConstraint")
		weld.Part0 = root
		weld.Part1 = part
		weld.Parent = part
		part.Parent = model
	end

	local billboard = Instance.new("BillboardGui")
	billboard.Size = UDim2.fromOffset(160, 24)
	billboard.StudsOffset = Vector3.new(0, 3.2, 0)
	billboard.AlwaysOnTop = true
	local label = Instance.new("TextLabel")
	label.Size = UDim2.fromScale(1, 1)
	label.BackgroundTransparency = 1
	label.TextColor3 = Color3.new(1, 1, 1)
	label.TextStrokeTransparency = 0.5
	label.TextSize = 16
	label.Font = Enum.Font.GothamBold
	label.Parent = billboard
	billboard.Parent = root

	model.PrimaryPart = root
	model.Parent = folder
	table.insert(targets, { Root = root, Label = label, Home = home, Shield = shield, Strafes = strafes })
end

-- Position of the strafing target at `now`: back and forth at running speed.
function TestRange.StrafeOffset(now: number): number
	local period = 4 * STRAFE_HALF_WIDTH / STRAFE_SPEED
	local phase = (now / period) % 1
	return STRAFE_HALF_WIDTH * (if phase < 0.5 then 4 * phase - 1 else 3 - 4 * phase)
end

-- Shows the targets during warmup and removes them from the world during a match.
function TestRange.SetActive(active: boolean)
	folder.Parent = if active then Workspace else nil
	if active then
		for _, target in targets do
			LagCompensation.Register(target.Root)
		end
	end
end

function TestRange.Start()
	build("Low", Vector3.new(0, -1, 10), 0, false) -- on the floor of the basin
	build("Corner", Vector3.new(26, 3, -27), 25, false)
	build("Far", Vector3.new(-105, 3, -20), 50, false) -- at the end of Quay
	build("Strafing", Vector3.new(0, 3, -27), 50, true)

	RunService.PostSimulation:Connect(function()
		for _, target in targets do
			local health = target.Root:GetAttribute("Health")
			target.Label.Text = if health <= 0
				then "DOWN"
				else `{health} + {target.Root:GetAttribute("Shield")}`
		end
	end)
end

function TestRange.Simulate(_dt: number)
	local now = time()
	for _, target in targets do
		local root = target.Root
		if target.Strafes then
			root.CFrame = CFrame.new(target.Home + Vector3.new(TestRange.StrafeOffset(now), 0, 0))
		end
		if root:GetAttribute("Health") <= 0 then
			local resetAt = root:GetAttribute("ResetAt")
			if resetAt == 0 then
				root:SetAttribute("ResetAt", now + RESET_TIME)
			elseif now >= resetAt then
				root:SetAttribute("Health", 100)
				root:SetAttribute("Shield", target.Shield)
				root:SetAttribute("ResetAt", 0)
			end
		end
	end
end

return TestRange
