--!strict
-- Draws thrown Strobes as tumbling canisters, with a burst of light where they go off, and plays their sounds.
-- The server moves an invisible part per Strobe and decides who is blinded.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Effects = require(script.Parent:WaitForChild("Effects"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))

local FOLLOW_SPEED = 20 -- how quickly the canister follows the server's part, which moves in small jumps
local TURNS_PER_STUD = 0.04
-- A part that disappears this long before its end was removed by a new round, so it doesn't go off.
local END_MARGIN = 0.15
local BOUNCE_SOUNDS = 3
-- Every next bounce is this much quieter.
local BOUNCE_FADE = 0.6

type Canister = {
	Part: BasePart,
	Model: Model,
	Position: Vector3,
	Turn: CFrame,
	Axis: Vector3,
	EndsAt: number,
	Bounces: number,
}

local StrobeView = {}

local random = Random.new()
local canisters: { [Instance]: Canister } = {}

local function added(part: Instance)
	if not (part:IsA("BasePart") and part.Name == "Strobe") or canisters[part] then
		return
	end
	local model = (ReplicatedStorage:WaitForChild("EffectModels"):WaitForChild("Strobe") :: Model):Clone()
	model.Name = "StrobeCanister"
	local turn = CFrame.Angles(random:NextNumber(0, math.pi * 2), random:NextNumber(0, math.pi * 2), 0)
	model:PivotTo(CFrame.new(part.Position) * turn)
	model.Parent = Workspace
	canisters[part] = {
		Part = part,
		Model = model,
		Position = part.Position,
		Turn = turn,
		Axis = random:NextUnitVector(),
		EndsAt = part:GetAttribute("EndsAt"),
		Bounces = 0,
	}
	Sounds.Play("StrobeThrow", part.Position)
end

local function update(canister: Canister, deltaTime: number)
	local part = canister.Part
	if part.Parent == nil then
		canisters[part] = nil
		canister.Model:Destroy()
		if time() >= canister.EndsAt - END_MARGIN then
			Effects.Flash(part.Position)
			Sounds.Play("Strobe", part.Position)
		end
		return
	end
	local bounces = part:GetAttribute("Bounces") or 0
	if bounces > canister.Bounces then
		canister.Bounces = bounces
		local id = `StrobeBounce{random:NextInteger(1, BOUNCE_SOUNDS)}`
		Sounds.Play(id, part.Position, { Volume = BOUNCE_FADE ^ (bounces - 1) })
	end
	local position = canister.Position:Lerp(part.Position, 1 - math.exp(-FOLLOW_SPEED * deltaTime))
	-- It turns with its speed, so it comes to rest on the ground.
	local moved = (position - canister.Position).Magnitude
	canister.Turn = CFrame.fromAxisAngle(canister.Axis, moved * TURNS_PER_STUD * 2 * math.pi) * canister.Turn
	canister.Position = position
	canister.Model:PivotTo(CFrame.new(position) * canister.Turn)
end

function StrobeView.Start()
	Workspace.ChildAdded:Connect(added)
	for _, child in Workspace:GetChildren() do
		added(child)
	end
	RunService.PreRender:Connect(function(deltaTime)
		for _, canister in canisters do
			update(canister, deltaTime)
		end
	end)
end

return StrobeView
