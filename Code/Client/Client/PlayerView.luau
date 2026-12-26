--!strict
-- Draws everyone else at one exact moment of server time (see ViewLag), from the positions the server publishes.
-- The engine smooths some characters and not others, so with its own positions we could not tell the server what
-- we saw. This only moves what we see: the server never reads it.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Combat = ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Combat")
local BodyShape = require(Combat:WaitForChild("BodyShape"))
local PoseHistory = require(Combat:WaitForChild("PoseHistory"))
local HeldWeapons = require(script.Parent:WaitForChild("HeldWeapons"))
local ViewLag = require(script.Parent:WaitForChild("ViewLag"))

local HISTORY_TIME = 0.3

local PlayerView = {}

local histories: { [BasePart]: PoseHistory.History } = {}
local clock: Instance

local function place(root: BasePart, at: CFrame, now: number): BodyShape.State?
	local history = histories[root]
	if history == nil then
		history = PoseHistory.New(at)
		histories[root] = history
	end
	PoseHistory.Add(history, root, at, now, HISTORY_TIME)
	local pose = PoseHistory.At(history, ViewLag.Time)
	if pose == nil then
		return nil
	end
	-- An eliminated player stays where the server stopped them, out of sight.
	if (root:GetAttribute("Health") or 0) > 0 then
		root.CFrame = pose.CFrame
	end
	return pose.Shape
end

local function update(deltaTime: number)
	ViewLag.Update(deltaTime)
	local now = clock:GetAttribute("Time")
	local ownCharacter = Players.LocalPlayer.Character
	local shapes: { [BasePart]: BodyShape.State } = {}
	for _, record in clock:GetChildren() do
		-- The value is empty while that character is not streamed in.
		local root = (record :: ObjectValue).Value :: BasePart?
		local at = record:GetAttribute("CFrame")
		if root and at and root.Parent ~= ownCharacter and root:IsDescendantOf(Workspace) then
			shapes[root] = place(root, at, now) :: any
		end
	end
	for root in histories do
		if shapes[root] == nil then
			histories[root] = nil
		end
	end
	HeldWeapons.Update(shapes)
end

function PlayerView.Start()
	clock = Workspace:WaitForChild("ServerClock")
	-- Before the camera, because spectating follows these positions.
	RunService:BindToRenderStep("PlayerView", Enum.RenderPriority.Camera.Value - 10, update)
end

return PlayerView
