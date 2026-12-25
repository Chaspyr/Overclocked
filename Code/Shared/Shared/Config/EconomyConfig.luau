--!strict
-- Credits earned during a match.

return table.freeze({
	HalfStart = 800,
	OvertimeRound = 5000,
	Max = 9000,

	RoundWin = 3000,
	-- By number of losses in a row. The last value repeats.
	RoundLoss = { 1900, 2400, 2900 },
	Elimination = 200,
	Plant = 300, -- to each attacker
})
