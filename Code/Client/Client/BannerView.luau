--!strict
-- Draws the signs and domes of Banner. The server has an invisible part for each. FieldView draws the felt of a Mute.
-- What they hide is decided in Shared/Combat/Zones, with exactly the same sizes.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local Effects = require(script.Parent:WaitForChild("Effects"))
local Shapes = require(script.Parent:WaitForChild("Shapes"))

local GRAPHITE = Color3.fromHex("3B4152")
local ACCENT = Color3.fromHex("CC70F2")
local WINE = Color3.fromHex("5E2438")

-- Hidden inside the models. These block sight for a player whose game hasn't loaded the models yet.
local SIGN_CORE_LESS = Vector3.new(0.1, 0.1, 0.14)
-- A ball only shows from the outside, so nobody in the dome sees it.
local DOME_CORE = 0.995 -- of the radius
-- A sign that disappears this long before its end was closed.
local END_MARGIN = 0.15

-- The radius of the model of the dome.
local DOME_RADIUS = 20

local BannerView = {}

local models = ReplicatedStorage:WaitForChild("EffectModels")
local shown: { [Instance]: Folder } = {}

-- With the pivot in the middle of the whole ball. AbilityPreview shows the same one.
function BannerView.Dome(radius: number): BasePart
	local dome = (models:WaitForChild("Dome") :: BasePart):Clone()
	local scale = radius / DOME_RADIUS
	dome.Size *= scale
	dome.PivotOffset = CFrame.new(dome.PivotOffset.Position * scale) * dome.PivotOffset.Rotation
	return dome
end

local function createSign(zone: BasePart, folder: Folder)
	local sign = (models:WaitForChild("Sign") :: Model):Clone()
	-- Its pivot is at the height of the floor, and part of it is below that.
	sign:PivotTo(zone.CFrame * CFrame.new(0, zone.Size.Y / 2 - AbilityConfig.PopUp.Height, 0))
	local cross = sign:FindFirstChild("Cross") :: BasePart
	cross.CFrame = zone.CFrame * CFrame.new(zone:GetAttribute("Cross"))
	sign.Parent = folder
	Shapes.Part(GRAPHITE, zone.Size - SIGN_CORE_LESS, zone.CFrame, folder)
end

local function createDome(zone: BasePart, folder: Folder)
	local dome = BannerView.Dome(zone.Size.X / 2)
	dome:PivotTo(CFrame.new(zone.Position))
	dome.Parent = folder
	local core = Shapes.Part(WINE, zone.Size * DOME_CORE, CFrame.new(zone.Position), folder)
	core.Shape = Enum.PartType.Ball
end

local create: { [string]: (zone: BasePart, folder: Folder) -> () } = { PopUp = createSign, Incognito = createDome }

local function added(zone: Instance)
	local kind = zone:GetAttribute("Kind") or ""
	if not zone:IsA("BasePart") or create[kind] == nil or shown[zone] then
		return
	end
	local folder = Instance.new("Folder")
	folder.Name = kind .. "Drawing"
	create[kind](zone, folder)
	folder.Parent = Workspace
	shown[zone] = folder
end

local function update(zone: BasePart, folder: Folder)
	local endsAt = zone:GetAttribute("EndsAt")
	if zone.Parent ~= nil then
		return
	end
	shown[zone] = nil
	folder:Destroy()
	if zone:GetAttribute("Kind") == "PopUp" and time() < endsAt - END_MARGIN and not MatchState.IsClearing(time()) then
		Effects.Broken(zone.CFrame, zone.Size, GRAPHITE, ACCENT)
	end
end

function BannerView.Start()
	local folder = Workspace:WaitForChild(Zones.FolderName)
	folder.ChildAdded:Connect(added)
	for _, zone in folder:GetChildren() do
		added(zone)
	end
	RunService.PreRender:Connect(function()
		for zone, drawing in shown do
			update(zone :: BasePart, drawing)
		end
	end)
end

return BannerView
