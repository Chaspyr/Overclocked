--!strict
-- Our own settings. They work at once, and the server remembers them for the next visit.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local SettingsConfig =
	require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"):WaitForChild("SettingsConfig"))

local Settings = {}

local values: { [string]: string } = {}
for _, setting in SettingsConfig.List do
	values[setting.Id] = setting.Default
end
-- Saved settings can arrive after the player already changed something.
local touched: { [string]: true } = {}
local remote: RemoteEvent? = nil

function Settings.Get(id: string): string
	return values[id]
end

function Settings.Set(id: string, option: string)
	if values[id] == option then
		return
	end
	values[id] = option
	touched[id] = true
	if remote then
		remote:FireServer(id, option)
	end
end

function Settings.EnemyColors(): { Outline: Color3, Text: Color3 }
	return (SettingsConfig.EnemyColors :: any)[values.EnemyColor]
end

function Settings.Start()
	local event = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("Settings") :: RemoteEvent
	remote = event
	event.OnClientEvent:Connect(function(saved: { [string]: string })
		for id, option in saved do
			if not touched[id] then
				values[id] = option
			end
		end
	end)
end

return Settings
