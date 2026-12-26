--!strict
-- Draws bullet lines: predicted ones for our own shots, reported ones for everyone else's.
-- Also tells GunSounds about our own shots, and where bullets end.

local Debris = game:GetService("Debris")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Gunplay = require(Shared:WaitForChild("Simulation"):WaitForChild("Gunplay"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local GunSounds = require(script.Parent:WaitForChild("GunSounds"))
local HeldWeapons = require(script.Parent:WaitForChild("HeldWeapons"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))
local ViewModel = require(script.Parent:WaitForChild("ViewModel"))

local LIFETIME = 0.06

local Tracers = {}

local function draw(from: Vector3, to: Vector3)
	local length = (to - from).Magnitude
	if length < 1 then
		return
	end
	local part = Instance.new("Part")
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.Material = Enum.Material.Neon
	part.Color = Color3.fromRGB(255, 220, 140)
	part.Transparency = 0.3
	part.Size = Vector3.new(0.05, 0.05, length)
	part.CFrame = CFrame.lookAt(from, to) * CFrame.new(0, 0, -length / 2)
	part.Parent = Workspace
	Debris:AddItem(part, LIFETIME)
end

function Tracers.Start()
	Gunplay.OnClientShot = function(shot)
		GunSounds.OwnShot(shot)
		if shot.Weapon.Melee then
			return
		end
		local params = RaycastParams.new()
		params.FilterType = Enum.RaycastFilterType.Exclude
		params.FilterDescendantsInstances = { Players.LocalPlayer.Character :: Instance }
		local muzzle = ViewModel.Muzzle()
		local targets = {}
		for _, direction in shot.Directions do
			local result = Workspace:Raycast(shot.Origin, direction * shot.Weapon.Range, params)
			local distance = if result then result.Distance else shot.Weapon.Range
			local target = shot.Origin + direction * (Zones.BulletStop(shot.Origin, direction, distance) or distance)
			-- Without a weapon model, start below the eye, or the line would be seen end-on.
			draw(muzzle or shot.Origin + Vector3.new(0, -0.6, 0) + direction * 2, target)
			table.insert(targets, target)
		end
		GunSounds.Impact(shot.Origin, targets)
	end
	local shotFired = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("ShotFired") :: RemoteEvent
	shotFired.OnClientEvent:Connect(function(shooter: Player, origin: Vector3, targets: { Vector3 })
		local muzzle = if shooter == Spectator.Target then ViewModel.Muzzle() else HeldWeapons.Muzzle(shooter)
		for _, target in targets do
			draw(muzzle or origin, target)
		end
		GunSounds.Impact(origin, targets)
	end)
end

return Tracers
