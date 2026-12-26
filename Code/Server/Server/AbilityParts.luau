--!strict
-- Makes the parts that abilities put into the world, in two folders. Zones are areas and walls. Objects are small things
-- that bullets can hit but that nothing lands on, see Shared/Combat/Ground.
-- Something with the attribute Health breaks when it is shot, see ShotResolver. With EnemiesOnly (the UserId of the owner)
-- only the other team can break it.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Zones = require(ReplicatedStorage.Shared.Combat.Zones)

local AbilityParts = {}

-- Persistent, so nobody can look through smoke that is too far away to have streamed in.
local function newFolder(name: string): Model
	local folder = Instance.new("Model")
	folder.Name = name
	folder.ModelStreamingMode = Enum.ModelStreamingMode.Persistent
	return folder
end
local zones = newFolder(Zones.FolderName)
local objects = newFolder(Zones.ObjectsFolderName)

function AbilityParts.New(color: Color3): Part
	local part = Instance.new("Part")
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.Material = Enum.Material.SmoothPlastic
	part.Color = color
	return part
end

-- For things that only the client draws.
function AbilityParts.Invisible(size: Vector3, at: CFrame): Part
	local part = AbilityParts.New(Color3.new(1, 1, 1))
	part.Transparency = 1
	part.Size = size
	part.CFrame = at
	return part
end

function AbilityParts.AddZone(part: Part, kind: string, startsAt: number, endsAt: number)
	part.Name = kind
	part:SetAttribute("Kind", kind)
	part:SetAttribute("StartsAt", startsAt)
	part:SetAttribute("EndsAt", endsAt)
	part.Parent = zones
end

function AbilityParts.AddObject(part: Part, kind: string)
	part.Name = kind
	part:SetAttribute("Kind", kind)
	part.Parent = objects
end

-- From now on, bullets of the owner's enemies hit it. Without an owner, those of everyone do. Without health, one is enough.
function AbilityParts.MakeFragile(part: Part, owner: Player?, health: number?)
	part.CanQuery = true
	part:SetAttribute("Health", health or 1)
	part:SetAttribute("EnemiesOnly", if owner then owner.UserId else nil)
end

function AbilityParts.IsBroken(part: BasePart): boolean
	return (part:GetAttribute("Health") or 1) <= 0
end

function AbilityParts.Zones(): { BasePart }
	return zones:GetChildren() :: any
end

function AbilityParts.Clear()
	zones:ClearAllChildren()
	objects:ClearAllChildren()
end

function AbilityParts.Start()
	zones.Parent = Workspace
	objects.Parent = Workspace
end

return AbilityParts
