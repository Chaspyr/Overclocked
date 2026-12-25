--!strict
-- Spawns characters. Match decides who spawns, when and where.
-- Agents with a model in ServerStorage.AgentModels get their own body. The others share one plain avatar.

local PhysicsService = game:GetService("PhysicsService")
local Players = game:GetService("Players")
local ServerStorage = game:GetService("ServerStorage")
local Workspace = game:GetService("Workspace")

-- TEMPORARY: makes the plain avatar stand as high as Surge, so nobody sees over cover that others can't.
-- The hitboxes expect this height too. Remove it once every agent has a model.
local PLAIN_HIP_HEIGHT = 2.02

-- Some walls of the map stop only players. They belong to a collision group that only touches this one, so shots
-- and thrown things pass through. Code/Tools/build_map.luau makes both groups.
local PLAYER_GROUP = "Players"

local Spawner = {}

local loading: { [Player]: true } = {}
local plainAnimate: Instance? = nil

local function joinPlayerGroup(character: Model)
	local function add(instance: Instance)
		if instance:IsA("BasePart") then
			instance.CollisionGroup = PLAYER_GROUP
		end
	end
	character.DescendantAdded:Connect(add)
	for _, instance in character:GetDescendants() do
		add(instance)
	end
end

function Spawner.IsLoading(player: Player): boolean
	return loading[player] == true
end

local function modelFor(player: Player): Model?
	local models = ServerStorage:FindFirstChild("AgentModels")
	return models and models:FindFirstChild(player:GetAttribute("Agent") or "") :: Model?
end

-- Roblox's own animation scripts, taken from a plain avatar because they only come with those.
local function animate(): Instance
	local existing = plainAnimate
	if existing == nil then
		local plain = Players:CreateHumanoidModelFromDescriptionAsync(
			Instance.new("HumanoidDescription"),
			Enum.HumanoidRigType.R15
		)
		existing = plain:WaitForChild("Animate")
		existing.Parent = nil
		plain:Destroy()
		plainAnimate = existing
	end
	return (existing :: Instance):Clone()
end

-- Roblox's jump and fall animations throw the body up to a stud away from the hitboxes. The idle animation plays
-- instead, and Shared/Combat/BodyShape adds the pose for the air.
local function calmJump(scripts: Instance)
	local idleFolder = scripts:FindFirstChild("idle")
	local idle = idleFolder and idleFolder:FindFirstChildOfClass("Animation")
	for _, name in { "jump", "fall" } do
		local folder = scripts:FindFirstChild(name)
		local animation = folder and folder:FindFirstChildOfClass("Animation")
		if animation and idle then
			animation.AnimationId = idle.AnimationId
		end
	end
end

local function spawnModel(player: Player, template: Model, at: CFrame)
	local scripts = animate()
	if player.Parent == nil then
		return
	end
	local character = template:Clone()
	character.Name = player.Name
	calmJump(scripts)
	scripts.Parent = character
	local humanoid = character:FindFirstChildOfClass("Humanoid") :: Humanoid
	humanoid.DisplayName = player.DisplayName
	character:PivotTo(at)
	joinPlayerGroup(character)

	local old = player.Character
	player.Character = character
	character.Parent = Workspace
	if old then
		old:Destroy()
	end
end

-- Yields until the character is in the world. Returns nil if the player left or spawning failed.
function Spawner.Spawn(player: Player, at: CFrame): Model?
	while loading[player] do
		task.wait()
	end
	if player.Parent == nil then
		return nil
	end

	loading[player] = true
	local template = modelFor(player)
	local ok, problem = pcall(function()
		if template then
			spawnModel(player, template, at)
		else
			player:LoadCharacterWithHumanoidDescriptionAsync(Instance.new("HumanoidDescription"))
		end
	end)
	loading[player] = nil

	local character = player.Character
	if not ok or character == nil then
		if player.Parent then
			warn(`Could not spawn {player.Name}: {problem}`)
		end
		return nil
	end
	local humanoid = character:WaitForChild("Humanoid", 5) :: Humanoid?
	if humanoid then
		humanoid.UseJumpPower = false
		if template == nil then
			humanoid.HipHeight = PLAIN_HIP_HEIGHT
			calmJump(character:WaitForChild("Animate"))
		end
	end
	if template == nil then
		joinPlayerGroup(character)
		character:PivotTo(at)
	end
	return character
end

function Spawner.Start()
	Players.CharacterAutoLoads = false
	assert(PhysicsService:IsCollisionGroupRegistered(PLAYER_GROUP), "Build the map first, it makes the collision groups")
end

return Spawner