--!strict
-- Weapons on the ground: dropping the held one, picking one up, and dropping one on elimination.
-- The simulation only collects key presses here. The changes happen after the step and are not predicted.
-- The Pistol is free and everyone always has a sidearm, so it is never dropped.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage.Shared
local HoldUse = require(Shared.Simulation.HoldUse)
local Dropped = require(Shared.Combat.Dropped)
local Ground = require(Shared.Combat.Ground)
local Loadout = require(Shared.Combat.Loadout)
local MatchConfig = require(Shared.Config.MatchConfig)
local ShopItems = require(Shared.Config.ShopItems)
local Shop = require(script.Parent.Shop)

type Category = "Primary" | "Sidearm"
type Request = "Drop" | "Pickup"

local ACTIONS: { [string]: Request } = { DropAction = "Drop", PickupAction = "Pickup" }

local Drops = {}

-- On a controller, picking up shares its button with HoldUse, which goes first.
Drops.Actions = {
	{ Name = "DropAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.G, Enum.KeyCode.DPadLeft } },
	{ Name = "PickupAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.F, Enum.KeyCode.DPadDown } },
}

local folder = Instance.new("Folder")
folder.Name = Dropped.FolderName

-- Luau tables are safe here: the server never rolls back.
local wasHeld: { [Player]: { [string]: boolean } } = {}
local requests: { { Player: Player, Kind: Request } } = {}

local function livingRoot(player: Player): BasePart?
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	return if root and (root:GetAttribute("Health") or 0) > 0 then root else nil
end

local function categoryOf(weapon: string): Category?
	for _, item in ShopItems do
		if item.Value == weapon and item.Category ~= "Shield" then
			return item.Category :: Category
		end
	end
	return nil
end

-- Lays the weapon model on its side on the part.
local function addModel(weapon: string, part: BasePart)
	local model = ReplicatedStorage.WeaponModels[weapon]:Clone() :: Model
	local center, size = model:GetBoundingBox()
	local onSide = part.CFrame * CFrame.Angles(0, math.rad(90), 0) * CFrame.Angles(0, 0, math.rad(90))
	local floor = part.Position.Y - part.Size.Y / 2
	local place = CFrame.new(0, floor + size.X / 2 - part.Position.Y, 0) * onSide
	model:PivotTo(place * center:ToObjectSpace(model:GetPivot()))
	model.Parent = part
end

local function place(weapon: string, ammo: number, above: Vector3)
	local ground = Ground.Below(above)
	if ground == nil then
		return
	end
	local part = Instance.new("Part")
	part.Name = weapon
	part.Size = if categoryOf(weapon) == "Primary" then Vector3.new(3, 0.3, 0.6) else Vector3.new(1.2, 0.3, 0.6)
	part.Transparency = 1
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.Position = ground + Vector3.new(0, part.Size.Y / 2, 0)
	addModel(weapon, part)
	part:SetAttribute("Weapon", weapon)
	part:SetAttribute("Ammo", ammo)
	part.Parent = folder
end

-- Takes the weapon out of the player's hands. Returns nothing if there is no weapon to drop.
local function take(player: Player, root: BasePart, category: Category): (string?, number)
	local weapon = root:GetAttribute(category)
	if weapon == nil or categoryOf(weapon) ~= category then
		return nil, 0
	end
	local ammo = root:GetAttribute("Ammo" .. Loadout.Slots[category]) or 0
	Shop.Remove(player, root, category)
	return weapon, ammo
end

local function drop(player: Player, root: BasePart)
	local slot = Loadout.HeldSlot(root)
	if slot == Loadout.Slots.Knife then
		return
	end
	local weapon, ammo = take(player, root, if slot == Loadout.Slots.Primary then "Primary" else "Sidearm")
	if weapon then
		local look = root.CFrame.LookVector
		local forward = Vector3.new(look.X, 0, look.Z).Unit
		local ahead = Ground.Ahead(root.Position, forward, MatchConfig.DropDistance)
		-- There is no ground past the railings, so a weapon thrown at the water lands at the player's feet.
		place(weapon, ammo, if Ground.Below(ahead) then ahead else root.Position)
	end
end

local function pickUp(player: Player, root: BasePart)
	local part = Dropped.Nearest(root.Position)
	local category = part and categoryOf(part:GetAttribute("Weapon"))
	if part == nil or category == nil then
		return
	end
	part.Parent = nil
	local old, oldAmmo = take(player, root, category)
	if old then
		place(old, oldAmmo, root.Position)
	end
	Shop.Give(player, root, category, part:GetAttribute("Weapon"), part:GetAttribute("Ammo"))
	part:Destroy()
end

-- Leaves the best weapon of an eliminated player where they fell.
function Drops.DropOnElimination(player: Player)
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	if root == nil then
		return
	end
	local weapon, ammo = take(player, root, "Primary")
	if weapon == nil then
		weapon, ammo = take(player, root, "Sidearm")
	end
	if weapon then
		place(weapon, ammo, root.Position)
	end
end

function Drops.Reset()
	table.clear(requests)
	folder:ClearAllChildren()
end

function Drops.SimulatePlayer(player: Player, _humanoid: Humanoid, _root: BasePart, context: Instance, _dt: number)
	local before = wasHeld[player] or {}
	wasHeld[player] = before
	for name, kind in ACTIONS do
		local action = context:FindFirstChild(name) :: InputAction?
		local held = action ~= nil and action:GetState() == true
		if held and not before[name] then
			table.insert(requests, { Player = player, Kind = kind })
		end
		before[name] = held
	end
end

-- Call once after every step.
function Drops.Update()
	for _, request in requests do
		local root = livingRoot(request.Player)
		if root == nil or HoldUse.IsBusy(root) or not Shop.IsEquipped(request.Player) then
			continue
		elseif request.Kind == "Drop" then
			-- With an ability in hand, there is no weapon to drop.
			if Loadout.Ability(root) == nil then
				drop(request.Player, root)
			end
		else
			pickUp(request.Player, root)
		end
	end
	table.clear(requests)
end

function Drops.Start()
	folder.Parent = Workspace
	Players.PlayerRemoving:Connect(function(player)
		wasHeld[player] = nil
	end)
end

return Drops
