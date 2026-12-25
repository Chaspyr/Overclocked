--!strict
-- Shows the two orbs, with the shapes in ReplicatedStorage.EffectModels.Orb, and plays their sounds.
-- Only the base stays behind after a capture. Reads the simulation and never writes to it.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local HoldUse = require(Shared:WaitForChild("Simulation"):WaitForChild("HoldUse"))
local MapConfig = require(Shared:WaitForChild("Config"):WaitForChild("MapConfig"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Orbs = require(Shared:WaitForChild("Match"):WaitForChild("Orbs"))
local Effects = require(script.Parent:WaitForChild("Effects"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local Style = require(script.Parent:WaitForChild("Style"))
local UseHud = require(script.Parent:WaitForChild("UseHud"))
local ViewLag = require(script.Parent:WaitForChild("ViewLag"))

-- Radians per second. While someone captures it, it turns faster and faster.
local TURN_SPEED = 0.8
local CAPTURE_TURN_SPEED = 9
local CAGE_SPEED = -0.6 -- compared to the core
local FLOAT_HEIGHT = 0.15
local FLOAT_TIME = 3
local FADE = 0.15

type Shown = { Ground: Vector3, Floating: Folder, Core: BasePart, Glow: BasePart, Cage: BasePart, Angle: number, TakenBy: number }

local OrbView = {}

local folder = Instance.new("Folder")
local shown: { [string]: Shown } = {}
-- The sound of every player who captures an orb now.
local capturing: { [Player]: Sounds.Playing } = {}

local function clonePart(model: Instance, name: string, parent: Instance): BasePart
	local part = (model:WaitForChild(name) :: BasePart):Clone()
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.Parent = parent
	return part
end

local function create(model: Instance, ground: Vector3): Shown
	local base = clonePart(model, "Base", folder)
	base.CFrame = CFrame.new(ground + Vector3.new(0, base.Size.Y / 2, 0))
	local floating = Instance.new("Folder")
	floating.Name = "Floating"
	local glow = clonePart(model, "Glow", floating)
	glow.Color = Style.GlowingGreen
	glow.Material = Enum.Material.Neon
	glow.CastShadow = false
	return {
		Ground = ground,
		Floating = floating,
		Core = clonePart(model, "Core", floating),
		Glow = glow,
		Cage = clonePart(model, "Cage", floating),
		Angle = 0,
		TakenBy = 0,
	}
end

-- How far each orb has been captured, from 0 to 1. Also keeps the sounds of capturing going.
local function updateCapturing(): { [string]: number }
	local progress: { [string]: number } = {}
	local busy: { [Player]: true } = {}
	for _, player in Players:GetPlayers() do
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local name = if root and root:GetAttribute("UseKind") == "Orb" then Orbs.At(root.Position) else nil
		if root == nil or name == nil then
			continue
		end
		local isOwn = player == Players.LocalPlayer
		local age = (if isOwn then time() else ViewLag.Time) - root:GetAttribute("UseStartedAt")
		if age < 0 then
			continue
		end
		busy[player] = true
		progress[name] = math.max(progress[name] or 0, math.min(age / HoldUse.Duration("Orb"), 1))
		if capturing[player] == nil then
			-- Our own sound doesn't come from a place, or it would move around while we turn.
			local where = if isOwn then nil else shown[name].Ground + Vector3.yAxis * Orbs.Height
			-- As long as the capture itself, so someone who hears it halfway hears how far it is.
			capturing[player] = Sounds.Play("OrbCapture", where, { Skip = age }) :: any
		end
	end
	for player, sound in capturing do
		if not busy[player] then
			Sounds.Stop(sound, FADE)
			capturing[player] = nil
		end
	end
	return progress
end

local function taken(orb: Shown)
	local center = orb.Ground + Vector3.yAxis * Orbs.Height
	local isOwn = orb.TakenBy == Players.LocalPlayer.UserId
	Effects.OrbTaken(center)
	Sounds.Play("OrbTaken", if isOwn then nil else center)
	if isOwn then
		UseHud.Show("+1 Overclock point")
	end
end

local function update(deltaTime: number)
	local state = MatchState.Get()
	if state == nil then
		return
	end
	local progress = updateCapturing()
	for name, orb in shown do
		local takenBy = state:GetAttribute(Orbs.Attribute(name)) or 0
		if takenBy ~= orb.TakenBy then
			orb.TakenBy = takenBy
			if takenBy ~= 0 then
				taken(orb)
			end
		end

		local isFree = Orbs.IsFree(name)
		orb.Floating.Parent = if isFree then folder else nil
		if not isFree then
			continue
		end
		local captured = progress[name] or 0
		orb.Angle += (TURN_SPEED + CAPTURE_TURN_SPEED * captured) * deltaTime
		local height = Orbs.Height + FLOAT_HEIGHT * math.sin(time() / FLOAT_TIME * 2 * math.pi)
		local center = CFrame.new(orb.Ground + Vector3.yAxis * height)
		orb.Core.CFrame = center * CFrame.Angles(0, orb.Angle, 0)
		orb.Glow.CFrame = orb.Core.CFrame
		orb.Cage.CFrame = center * CFrame.Angles(0, orb.Angle * CAGE_SPEED, 0)
	end
end

function OrbView.Start()
	folder.Name = "Orbs"
	folder.Parent = Workspace
	task.spawn(function()
		local model = ReplicatedStorage:WaitForChild("EffectModels"):WaitForChild("Orb")
		-- Whoever joins in the middle of a round doesn't get the sparks of an earlier capture.
		local state = Workspace:WaitForChild(MatchState.FolderName)
		for name, ground in MapConfig.Orbs do
			shown[name] = create(model, ground)
			shown[name].TakenBy = state:GetAttribute(Orbs.Attribute(name)) or 0
		end
		RunService.PreRender:Connect(update)
	end)
end

return OrbView
