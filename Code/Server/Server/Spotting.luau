--!strict
-- Decides which enemies each team sees, for the minimap. An enemy counts while a living player has them on screen, with
-- no wall, smoke, sign or dome in between, and isn't blinded. Only the team that sees them is told.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local AbilityAim = require(Shared.Combat.AbilityAim)
local Ground = require(Shared.Combat.Ground)
local Zones = require(Shared.Combat.Zones)
local Remotes = require(script.Parent.Remotes)

local INTERVAL = 0.1
-- The client tells its field of view and screen, so nobody can claim to see more than this.
local MAX_FIELD_OF_VIEW, MAX_ASPECT = 70, 2.4
-- To the left and right of the middle of the body, so a shoulder around a corner counts too.
local SHOULDER = 0.9

local Spotting = {}

local function livingRoot(player: Player): BasePart?
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	return if root and (root:GetAttribute("Health") or 0) > 0 then root else nil
end

local function isBlinded(root: BasePart, now: number): boolean
	local state = Abilities.State(root)
	return state ~= nil and now < (state:GetAttribute("FlashEndsAt") or 0)
end

local function sees(eye: Vector3, camera: any, target: BasePart, params: RaycastParams): boolean
	-- Half of the view, as a slope.
	local view: CFrame, screen: Vector2 = camera.CFrame, camera.ViewportSize
	local up = math.tan(math.rad(math.min(camera.FieldOfView, MAX_FIELD_OF_VIEW) / 2))
	local aside = up * math.clamp(screen.X / math.max(screen.Y, 1), 0, MAX_ASPECT)
	local side = view.RightVector * SHOULDER
	local middle = target.Position
	for _, point in { AbilityAim.Eye(target), middle, middle + side, middle - side } do
		local offset = view:VectorToObjectSpace(point - eye)
		local ahead = -offset.Z
		local onScreen = ahead > 0 and math.abs(offset.X) <= ahead * aside and math.abs(offset.Y) <= ahead * up
		if onScreen and not Workspace:Raycast(eye, point - eye, params) and not Zones.SmokeBetween(eye, point) then
			return true
		end
	end
	return false
end

function Spotting.Start()
	local spotted = Remotes.Create("Spotted")
	local nextAt = 0

	RunService.PostSimulation:Connect(function()
		local now = time()
		if now < nextAt then
			return
		end
		nextAt = now + INTERVAL

		local roots: { [Player]: BasePart } = {}
		for _, player in Players:GetPlayers() do
			local root = if player.Team then livingRoot(player) else nil
			if root then
				roots[player] = root
			end
		end
		local params = Ground.IgnorePlayers()
		local seen: { [Team]: { [Player]: Vector3 } } = {}
		for player, root in roots do
			if isBlinded(root, now) then
				continue
			end
			local team = player.Team :: Team
			local list = seen[team] or {}
			seen[team] = list
			local eye, camera = AbilityAim.Eye(root), player:GetCameraState()
			for enemy, target in roots do
				if enemy.Team ~= team and list[enemy] == nil and sees(eye, camera, target, params) then
					list[enemy] = target.Position
				end
			end
		end

		for team, list in seen do
			-- Instances can't be keys in a remote event.
			local enemies = {}
			for enemy, position in list do
				table.insert(enemies, { Player = enemy, Position = position })
			end
			if #enemies > 0 then
				for _, player in team:GetPlayers() do
					spotted:FireClient(player, enemies)
				end
			end
		end
	end)
end

return Spotting
