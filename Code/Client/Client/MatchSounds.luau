--!strict
-- Decides when the sounds of the bomb and the rounds play. Only reads the match state.
-- BombView plays the beep, because it belongs to the light. UseSounds plays planting and defusing.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))

-- The last seconds before the barriers open or the match starts.
local COUNTDOWN = 3
-- The end of a round waits for the sound of what ended it, in seconds.
local END_DELAY = { Eliminated = 0.35, Detonated = 1, Defused = 0.6 }
-- Just above the ground, or the floor would muffle it.
local ABOVE_GROUND = Vector3.new(0, 1, 0)

local MatchSounds = {}

-- Nil until we have seen the first state, so whoever joins halfway doesn't hear what already happened.
local lastBomb: string? = nil
local lastPhase: string? = nil
local lastSecond = 0
-- The sound of the end of a round that still has to play, and when.
local waiting: string? = nil
local waitingUntil = 0

local function bombChanged(state: Instance, bomb: string)
	local place = state:GetAttribute("BombPosition") + ABOVE_GROUND
	if bomb == "Planted" then
		Sounds.Play("BombPlanted", place)
	elseif bomb == "Defused" then
		Sounds.Play("BombDefused", place)
	elseif bomb == "Detonated" then
		Sounds.Play("BombBlast", place)
	elseif bomb == "Carried" and lastBomb == "Dropped" then
		local viewed = Spectator.Target or Players.LocalPlayer
		if state:GetAttribute("BombHolder") == viewed.UserId then
			Sounds.Play("BombPickup")
		end
	end
end

local function phaseChanged(state: Instance, phase: string)
	waiting = nil
	-- Someone without a team watches from Alpha's side, as in MatchHud.
	local team = Players.LocalPlayer.Team
	local won = state:GetAttribute("LastWinner") == if team then team.Name else "Alpha"
	if phase == "Live" then
		Sounds.Play("RoundStart")
	elseif phase == "RoundEnd" then
		waiting = if won then "RoundWon" else "RoundLost"
		waitingUntil = os.clock() + (END_DELAY[state:GetAttribute("LastReason")] or 0)
	elseif phase == "MatchEnd" then
		Sounds.Play(if won then "MatchWon" else "MatchLost")
	end
end

local function update()
	local state = MatchState.Get()
	if state == nil or state:GetAttribute("BombState") == nil then
		return
	end
	local bomb, phase = state:GetAttribute("BombState"), state:GetAttribute("Phase")
	if bomb ~= lastBomb then
		if lastBomb then
			bombChanged(state, bomb)
		end
		lastBomb = bomb
	end
	if phase ~= lastPhase then
		if lastPhase then
			phaseChanged(state, phase)
		end
		lastPhase = phase
	end
	if waiting and os.clock() >= waitingUntil then
		Sounds.Play(waiting)
		waiting = nil
	end

	-- Without an end time, the warmup waits for players.
	local counts = phase == "Buy" or (phase == "Warmup" and state:GetAttribute("PhaseEndsAt") > 0)
	local second = if counts then math.ceil(state:GetAttribute("PhaseEndsAt") - time()) else 0
	if second ~= lastSecond then
		lastSecond = second
		if second >= 1 and second <= COUNTDOWN then
			Sounds.Play("Countdown")
		end
	end
end

function MatchSounds.Start()
	RunService.PreRender:Connect(update)
end

return MatchSounds
