--!strict
-- Everything the buy menu sells, in display order.
-- Category is the root attribute the item sets, and Value is what it sets it to. A player has one item per category.

export type Category = "Sidearm" | "Primary" | "Shield"
export type ShopItem = {
	Id: string,
	Name: string,
	Detail: string,
	Category: Category,
	Value: string | number,
	Price: number,
}

local ShopItems: { ShopItem } = {
	{ Id = "Desert Eagle", Name = "Desert Eagle", Detail = "Heavy pistol", Category = "Sidearm", Value = "Desert Eagle", Price = 800 },
	{ Id = "Shotgun", Name = "Shotgun", Detail = "Pump action, close range", Category = "Primary", Value = "Shotgun", Price = 1200 },
	{ Id = "MP5", Name = "MP5", Detail = "SMG", Category = "Primary", Value = "MP5", Price = 1600 },
	{ Id = "AK47", Name = "AK47", Detail = "Precise rifle", Category = "Primary", Value = "AK47", Price = 2900 },
	{ Id = "M4", Name = "M4", Detail = "Silenced rifle", Category = "Primary", Value = "M4", Price = 2900 },
	{ Id = "LMG", Name = "LMG", Detail = "Machine gun, 75 rounds", Category = "Primary", Value = "LMG", Price = 3200 },
	{ Id = "Sniper", Name = "Sniper", Detail = "Bolt action, scope", Category = "Primary", Value = "Sniper", Price = 4700 },
	{ Id = "LightShield", Name = "Light shield", Detail = "25 shield", Category = "Shield", Value = 25, Price = 400 },
	{ Id = "HeavyShield", Name = "Heavy shield", Detail = "50 shield", Category = "Shield", Value = 50, Price = 1000 },
}

return ShopItems
