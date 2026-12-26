--!strict
-- Draws the tape and the Kick of Loop. The server decides what they do, see Tapes and AbilityEffects. Everyone sees them,
-- because enemies may shoot the tape.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local AbilityAim = require(Shared:WaitForChild("Combat"):WaitForChild("AbilityAim"))
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local Ground = require(Shared:WaitForChild("Combat"):WaitForChild("Ground"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local Effects = require(script.Parent:WaitForChild("Effects"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))

local ACCENT = Color3.fromHex("3D8D9B")
-- Darker, because the glow makes it lighter.
local GLOWING_ACCENT = Color3.fromHex("2D6E7A")
local RETURN_RING = 4
-- A tape that disappears this long before its end was shot.
local END_MARGIN = 0.15
local LINES = 7
-- The blast starts at this height, so a curb doesn't stop it.
local KICK_HEIGHT = 2.5
local TOO_LATE = 1

type Line = { From: Vector3, To: Vector3, Room: number }

local LoopView = {}

local models = ReplicatedStorage:WaitForChild("EffectModels")
local tapes: { [Instance]: BasePart } = {}

-- From the feet of Loop to the end of what a Kick at `from` reaches, or to the first wall. Room is between two ends.
function LoopView.KickLines(from: CFrame): { Line }
	local config, params = AbilityConfig.Kick, Ground.IgnorePlayers()
	local above = Vector3.new(0, KICK_HEIGHT, 0)
	local lines: { Line } = {}
	for index = 1, LINES do
		local side = (index - 0.5) / LINES * 2 - 1
		local start = from * Vector3.new(side * AbilityAim.KickHalfWidth(0), 0, 0)
		local finish = from * Vector3.new(side * AbilityAim.KickHalfWidth(config.Length), 0, -config.Length)
		local hit = Workspace:Raycast(start + above, finish - start, params)
		if hit then
			finish = hit.Position - above
		end
		table.insert(lines, { From = start, To = finish, Room = config.FarWidth / LINES })
	end
	return lines
end

local function tapeAdded(part: Instance)
	if not part:IsA("BasePart") or part:GetAttribute("Kind") ~= "Undo" or tapes[part] then
		return
	end
	local tape = (models:WaitForChild("Tape") :: BasePart):Clone()
	tape:PivotTo(part.CFrame * CFrame.new(0, -part.Size.Y / 2, 0))
	tape.Parent = Workspace
	tapes[part] = tape
	if time() < part:GetAttribute("EndsAt") - AbilityConfig.Undo.Time + TOO_LATE then
		Sounds.Play("Undo", part.Position)
	end
end

local function updateTape(part: BasePart, tape: BasePart)
	local returned = part:GetAttribute("Returned") == true
	if part.Parent ~= nil and not returned then
		return
	end
	tape:Destroy()
	-- A used tape stays in the list until the server removes it, so it isn't drawn again.
	if part.Parent == nil then
		tapes[part] = nil
	end
	if tape:GetAttribute("Done") then
		return
	end
	tape:SetAttribute("Done", true)
	if returned then
		Effects.Ripple(CFrame.new(part.Position), RETURN_RING, GLOWING_ACCENT)
	elseif time() < part:GetAttribute("EndsAt") - END_MARGIN and not MatchState.IsClearing(time()) then
		Effects.Sparks(part.Position, GLOWING_ACCENT)
		Sounds.Play("UndoBroken", part.Position)
	end
end

local function zoneAdded(zone: Instance)
	if zone:IsA("BasePart") and zone:GetAttribute("Kind") == "Kick" and time() < zone:GetAttribute("StartsAt") + TOO_LATE then
		Effects.Kick(LoopView.KickLines(zone.CFrame), ACCENT)
	end
end

function LoopView.Start()
	local objects = Workspace:WaitForChild(Zones.ObjectsFolderName)
	objects.ChildAdded:Connect(tapeAdded)
	for _, part in objects:GetChildren() do
		tapeAdded(part)
	end
	Workspace:WaitForChild(Zones.FolderName).ChildAdded:Connect(zoneAdded)
	RunService.PreRender:Connect(function()
		for part, tape in tapes do
			updateTape(part :: BasePart, tape)
		end
	end)
end

return LoopView
