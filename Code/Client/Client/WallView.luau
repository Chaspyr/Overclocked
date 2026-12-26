--!strict
-- Draws the Barrier and the Firewall of Patch. The server has an invisible part for each, see AbilityEffects.
-- A Barrier unfolds like a harmonica and shows in three steps how much is left. A Firewall is a grid you can look through.
-- The panels of the Barrier are in ReplicatedStorage.EffectModels.Barrier, made by Code/Tools/build_ability_objects.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local Effects = require(script.Parent:WaitForChild("Effects"))
local Shapes = require(script.Parent:WaitForChild("Shapes"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))

local GUNMETAL = Color3.fromHex("555B6A")
local INK = Color3.fromHex("262B40")
local PINK = Color3.fromHex("E0568F")
-- Darker, because the glow makes it lighter.
local GLOWING_PINK = Color3.fromHex("B93F72")

local PANELS = 4
local STEPS = { "Whole", "Damaged", "Broken" }
-- The line between a panel and the next one, around which both turn. From the report of the model.
local FOLDS = { Vector3.new(1.5, 0, 0.28), Vector3.new(0, 0, -0.28), Vector3.new(-1.5, 0, 0.28) }
-- How far every panel is turned at first. Folded further, the band of one panel cuts into the next.
local FOLDED = math.rad(60)
-- Parts of the unfolding, on the blows in its sound: first the folded wall appears, then it opens in two pulls.
local APPEARED, OPENED = 0.32, 0.97
local PULLS = 2
local SMALLEST = 0.1
-- Inside the panels, for a player whose game hasn't loaded them yet. Thinner than the deepest crack leaves.
local CORE_LESS = Vector3.new(0.1, 0.1, 0.52)

local GRID = 2
local LINE, EDGE = 0.05, 0.2

type Panel = { Part: BasePart, Number: number, Offset: CFrame, Size: Vector3 }
type Barrier = {
	Zone: BasePart,
	Floor: CFrame, -- the middle of the wall, at the height of the floor
	Folder: Folder,
	Panels: { { Panel } }, -- of every step
	Step: number,
	Risen: boolean,
}

local WallView = {}

local barriers: { [Instance]: Barrier } = {}
local screens: { [Instance]: Folder } = {}

local function newFolder(name: string): Folder
	local folder = Instance.new("Folder")
	folder.Name = name
	folder.Parent = Workspace
	return folder
end

-- Where every panel stands when each is turned this far. The middle of the wall stays in place.
local function fold(turn: number): { CFrame }
	local places = { CFrame.Angles(0, -turn, 0) }
	for index, line in FOLDS do
		local way = if index % 2 == 1 then 1 else -1
		places[index + 1] = CFrame.new(places[index] * line) * CFrame.Angles(0, way * turn, 0) * CFrame.new(-line)
	end
	local width = AbilityConfig.Barrier.Width / PANELS
	local middle = Vector3.zero
	for index, place in places do
		middle += place * Vector3.new(((PANELS + 1) / 2 - index) * width, 0, 0) / PANELS
	end
	for index, place in places do
		places[index] = CFrame.new(-middle) * place
	end
	return places
end

-- `part` goes from 0 to 1 while the wall unfolds. Returns how far the panels are turned, and how large they are.
local function unfolding(part: number): (number, number)
	if part < APPEARED then
		local grown = 1 - (1 - part / APPEARED) ^ 2
		return FOLDED, SMALLEST + (1 - SMALLEST) * grown
	end
	-- Every pull starts slowly and ends with a blow.
	local pulls = math.min((part - APPEARED) / (OPENED - APPEARED), 1) * PULLS
	local done = math.floor(pulls)
	return FOLDED * (1 - (done + (pulls - done) ^ 2) / PULLS), 1
end

local function movePanels(barrier: Barrier, turn: number, scale: number)
	local places = fold(turn)
	for _, panels in barrier.Panels do
		for _, panel in panels do
			local place = places[panel.Number] * panel.Offset
			panel.Part.Size = panel.Size * scale
			panel.Part.CFrame = barrier.Floor * CFrame.new(place.Position * scale) * place.Rotation
		end
	end
end

local function showStep(barrier: Barrier, step: number)
	barrier.Step = step
	for index, panels in barrier.Panels do
		for _, panel in panels do
			panel.Part.Parent = if index == step then barrier.Folder else nil
		end
	end
end

local function createBarrier(zone: BasePart): Barrier
	local model = ReplicatedStorage:WaitForChild("EffectModels"):WaitForChild("Barrier") :: Model
	local barrier: Barrier = {
		Zone = zone,
		Floor = zone.CFrame * CFrame.new(0, zone.Size.Y / 2 - AbilityConfig.Barrier.Height, 0),
		Folder = newFolder("BarrierWall"),
		Panels = {},
		Step = 0,
		Risen = false,
	}
	for index, step in STEPS do
		barrier.Panels[index] = {}
		for number = 1, PANELS do
			local part = (model:WaitForChild(step .. number) :: BasePart):Clone()
			part.CastShadow = true
			barrier.Panels[index][number] = {
				Part = part,
				Number = number,
				Offset = model:GetPivot():ToObjectSpace(part.CFrame),
				Size = part.Size,
			}
		end
	end
	return barrier
end

-- A thin line every few studs, a clear edge, and a hint of color in between.
local function createScreen(zone: BasePart): Folder
	local folder = newFolder("FirewallScreen")
	local size = zone.Size
	local function add(partSize: Vector3, x: number, y: number)
		local part = Shapes.Part(GLOWING_PINK, partSize, zone.CFrame * CFrame.new(x, y, 0), folder)
		part.Material = Enum.Material.Neon
	end
	for index = 1, math.round(size.X / GRID) - 1 do
		add(Vector3.new(LINE, size.Y, LINE), index * GRID - size.X / 2, 0)
	end
	for index = 1, math.ceil(size.Y / GRID) - 1 do
		add(Vector3.new(size.X, LINE, LINE), 0, size.Y / 2 - index * GRID)
	end
	for _, side in { -1, 1 } do
		add(Vector3.new(EDGE, size.Y, EDGE), side * (size.X - EDGE) / 2, 0)
	end
	add(Vector3.new(size.X, EDGE, EDGE), 0, (size.Y - EDGE) / 2)
	local film = Shapes.Part(PINK, Vector3.new(size.X, size.Y, 0.02), zone.CFrame, folder)
	film.Transparency = 0.93
	return folder
end

local function added(zone: Instance)
	local kind = zone:GetAttribute("Kind")
	if not zone:IsA("BasePart") then
		return
	elseif kind == "Barrier" and barriers[zone] == nil then
		barriers[zone] = createBarrier(zone)
	elseif kind == "Firewall" and screens[zone] == nil then
		screens[zone] = createScreen(zone)
	end
end

local function updateBarrier(barrier: Barrier)
	local zone = barrier.Zone
	if zone.Parent == nil then
		barriers[zone] = nil
		barrier.Folder:Destroy()
		-- A new round removes it without a sound.
		if not MatchState.IsClearing(time()) then
			local height = AbilityConfig.Barrier.Height
			local above = Vector3.new(zone.Size.X, height, zone.Size.Z)
			Effects.Broken(barrier.Floor * CFrame.new(0, height / 2, 0), above, GUNMETAL, PINK)
			Sounds.Play("BarrierBroken", zone.Position)
		end
		return
	end
	if not barrier.Risen then
		local part = math.clamp(1 - (zone:GetAttribute("StartsAt") - time()) / AbilityConfig.Barrier.UnfoldTime, 0, 1)
		movePanels(barrier, unfolding(part))
		barrier.Risen = part >= 1
		if barrier.Risen then
			Shapes.Part(INK, zone.Size - CORE_LESS, zone.CFrame, barrier.Folder)
		end
	end
	local left = (zone:GetAttribute("Health") or 0) / AbilityConfig.Barrier.Health
	local step = if left > 2 / 3 then 1 elseif left > 1 / 3 then 2 else 3
	if step ~= barrier.Step then
		showStep(barrier, step)
	end
end

function WallView.Start()
	local folder = Workspace:WaitForChild(Zones.FolderName)
	folder.ChildAdded:Connect(added)
	for _, zone in folder:GetChildren() do
		added(zone)
	end
	RunService.PreRender:Connect(function()
		for _, barrier in barriers do
			updateBarrier(barrier)
		end
		for zone, screen in screens do
			-- Without waiting for the server to remove it.
			if zone.Parent == nil or time() >= zone:GetAttribute("EndsAt") then
				screens[zone] = nil
				screen:Destroy()
			end
		end
	end)
end

return WallView
