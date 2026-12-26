--!strict
-- What abilities do to our view: blindness from flashes and the inside of smoke and void walls. Only reads the simulation.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Abilities = require(Shared:WaitForChild("Simulation"):WaitForChild("Abilities"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))

-- The last part of a flash, during which sight comes back.
local FADE_TIME = 0.8
-- What fills the view inside each kind. Vapor is a purplish gray, which the lighting makes lighter on screen. More purple
-- would make the blue outlines of teammates hard to see.
local INSIDE_COLORS = {
	Vapor = Color3.fromRGB(95, 93, 101),
	Blackout = Color3.new(0, 0, 0),
	PopUp = Color3.fromHex("3B4152"),
}
local SMOKE_THICKNESS = 0.05

local AbilityView = {}

local function overlay(parent: Instance, name: string, color: Color3): Frame
	local frame = Instance.new("Frame")
	frame.Name = name
	frame.Size = UDim2.fromScale(1, 1)
	frame.BackgroundColor3 = color
	frame.BorderSizePixel = 0
	frame.Visible = false
	frame.Parent = parent
	return frame
end

-- Covers the view while the camera is inside smoke. It is a part right in front of the camera and not a layer over the
-- screen, because the outlines of teammates have to show through it.
local function createSmoke(): Part
	local plate = Instance.new("Part")
	plate.Name = "SmokeView"
	plate.Anchored = true
	plate.CanCollide = false
	plate.CanQuery = false
	plate.CanTouch = false
	plate.CastShadow = false
	-- The same color in light and shade.
	plate.Material = Enum.Material.Neon
	plate.Size = Vector3.new(40, 40, SMOKE_THICKNESS)
	return plate
end

local function rootOf(player: Player?): BasePart?
	local character = player and player.Character
	return character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
end

function AbilityView.Start()
	local player = Players.LocalPlayer
	local gui = Instance.new("ScreenGui")
	gui.Name = "AbilityView"
	-- Also over the part next to the camera notch of a phone, or a flash would leave an edge to look through.
	gui.ScreenInsets = Enum.ScreenInsets.None
	gui.ResetOnSpawn = false
	-- Behind the rest of the interface.
	gui.DisplayOrder = -1
	local flash = overlay(gui, "Flash", Color3.new(1, 1, 1))
	gui.Parent = player:WaitForChild("PlayerGui")
	local smoke = createSmoke()

	-- After the camera has moved, or smoke would show one frame late.
	RunService:BindToRenderStep("AbilityView", Enum.RenderPriority.Last.Value, function()
		local now = time()
		local camera = Workspace.CurrentCamera
		local inside = Zones.SmokeAt(camera.CFrame.Position)
		if inside then
			smoke.Color = INSIDE_COLORS[inside]
			smoke.CFrame = camera.CFrame * CFrame.new(0, 0, camera.NearPlaneZ - SMOKE_THICKNESS)
			smoke.Parent = camera
		else
			smoke.Parent = nil
		end

		-- A spectator sees what the watched player sees.
		local viewed = rootOf(Spectator.Target or player)
		local state = if viewed then Abilities.State(viewed) else nil
		local left = if state then (state:GetAttribute("FlashEndsAt") or 0) - now else 0
		local alive = viewed ~= nil and (viewed:GetAttribute("Health") or 0) > 0
		flash.Visible = alive and left > 0
		flash.BackgroundTransparency = 1 - math.clamp(left / FADE_TIME, 0, 1)
	end)
end

return AbilityView
