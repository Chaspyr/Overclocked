--!strict
-- Shows the dropped, planted or defused bomb, with the shapes in ReplicatedStorage.EffectModels.Bomb.
-- Its light only blinks while it is planted. Reads the match state and never writes to it.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Style = require(script.Parent:WaitForChild("Style"))

-- Seconds from one blink to the next. Never more than three blinks per second, for players who are sensitive to flashes.
local BLINK_TIME = 1
local LAST_BLINK_TIME = 0.5
local LAST_SECONDS = 10

local VISIBLE = { Dropped = true, Planted = true, Defused = true }

local BombView = {}

local function isLit(state: Instance): boolean
	if state:GetAttribute("BombState") ~= "Planted" then
		return false
	end
	-- Only during this phase is the end of the phase also the blast.
	local left = state:GetAttribute("PhaseEndsAt") - time()
	local isLast = MatchState.Phase() == "Planted" and left <= LAST_SECONDS
	local blinkTime = if isLast then LAST_BLINK_TIME else BLINK_TIME
	return left % blinkTime > blinkTime / 2
end

function BombView.Start()
	task.spawn(function()
		-- The pivot of the model is at the bottom center.
		local bomb = (ReplicatedStorage:WaitForChild("EffectModels"):WaitForChild("Bomb") :: Model):Clone()
		bomb:WaitForChild("Body")
		local glow = bomb:WaitForChild("Glow") :: BasePart
		for _, part in bomb:GetChildren() do
			if part:IsA("BasePart") then
				part.Anchored = true
				part.CanCollide = false
				part.CanQuery = false
				part.CanTouch = false
			end
		end
		glow.CastShadow = false

		RunService.PreRender:Connect(function()
			local state = MatchState.Get()
			if state == nil or not VISIBLE[state:GetAttribute("BombState")] then
				bomb.Parent = nil
				return
			end
			local lit = isLit(state)
			glow.Color = if lit then Style.White else Style.Graphite
			glow.Material = if lit then Enum.Material.Neon else Enum.Material.SmoothPlastic
			bomb:PivotTo(CFrame.new(state:GetAttribute("BombPosition")))
			bomb.Parent = Workspace
		end)
	end)
end

return BombView
