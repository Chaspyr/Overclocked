--!strict
-- Match length and phase times, in rounds and seconds.

return table.freeze({
	TeamSize = 5,
	-- Players each team needs before a match starts. This is 1 for testing in DEV and becomes 5 for release.
	MinPerTeam = 1,

	RoundsToWin = 7,
	RoundsPerHalf = 6,
	WinBy = 2,

	StartCountdown = 20, -- also the time to choose an agent
	BuyTime = 30,
	FirstBuyTime = 45, -- first round of each half
	RoundTime = 100,
	RoundEndTime = 5,
	MatchEndTime = 10,
	WarmupRespawnTime = 2,

	AssistDamage = 40, -- to someone whom a teammate then eliminates in the same round

	PlantTime = 4,
	BombTime = 45,
	DefuseTime = 7, -- progress is saved at the halfway point
	OrbTime = 3, -- progress is lost when the player lets go
	-- Distances in studs, from the center of the character.
	DefuseReach = 6,
	OrbReach = 5,
	PickupReach = 5,
	DropDistance = 6, -- how far in front of the player a weapon lands when dropped by choice
	BlastRadius = 40, -- everyone within it is eliminated
})

