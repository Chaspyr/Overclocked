--!strict
-- The sound of every player who holds the use key now: planting, defusing or capturing an orb.
-- Each sound is as long as the hold itself, so someone who hears it halfway hears how far it is.
-- Only reads the simulation.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local HoldUse = require(Shared:WaitForChild("Simulation"):WaitForChild("HoldUse"))
local MapConfig = require(Shared:WaitForChild("Config"):WaitForChild("MapConfig"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Orbs = require(Shared:WaitForChild("Match"):WaitForChild("Orbs"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local ViewLag = require(script.Parent:WaitForChild("ViewLag"))

local SOUNDS: { [HoldUse.Kind]: string } = { Plant = "BombPlanting", Defuse = "BombDefusing", Orb = "OrbCapture" }
local FADE = 0.15
-- Just above the ground, or the floor would muffle it.
local ABOVE_GROUND = Vector3.new(0, 1, 0)

type Held = { Kind: HoldUse.Kind, Sound: Sounds.Playing? }

local UseSounds = {}

local held: { [Player]: Held } = {}

-- Where the sound comes from. Nil if there is nothing to use here.
local function placeOf(kind: HoldUse.Kind, root: BasePart): Vector3?
	if kind == "Orb" then
		local name = Orbs.At(root.Position)
		return if name then MapConfig.Orbs[name] + Vector3.yAxis * Orbs.Height else nil
	elseif kind == "Defuse" then
		local state = MatchState.Get()
		return if state then state:GetAttribute("BombPosition") + ABOVE_GROUND else nil
	end
	return root.Position
end

local function update()
	local busy: { [Player]: true } = {}
	for _, player in Players:GetPlayers() do
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local kind = if root then root:GetAttribute("UseKind") or "" else ""
		if root == nil or kind == "" then
			continue
		end
		local isOwn = player == Players.LocalPlayer
		local age = (if isOwn then time() else ViewLag.Time) - root:GetAttribute("UseStartedAt")
		local place = placeOf(kind, root)
		if age < 0 or place == nil then
			continue
		end
		local now = held[player]
		if now and now.Kind ~= kind then
			Sounds.Stop(now.Sound, FADE)
			now = nil :: any
		end
		busy[player] = true
		if now == nil then
			-- Our own sound doesn't come from a place, or it would move around while we turn.
			local where = if isOwn then nil else place
			held[player] = { Kind = kind, Sound = Sounds.Play(SOUNDS[kind], where, { Skip = age }) }
		end
	end
	for player, now in held do
		if not busy[player] then
			Sounds.Stop(now.Sound, FADE)
			held[player] = nil
		end
	end
end

function UseSounds.Start()
	RunService.PreRender:Connect(update)
end

return UseSounds
