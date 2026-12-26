--!strict
-- How each ability behaves, in studs and seconds. All values are first guesses to tune in playtests.

return table.freeze({
	DefaultAgent = "Surge",
	-- In the menu. Someone who hasn't chosen gets the first one that is free in their team, so the first four have
	-- different roles.
	AgentOrder = { "Surge", "Haze", "Ping", "Patch", "Loop", "Banner", "Byte", "Branch" },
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

	-- Sticks to the first surface it touches, and scans once after the delay.
	Pulse = {
		ThrowSpeed = 75,
		ThrowLift = 12,
		Gravity = 90,
		Radius = 0.45,
		MaxFlight = 2.5,
		StickDelay = 0.8,
		Range = 50,
		MarkTime = 2,
	},
	-- Goes off this long after it lands on a floor.
	Jolt = {
		ThrowSpeed = 75,
		ThrowLift = 12,
		Gravity = 90,
		Bounce = 0.3,
		Radius = 0.45,
		MaxFlight = 2.5,
		LandDelay = 0.4,
		Range = 12,
		Time = 1.5,
		SpeedFactor = 0.5,
	},
	-- Height: how far above and below the floor of Ping it still touches someone.
	PacketLoss = { Width = 30, Length = 120, Height = 20, Speed = 40, Time = 8 },

	-- Range: how far away the wall may be. Enemies see the wire from SeenFrom.
	Tripwire = { Range = 16, Length = 16, Height = 1, SlowTime = 1.5, SpeedFactor = 0.6, MarkTime = 2, SeenFrom = 20 },
	Barrier = { Range = 14, Width = 6, Height = 8, Thickness = 0.8, UnfoldTime = 1, Health = 500 },
	Firewall = { Range = 40, Width = 24, Height = 12, Thickness = 0.2, Time = 10 },

	-- Time: how long the way back stays open. ReturnDelay: from the key until Loop is back. NoShooting: after that.
	Undo = { Time = 8, ReturnDelay = 0.3, NoShooting = 0.5 },
	-- The area gets wider away from Loop. Height: how far above and below him it still reaches. Speed: of players, which
	-- moves them about 12 studs in PushTime.
	Kick = { Length = 15, NearWidth = 4, FarWidth = 20, Height = 6, Speed = 42, PushTime = 0.3, ThrownSpeed = 55, ThrownLift = 12 },
	Refresh = { Time = 12, Health = 50 },

	-- Cross: the size of the cross that closes the sign.
	PopUp = { Range = 80, Width = 14, Height = 10, Thickness = 0.3, Time = 18, Cross = 1.8 },
	-- Height: how far above and below the ground it still silences.
	Mute = { Range = 60, Radius = 12, Height = 12, Delay = 0.3, Time = 10 },
	Incognito = { Range = 60, Radius = 20, Time = 15 },

	-- Range: how far it drives. Sense: how close an enemy has to be. Linger: how long it stays where its way ends, or
	-- after it found someone.
	Mouse = { Range = 70, Speed = 20, Sense = 8, MarkTime = 2, Linger = 1 },
	-- Angle: between two mice, in degrees. ChaseTime: how long a mouse tries to reach the enemy it found.
	Multitask = {
		Range = 80,
		Speed = 20,
		Sense = 8,
		MarkTime = 2,
		Linger = 1,
		Mice = 5,
		Angle = 12,
		ChaseTime = 2.5,
		HoldTime = 3,
		SpeedFactor = 0.6,
	},
	-- Plays for Time, this long after it lands on a floor.
	Playback = {
		ThrowSpeed = 75,
		ThrowLift = 12,
		Gravity = 90,
		Bounce = 0.3,
		Radius = 0.45,
		MaxFlight = 2.5,
		LandDelay = 0.5,
		Time = 6,
	},

	-- PerSecond and Total are health. Total is for the whole team together.
	Recovery = { Range = 14, Radius = 8, Health = 100, PerSecond = 10, Total = 60, Time = 12 },
	-- Enemies see the cables from SeenFrom.
	Tangle = { Range = 20, Radius = 5, HoldTime = 2, SeenFrom = 15 },
	SafeMode = { Radius = 25, Shield = 50, Time = 10 },
})
