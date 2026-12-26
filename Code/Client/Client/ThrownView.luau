--!strict
-- Draws a thrown Strobe, Pulse, Jolt or Playback as a tumbling object, with a burst where it goes off, and plays its sounds.
-- The server moves an invisible part for each one and decides whom it affects, see ThrownAbilities.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local Effects = require(script.Parent:WaitForChild("Effects"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))

local FOLLOW_SPEED = 20 -- how quickly it follows the server's part, which moves in small jumps
local TURNS_PER_STUD = 0.04
-- A part that disappears this long before its end was removed by a new round or shot, so it doesn't go off.
local END_MARGIN = 0.15
local BOUNCE_SOUNDS = 3
-- Every next bounce is this much quieter.
local BOUNCE_FADE = 0.6

-- Darker and greener than the accent of Ping, because the glow makes it lighter and bluer.
local PING_COLOR = Color3.fromHex("2BA878")
-- The ring of a scan only shows that it happened. It reaches much further than this.
local SCAN_RING = 10

type Object = {
	Part: BasePart,
	Kind: string,
	Model: Model,
	Position: Vector3,
	Turn: CFrame,
	Axis: Vector3,
	EndsAt: number,
	Bounces: number,
	Stuck: boolean,
	SwitchedOn: boolean,
}

local ThrownView = {}

local goOff: { [string]: (at: CFrame) -> () } = {
	Strobe = function(at)
		Effects.Flash(at.Position)
	end,
	Pulse = function(at)
		Effects.Ripple(CFrame.fromRotationBetweenVectors(Vector3.yAxis, at.LookVector) + at.Position, SCAN_RING, PING_COLOR)
	end,
	-- Exactly as far as it reaches.
	Jolt = function(at)
		Effects.Ripple(CFrame.new(at.Position), AbilityConfig.Jolt.Range, PING_COLOR)
		Effects.Sparks(at.Position, PING_COLOR)
	end,
	-- ByteView draws the speaker from here.
	Playback = function() end,
}

local random = Random.new()
local objects: { [Instance]: Object } = {}

local function added(part: Instance)
	local kind = part:GetAttribute("Kind") or ""
	if not part:IsA("BasePart") or goOff[kind] == nil or objects[part] then
		return
	end
	local model = (ReplicatedStorage:WaitForChild("EffectModels"):WaitForChild(kind) :: Model):Clone()
	model.Name = "Thrown" .. kind
	local turn = CFrame.Angles(random:NextNumber(0, math.pi * 2), random:NextNumber(0, math.pi * 2), 0)
	model:PivotTo(CFrame.new(part.Position) * turn)
	model.Parent = Workspace
	objects[part] = {
		Part = part,
		Kind = kind,
		Model = model,
		Position = part.Position,
		Turn = turn,
		Axis = random:NextUnitVector(),
		EndsAt = part:GetAttribute("EndsAt") or math.huge,
		Bounces = 0,
		Stuck = false,
		SwitchedOn = false,
	}
	Sounds.Play("StrobeThrow", part.Position)
end

local function update(object: Object, deltaTime: number)
	local part = object.Part
	if part.Parent == nil then
		objects[part] = nil
		object.Model:Destroy()
		if time() >= object.EndsAt - END_MARGIN then
			goOff[object.Kind](part.CFrame)
			if object.Kind ~= "Playback" then
				Sounds.Play(object.Kind, part.Position)
			end
		elseif object.Stuck and not MatchState.IsClearing(time()) then
			-- Someone shot it.
			Effects.Sparks(part.Position, PING_COLOR)
			Sounds.Play("PulseBroken", part.Position)
		end
		return
	end
	object.EndsAt = part:GetAttribute("EndsAt") or object.EndsAt
	-- A speaker switches on when it lands. That sound is over before its fake sounds start.
	if object.Kind == "Playback" and not object.SwitchedOn and object.EndsAt < math.huge then
		object.SwitchedOn = true
		Sounds.Play("Playback", part.Position)
	end
	-- Only a scanner gets health, when it sticks.
	object.Stuck = part:GetAttribute("Health") ~= nil
	local bounces = part:GetAttribute("Bounces") or 0
	if bounces > object.Bounces then
		object.Bounces = bounces
		local id = `StrobeBounce{random:NextInteger(1, BOUNCE_SOUNDS)}`
		Sounds.Play(id, part.Position, { Volume = BOUNCE_FADE ^ (bounces - 1) })
	end
	local follow = 1 - math.exp(-FOLLOW_SPEED * deltaTime)
	local position = object.Position:Lerp(part.Position, follow)
	-- It turns with its speed, so it comes to rest on the ground.
	local moved = (position - object.Position).Magnitude
	object.Turn = if object.Stuck
		then object.Turn:Lerp(part.CFrame.Rotation, follow)
		else CFrame.fromAxisAngle(object.Axis, moved * TURNS_PER_STUD * 2 * math.pi) * object.Turn
	object.Position = position
	object.Model:PivotTo(CFrame.new(position) * object.Turn)
end

function ThrownView.Start()
	local folder = Workspace:WaitForChild(Zones.ObjectsFolderName)
	folder.ChildAdded:Connect(added)
	for _, child in folder:GetChildren() do
		added(child)
	end
	RunService.PreRender:Connect(function(deltaTime)
		for _, object in objects do
			update(object, deltaTime)
		end
	end)
end

return ThrownView
