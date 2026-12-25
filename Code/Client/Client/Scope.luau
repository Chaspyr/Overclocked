--!strict
-- Zooms the camera while looking through a scope, and decides how fast the view turns. In a scope it turns slower, so
-- aiming feels the same. The mouse follows the setting in the Roblox menu, a controller and touch also follow ours.
-- Only reads the simulation.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local StarterPlayer = game:GetService("StarterPlayer")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

local Loadout = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Combat"):WaitForChild("Loadout"))
local Settings = require(script.Parent:WaitForChild("Settings"))

local NORMAL_FIELD_OF_VIEW = 70
-- Roblox turns the view one degree per pixel on touch, which is too fast to aim at a head.
local TOUCH_SPEED = 0.45
-- What the setting does at 0 and at 100. Halfway is 1.
local SLOWEST, FASTEST = 0.2, 1.8

local Scope = {}

local function lookSpeed(): number
	local chosen = tonumber(Settings.Get("LookSpeed")) or 50
	return SLOWEST + (FASTEST - SLOWEST) * chosen / 100
end

function Scope.Start()
	local player = Players.LocalPlayer
	local gameSettings = UserSettings():GetService("UserGameSettings")
	-- The camera script of Roblox reads these. Its own contexts, and not the copies under the player.
	local look = StarterPlayer:WaitForChild("PlayerModule")
		:WaitForChild("InputContexts")
		:WaitForChild("CameraContext")
		:WaitForChild("CameraRotationAction")
	local touch = look:WaitForChild("TouchBinding") :: InputBinding
	local gamepad = look:WaitForChild("GamepadBinding") :: InputBinding

	RunService.RenderStepped:Connect(function()
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local fieldOfView = NORMAL_FIELD_OF_VIEW
		if root and root:GetAttribute("Scoped") and (root:GetAttribute("Health") or 0) > 0 then
			local scope = Loadout.Held(root).Scope
			fieldOfView = if scope then scope.FieldOfView else fieldOfView
		end
		Workspace.CurrentCamera.FieldOfView = fieldOfView

		local zoom = math.tan(math.rad(fieldOfView / 2)) / math.tan(math.rad(NORMAL_FIELD_OF_VIEW / 2))
		UserInputService.MouseDeltaSensitivity = zoom
		touch.Scale = TOUCH_SPEED * lookSpeed() * zoom
		gamepad.Scale = gameSettings.GamepadCameraSensitivity * lookSpeed() * zoom
	end)
end

return Scope
