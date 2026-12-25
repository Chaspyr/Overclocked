--!strict
-- How each ability behaves, in studs and seconds. All values are first guesses to tune in playtests.

return table.freeze({
	DefaultAgent = "Surge",
	UseDelay = 0.4, -- between two abilities of the same player
	DrawTime = 0.2, -- to take an ability in hand, before it can be confirmed
	WarmupRefill = 3, -- during warmup, charges come back this long after the last use

	Dash = { Speed = 80, Time = 0.22 },
	Strobe = {
		ThrowSpeed = 75,
		ThrowLift = 12,
		Gravity = 90,
		Bounce = 0.4,
		Radius = 0.45, -- how close its center comes to a wall
		Fuse = 1.1,
		Range = 100,
		-- Angle between the player's view and the flash, in degrees.
		FullAngle = 60,
		PartialAngle = 90,
		FullTime = 2.2,
		PartialTime = 0.9,
	},
	Redline = { Time = 10, PerElimination = 3, SpeedFactor = 1.2, ReloadFactor = 0.6 },

	Vapor = { Range = 100, Radius = 10, Time = 15 },
	-- The delay lets every client know about the field before it starts slowing anyone.
	Coolant = { Range = 60, Radius = 12, Delay = 0.5, Time = 8, SpeedFactor = 0.5 },
	Blackout = { Start = 8, Length = 120, Height = 40, Thickness = 4, Time = 20 },
})
