--!strict
-- An eliminated player breaks up into squares and sparks in the colors of their agent, and the body is gone at once.
-- Every client does this itself, with the last pose it showed. The practice targets of warmup do the same.
-- Only for show: the server decides who is eliminated, and stops the body.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Agents = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"):WaitForChild("Agents"))
local Effects = require(script.Parent:WaitForChild("Effects"))

local CREAM = Color3.fromHex("F5EDDC")
-- Our own squares are in front of us, or we would stand inside them and see almost nothing.
local OWN_OFFSET = CFrame.new(0, 0, -4)
local LEGS = { "LowerTorso", "UpperLeg", "LowerLeg", "Foot" }

local Eliminations = {}

-- Where we last saw everyone who is still in the round.
local living: { [BasePart]: CFrame } = {}
local hidden: { [Model]: true } = {}

local function setHidden(character: Model, value: boolean)
	-- Every frame, because the camera and spectating change this too, and parts can stream in late.
	for _, instance in character:GetDescendants() do
		if instance:IsA("BasePart") or instance:IsA("Decal") then
			instance.LocalTransparencyModifier = if value then 1 else 0
		end
	end
end

local function agentColor(colors: Agents.Colors, partName: string): Color3
	if partName == "Head" then
		return colors.Head
	end
	for _, name in LEGS do
		if string.find(partName, name, 1, true) then
			return colors.Legs
		end
	end
	return colors.Top
end

local function breakUp(character: Model, root: BasePart, seen: CFrame, player: Player?)
	local agent = player and Agents[player:GetAttribute("Agent") or ""]
	if player == Players.LocalPlayer then
		seen *= OWN_OFFSET
	end
	local pieces: { Effects.Piece } = {}
	for _, part in character:GetChildren() do
		if not part:IsA("BasePart") or part == root then
			continue
		end
		table.insert(pieces, {
			-- The engine may already have moved the root to where the server stopped it.
			At = seen * root.CFrame:ToObjectSpace(part.CFrame),
			Size = part.Size,
			Color = if agent then agentColor(agent.Colors, part.Name) else part.Color,
		})
	end
	local accent, sparkColor = CREAM, CREAM
	if agent then
		accent, sparkColor = agent.Colors.Accent, agent.Colors.Spark
	end
	Effects.Eliminated(seen.Position, pieces, accent, sparkColor)
end

local function update(character: Model, player: Player?)
	local root = character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if root == nil then
		return
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if (root:GetAttribute("Health") or 1) > 0 and (humanoid == nil or humanoid.Health > 0) then
		living[root] = root.CFrame
		if hidden[character] then
			hidden[character] = nil
			setHidden(character, false)
		end
		return
	end
	-- Someone who was already eliminated when they came into view has no pose to break up.
	local seen = living[root]
	if seen then
		living[root] = nil
		breakUp(character, root, seen, player)
	end
	hidden[character] = true
	setHidden(character, true)
end

function Eliminations.Start()
	-- After PlayerView has placed everyone, and after the camera and spectating have changed who is visible.
	RunService:BindToRenderStep("Eliminations", Enum.RenderPriority.Last.Value, function()
		for _, player in Players:GetPlayers() do
			if player.Character then
				update(player.Character, player)
			end
		end
		local range = Workspace:FindFirstChild("TestRange")
		for _, target in if range then range:GetChildren() else {} do
			update(target :: Model, nil)
		end
		for root in living do
			if not root:IsDescendantOf(Workspace) then
				living[root] = nil
			end
		end
		for character in hidden do
			if not character:IsDescendantOf(Workspace) then
				hidden[character] = nil
			end
		end
	end)
end

return Eliminations
