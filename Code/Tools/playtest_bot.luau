-- Turns test players into bots that press the real controls. Not part of the game and not synced.
--
-- 1. Copy this file to Code/Shared/Shared/PlaytestBot.luau and start a multiplayer test.
-- 2. Run `require(game.ReplicatedStorage.Shared.PlaytestBot)()` on the server first, then on every client.
-- 3. Give commands from the server, with the functions in `_G.Bots`.
-- 4. Delete the copy after testing.
--
-- A command is a list of steps:
--   { "go", { points } }        run to each point          { "look", point or nil }   aim at a point, or where it runs
--   { "press", action, time }   press a control            { "set", action, value }   hold or release a control
--   { "wait", time }            wait                       { "done", time }           wait until it has arrived
--   { "stop" }                  stand still

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local FLAT = Vector3.new(1, 0, 1)

local function startServer()
	local event = Instance.new("RemoteEvent")
	event.Name = "PlaytestBot"
	event.Parent = ReplicatedStorage

	local Bots = {}
	_G.Bots = Bots
	function Bots.Player(n)
		return Players["Player" .. n]
	end
	function Bots.Root(n)
		local character = Bots.Player(n).Character
		return character and character:FindFirstChild("HumanoidRootPart")
	end
	function Bots.Do(n, steps)
		event:FireClient(Bots.Player(n), steps)
	end
	function Bots.Stop()
		for _, player in Players:GetPlayers() do
			event:FireClient(player, { { "stop" }, { "look", nil } })
		end
	end
	-- Feet at `position`.
	function Bots.Put(n, position)
		Bots.Player(n).Character:PivotTo(CFrame.new(position + Vector3.new(0, 3.1, 0)))
	end
	-- Starts the next round, with this many seconds to buy.
	function Bots.NewRound(buyTime)
		local match = Workspace.Match
		if match:GetAttribute("Phase") ~= "Warmup" then
			match:SetAttribute("Phase", "RoundEnd")
		end
		match:SetAttribute("PhaseEndsAt", time())
		repeat
			task.wait()
		until match:GetAttribute("Phase") == "Buy"
		match:SetAttribute("PhaseEndsAt", time() + buyTime)
		task.wait(1.2)
		Bots.Stop()
	end
	function Bots.Warmup()
		local match = Workspace.Match
		match:SetAttribute("Phase", "MatchEnd")
		match:SetAttribute("PhaseEndsAt", time())
		repeat
			task.wait()
		until match:GetAttribute("Phase") == "Warmup"
		task.wait(1.5)
		match:SetAttribute("PhaseEndsAt", time() + 3000)
		Bots.Stop()
	end
	-- Places the players of `tests` ({ [n] = { Name, At, Steps } }), runs their steps and tells how high each one got.
	function Bots.Run(tests, seconds)
		Bots.Stop()
		task.wait(0.3)
		for n, test in tests do
			Bots.Put(n, test.At)
		end
		task.wait(0.9)
		local highest = {}
		for n, test in tests do
			highest[n] = -99
			Bots.Do(n, test.Steps)
		end
		local finish = time() + seconds
		while time() < finish do
			for n in tests do
				local root = Bots.Root(n)
				highest[n] = math.max(highest[n], if root then root.Position.Y - 3 else -99)
			end
			task.wait()
		end
		return highest
	end
end

local function startClient()
	local player = Players.LocalPlayer
	local contexts = { player.InputContexts.CharacterContext, player.GameplayContext }
	local bindings = {}
	local path = {}
	local look = nil
	local moving = false
	local run = 0

	local function set(name, value)
		if bindings[name] == nil then
			local binding = Instance.new("InputBinding")
			binding.Type = Enum.InputBindingType.Scriptable
			binding.Parent = contexts[1]:FindFirstChild(name) or contexts[2]:FindFirstChild(name)
			bindings[name] = binding
		end
		bindings[name]:Fire(value)
	end

	RunService:BindToRenderStep("PlaytestBot", Enum.RenderPriority.Camera.Value + 5, function()
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if root == nil then
			return
		end
		local camera = Workspace.CurrentCamera
		local target = path[1]
		if target and ((target - root.Position) * FLAT).Magnitude < (if #path > 1 then 1.2 else 0.6) then
			table.remove(path, 1)
			target = path[1]
		end
		local eye = camera.CFrame.Position
		local at = look or (target and Vector3.new(target.X, eye.Y, target.Z))
		if at and (at - eye).Magnitude > 0.5 then
			camera.CFrame = CFrame.lookAt(eye, at)
		end
		if target then
			local ahead = (camera.CFrame.LookVector * FLAT).Unit
			local wanted = ((target - root.Position) * FLAT).Unit
			set("MoveAction", Vector2.new(wanted:Dot(ahead:Cross(Vector3.yAxis)), wanted:Dot(ahead)))
			moving = true
		elseif moving then
			set("MoveAction", Vector2.zero)
			moving = false
		end
	end)

	ReplicatedStorage:WaitForChild("PlaytestBot").OnClientEvent:Connect(function(steps)
		run += 1
		local mine = run
		for _, step in steps do
			if mine ~= run then
				return
			end
			local kind = step[1]
			if kind == "go" then
				path = step[2]
			elseif kind == "look" then
				look = step[2]
			elseif kind == "set" then
				set(step[2], step[3])
			elseif kind == "press" then
				set(step[2], true)
				task.wait(step[3] or 0.1)
				set(step[2], false)
			elseif kind == "wait" then
				task.wait(step[2])
			elseif kind == "done" then
				local finish = os.clock() + (step[2] or 20)
				while #path > 0 and os.clock() < finish and mine == run do
					task.wait()
				end
			elseif kind == "stop" then
				path = {}
			end
		end
	end)
end

return function()
	if RunService:IsServer() then
		startServer()
	else
		startClient()
	end
	return "ready"
end
