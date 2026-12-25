--!strict
-- Turns off the sounds Roblox gives every character for running, jumping and dying. They also play while walking
-- silently, and skip our volume and walls.
-- The usual way, an own script called RbxCharacterSounds in StarterPlayerScripts, doesn't work: since 2026 Roblox
-- overwrites it with its own copy when the game starts.

local Players = game:GetService("Players")

local SCRIPT_NAME = "RbxCharacterSounds"

local StandardSounds = {}

-- What the script made before we could stop it. Our own sounds are never inside a character.
local function removeSounds(character: Model?)
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if root == nil then
		return
	end
	for _, child in root:GetChildren() do
		if child:IsA("Sound") or child:IsA("AudioPlayer") then
			child:Destroy()
		end
	end
end

local function stop(child: Instance)
	if child.Name ~= SCRIPT_NAME then
		return
	end
	child:Destroy()
	for _, player in Players:GetPlayers() do
		removeSounds(player.Character)
	end
end

function StandardSounds.TurnOff()
	local scripts = Players.LocalPlayer:WaitForChild("PlayerScripts")
	scripts.ChildAdded:Connect(stop)
	for _, child in scripts:GetChildren() do
		stop(child)
	end
end

return StandardSounds
