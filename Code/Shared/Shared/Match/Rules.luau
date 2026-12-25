--!strict
-- The rules of a match as pure functions: no instances and no clock.

local EconomyConfig = require(script.Parent.Parent.Config.EconomyConfig)
local MatchConfig = require(script.Parent.Parent.Config.MatchConfig)

export type TeamName = "Alpha" | "Bravo"
export type Side = "Attack" | "Defense"
export type Reason = "Eliminated" | "Time" | "Detonated" | "Defused" | "Left"

-- TimeUp is the end of the round clock before a plant, and the end of the bomb timer after one.
export type RoundFacts = {
	AttackersAlive: number,
	DefendersAlive: number,
	TimeUp: boolean,
	Planted: boolean,
	Defused: boolean,
}

local Rules = {}

Rules.TeamNames = { "Alpha", "Bravo" } :: { TeamName }

function Rules.Other(team: TeamName): TeamName
	return if team == "Alpha" then "Bravo" else "Alpha"
end

function Rules.IsOvertime(round: number): boolean
	return round > 2 * MatchConfig.RoundsPerHalf
end

function Rules.IsFirstOfHalf(round: number): boolean
	return round == 1 or round == MatchConfig.RoundsPerHalf + 1
end

-- Alpha attacks in the first half and Bravo in the second. In overtime they swap every round.
function Rules.Attacker(round: number): TeamName
	if Rules.IsOvertime(round) then
		return if (round - 2 * MatchConfig.RoundsPerHalf) % 2 == 1 then "Alpha" else "Bravo"
	end
	return if round <= MatchConfig.RoundsPerHalf then "Alpha" else "Bravo"
end

function Rules.SideOf(team: TeamName, round: number): Side
	return if Rules.Attacker(round) == team then "Attack" else "Defense"
end

function Rules.BuyTime(round: number): number
	return if Rules.IsFirstOfHalf(round) then MatchConfig.FirstBuyTime else MatchConfig.BuyTime
end

-- Who has won the round, or nil while it is still going.
function Rules.RoundResult(facts: RoundFacts): (Side?, Reason?)
	if facts.Planted then
		-- The bomb decides now. Defenders must defuse it, even after eliminating every attacker.
		if facts.Defused then
			return "Defense", "Defused"
		elseif facts.TimeUp then
			return "Attack", "Detonated"
		elseif facts.DefendersAlive == 0 then
			return "Attack", "Eliminated"
		end
	elseif facts.AttackersAlive == 0 then
		return "Defense", "Eliminated" -- also when both teams are out
	elseif facts.DefendersAlive == 0 then
		return "Attack", "Eliminated"
	elseif facts.TimeUp then
		return "Defense", "Time"
	end
	return nil, nil
end

-- Who has won the match, or nil. A 7–6 lead only happens in overtime, so the win-by-two check covers that.
function Rules.MatchWinner(alphaScore: number, bravoScore: number): TeamName?
	local enough = math.max(alphaScore, bravoScore) >= MatchConfig.RoundsToWin
	if enough and math.abs(alphaScore - bravoScore) >= MatchConfig.WinBy then
		return if alphaScore > bravoScore then "Alpha" else "Bravo"
	end
	return nil
end

-- Credits for losing, by the number of losses in a row including this one.
function Rules.LossIncome(streak: number): number
	return EconomyConfig.RoundLoss[math.clamp(streak, 1, #EconomyConfig.RoundLoss)]
end

return Rules
