--!strict
-- Footsteps and landings. They follow from how everyone moves on our screen, so sound and picture match.
-- Running is heard, walking and crouching aren't. Only reads the simulation.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local MovementConfig = require(Shared:WaitForChild("Config"):WaitForChild("MovementConfig"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))
local ViewLag = require(script.Parent:WaitForChild("ViewLag"))

-- Faster than this over the ground is running. The slowest gun runs at 14.
local RUNNING = MovementConfig.WalkSpeed + 2
-- A Dash has its own sound.
local DASHING = AbilityConfig.Dash.Speed / 2
-- A fall of at least this many studs, until just above the ground, is heard: a jump or a drop, but not a ramp.
local LANDING = 1.5
-- Our own steps are quieter, so we can still hear others.
local OWN_VOLUME = 0.5
-- How quickly the measured speed follows, per second.
local SPEED_FOLLOW = 15
-- Slower than the speed, or someone who walks into Coolant would seem to run for a moment.
local LIMIT_FOLLOW = 6
-- Further than this in one frame is a new place, not movement.
local JUMP_DISTANCE = 12
-- The ground can be this far below the feet, for ramps and stairs.
local GROUND_MARGIN = 0.7
-- Just above the ground, or the floor would muffle it.
local ABOVE_GROUND = 1

type Moving = {
	Root: BasePart,
	Position: Vector3,
	Speed: number, -- over the ground
	Limit: number, -- faster than this is running
	Travelled: number, -- since the last step. Kept while standing still, so tapping the keys isn't silent
	InAir: boolean,
	Highest: number, -- since leaving the ground
}

local MoveSounds = {}

-- Studs per step.
MoveSounds.Stride = 5.5

local moving: { [Player]: Moving } = {}
local groundParams: RaycastParams

local function play(player: Player, name: string, feet: Vector3)
	-- What we do ourselves doesn't come from a place, or it would move around while we turn.
	if player == (Spectator.Target or Players.LocalPlayer) then
		Sounds.PlayVersion(name, nil, { Volume = OWN_VOLUME })
	else
		Sounds.PlayVersion(name, feet + Vector3.new(0, ABOVE_GROUND, 0))
	end
end

local function updatePlayer(player: Player, entry: Moving, humanoid: Humanoid, deltaTime: number)
	local position = entry.Root.Position
	local moved = position - entry.Position
	entry.Position = position
	if moved.Magnitude > JUMP_DISTANCE then
		entry.InAir = false
		return
	end
	local distance = Vector3.new(moved.X, 0, moved.Z).Magnitude
	entry.Speed += (distance / deltaTime - entry.Speed) * (1 - math.exp(-SPEED_FOLLOW * deltaTime))

	local height = humanoid.HipHeight + entry.Root.Size.Y / 2
	local feet = position - Vector3.new(0, height, 0)
	local grounded = Workspace:Raycast(position, Vector3.new(0, -height - GROUND_MARGIN, 0), groundParams) ~= nil
	if not grounded then
		entry.Highest = if entry.InAir then math.max(entry.Highest, position.Y) else position.Y
		entry.InAir = true
		return
	end
	if entry.InAir then
		entry.InAir = false
		if entry.Highest - position.Y > LANDING then
			entry.Travelled = 0
			play(player, "Landing", feet)
		end
	end

	local now = if player == Players.LocalPlayer then time() else ViewLag.Time
	local limit = RUNNING * Zones.SpeedFactor(position, now)
	entry.Limit = math.max(limit, entry.Limit + (limit - entry.Limit) * (1 - math.exp(-LIMIT_FOLLOW * deltaTime)))
	if entry.Speed < entry.Limit or entry.Speed > DASHING then
		return
	end
	entry.Travelled += distance
	if entry.Travelled >= MoveSounds.Stride then
		entry.Travelled %= MoveSounds.Stride
		play(player, "Step", feet)
	end
end

local function update(deltaTime: number)
	for _, player in Players:GetPlayers() do
		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if root == nil or humanoid == nil or (root:GetAttribute("Health") or 0) <= 0 then
			moving[player] = nil
			continue
		end
		local entry = moving[player]
		if entry == nil or entry.Root ~= root then
			entry = {
				Root = root,
				Position = root.Position,
				Speed = 0,
				Limit = RUNNING,
				Travelled = 0,
				InAir = false,
				Highest = 0,
			}
			moving[player] = entry
		end
		updatePlayer(player, entry, humanoid, math.max(deltaTime, 1e-3))
	end
end

-- A step of the speaker of Byte. It has to sound exactly like one of another player.
function MoveSounds.Fake(feet: Vector3)
	Sounds.PlayVersion("Step", feet + Vector3.new(0, ABOVE_GROUND, 0))
end

function MoveSounds.Start()
	groundParams = RaycastParams.new()
	groundParams.FilterType = Enum.RaycastFilterType.Include
	groundParams.FilterDescendantsInstances = { Workspace:WaitForChild("Map") }
	Players.PlayerRemoving:Connect(function(player)
		moving[player] = nil
	end)
	-- After PlayerView has placed everyone, and after the camera has moved.
	RunService:BindToRenderStep("MoveSounds", Enum.RenderPriority.Camera.Value + 10, update)
end

return MoveSounds
