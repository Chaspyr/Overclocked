--!strict
-- The agents by id, and what each ability costs. How the abilities behave is in AbilityConfig.
-- Colors are those of the squares and sparks an eliminated agent breaks up into, taken from their clothes and hair.
-- Spark is darker than the accent, because the glow makes it lighter.
-- Glow is the color of the body during an ability that makes it glow. Without it that is the accent.
-- Each agent has a signature (free every round), a basic (bought) and an Overclock (charged with points).
-- Aim is for abilities that end up somewhere on the map. The player takes them in hand first and sees a projection of
-- where they go, see AbilityAim and the client's AbilityPreview. Without Aim, the key uses the ability at once.
-- Verb is what the fire button does with an ability in hand, if that isn't the word of its Aim.

export type Aim = "Throw" | "Place"

export type Signature = {
	Id: string,
	Name: string,
	Detail: string,
	Aim: Aim?,
	Verb: string?,
	Charges: number,
	RegainEliminations: number?, -- eliminations that earn a used charge back
	RegainTime: number?, -- seconds after which a used charge comes back
}
export type Basic = {
	Id: string,
	Name: string,
	Detail: string,
	Aim: Aim?,
	Verb: string?,
	Charges: number,
	Price: number,
}
export type Overclock = { Id: string, Name: string, Detail: string, Aim: Aim?, Verb: string?, Points: number }
export type Ability = Signature | Basic | Overclock
export type Colors = { Head: Color3, Top: Color3, Legs: Color3, Accent: Color3, Spark: Color3, Glow: Color3? }
export type Agent = {
	Name: string,
	Role: string,
	Colors: Colors,
	Signature: Signature,
	Basic: Basic,
	Overclock: Overclock,
}

local Agents: { [string]: Agent } = {
	Surge = {
		Name = "Surge",
		Role = "Duelist",
		Colors = {
			Head = Color3.fromHex("2B2422"),
			Top = Color3.fromHex("262B40"),
			Legs = Color3.fromHex("3B4152"),
			Accent = Color3.fromHex("FFC21F"),
			Spark = Color3.fromHex("D9AE55"),
		},
		Signature = {
			Id = "Dash",
			Name = "Dash",
			Detail = "Burst in the direction you are moving. Two eliminations earn it back.",
			Charges = 1,
			RegainEliminations = 2,
		},
		Basic = {
			Id = "Strobe",
			Name = "Strobe",
			Detail = "Throw a flash that blinds anyone looking at it, teammates too.",
			Aim = "Throw",
			Charges = 2,
			Price = 200,
		},
		Overclock = {
			Id = "Redline",
			Name = "Redline",
			Detail = "Move and reload faster for 10 seconds. Each elimination adds 3 seconds.",
			Points = 6,
		},
	},
	Haze = {
		Name = "Haze",
		Role = "Controller",
		Colors = {
			Head = Color3.fromHex("D0A552"),
			Top = Color3.fromHex("2B5A4E"),
			Legs = Color3.fromHex("5B3A5E"),
			Accent = Color3.fromHex("7B5CF0"),
			Spark = Color3.fromHex("5A3FD0"),
		},
		Signature = {
			Id = "Vapor",
			Name = "Vapor",
			Detail = "Place a smoke sphere where you aim. It lasts 15 seconds.",
			Aim = "Place",
			Charges = 2,
		},
		Basic = {
			Id = "Coolant",
			Name = "Coolant",
			Detail = "Cover the ground where you aim. It slows everyone in it, teammates too.",
			Aim = "Place",
			Charges = 2,
			Price = 200,
		},
		Overclock = {
			Id = "Blackout",
			Name = "Blackout",
			Detail = "Raise a long void wall in the direction you aim.",
			Aim = "Place",
			Points = 7,
		},
	},
	Ping = {
		Name = "Ping",
		Role = "Initiator",
		Colors = {
			Head = Color3.fromHex("2B2422"),
			Top = Color3.fromHex("87432A"),
			Legs = Color3.fromHex("2F5568"),
			Accent = Color3.fromHex("5FE3C0"),
			Spark = Color3.fromHex("3DB797"),
		},
		Signature = {
			Id = "Pulse",
			Name = "Pulse",
			Detail = "Throw a scanner that shows your team where enemies near it stood. Back after 40 seconds.",
			Aim = "Throw",
			Charges = 1,
			RegainTime = 40,
		},
		Basic = {
			Id = "Jolt",
			Name = "Jolt",
			Detail = "Throw a charge that slows everyone close to it and makes their shots inaccurate, teammates too.",
			Aim = "Throw",
			Charges = 2,
			Price = 200,
		},
		Overclock = {
			Id = "PacketLoss",
			Name = "Packet Loss",
			Detail = "Send a wide wave through walls. Enemies it touches can't use abilities for 8 seconds.",
			Aim = "Place",
			Points = 7,
		},
	},
	Patch = {
		Name = "Patch",
		Role = "Sentinel",
		Colors = {
			Head = Color3.fromHex("3B4152"),
			Top = Color3.fromHex("36547C"),
			Legs = Color3.fromHex("5E4334"),
			Accent = Color3.fromHex("E0568F"),
			Spark = Color3.fromHex("B93F72"),
		},
		Signature = {
			Id = "Tripwire",
			Name = "Tripwire",
			Detail = "Stretch a wire between two walls. It slows the first enemy who crosses it and marks the spot.",
			Aim = "Place",
			Charges = 2,
		},
		Basic = {
			Id = "Barrier",
			Name = "Barrier",
			Detail = "Unfold a wall that stops everyone and everything, until it is shot down.",
			Aim = "Place",
			Charges = 2,
			Price = 200,
		},
		Overclock = {
			Id = "Firewall",
			Name = "Firewall",
			Detail = "Raise a see-through screen that stops bullets but not players, for 10 seconds.",
			Aim = "Place",
			Points = 7,
		},
	},
	Loop = {
		Name = "Loop",
		Role = "Duelist",
		Colors = {
			Head = Color3.fromHex("B9582B"),
			Top = Color3.fromHex("4E5A2E"),
			Legs = Color3.fromHex("3B4152"),
			Accent = Color3.fromHex("3D8D9B"),
			Spark = Color3.fromHex("2D6E7A"),
			Glow = Color3.fromHex("7DF0FF"),
		},
		Signature = {
			Id = "Undo",
			Name = "Undo",
			Detail = "Leave a tape. Press the key again within 8 seconds to go back to it. Two eliminations earn it back.",
			Aim = "Place",
			Charges = 1,
			RegainEliminations = 2,
		},
		Basic = {
			Id = "Kick",
			Name = "Kick",
			Detail = "Push everyone in front of you away with a blast of air, teammates too. It does no damage.",
			Aim = "Place",
			Verb = "Kick",
			Charges = 2,
			Price = 200,
		},
		Overclock = {
			Id = "Refresh",
			Name = "Refresh",
			Detail = "For 12 seconds, each elimination gives you 50 health and a full magazine.",
			Points = 6,
		},
	},
	Banner = {
		Name = "Banner",
		Role = "Controller",
		Colors = {
			Head = Color3.fromHex("4E3529"),
			Top = Color3.fromHex("765516"),
			Legs = Color3.fromHex("5E2438"),
			Accent = Color3.fromHex("CC70F2"),
			Spark = Color3.fromHex("A24FC8"),
		},
		Signature = {
			Id = "PopUp",
			Name = "Pop-up",
			Detail = "Put up a large sign that nobody can look through. Anyone can close it by shooting the cross.",
			Aim = "Place",
			Charges = 2,
		},
		Basic = {
			Id = "Mute",
			Name = "Mute",
			Detail = "Cover the ground with felt. Nobody can hear what happens on it, except the bomb.",
			Aim = "Place",
			Charges = 2,
			Price = 200,
		},
		Overclock = {
			Id = "Incognito",
			Name = "Incognito",
			Detail = "Put up a large dome that nobody can look into or out of, for 15 seconds.",
			Aim = "Place",
			Points = 7,
		},
	},
	Byte = {
		Name = "Byte",
		Role = "Initiator",
		Colors = {
			Head = Color3.fromHex("2B2422"),
			Top = Color3.fromHex("2E3566"),
			Legs = Color3.fromHex("5F5230"),
			Accent = Color3.fromHex("FDCBF8"),
			Spark = Color3.fromHex("C483BE"),
		},
		Signature = {
			Id = "Mouse",
			Name = "Mouse",
			Detail = "Send a wind-up mouse straight ahead. It shows your team where the first enemy it finds stood.",
			Aim = "Place",
			Verb = "Send",
			Charges = 2,
		},
		Basic = {
			Id = "Playback",
			Name = "Playback",
			Detail = "Throw a speaker that fakes shots of the gun you carry in hand, or footsteps with the Bayonet.",
			Aim = "Throw",
			Charges = 2,
			Price = 200,
		},
		Overclock = {
			Id = "Multitask",
			Name = "Multitask",
			Detail = "Send five mice at once. Each one holds on to an enemy, who moves slower for 3 seconds.",
			Aim = "Place",
			Verb = "Send",
			Points = 7,
		},
	},
	Branch = {
		Name = "Branch",
		Role = "Sentinel",
		Colors = {
			Head = Color3.fromHex("7A3157"),
			Top = Color3.fromHex("7A3157"),
			Legs = Color3.fromHex("5E4334"),
			Accent = Color3.fromHex("62B811"),
			Spark = Color3.fromHex("4A8F0C"),
		},
		Signature = {
			Id = "Recovery",
			Name = "Recovery",
			Detail = "Put down a plant that heals teammates near it, 60 health in total. Enemies can shoot it.",
			Aim = "Place",
			Charges = 1,
		},
		Basic = {
			Id = "Tangle",
			Name = "Tangle",
			Detail = "Spread cables on the ground. They hold the first enemy who steps on them for 2 seconds.",
			Aim = "Place",
			Charges = 2,
			Price = 200,
		},
		Overclock = {
			Id = "SafeMode",
			Name = "Safe Mode",
			Detail = "Give yourself and every teammate close to you 50 extra protection for 10 seconds.",
			Points = 8,
		},
	},
}

return Agents
