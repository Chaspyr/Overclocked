--!strict
-- Marks where an enemy stood when Pulse scanned them, a tripwire caught them or a mouse found them, also behind walls.
-- A mark stands still and fades, so it never shows where they are now. The Minimap shows the same marks.
-- Also tells us when it happened to us.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Settings = require(script.Parent:WaitForChild("Settings"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local Style = require(script.Parent:WaitForChild("Style"))
local UseHud = require(script.Parent:WaitForChild("UseHud"))

local SIZE = 22
local DOT = 6
local STROKE = 3
local FADE_TIME = 0.5

local MESSAGES = {
	Scanned = "An enemy scanner saw you",
	Tripped = "You ran into a tripwire",
	Found = "An enemy mouse found you",
	Grabbed = "An enemy mouse slows you down",
	Tangled = "You are stuck in cables",
}

export type Mark = {
	Position: Vector3,
	EndsAt: number,
	Transparency: number,
	Ring: Frame,
	Stroke: UIStroke,
	Dot: Frame,
}

local Marks = {}

-- Those that show now.
Marks.List = {} :: { Mark }

local function square(parent: Instance, size: number): Frame
	local frame = Instance.new("Frame")
	frame.AnchorPoint = Vector2.new(0.5, 0.5)
	frame.Position = UDim2.fromScale(0.5, 0.5)
	frame.Size = UDim2.fromOffset(size, size)
	frame.BorderSizePixel = 0
	frame.Parent = parent
	return frame
end

-- An open diamond with a dot in it.
local function add(screen: Frame, position: Vector3, seconds: number)
	local ring = square(screen, SIZE)
	ring.Name = "Mark"
	ring.BackgroundTransparency = 1
	ring.Rotation = 45
	ring.Visible = false
	local stroke = Instance.new("UIStroke")
	stroke.Thickness = STROKE
	stroke.LineJoinMode = Enum.LineJoinMode.Miter
	stroke.Parent = ring
	table.insert(Marks.List, {
		Position = position,
		EndsAt = time() + seconds,
		Transparency = 0,
		Ring = ring,
		Stroke = stroke,
		Dot = square(ring, DOT),
	})
end

local function update()
	local now, color = time(), Settings.EnemyColors().Outline
	local camera = Workspace.CurrentCamera
	for index = #Marks.List, 1, -1 do
		local mark = Marks.List[index]
		if now >= mark.EndsAt then
			mark.Ring:Destroy()
			table.remove(Marks.List, index)
			continue
		end
		local point = camera:WorldToViewportPoint(mark.Position)
		mark.Ring.Visible = point.Z > 0
		mark.Ring.Position = Style.FromViewport(Vector2.new(point.X, point.Y))
		mark.Transparency = 1 - math.clamp((mark.EndsAt - now) / FADE_TIME, 0, 1)
		mark.Stroke.Color = color
		mark.Stroke.Transparency = mark.Transparency
		mark.Dot.BackgroundColor3 = color
		mark.Dot.BackgroundTransparency = mark.Transparency
	end
end

function Marks.Start()
	local gui, screen = Style.Screen("Marks")
	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")

	local remotes = ReplicatedStorage:WaitForChild("Remotes")
	local marked = remotes:WaitForChild("Marked") :: RemoteEvent
	marked.OnClientEvent:Connect(function(positions: { Vector3 }, seconds: number, event: string)
		for _, position in positions do
			add(screen, position, seconds)
		end
		if event == "Tripped" then
			Sounds.Play("TripwireAlarm")
		end
	end)
	local affected = remotes:WaitForChild("Affected") :: RemoteEvent
	affected.OnClientEvent:Connect(function(event: string)
		UseHud.Show(MESSAGES[event], true)
		Sounds.Play(event)
	end)

	-- After the camera has moved, or a mark would trail behind.
	RunService:BindToRenderStep("Marks", Enum.RenderPriority.Last.Value, update)
end

return Marks
