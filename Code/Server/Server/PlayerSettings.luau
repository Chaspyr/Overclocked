--!strict
-- Remembers the settings of each player between visits. Nothing in a match depends on them, and only the player
-- receives their own, because settings can say something personal, such as being color blind.
-- Without access to data stores, settings last until the player leaves.

local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local SettingsConfig = require(ReplicatedStorage.Shared.Config.SettingsConfig)
local Remotes = require(script.Parent.Remotes)

local STORE_NAME = "PlayerSettings"
-- Studio only has access if the owner turned it on. Trying again without it would make every test stop later.
local ATTEMPTS = if RunService:IsStudio() then 1 else 4

type Values = { [string]: string }

local PlayerSettings = {}

local remote: RemoteEvent

-- What each player changed since they joined.
local changed: { [Player]: Values } = {}
local saving = 0

-- The user id is in the key, so Roblox can delete the data when a player asks for that.
local function keyOf(player: Player): string
	return "User_" .. player.UserId
end

local function attempt(what: string, request: (store: GlobalDataStore) -> any): any
	local problem: any = nil
	for try = 1, ATTEMPTS do
		local ok, result = pcall(function()
			return request(DataStoreService:GetDataStore(STORE_NAME))
		end)
		if ok then
			return result
		end
		problem = result
		if try < ATTEMPTS then
			task.wait(2 ^ (try - 1) + math.random())
		end
	end
	warn(`Could not {what} settings: {problem}`)
	return nil
end

local function load(player: Player)
	changed[player] = {}
	local saved = attempt("load", function(store)
		return store:GetAsync(keyOf(player))
	end)
	if typeof(saved) ~= "table" or player.Parent == nil then
		return
	end
	local valid: Values = {}
	for id, option in saved do
		if SettingsConfig.IsValid(id, option) then
			valid[id] = option
		end
	end
	remote:FireClient(player, valid)
end

local function save(player: Player)
	local values = changed[player]
	changed[player] = nil
	if values == nil or next(values) == nil then
		return
	end
	local userId = player.UserId
	local key = keyOf(player)
	saving += 1
	attempt("save", function(store)
		return store:UpdateAsync(key, function(old: any)
			local data = if typeof(old) == "table" then old else {}
			for id, option in values do
				data[id] = option
			end
			return data, { userId }
		end)
	end)
	saving -= 1
end

local function change(player: Player, id: unknown, option: unknown)
	local values = changed[player]
	if values and SettingsConfig.IsValid(id, option) then
		values[id :: string] = option :: string
	end
end

function PlayerSettings.Start()
	remote = Remotes.Create("Settings")
	remote.OnServerEvent:Connect(change)
	Players.PlayerRemoving:Connect(save)
	Players.PlayerAdded:Connect(load)
	for _, player in Players:GetPlayers() do
		task.spawn(load, player)
	end
	game:BindToClose(function()
		for _, player in Players:GetPlayers() do
			task.spawn(save, player)
		end
		while saving > 0 do
			task.wait()
		end
	end)
end

return PlayerSettings
