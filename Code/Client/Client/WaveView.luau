--!strict
-- Draws the Packet Loss of Ping: a front of bars that rise like the signal of a phone and run along the ground.
-- The server decides whom it touches, see AbilityEffects.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local Ground = require(Shared:WaitForChild("Combat"):WaitForChild("Ground"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local Shapes = require(script.Parent:WaitForChild("Shapes"))

-- Darker and greener than the accent of Ping, because the glow makes it lighter and bluer.
local COLOR = Color3.fromHex("2BA878")
local BARS = 15
local BAR_PART = 0.55 -- of the room each bar has
-- Three heights that repeat, like the bars on her back.
local HEIGHTS = { 2, 3.5, 5 }
-- Later rows are lower and more see-through, so the front is clear.
local ROWS = { { Behind = 0, Height = 1, Transparency = 0.1 }, { Behind = 2.5, Height = 0.6, Transparency = 0.5 } }
local GROW_TIME, SHRINK_TIME = 0.15, 0.25

type Bar = { Part: BasePart, X: number, Height: number, Behind: number, Floor: number }
type Wave = { Zone: BasePart, Folder: Folder, Bars: { Bar }, StartsAt: number, EndsAt: number }

local WaveView = {}

local waves: { [Instance]: Wave } = {}

local function added(zone: Instance)
	if not zone:IsA("BasePart") or zone:GetAttribute("Kind") ~= "PacketLoss" or waves[zone] then
		return
	end
	local folder = Instance.new("Folder")
	folder.Name = "PacketLossWave"
	local room = zone.Size.X / BARS
	local wave: Wave = {
		Zone = zone,
		Folder = folder,
		Bars = {},
		StartsAt = zone:GetAttribute("StartsAt"),
		EndsAt = zone:GetAttribute("EndsAt"),
	}
	for _, row in ROWS do
		for index = 1, BARS do
			local height = HEIGHTS[(index - 1) % #HEIGHTS + 1] * row.Height
			local part = Shapes.Part(COLOR, Vector3.new(room * BAR_PART, height, 0.3), zone.CFrame, folder)
			part.Material = Enum.Material.Neon
			part.Transparency = row.Transparency
			table.insert(wave.Bars, {
				Part = part,
				X = (index - (BARS + 1) / 2) * room,
				Height = height,
				Behind = row.Behind,
				Floor = zone.Position.Y,
			})
		end
	end
	folder.Parent = Workspace
	waves[zone] = wave
end

local function update(wave: Wave)
	local zone, now = wave.Zone, time()
	if zone.Parent == nil or now >= wave.EndsAt then
		waves[zone] = nil
		wave.Folder:Destroy()
		return
	end
	local grown = math.clamp(math.min((now - wave.StartsAt) / GROW_TIME, (wave.EndsAt - now) / SHRINK_TIME), 0.02, 1)
	local front = (now - wave.StartsAt) * AbilityConfig.PacketLoss.Speed
	for _, bar in wave.Bars do
		local at = zone.CFrame * Vector3.new(bar.X, 0, zone.Size.Z / 2 - math.max(front - bar.Behind, 0))
		local ground = Ground.Below(at + Vector3.new(0, 2, 0))
		if ground then
			bar.Floor = ground.Y
		end
		local height = bar.Height * grown
		bar.Part.Size = Vector3.new(bar.Part.Size.X, height, bar.Part.Size.Z)
		bar.Part.CFrame = CFrame.new(at.X, bar.Floor + height / 2, at.Z) * zone.CFrame.Rotation
	end
end

function WaveView.Start()
	local folder = Workspace:WaitForChild(Zones.FolderName)
	folder.ChildAdded:Connect(added)
	for _, zone in folder:GetChildren() do
		added(zone)
	end
	RunService.PreRender:Connect(function()
		for _, wave in waves do
			update(wave)
		end
	end)
end

return WaveView
