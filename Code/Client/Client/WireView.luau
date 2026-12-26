--!strict
-- Draws the tripwires of Patch. His team always sees them, and enemies only from close by. A wire that was switched off by a
-- Packet Loss is gray. The server decides who crosses one, see Tripwires.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local OtherPlayers = require(script.Parent:WaitForChild("OtherPlayers"))
local Shapes = require(script.Parent:WaitForChild("Shapes"))

local PINK = Color3.fromHex("E0568F")
local GUNMETAL = Color3.fromHex("555B6A")
local ASLEEP = Color3.fromHex("8E9197")
local WIDTH = 0.07
local END_SIZE = Vector3.new(0.5, 0.5, 0.3)
local BAND_SIZE = Vector3.new(0.54, 0.16, 0.2)
-- An enemy sees it appear over this many studs.
local FADE = 4

type Wire = { Zone: BasePart, Folder: Folder, Colored: { BasePart }, All: { BasePart } }

local WireView = {}

local wires: { [Instance]: Wire } = {}

local function added(zone: Instance)
	if not zone:IsA("BasePart") or zone:GetAttribute("Kind") ~= "Tripwire" or wires[zone] then
		return
	end
	local folder = Instance.new("Folder")
	folder.Name = "TripwireLine"
	local length = zone.Size.Z
	local line = Shapes.Part(PINK, Vector3.new(WIDTH, WIDTH, length), zone.CFrame, folder)
	local wire: Wire = { Zone = zone, Folder = folder, Colored = { line }, All = { line } }
	for _, side in { -1, 1 } do
		local at = zone.CFrame * CFrame.new(0, 0, side * (length - END_SIZE.Z) / 2)
		local band = Shapes.Part(PINK, BAND_SIZE, at, folder)
		table.insert(wire.Colored, band)
		table.insert(wire.All, band)
		table.insert(wire.All, Shapes.Part(GUNMETAL, END_SIZE, at, folder))
	end
	folder.Parent = Workspace
	wires[zone] = wire
end

local function update(wire: Wire)
	local zone = wire.Zone
	if zone.Parent == nil then
		wires[zone] = nil
		wire.Folder:Destroy()
		return
	end
	local owner = Players:GetPlayerByUserId(zone:GetAttribute("OwnerId"))
	local transparency = 0
	if owner and owner ~= Players.LocalPlayer and OtherPlayers.IsEnemy(owner) then
		local offset = zone.CFrame:PointToObjectSpace(Workspace.CurrentCamera.CFrame.Position)
		local closest = Vector3.new(0, 0, math.clamp(offset.Z, -zone.Size.Z / 2, zone.Size.Z / 2))
		transparency = math.clamp(((offset - closest).Magnitude - AbilityConfig.Tripwire.SeenFrom) / FADE, 0, 1)
	end
	local color = if time() < (zone:GetAttribute("AsleepUntil") or 0) then ASLEEP else PINK
	for _, part in wire.Colored do
		part.Color = color
	end
	for _, part in wire.All do
		part.Transparency = transparency
	end
end

function WireView.Start()
	local folder = Workspace:WaitForChild(Zones.FolderName)
	folder.ChildAdded:Connect(added)
	for _, zone in folder:GetChildren() do
		added(zone)
	end
	RunService.PreRender:Connect(function()
		for _, wire in wires do
			update(wire)
		end
	end)
end

return WireView
