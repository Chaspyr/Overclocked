--!strict
-- The agents by id, and what each ability costs. How the abilities behave is in AbilityConfig.
-- Each agent has a signature (free every round), a basic (bought) and an Overclock (charged with points).
-- Aim is for abilities that end up somewhere on the map. The player takes them in hand first and sees a projection of
-- where they go, see AbilityAim and the client's AbilityPreview. Without Aim, the key uses the ability at once.

export type Aim = "Throw" | "Place"

export type Signature = {
	Id: string,
	Name: string,
	Detail: string,
	Aim: Aim?,
	Charges: number,
	RegainEliminations: number?, -- eliminations that earn a used charge back
}
export type Basic = { Id: string, Name: string, Detail: string, Aim: Aim?, Charges: number, Price: number }
export type Overclock = { Id: string, Name: string, Detail: string, Aim: Aim?, Points: number }
export type Ability = Signature | Basic | Overclock
export type Agent = { Name: string, Role: string, Signature: Signature, Basic: Basic, Overclock: Overclock }

local Agents: { [string]: Agent } = {
	Surge = {
		Name = "Surge",
		Role = "Duelist",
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
}

return Agents
