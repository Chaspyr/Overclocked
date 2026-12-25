-- Turns uploaded gun models into the models the game uses. Not part of the game and not synced.
--
-- 1. Insert the uploaded guns in ServerStorage, with the names in the first column of GUNS.
-- 2. Run this file in Edit mode. It replaces the guns in ReplicatedStorage.WeaponModels and leaves the originals alone.
--
-- For the skins in Blender/models/baseline_guns, only storm is known to have the same shape as the plain guns.

local ServerStorage = game:GetService("ServerStorage")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- Uploaded model, weapon id, height of the grip above the bottom and its distance behind the center, and parts to leave out.
local GUNS = {
	{ "pistol", "Pistol", 0.36, 0.62, { Silencer = true } },
	{ "desert_eagle", "Desert Eagle", 0.395, 0.446 },
	{ "mp5", "MP5", 0.72, 0.163 },
	{ "shotgun", "Shotgun", 0.69, 0.58 },
	{ "ak47", "AK47", 0.7315, 0.644 },
	{ "m4_silenced", "M4", 0.6425, 0.5945 },
	{ "lmg", "LMG", 0.433, 0.624 },
	{ "sniper", "Sniper", 0.419, 0.659 },
}
-- The game calls the part that moves with every shot Bolt.
local NAMES = { Slide = "Bolt" }

local function build(source: Model, id: string, height: number, depth: number, without: { [string]: boolean }): Model
	local copy = source:Clone()
	-- Models arrive with a random rotation, but their parts are not turned inside them.
	local turned = copy:FindFirstChildWhichIsA("BasePart").CFrame.Rotation
	-- The trigger is exactly in the middle of the gun. The whole model isn't, because of bolts and handles.
	local trigger = (turned:Inverse() * (copy:FindFirstChild(source.Name .. "_Trigger") :: BasePart).CFrame).Position
	local low, high = Vector3.one * math.huge, Vector3.one * -math.huge
	for _, part in copy:GetChildren() do
		if part:IsA("BasePart") then
			local place = turned:Inverse() * part.CFrame
			low = low:Min(place.Position - part.Size / 2)
			high = high:Max(place.Position + part.Size / 2)
		end
	end
	local grip = turned * CFrame.new(trigger.X, low.Y + height, (low.Z + high.Z) / 2 + depth)

	local model = Instance.new("Model")
	model.Name = id
	for _, part in copy:GetChildren() do
		local name = string.sub(part.Name, #source.Name + 2)
		if part:IsA("BasePart") and not without[name] then
			part.Name = NAMES[name] or name
			part.CFrame = grip:ToObjectSpace(part.CFrame)
			part.Anchored = true
			part.CanCollide = false
			part.CanTouch = false
			part.CanQuery = false
			part.Parent = model
		end
	end
	local body = model:FindFirstChild("Body") :: BasePart
	model.PrimaryPart = body
	body.PivotOffset = body.CFrame:Inverse()
	copy:Destroy()
	return model
end

local done = {}
for _, gun in GUNS do
	local source, id = ServerStorage:FindFirstChild(gun[1]), gun[2]
	assert(source, gun[1] .. " is not in ServerStorage")
	local model = build(source, id, gun[3], gun[4], gun[5] or {})
	local old = ReplicatedStorage.WeaponModels:FindFirstChild(id)
	if old then
		old:Destroy()
	end
	model.Parent = ReplicatedStorage.WeaponModels
	local size = model:GetExtentsSize()
	table.insert(done, string.format("%s %.2f x %.2f x %.2f", id, size.X, size.Y, size.Z))
end
return table.concat(done, "\n")