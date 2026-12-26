--!strict
-- Shakes the view while a Jolt affects us, unless that is switched off in the settings. The view only leans from side to
-- side around the point we aim at. So we aim at exactly the same point, and switching it off gives no advantage.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Abilities = require(Shared:WaitForChild("Simulation"):WaitForChild("Abilities"))
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local Settings = require(script.Parent:WaitForChild("Settings"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))

local ANGLE = math.rad(2.5)
-- Two speeds that never line up, in turns per second.
local FAST, SLOW = 7, 4.3

local ViewShake = {}

function ViewShake.Start()
	-- After the camera and the spectator view have moved, and before the weapon follows them.
	RunService:BindToRenderStep("ViewShake", Enum.RenderPriority.Camera.Value + 2, function()
		if Settings.Get("ViewShake") ~= "On" then
			return
		end
		local character = (Spectator.Target or Players.LocalPlayer).Character
		local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local state = if root and (root:GetAttribute("Health") or 0) > 0 then Abilities.State(root) else nil
		local left = if state then (state:GetAttribute("JoltEndsAt") or 0) - time() else 0
		if left <= 0 then
			return
		end
		local strength = math.min(left / AbilityConfig.Jolt.Time, 1)
		local now = os.clock() * 2 * math.pi
		local lean = (math.sin(now * FAST) + math.sin(now * SLOW)) / 2 * ANGLE * strength
		local camera = Workspace.CurrentCamera
		camera.CFrame *= CFrame.Angles(0, 0, lean)
	end)
end

return ViewShake
