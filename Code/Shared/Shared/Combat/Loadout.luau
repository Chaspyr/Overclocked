--!strict
-- Which weapons a character carries. The server writes the attributes Primary and Sidearm (weapon ids, "" = none)
-- on the root, and the simulation writes WeaponSlot. Everyone always has a knife.
-- An ability can be in hand in front of the weapon. The simulation writes its slot to Readied on the Humanoid.

local Agents = require(script.Parent.Parent.Config.Agents)
local Weapons = require(script.Parent.Parent.Config.Weapons)

local SLOT_ATTRIBUTES = { "Primary", "Sidearm" }

local Loadout = {}

Loadout.Slots = { Primary = 1, Sidearm = 2, Knife = 3 }

function Loadout.InSlot(root: BasePart, slot: number): Weapons.Weapon?
	if slot == Loadout.Slots.Knife then
		return Weapons.Bayonet
	end
	return Weapons[root:GetAttribute(SLOT_ATTRIBUTES[slot]) or ""]
end

function Loadout.HeldSlot(root: BasePart): number
	return root:GetAttribute("WeaponSlot") or Loadout.Slots.Sidearm
end

-- The weapon in hand, or the one that comes back after the ability in hand.
function Loadout.Held(root: BasePart): Weapons.Weapon
	return Loadout.InSlot(root, Loadout.HeldSlot(root)) or Weapons.Bayonet
end

-- The ability in hand with its slot, or nil while a weapon is in hand.
function Loadout.Ability(root: BasePart): (Agents.Ability?, string?)
	local state = root.Parent and root.Parent:FindFirstChildOfClass("Humanoid")
	local slot = state and state:GetAttribute("Readied") or ""
	local agent = if state then Agents[state:GetAttribute("Agent") or ""] else nil
	if agent == nil or slot == "" then
		return nil, nil
	end
	return (agent :: any)[slot], slot
end

-- The name of the model in hand, which has an entry in WeaponModels.
function Loadout.InHand(root: BasePart): string
	local ability = Loadout.Ability(root)
	return if ability then ability.Id else Loadout.Held(root).Name
end

return Loadout
