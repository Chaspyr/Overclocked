--!strict
-- Plain blocks that only show something: nothing collides with them and no ray hits them. Also a ring of them on the ground.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Ground = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Combat"):WaitForChild("Ground"))

local RING_WIDTH = 0.25
local RING_PART = 0.6 -- of the distance between two dashes
-- Looks for the ground from a little higher, to lie on top of a curb.
local RING_ABOVE = 5

local Shapes = {}

Shapes.RingDashes = 32

function Shapes.Part(color: Color3, size: Vector3, at: CFrame, parent: Instance?): Part
	local part = Instance.new("Part")
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.Material = Enum.Material.SmoothPlastic
	part.Color = color
	part.Size = size
	part.CFrame = at
	part.Parent = parent
	return part
end

function Shapes.RingDashSize(radius: number): Vector3
	return Vector3.new(RING_WIDTH, 0.06, 2 * math.pi * radius / Shapes.RingDashes * RING_PART)
end

-- Where a dash of a ring lies, or nil if there is no ground.
function Shapes.RingDashPlace(index: number, radius: number, center: Vector3): CFrame?
	local turn = CFrame.Angles(0, index / Shapes.RingDashes * 2 * math.pi, 0)
	local ground = Ground.Below(center + turn * Vector3.new(radius, RING_ABOVE, 0))
	return if ground then CFrame.new(ground + Vector3.new(0, 0.05, 0)) * turn else nil
end

return Shapes
