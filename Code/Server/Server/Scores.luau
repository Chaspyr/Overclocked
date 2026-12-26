--!strict
-- Counts eliminations, deaths and assists, and tells every client about each elimination for the feed.
-- They are the attributes Eliminations, Deaths and Assists on the Player. Nothing counts during warmup.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local MatchConfig = require(Shared.Config.MatchConfig)
local MatchState = require(Shared.Match.MatchState)
local Remotes = require(script.Parent.Remotes)

local COUNTS = { "Eliminations", "Deaths", "Assists" }

local Scores = {}

local eliminated: RemoteEvent
-- Damage each player took from others since they spawned, by who did it.
local taken: { [Player]: { [Player]: number } } = {}
-- Players who are out while nobody has said why yet, and since when.
local unexplained: { [Player]: number } = {}
local explained: { [Player]: true } = {}

local function count(player: Player, name: string)
	if MatchState.Phase() ~= "Warmup" then
		player:SetAttribute(name, (player:GetAttribute(name) or 0) + 1)
	end
end

local function report(victim: Player, attacker: Player?, cause: string, head: boolean)
	local assists = {}
	for other, damage in taken[victim] or {} do
		if other ~= attacker and other.Parent and damage >= MatchConfig.AssistDamage then
			table.insert(assists, other)
			count(other, "Assists")
		end
	end
	taken[victim] = nil
	count(victim, "Deaths")
	if attacker then
		count(attacker, "Eliminations")
	end
	eliminated:FireAllClients(victim, attacker, cause, head, assists)
end

function Scores.Damaged(attacker: Player, victim: Player, amount: number)
	local from = taken[victim] or {}
	taken[victim] = from
	from[attacker] = (from[attacker] or 0) + amount
end

function Scores.Eliminated(attacker: Player, victim: Player, weapon: string, head: boolean)
	explained[victim] = true
	report(victim, attacker, weapon, head)
end

-- Someone is no longer in the round. If a player did it, that can be reported later in the same step.
function Scores.Out(player: Player)
	unexplained[player] = time()
end

-- Call every step. Reports those who were not eliminated by a player.
function Scores.Update()
	for player, since in unexplained do
		if time() > since then
			unexplained[player] = nil
			if not explained[player] and player.Parent then
				local state = MatchState.Get()
				local bomb = state ~= nil and state:GetAttribute("BombState") == "Detonated"
				report(player, nil, if bomb then "Bomb" else "", false)
			end
		end
	end
end

function Scores.StartRound()
	table.clear(taken)
	table.clear(unexplained)
	table.clear(explained)
end

function Scores.Reset()
	Scores.StartRound()
	for _, player in Players:GetPlayers() do
		for _, name in COUNTS do
			player:SetAttribute(name, 0)
		end
	end
end

function Scores.Start()
	eliminated = Remotes.Create("Eliminated")
	Players.PlayerRemoving:Connect(function(player)
		taken[player] = nil
		unexplained[player] = nil
		explained[player] = nil
	end)
end

return Scores
