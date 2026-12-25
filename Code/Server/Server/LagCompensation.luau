--!strict
-- Remembers where every target was and in which pose, so a shot can be tested against what the shooter saw.
-- Also publishes the exact positions with the time, from which clients draw everyone else (Client/PlayerView).
-- Luau tables are safe here: the server never rolls back.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local PoseHistory = require(ReplicatedStorage.Shared.Combat.PoseHistory)

local LagCompensation = {}

-- View lag without added ping is 0.15 to 0.25 s in Studio, so this leaves at least 150 ms for ping.
LagCompensation.MaxRewind = 0.4
local HISTORY_TIME = 0.5

local histories: { [BasePart]: PoseHistory.History } = {}
local records: { [BasePart]: ObjectValue } = {}
local extraTargets: { [BasePart]: true } = {}
local clock: Folder

-- For targets that are not players.
function LagCompensation.Register(root: BasePart)
	extraTargets[root] = true
end

local function record(root: BasePart, now: number)
	local history = histories[root]
	if history == nil then
		history = PoseHistory.New(root.CFrame)
		histories[root] = history
		local new = Instance.new("ObjectValue")
		new.Name = "Target"
		new.Value = root
		new.Parent = clock
		records[root] = new
	end
	PoseHistory.Add(history, root, root.CFrame, now, HISTORY_TIME)
	records[root]:SetAttribute("CFrame", root.CFrame)
end

local function forgetRemoved()
	for root in histories do
		if not root:IsDescendantOf(Workspace) then
			records[root]:Destroy()
			records[root] = nil
			histories[root] = nil
			extraTargets[root] = nil
		end
	end
end

function LagCompensation.Start()
	clock = Instance.new("Folder")
	clock.Name = "ServerClock"
	clock:SetAttribute("Time", 0)
	clock.Parent = Workspace
	-- Nothing can be destroyed inside the simulation.
	RunService.PostSimulation:Connect(forgetRemoved)
end

function LagCompensation.Simulate(_dt: number)
	local now = time()
	clock:SetAttribute("Time", now)
	for _, player in Players:GetPlayers() do
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if root then
			record(root :: BasePart, now)
		end
	end
	for root in extraTargets do
		record(root, now)
	end
end

-- Where `root` was at `at`.
function LagCompensation.PoseAt(root: BasePart, at: number): PoseHistory.Pose?
	local history = histories[root]
	return if history then PoseHistory.At(history, at) else nil
end

function LagCompensation.Targets(): { [BasePart]: PoseHistory.History }
	return histories
end

return LagCompensation
