--!strict
-- How weapon models are held and how their parts move, by weapon id. Every weapon needs an entry here, and so does
-- every ability that is taken in hand.
-- The models are in ReplicatedStorage.WeaponModels and AbilityModels. Each has a part Body, and the moving parts named
-- in Moves. The Body of an ability without an object is invisible.
-- Everything is measured from the grip of the weapon: -Z is forward, +Y is up.

-- What a part does when it is fully moved. It turns first, then slides.
export type Move = {
	Slide: Vector3?,
	Turn: number?, -- in radians, around `Axis` through `Around`
	Axis: Vector3?,
	Around: Vector3?,
}
export type WeaponModel = {
	Action: "Automatic" | "PumpAction" | "BoltAction" | "Knife" | "Ability", -- which movements WeaponMotion plays
	Moves: { [string]: Move },
	Muzzle: Vector3?,
	Kick: number, -- how hard it jumps back when firing
	Stance: number, -- how far the upper body turns, in radians. The hitboxes turn along
	-- Where each hand holds. At identity, the hand hangs down with its thumb forward.
	RightHold: CFrame?, -- nil leaves the right arm free
	LeftHold: CFrame?, -- nil leaves the left arm free
	LeftPart: string?, -- the part the left hand holds and moves along with, such as a pump
	ReloadHold: CFrame?, -- the left hand while it reloads
	ReloadPart: string?, -- the part that hand holds and moves along with
	ReloadLift: number?, -- how far the weapon comes up in first person while reloading, to keep that hand in view
	BoltHold: CFrame?, -- the right hand while it works the bolt by hand
	-- Place in front of our own camera. A gun points at the crosshair and sits about twice as far to the right of it as
	-- below it, with its muzzle on the same spot for every gun. The end of the stock stays out of view.
	View: CFrame,
	Carry: CFrame, -- place in front of the shoulders of a character
	AimDown: Vector3?, -- how far it moves when aiming down, if the usual distance in HeldWeapons isn't enough
	Swing: CFrame?, -- how far a knife moves in a cut and an ability when it is used, on top of View
	CarrySwing: CFrame?, -- the same on top of Carry. Shorter, or the arm of the character can't reach
}

-- The guns have the same grip, so the right hand holds them in the same way, a little higher on a pistol.
local GRIP = CFrame.new(0, -0.14, 0.04) * CFrame.Angles(math.rad(80), 0, 0)
local PISTOL_GRIP = CFrame.new(0, 0.06, 0) * GRIP
-- The left hand below the front of a gun, or around a magazine. The palm is about 0.1 below this point, so a LeftHold
-- lies that much above the underside of the gun. Otherwise the gun floats above the hand.
local BELOW = CFrame.Angles(0, math.rad(35), 0) * CFrame.Angles(0, 0, math.rad(75))
-- The left hand around the right one, on a pistol.
local AROUND_HAND = CFrame.new(-0.06, -0.14, -0.06) * CFrame.Angles(0, math.rad(28), 0) * CFrame.Angles(math.rad(78), 0, 0)
-- The right hand around the middle of a canister that stands upright.
local AROUND_CANISTER = CFrame.new(0.17, 0, 0.06) * CFrame.Angles(math.rad(80), 0, 0)
-- The upper body turns away from the left hand, so that hand can reach the front of a weapon.
local RIFLE_STANCE = math.rad(-60)
local PISTOL_STANCE = math.rad(-8)

local WeaponModels: { [string]: WeaponModel } = {
	Bayonet = {
		Action = "Knife",
		Moves = {},
		Kick = 0,
		Stance = 0,
		-- Calculated by the Blender session, so the hands of both agents close around the handle.
		RightHold = CFrame.new(-0.01, -0.015, 0)
			* CFrame.Angles(0, math.rad(7), 0)
			* CFrame.Angles(0, 0, math.rad(20))
			* CFrame.Angles(math.rad(11), 0, 0),
		-- Low and to the side, so the long blade stays away from the crosshair, also during a cut.
		View = CFrame.new(1.05, -0.92, -1.65) * CFrame.Angles(0, math.rad(17), 0) * CFrame.Angles(math.rad(24), 0, 0),
		Carry = CFrame.new(0.65, -0.65, -0.85) * CFrame.Angles(math.rad(35), 0, 0),
		Swing = CFrame.new(-0.95, 0.22, -0.35) * CFrame.Angles(0, math.rad(60), 0) * CFrame.Angles(math.rad(-22), 0, 0),
		CarrySwing = CFrame.new(-0.45, 0, -0.15) * CFrame.Angles(0, math.rad(55), 0) * CFrame.Angles(math.rad(-35), 0, 0),
	},
	Pistol = {
		Action = "Automatic",
		Moves = {
			Magazine = { Slide = Vector3.new(0, -0.5, 0.09) },
			Bolt = { Slide = Vector3.new(0, 0, 0.22) },
		},
		Muzzle = Vector3.new(0, 0.336, -0.8),
		Kick = 1,
		Stance = PISTOL_STANCE,
		RightHold = PISTOL_GRIP,
		LeftHold = AROUND_HAND,
		ReloadHold = CFrame.new(0, -0.35, 0.12) * BELOW,
		ReloadLift = 0.3,
		ReloadPart = "Magazine",
		View = CFrame.new(0.55, -0.62, -1.6),
		Carry = CFrame.new(0.12, -0.24, -1),
	},
	["Desert Eagle"] = {
		Action = "Automatic",
		Moves = {
			Magazine = { Slide = Vector3.new(0, -0.5, 0.09) },
			Bolt = { Slide = Vector3.new(0, 0, 0.22) },
			Hammer = { Turn = math.rad(-50), Axis = Vector3.xAxis, Around = Vector3.new(0, 0.29, 0.14) },
		},
		Muzzle = Vector3.new(0, 0.393, -1.142),
		Kick = 1.8,
		Stance = PISTOL_STANCE,
		RightHold = PISTOL_GRIP,
		LeftHold = AROUND_HAND,
		ReloadHold = CFrame.new(0, -0.35, 0.12) * BELOW,
		ReloadLift = 0.3,
		ReloadPart = "Magazine",
		View = CFrame.new(0.55, -0.68, -1.6),
		Carry = CFrame.new(0.12, -0.24, -1),
	},
	MP5 = {
		Action = "Automatic",
		Moves = {
			Magazine = { Slide = Vector3.new(0, -0.35, 0) },
			Bolt = { Slide = Vector3.new(0, 0, 0.24) },
		},
		Muzzle = Vector3.new(0, 0.283, -1.533),
		Kick = 0.7,
		Stance = RIFLE_STANCE,
		RightHold = GRIP,
		LeftHold = CFrame.new(0, 0.155, -1) * BELOW,
		ReloadHold = CFrame.new(0, -0.37, -0.71) * BELOW,
		ReloadPart = "Magazine",
		View = CFrame.new(0.72, -0.65, -1.4),
		Carry = CFrame.new(0.1, -0.32, -0.8),
	},
	Shotgun = {
		Action = "PumpAction",
		Moves = {
			Pump = { Slide = Vector3.new(0, 0, 0.26) },
			Bolt = { Slide = Vector3.new(0, 0, 0.26) },
		},
		Muzzle = Vector3.new(0, -0.012, -2.229),
		Kick = 2.2,
		Stance = RIFLE_STANCE,
		RightHold = GRIP,
		LeftHold = CFrame.new(0, -0.15, -1.12) * BELOW,
		LeftPart = "Pump",
		ReloadHold = CFrame.new(0, -0.3, -0.65) * BELOW,
		View = CFrame.new(0.72, -0.42, -1.2),
		Carry = CFrame.new(0.1, -0.2, -0.64),
		AimDown = Vector3.new(0, 0, -0.8), -- its stock sits lower than on the other guns
	},
	AK47 = {
		Action = "Automatic",
		Moves = {
			Magazine = { Slide = Vector3.new(0, -0.35, 0) },
			Bolt = { Slide = Vector3.new(0, 0, 0.28) },
		},
		Muzzle = Vector3.new(0, 0.25, -2.282),
		Kick = 1,
		Stance = RIFLE_STANCE,
		RightHold = GRIP,
		LeftHold = CFrame.new(0, 0.15, -1.26) * BELOW,
		ReloadHold = CFrame.new(0, -0.3, -0.85) * BELOW,
		ReloadPart = "Magazine",
		View = CFrame.new(0.72, -0.61, -1.1),
		Carry = CFrame.new(0.1, -0.32, -0.54),
	},
	M4 = {
		Action = "Automatic",
		Moves = {
			Magazine = { Slide = Vector3.new(0, -0.3, 0) },
			Bolt = { Slide = Vector3.new(0, 0, 0.2) },
			ChargingHandle = { Slide = Vector3.new(0, 0, 0.25) },
		},
		Muzzle = Vector3.new(0, 0.26, -2.2),
		Kick = 0.9,
		Stance = RIFLE_STANCE,
		RightHold = GRIP,
		LeftHold = CFrame.new(0, 0.22, -1.1) * BELOW,
		ReloadHold = CFrame.new(0, -0.32, -0.68) * BELOW,
		ReloadPart = "Magazine",
		View = CFrame.new(0.72, -0.62, -1.15),
		Carry = CFrame.new(0.15, -0.32, -0.7),
	},
	LMG = {
		Action = "Automatic",
		Moves = {
			Magazine = { Slide = Vector3.new(-0.1, -0.35, 0) },
			Bolt = { Slide = Vector3.new(0, 0, 0.3) },
		},
		Muzzle = Vector3.new(0, 0.255, -2.446),
		Kick = 1.2,
		Stance = RIFLE_STANCE,
		RightHold = GRIP,
		LeftHold = CFrame.new(0, 0.13, -1.02) * BELOW,
		ReloadHold = CFrame.new(0, -0.4, -0.74) * BELOW,
		ReloadPart = "Magazine",
		View = CFrame.new(0.76, -0.66, -1.2),
		Carry = CFrame.new(0.1, -0.32, -0.77),
	},
	Sniper = {
		Action = "BoltAction",
		Moves = {
			Magazine = { Slide = Vector3.new(0, -0.25, 0) },
			Bolt = {
				Turn = math.rad(50),
				Axis = Vector3.zAxis,
				Around = Vector3.new(0, 0.27, 0),
				Slide = Vector3.new(0, 0, 0.22),
			},
		},
		Muzzle = Vector3.new(0, 0.265, -2.476),
		Kick = 2.2,
		Stance = RIFLE_STANCE,
		RightHold = GRIP,
		LeftHold = CFrame.new(0, 0.11, -1.06) * BELOW,
		ReloadHold = CFrame.new(0, -0.2, -0.68) * BELOW,
		ReloadPart = "Magazine",
		BoltHold = CFrame.new(0.39, 0.13, 0.07) * CFrame.Angles(math.rad(60), 0, 0),
		View = CFrame.new(0.74, -0.76, -1.15),
		Carry = CFrame.new(0.15, -0.32, -0.73),
	},

	Strobe = {
		Action = "Ability",
		Moves = {},
		Kick = 0,
		Stance = 0,
		RightHold = AROUND_CANISTER,
		View = CFrame.new(0.95, -0.75, -1.75) * CFrame.Angles(math.rad(12), 0, math.rad(-10)),
		Carry = CFrame.new(0.65, -0.35, -0.95),
		Swing = CFrame.new(-0.3, 0.45, -0.7) * CFrame.Angles(math.rad(-45), 0, 0),
		CarrySwing = CFrame.new(-0.1, 0.4, -0.25) * CFrame.Angles(math.rad(-40), 0, 0),
	},
	Vapor = {
		Action = "Ability",
		Moves = {},
		Kick = 0,
		Stance = 0,
		-- Measured by the Blender session, so the fingers of Haze close around the canister.
		RightHold = CFrame.new(0.281, 0.055, -0.063)
			* CFrame.Angles(0, math.rad(-22.5), 0)
			* CFrame.Angles(0, 0, math.rad(12))
			* CFrame.Angles(math.rad(81), 0, 0),
		View = CFrame.new(0.98, -0.84, -1.85) * CFrame.Angles(0, math.rad(8), 0),
		Carry = CFrame.new(0.65, -0.35, -0.95),
		Swing = CFrame.new(-0.1, 0.2, -0.5) * CFrame.Angles(math.rad(-25), 0, 0),
		CarrySwing = CFrame.new(0, 0.2, -0.25) * CFrame.Angles(math.rad(-25), 0, 0),
	},
	-- The left arm points the nozzle on Haze's wrist.
	Coolant = {
		Action = "Ability",
		Moves = {},
		Kick = 0,
		Stance = 0,
		LeftHold = CFrame.Angles(math.rad(95), 0, 0),
		View = CFrame.new(-0.7, -0.75, -2) * CFrame.Angles(0, math.rad(-8), 0),
		Carry = CFrame.new(-0.55, -0.25, -1.25),
		Swing = CFrame.new(0.05, 0.15, -0.3) * CFrame.Angles(math.rad(10), 0, 0),
		CarrySwing = CFrame.new(0, 0.1, -0.15) * CFrame.Angles(math.rad(10), 0, 0),
	},
	-- A small void wall above the open right hand.
	Blackout = {
		Action = "Ability",
		Moves = {},
		Kick = 0,
		Stance = 0,
		RightHold = CFrame.new(0, -0.42, 0.05) * CFrame.Angles(0, 0, math.rad(-80)) * CFrame.Angles(math.rad(90), 0, 0),
		View = CFrame.new(0.95, -0.55, -1.9),
		Carry = CFrame.new(0.6, 0, -1),
		Swing = CFrame.new(0, 0.3, -0.3),
		CarrySwing = CFrame.new(0, 0.25, -0.15),
	},
}

return WeaponModels
