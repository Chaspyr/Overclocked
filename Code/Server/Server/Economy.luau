--!strict
-- Credits. Each player's balance is the attribute Credits on the Player, which only the server can change.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local EconomyConfig = require(Shared.Config.EconomyConfig)
local Rules = require(Shared.Match.Rules)

local Economy = {}

local lossStreaks: { [Rules.TeamName]: number } = { Alpha = 0, Bravo = 0 }

local function setAll(amount: number)
	for _, player in Players:GetPlayers() do
		player:SetAttribute("Credits", amount)
	end
end

function Economy.Get(player: Player): number
	return player:GetAttribute("Credits") or 0
end

function Economy.Add(player: Player, amount: number)
	player:SetAttribute("Credits", math.clamp(Economy.Get(player) + amount, 0, EconomyConfig.Max))
end

local function addToTeam(team: Rules.TeamName, amount: number)
	for _, player in Players:GetPlayers() do
		if player.Team and player.Team.Name == team then
			Economy.Add(player, amount)
		end
	end
end

-- For players who join during a match.
function Economy.Join(player: Player)
	if player:GetAttribute("Credits") == nil then
		player:SetAttribute("Credits", EconomyConfig.HalfStart)
	end
end

function Economy.StartRound(round: number)
	if Rules.IsOvertime(round) then
		setAll(EconomyConfig.OvertimeRound)
	elseif Rules.IsFirstOfHalf(round) then
		setAll(EconomyConfig.HalfStart)
		lossStreaks.Alpha = 0
		lossStreaks.Bravo = 0
	end
end

function Economy.PayRound(winner: Rules.TeamName)
	local loser = Rules.Other(winner)
	lossStreaks[winner] = 0
	lossStreaks[loser] += 1
	addToTeam(winner, EconomyConfig.RoundWin)
	addToTeam(loser, Rules.LossIncome(lossStreaks[loser]))
end

function Economy.PayElimination(player: Player)
	Economy.Add(player, EconomyConfig.Elimination)
end

function Economy.PayPlant(attackers: Rules.TeamName)
	addToTeam(attackers, EconomyConfig.Plant)
end

return Economy
