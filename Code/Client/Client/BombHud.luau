--!strict
-- Bomb interface: who has it, a marker on the bomb and the start of the blast. UseHud shows planting and defusing.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Device = require(script.Parent:WaitForChild("Device"))
local Effects = require(script.Parent:WaitForChild("Effects"))
local OpenMenu = require(script.Parent:WaitForChild("OpenMenu"))
local Style = require(script.Parent:WaitForChild("Style"))

local MARKER_OFFSET = Vector3.new(0, 2.5, 0)

local BombHud = {}

function BombHud.Start()
	local player = Players.LocalPlayer
	local playerGui = player:WaitForChild("PlayerGui")

	local gui, screen = Style.Screen("BombHud")

	local carrying = Style.HudLabel(screen, 13)
	carrying.AnchorPoint = Vector2.new(0.5, 1)
	Device.Watch(function()
		-- On touch, the health is there.
		carrying.Position = Style.AboveAbilities(if Device.Kind() == "Touch" then 1 else 0)
	end)
	carrying.Size = UDim2.fromOffset(500, 18)
	carrying.TextColor3 = Style.Orange

	-- A label placed on screen each frame, so it shows through walls and doesn't need the bomb to have streamed in.
	local marker = Style.HudLabel(screen, 12)
	marker.Name = "Marker"
	marker.AnchorPoint = Vector2.new(0.5, 0.5)
	marker.Size = UDim2.fromOffset(120, 24)
	marker.Text = "BOMB"
	marker.TextColor3 = Style.Orange
	marker.Visible = false
	gui.Parent = playerGui

	local lastBomb = "None"

	-- Last, so the marker uses this frame's camera.
	RunService:BindToRenderStep("BombHud", Enum.RenderPriority.Last.Value, function()
		local state = MatchState.Get()
		if state == nil or state:GetAttribute("BombState") == nil then
			return
		end
		local bomb = state:GetAttribute("BombState")
		local position = state:GetAttribute("BombPosition")
		local attacking = player.Team ~= nil and player.Team.Name == state:GetAttribute("Attacker")

		if bomb == "Detonated" and lastBomb == "Planted" then
			Effects.Blast(position)
		end
		lastBomb = bomb

		-- Defenders only learn where the bomb is once it is planted.
		local known = bomb == "Planted" or (bomb == "Dropped" and attacking)
		local camera = Workspace.CurrentCamera
		if known and camera then
			local point = camera:WorldToViewportPoint(position + MARKER_OFFSET)
			marker.Position = Style.FromViewport(Vector2.new(point.X, point.Y))
			marker.Visible = point.Z > 0
		else
			marker.Visible = false
		end

		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local alive = root ~= nil and (root:GetAttribute("Health") or 0) > 0

		-- A menu would cover this text only partly.
		carrying.Visible = not OpenMenu.Any()
		if bomb == "Dropped" and attacking then
			carrying.Text = "The bomb is dropped"
		elseif bomb == "Carried" and alive and state:GetAttribute("BombHolder") == player.UserId then
			carrying.Text = "You have the bomb"
		else
			carrying.Text = ""
		end
	end)
end

return BombHud
