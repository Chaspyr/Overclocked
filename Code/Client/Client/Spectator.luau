--!strict
-- Camera work around rounds: shows a living teammate's view after our elimination, and points our own view
-- away from the spawn when a round starts.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local MapConfig = require(Shared:WaitForChild("Config"):WaitForChild("MapConfig"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local MovementConfig = require(Shared:WaitForChild("Config"):WaitForChild("MovementConfig"))
local Rules = require(Shared:WaitForChild("Match"):WaitForChild("Rules"))
local Controls = require(script.Parent:WaitForChild("Controls"))
local Device = require(script.Parent:WaitForChild("Device"))
local Style = require(script.Parent:WaitForChild("Style"))

-- Time to see our own elimination before the view switches.
local DEATH_VIEW_TIME = 1.5
-- A new character takes a moment to arrive at its spawn point.
local FACING_TIME = 0.5
local TURN_SPEED = 25

local Spectator = {}

-- Who we are watching, or nil while we have our own view.
Spectator.Target = nil :: Player?

local function livingRoot(player: Player): BasePart?
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if root and humanoid and humanoid.Health > 0 and (root:GetAttribute("Health") or 1) > 0 then
		return root
	end
	return nil
end

-- Someone without a team may watch everyone.
local function livingTeammates(player: Player): { Player }
	local result = {}
	for _, other in Players:GetPlayers() do
		local allowed = player.Team == nil or other.Team == player.Team
		if other ~= player and allowed and livingRoot(other) then
			table.insert(result, other)
		end
	end
	table.sort(result, function(a, b)
		return a.UserId < b.UserId
	end)
	return result
end

local function setHidden(player: Player, hidden: boolean)
	for _, part in if player.Character then player.Character:GetDescendants() else {} do
		if part:IsA("BasePart") then
			part.LocalTransparencyModifier = if hidden then 1 else 0
		end
	end
end

function Spectator.Start()
	local player = Players.LocalPlayer
	local label = Instance.new("TextLabel")
	label.AnchorPoint = Vector2.new(0.5, 1)
	Device.Watch(function()
		label.Position = Style.AboveAbilities(2)
	end)
	label.Size = UDim2.fromOffset(500, 20)
	label.BackgroundTransparency = 1
	label.Font = Style.Font
	label.TextColor3 = Color3.new(1, 1, 1)
	label.TextStrokeTransparency = Style.HudStroke
	label.TextSize = 14
	label.Visible = false
	label.Parent = player:WaitForChild("PlayerGui"):WaitForChild("MatchHud"):WaitForChild("Screen")

	local target: Player? = nil
	local view = CFrame.identity
	local downSince: number? = nil
	local facedCharacter: Model? = nil
	local faceUntil = 0

	local function setTarget(new: Player?)
		if target == new then
			return
		end
		if target then
			setHidden(target, false)
		end
		target = new
		Spectator.Target = new
		label.Visible = new ~= nil
	end

	local context = player:WaitForChild("GameplayContext")
	local fireAction = context:WaitForChild("FireAction") :: InputAction
	fireAction.Pressed:Connect(function()
		if target == nil then
			return
		end
		local teammates = livingTeammates(player)
		if #teammates > 0 then
			setTarget(teammates[(table.find(teammates, target) or 0) % #teammates + 1])
			view = CFrame.identity
		end
	end)

	local function followTarget(camera: Camera, deltaTime: number)
		local watched = target :: Player
		local root = livingRoot(watched) :: BasePart
		local eyeHeight = if root:GetAttribute("Crouching") then MovementConfig.CrouchEye else MovementConfig.StandEye
		local _, yaw = root.CFrame:ToOrientation()
		local pitch = math.rad(root:GetAttribute("AimPitch") or 0)
		local goal = CFrame.new(root.Position + Vector3.new(0, eyeHeight, 0)) * CFrame.fromOrientation(pitch, yaw, 0)
		view = if view == CFrame.identity then goal else view:Lerp(goal, 1 - math.exp(-TURN_SPEED * deltaTime))
		setHidden(watched, true)
		camera.CameraType = Enum.CameraType.Scriptable
		camera.CFrame = view
	end

	RunService:BindToRenderStep("Spectator", Enum.RenderPriority.Camera.Value + 1, function(deltaTime)
		local camera = Workspace.CurrentCamera
		local phase = MatchState.Phase()

		local ownRoot = livingRoot(player)
		if ownRoot then
			downSince = nil
			setTarget(nil)
			if camera.CameraType == Enum.CameraType.Scriptable then
				camera.CameraType = Enum.CameraType.Custom
			end
			-- The engine does not attach the camera to a character that spawned while we were spectating.
			local humanoid = (ownRoot.Parent :: Instance):FindFirstChildOfClass("Humanoid")
			if camera.CameraSubject ~= humanoid then
				camera.CameraSubject = humanoid
			end
			if player.Character ~= facedCharacter then
				facedCharacter = player.Character
				faceUntil = os.clock() + FACING_TIME
			end
			local state = MatchState.Get()
			if state and phase == "Buy" and player.Team and os.clock() < faceUntil then
				local side = Rules.SideOf(player.Team.Name :: Rules.TeamName, state:GetAttribute("Round"))
				camera.CFrame = CFrame.lookAlong(camera.CFrame.Position, MapConfig.Spawns[side].Facing)
			end
			return
		end

		local since = downSince or os.clock()
		downSince = since
		local waiting = player.Character ~= nil and os.clock() - since < DEATH_VIEW_TIME
		if phase == "Warmup" or waiting then
			setTarget(nil)
			return
		end
		if target == nil or livingRoot(target) == nil then
			setTarget(livingTeammates(player)[1])
			view = CFrame.identity
		end
		if target then
			local hint = Controls.Hint("%s to switch", "FireAction", "NEXT to switch")
			label.Text = `Spectating {target.DisplayName}  ·  {hint}`
			followTarget(camera, deltaTime)
		end
	end)
end

return Spectator
