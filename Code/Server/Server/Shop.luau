--!strict
-- What players carry: equips new characters, keeps survivors' equipment, and handles buying and refunding.
-- Tells the client what it bought this round through the player attributes BoughtSidearm, BoughtPrimary and
-- BoughtShield.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local Loadout = require(Shared.Combat.Loadout)
local MatchState = require(Shared.Match.MatchState)
local ShopItems = require(Shared.Config.ShopItems)
local Weapons = require(Shared.Config.Weapons)
local Economy = require(script.Parent.Economy)
local Remotes = require(script.Parent.Remotes)

type Equipment = { Sidearm: string, Primary: string, Shield: number }
-- Before is what the player had in that category when the round started, to restore on a refund.
type Purchase = { Item: ShopItems.ShopItem, Before: string | number }

local MAX_HEALTH = 100
local CATEGORIES = { "Sidearm", "Primary", "Shield" }
local NOTHING: Equipment = { Sidearm = "Pistol", Primary = "", Shield = 0 }
local PRACTICE: Equipment = { Sidearm = "Pistol", Primary = "AK47", Shield = 50 }

local Shop = {}

local kept: { [Player]: Equipment } = {}
-- What each player last chose during warmup, where everything is free.
local practice: { [Player]: Equipment } = {}
local purchases: { [Player]: { [string]: Purchase } } = {}

local function livingRoot(player: Player): BasePart?
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	return if root and (root:GetAttribute("Health") or 0) > 0 then root else nil
end

-- Without `ammo`, a weapon comes with a full magazine.
local function setCategory(root: BasePart, category: string, value: string | number, ammo: number?)
	root:SetAttribute(category, value)
	if category == "Shield" then
		return
	end
	local slots = Loadout.Slots
	local slot = slots[category]
	local weapon = Weapons[value :: string]
	root:SetAttribute("Ammo" .. slot, ammo or (if weapon then weapon.Magazine else 0))

	-- A new primary is taken in hand at once. A new sidearm is not, if there is a primary to hold.
	local held = Loadout.HeldSlot(root)
	local wanted = held
	if category == "Primary" then
		wanted = if weapon then slots.Primary elseif held == slots.Primary then slots.Sidearm else held
	elseif held ~= slots.Primary then
		wanted = slots.Sidearm
	end
	if wanted ~= held or held == slot then
		root:SetAttribute("WeaponSlot", wanted)
		root:SetAttribute("EquipReadyAt", time() + Loadout.Held(root).EquipTime)
		root:SetAttribute("ReloadEndsAt", 0)
		root:SetAttribute("Spray", 0)
	end
end

local function clearPurchase(player: Player, category: string)
	if purchases[player] then
		purchases[player][category] = nil
	end
	player:SetAttribute("Bought" .. category, nil)
end

local function clearPurchases(player: Player)
	for _, category in CATEGORIES do
		clearPurchase(player, category)
	end
	purchases[player] = nil
end

-- False between the start of a round and the player's new spawn. Until then they still have last round's character,
-- whose equipment has already been carried over.
function Shop.IsEquipped(player: Player): boolean
	return MatchState.Phase() == "Warmup" or purchases[player] ~= nil
end

-- For weapons that change hands outside the shop. They can't be refunded afterwards.
function Shop.Give(player: Player, root: BasePart, category: "Primary" | "Sidearm", weapon: string, ammo: number)
	clearPurchase(player, category)
	setCategory(root, category, weapon, ammo)
end

function Shop.Remove(player: Player, root: BasePart, category: "Primary" | "Sidearm")
	clearPurchase(player, category)
	setCategory(root, category, NOTHING[category])
end

local function equip(character: Model, equipment: Equipment)
	local root = character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if root == nil then
		return
	end
	setCategory(root, "Sidearm", equipment.Sidearm)
	setCategory(root, "Primary", equipment.Primary)
	setCategory(root, "Shield", equipment.Shield)
	-- Last, because having health is what makes the character usable.
	root:SetAttribute("Health", MAX_HEALTH)
end

function Shop.IsHurt(root: BasePart): boolean
	return root:GetAttribute("Health") < MAX_HEALTH
end

-- Gives health to someone who is alive, never shield.
function Shop.Heal(root: BasePart, health: number)
	root:SetAttribute("Health", math.min(root:GetAttribute("Health") + health, MAX_HEALTH))
end

-- What an elimination gives during a Refresh: health, and a full magazine for the gun in hand.
function Shop.Refresh(root: BasePart, health: number)
	Shop.Heal(root, health)
	local weapon = Loadout.Held(root)
	if not weapon.Melee then
		root:SetAttribute("Ammo" .. Loadout.HeldSlot(root), weapon.Magazine)
		root:SetAttribute("ReloadEndsAt", 0)
	end
end

function Shop.EquipForWarmup(player: Player, character: Model)
	equip(character, practice[player] or PRACTICE)
end

function Shop.EquipForRound(player: Player, character: Model)
	-- Buying opens only now, or a purchase could still land on last round's character.
	purchases[player] = {}
	equip(character, kept[player] or NOTHING)
end

-- Call before everyone respawns. Survivors keep their weapons and remaining shield, unless `reset` is set.
function Shop.StartRound(survivors: { [Player]: true }, reset: boolean)
	table.clear(kept)
	for _, player in Players:GetPlayers() do
		clearPurchases(player)
		local root = livingRoot(player)
		if root and survivors[player] and not reset then
			kept[player] = {
				Sidearm = root:GetAttribute("Sidearm") or NOTHING.Sidearm,
				Primary = root:GetAttribute("Primary") or "",
				Shield = root:GetAttribute("Shield") or 0,
			}
		end
	end
end

local function findItem(id: unknown): ShopItems.ShopItem?
	for _, item in ShopItems do
		if item.Id == id then
			return item
		end
	end
	return nil
end

-- Buys the item, or refunds it if it was bought this round. Swapping within a category refunds the first item.
function Shop.Buy(player: Player, id: unknown)
	local item = findItem(id)
	local root = livingRoot(player)
	if item == nil or root == nil then
		return
	end
	local category = item.Category

	if MatchState.Phase() == "Warmup" then
		if root:GetAttribute(category) ~= item.Value then
			local equipment = table.clone(practice[player] or PRACTICE) :: any
			equipment[category] = item.Value
			practice[player] = equipment
			setCategory(root, category, item.Value)
		end
		return
	end

	local bought = purchases[player]
	if bought == nil or not MatchState.IsBuying(time()) then
		return
	end
	local current = bought[category]
	local refund = if current then current.Item.Price else 0
	local before = if current then current.Before else root:GetAttribute(category)

	if current and current.Item == item then
		bought[category] = nil
		player:SetAttribute("Bought" .. category, nil)
		setCategory(root, category, before)
		Economy.Add(player, refund)
		return
	end

	local worse = category == "Shield" and (before :: number) >= (item.Value :: number)
	if worse or before == item.Value or Economy.Get(player) + refund < item.Price then
		return
	end
	bought[category] = { Item = item, Before = before }
	player:SetAttribute("Bought" .. category, item.Id)
	setCategory(root, category, item.Value)
	Economy.Add(player, refund - item.Price)
end

function Shop.Start()
	Remotes.Create("Buy").OnServerEvent:Connect(Shop.Buy)
	Players.PlayerRemoving:Connect(function(player)
		kept[player] = nil
		practice[player] = nil
		purchases[player] = nil
	end)
end

return Shop
