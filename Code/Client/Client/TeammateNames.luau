--!strict
-- The name of every living teammate above their head, in ally blue. Walls and smoke hide it, like the outline.
-- Only for show: reads the simulation, never writes to it.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local Device = require(script.Parent:WaitForChild("Device"))
local OtherPlayers = require(script.Parent:WaitForChild("OtherPlayers"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))

-- From the middle of the head to the bottom of the name, with room for hair.
local HEIGHT = Vector3.new(0, 1, 0)
local WIDTH, HEIGHT_ON_SCREEN, TEXT_SIZE = 200, 20, 15
-- The lighting of the map darkens labels in the world. With this, the blue looks the same as the outline.
local BRIGHTNESS = 2

local TeammateNames = {}

local names: { [Player]: BillboardGui } = {}

local function create(player: Player): BillboardGui
	local gui = Instance.new("BillboardGui")
	gui.Name = "TeammateName"
	gui.ResetOnSpawn = false
	gui.SizeOffset = Vector2.new(0, 0.5)
	gui.StudsOffsetWorldSpace = HEIGHT
	gui.Brightness = BRIGHTNESS

	local label = Instance.new("TextLabel")
	label.Size = UDim2.fromScale(1, 1)
	label.BackgroundTransparency = 1
	label.Font = Enum.Font.GothamBold
	label.Text = player.DisplayName
	label.TextColor3 = OtherPlayers.AllyColor
	label.TextStrokeTransparency = 0.4
	label.TextTruncate = Enum.TextTruncate.AtEnd
	label.Parent = gui
	Device.Watch(function()
		local scale = Device.Scale()
		gui.Size = UDim2.fromOffset(WIDTH * scale, HEIGHT_ON_SCREEN * scale)
		label.TextSize = TEXT_SIZE * scale
	end)

	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
	return gui
end

-- The head to put the name above, or nil for anyone who gets no name.
local function headOf(player: Player): BasePart?
	-- We look through the eyes of the player we spectate.
	if not OtherPlayers.IsTeammate(player) or player == Spectator.Target then
		return nil
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if character == nil or root == nil or (root:GetAttribute("Health") or 0) <= 0 then
		return nil
	end
	return character:FindFirstChild("Head") :: BasePart?
end

function TeammateNames.Start()
	RunService.RenderStepped:Connect(function()
		for _, player in Players:GetPlayers() do
			local head = headOf(player)
			local gui = names[player]
			if gui == nil and head then
				gui = create(player)
				names[player] = gui
			end
			if gui then
				gui.Adornee = head
				gui.Enabled = head ~= nil
			end
		end
	end)
	Players.PlayerRemoving:Connect(function(player)
		if names[player] then
			names[player]:Destroy()
			names[player] = nil
		end
	end)
end

return TeammateNames
