--!strict
-- Turns prediction off for everyone else's character. The engine would otherwise predict a teammate we spectate,
-- without their input. PlayerView then draws them at the moment the server uses for its hit check.
-- Also turns off the names Roblox draws, which would give enemies away behind smoke. TeammateNames draws ours.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local OtherPlayers = {}

OtherPlayers.AllyColor = Color3.fromHex("2F80FF")
-- For small letters, which are too dark to read in the color above.
OtherPlayers.AllyTextColor = Color3.fromHex("78ACFF")

local function stopPredicting(instance: Instance)
	if instance:IsA("BasePart") or instance:IsA("Humanoid") then
		RunService:SetPredictionMode(instance, Enum.PredictionMode.Off)
	end
end

-- Also true while we watch a teammate, because the teams stay the same.
function OtherPlayers.IsEnemy(player: Player): boolean
	local own = Players.LocalPlayer.Team
	return own ~= nil and player.Team ~= own
end

function OtherPlayers.IsTeammate(player: Player): boolean
	local own = Players.LocalPlayer.Team
	return own ~= nil and player.Team == own and player ~= Players.LocalPlayer
end

local function hideEngineNames()
	for _, player in Players:GetPlayers() do
		local humanoid = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
		if humanoid and humanoid.DisplayDistanceType ~= Enum.HumanoidDisplayDistanceType.None then
			humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
		end
	end
end

local function watchCharacter(character: Model)
	-- Parts can stream in and out at any time.
	character.DescendantAdded:Connect(stopPredicting)
	for _, instance in character:GetDescendants() do
		stopPredicting(instance)
	end
end

local function watchPlayer(player: Player)
	if player == Players.LocalPlayer then
		return
	end
	player.CharacterAdded:Connect(watchCharacter)
	if player.Character then
		watchCharacter(player.Character)
	end
end

function OtherPlayers.Start()
	Players.PlayerAdded:Connect(watchPlayer)
	for _, player in Players:GetPlayers() do
		watchPlayer(player)
	end
	RunService.RenderStepped:Connect(hideEngineNames)
end

return OtherPlayers
