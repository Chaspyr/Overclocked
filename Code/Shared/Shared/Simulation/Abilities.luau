--!strict
-- Using abilities. Runs inside the simulation, before movement and gunplay.
-- An ability with Aim (see Config/Agents) is taken in hand first. Then the fire button confirms it, and its own key or
-- a weapon key puts it away again. The other abilities are used at once.
-- The client predicts spending a charge, Dash, Redline, Undo and Refresh. Everything that others can see is made by the server.
-- Attributes on the Humanoid, because Server Authority allows 1,024 bytes of attributes per instance and the
-- root is nearly full: Agent, Signature and Basic (charges left), OverclockReady, AbilityReadyAt,
-- SignatureHeld, BasicHeld, OverclockHeld, DashEndsAt, DashDirection, RedlineEndsAt, Readied (the slot of the ability
-- in hand, or ""), ConfirmAt, Confirmed (clicked before ConfirmAt), and TriggerLocked (the fire button has to be released before it does anything).
-- Of Loop: RefreshEndsAt, RefreshedAt (his last elimination during it, set by Agents), UndoAt (where Undo
-- takes him), UndoEndsAt (until then he can go back, 0 without a tape) and UndoReturnAt (when he goes back, or went back).
-- What others did to this player, set by the server: FlashStartsAt and FlashEndsAt (Strobe), JoltEndsAt, SlowEndsAt
-- (Tripwire), GrabbedEndsAt (a mouse of Multitask), HeldEndsAt (Tangle: no walking or jumping), SilencedEndsAt (Packet
-- Loss: no abilities until then), PushVelocity and PushEndsAt (Kick, see Movement).
-- Of a Safe Mode, also set by the server: ExtraShield (how much of it is left) and ExtraEndsAt.
-- SignatureBackAt is 0 while no charge comes back.
-- The server's Agents module sets the agent and the charges when a character spawns.

local RunService = game:GetService("RunService")

local AbilityAim = require(script.Parent.Parent.Combat.AbilityAim)
local AbilityConfig = require(script.Parent.Parent.Config.AbilityConfig)
local Agents = require(script.Parent.Parent.Config.Agents)
local HoldUse = require(script.Parent.HoldUse)
local Loadout = require(script.Parent.Parent.Combat.Loadout)
local MatchState = require(script.Parent.Parent.Match.MatchState)

export type Slot = "Signature" | "Basic" | "Overclock"
export type Use = {
	Player: Player,
	Slot: Slot,
	Id: string,
	Origin: Vector3,
	Look: Vector3,
	Time: number,
	-- Only for abilities that are placed, see AbilityAim.Place.
	Place: CFrame?,
	Size: Vector3?,
}

local SLOTS: { Slot } = { "Signature", "Basic", "Overclock" }

local Abilities = {}

-- Set by the server's Agents module before the simulation starts.
Abilities.OnServerUse = nil :: ((use: Use) -> ())?

Abilities.Actions = {
	{ Name = "SignatureAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.Q, Enum.KeyCode.ButtonL1 } },
	{ Name = "BasicAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.C, Enum.KeyCode.ButtonR1 } },
	{ Name = "OverclockAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.X, Enum.KeyCode.DPadUp } },
}

-- The instance that holds a character's ability attributes.
function Abilities.State(root: BasePart): Humanoid?
	return root.Parent and root.Parent:FindFirstChildOfClass("Humanoid")
end

function Abilities.IsRedlining(state: Humanoid, now: number): boolean
	return now < (state:GetAttribute("RedlineEndsAt") or 0)
end

function Abilities.IsRefreshing(state: Humanoid, now: number): boolean
	return now < (state:GetAttribute("RefreshEndsAt") or 0)
end

-- How long Loop can still go back to his tape. 0 without a tape.
function Abilities.UndoLeft(state: Humanoid, now: number): number
	return math.max((state:GetAttribute("UndoEndsAt") or 0) - now, 0)
end

-- Not right after going back to a tape.
function Abilities.CanShoot(state: Humanoid, now: number): boolean
	local isBack = (state:GetAttribute("UndoEndsAt") or 0) == 0
	return not (isBack and now < (state:GetAttribute("UndoReturnAt") or 0) + AbilityConfig.Undo.NoShooting)
end

function Abilities.IsJolted(state: Humanoid, now: number): boolean
	return now < (state:GetAttribute("JoltEndsAt") or 0)
end

-- While true, no ability can be used.
function Abilities.IsSilenced(state: Humanoid, now: number): boolean
	return now < (state:GetAttribute("SilencedEndsAt") or 0)
end

-- While true, the cables of a Tangle keep someone in place.
function Abilities.IsHeld(state: Humanoid, now: number): boolean
	return now < (state:GetAttribute("HeldEndsAt") or 0)
end

-- What is left of the extra protection of a Safe Mode. Damage takes it before the shield.
function Abilities.ExtraShield(state: Humanoid, now: number): number
	return if now < (state:GetAttribute("ExtraEndsAt") or 0) then state:GetAttribute("ExtraShield") or 0 else 0
end

-- How much slower a Jolt, a tripwire or a mouse makes someone.
function Abilities.SpeedFactor(state: Humanoid, now: number): number
	return math.min(
		if Abilities.IsJolted(state, now) then AbilityConfig.Jolt.SpeedFactor else 1,
		if now < (state:GetAttribute("SlowEndsAt") or 0) then AbilityConfig.Tripwire.SpeedFactor else 1,
		if now < (state:GetAttribute("GrabbedEndsAt") or 0) then AbilityConfig.Multitask.SpeedFactor else 1
	)
end

-- The slot of the ability in hand, or nil while a weapon is in hand.
function Abilities.Readied(state: Humanoid): Slot?
	local slot = state:GetAttribute("Readied") or ""
	return if slot == "" then nil else slot
end

local function isHeld(context: Instance, name: string): boolean
	local action = context:FindFirstChild(name) :: InputAction?
	return action ~= nil and action:GetState() == true
end

local function isAvailable(state: Humanoid, slot: Slot): boolean
	if slot == "Overclock" then
		return state:GetAttribute("OverclockReady") == true
	end
	return (state:GetAttribute(slot) or 0) > 0
end

-- Takes a charge, or the ready Overclock. Only call this when it is available.
local function spend(state: Humanoid, slot: Slot)
	if slot == "Overclock" then
		state:SetAttribute("OverclockReady", false)
	else
		state:SetAttribute(slot, state:GetAttribute(slot) - 1)
	end
end

local function startDash(humanoid: Humanoid, root: BasePart, look: Vector3, now: number)
	local move = humanoid.MoveDirection
	local wanted = if move.Magnitude > 0.1 then move else look
	local flat = Vector3.new(wanted.X, 0, wanted.Z)
	-- Looking straight up or down leaves no direction, so use where the body faces.
	local direction = if flat.Magnitude > 0.01 then flat.Unit else root.CFrame.LookVector
	humanoid:SetAttribute("DashDirection", direction)
	humanoid:SetAttribute("DashEndsAt", now + AbilityConfig.Dash.Time)
end

-- Going back takes a moment, so whoever waits at the tape has a chance.
local function goBack(humanoid: Humanoid, now: number)
	humanoid:SetAttribute("UndoReturnAt", now + AbilityConfig.Undo.ReturnDelay)
	humanoid:SetAttribute("AbilityReadyAt", now + AbilityConfig.UseDelay)
end

-- Moves Loop to his tape once it is time.
local function finishGoingBack(humanoid: Humanoid, root: BasePart, able: boolean, now: number)
	local returnAt = humanoid:GetAttribute("UndoReturnAt") or 0
	if returnAt == 0 or (humanoid:GetAttribute("UndoEndsAt") or 0) == 0 then
		return
	elseif not able then
		humanoid:SetAttribute("UndoReturnAt", 0)
	elseif now >= returnAt then
		root.CFrame = CFrame.new(humanoid:GetAttribute("UndoAt")) * root.CFrame.Rotation
		root.AssemblyLinearVelocity = Vector3.zero
		humanoid:SetAttribute("UndoEndsAt", 0)
		humanoid:SetAttribute("PushEndsAt", 0)
	end
end

-- What happens once a charge is spent.
local function use(
	player: Player,
	humanoid: Humanoid,
	root: BasePart,
	slot: Slot,
	id: string,
	now: number,
	place: CFrame?,
	size: Vector3?
)
	humanoid:SetAttribute("AbilityReadyAt", now + AbilityConfig.UseDelay)
	local look = player:GetCameraState().CFrame.LookVector
	if id == "Dash" then
		startDash(humanoid, root, look, now)
	elseif id == "Redline" then
		humanoid:SetAttribute("RedlineEndsAt", now + AbilityConfig.Redline.Time)
	elseif id == "Refresh" then
		humanoid:SetAttribute("RefreshEndsAt", now + AbilityConfig.Refresh.Time)
	elseif id == "Undo" and place then
		humanoid:SetAttribute("UndoAt", place.Position + AbilityAim.FromFloor)
		humanoid:SetAttribute("UndoEndsAt", now + AbilityConfig.Undo.Time)
		humanoid:SetAttribute("UndoReturnAt", 0)
	end
	if RunService:IsServer() and Abilities.OnServerUse then
		Abilities.OnServerUse({
			Player = player,
			Slot = slot,
			Id = id,
			Origin = AbilityAim.Eye(root),
			Look = look,
			Time = now,
			Place = place,
			Size = size,
		})
	end
end

-- Takes an ability in hand, in front of the weapon.
local function takeInHand(humanoid: Humanoid, root: BasePart, slot: Slot, triggerHeld: boolean, now: number)
	humanoid:SetAttribute("Readied", slot)
	humanoid:SetAttribute("ConfirmAt", math.max(now + AbilityConfig.DrawTime, humanoid:GetAttribute("AbilityReadyAt") or 0))
	humanoid:SetAttribute("Confirmed", false)
	humanoid:SetAttribute("TriggerLocked", triggerHeld)
	-- Like switching weapons, this cancels a reload.
	root:SetAttribute("ReloadEndsAt", 0)
end

-- Brings the weapon back.
local function putAway(humanoid: Humanoid, root: BasePart, triggerHeld: boolean, now: number)
	humanoid:SetAttribute("Readied", "")
	-- Or the click that confirmed would also fire the weapon.
	humanoid:SetAttribute("TriggerLocked", triggerHeld)
	root:SetAttribute("EquipReadyAt", now + Loadout.Held(root).EquipTime)
	root:SetAttribute("NextShotAt", 0)
	root:SetAttribute("Spray", 0)
end

local function wantsWeapon(context: Instance, root: BasePart): boolean
	for category, slot in Loadout.Slots do
		if isHeld(context, category .. "Action") and Loadout.InSlot(root, slot) then
			return true
		end
	end
	return false
end

function Abilities.SimulatePlayer(player: Player, humanoid: Humanoid, root: BasePart, context: Instance, _dt: number)
	local now = time()
	local agent = Agents[humanoid:GetAttribute("Agent") or ""]
	local able = agent ~= nil
		and (root:GetAttribute("Health") or 0) > 0
		and not HoldUse.IsBusy(root)
		and not MatchState.IsBuying(now)
		and not Abilities.IsSilenced(humanoid, now)
	local triggerHeld = isHeld(context, "FireAction")
	if not triggerHeld and humanoid:GetAttribute("TriggerLocked") then
		humanoid:SetAttribute("TriggerLocked", false)
	end

	finishGoingBack(humanoid, root, able, now)
	local ready = Abilities.Readied(humanoid)
	if ready and not (able and isAvailable(humanoid, ready)) then
		putAway(humanoid, root, triggerHeld, now)
		ready = nil
	end

	for _, slot in SLOTS do
		local held = isHeld(context, slot .. "Action")
		local pressed = held and humanoid:GetAttribute(slot .. "Held") ~= true
		humanoid:SetAttribute(slot .. "Held", held)
		if not (pressed and able) then
			continue
		end
		local ability = (agent :: any)[slot]
		if ability.Id == "Undo" and Abilities.UndoLeft(humanoid, now) > 0 then
			if humanoid:GetAttribute("UndoReturnAt") == 0 then
				goBack(humanoid, now)
			end
		elseif ready == slot then
			putAway(humanoid, root, triggerHeld, now)
			ready = nil
		elseif not isAvailable(humanoid, slot) then
			continue
		elseif ability.Aim then
			takeInHand(humanoid, root, slot, triggerHeld, now)
			ready = slot
		elseif now >= (humanoid:GetAttribute("AbilityReadyAt") or 0) then
			spend(humanoid, slot)
			use(player, humanoid, root, slot, ability.Id, now)
		end
	end

	if ready == nil then
		return
	elseif wantsWeapon(context, root) then
		putAway(humanoid, root, triggerHeld, now)
		return
	end
	-- A click while the ability is still being taken in hand counts as soon as it is.
	if triggerHeld and not humanoid:GetAttribute("TriggerLocked") then
		humanoid:SetAttribute("Confirmed", true)
	end
	if humanoid:GetAttribute("Confirmed") and now >= (humanoid:GetAttribute("ConfirmAt") or 0) then
		local ability = (agent :: any)[ready]
		local place: CFrame?, size: Vector3? = nil, nil
		if ability.Aim == "Place" then
			place, size = AbilityAim.Place(ability.Id, AbilityAim.Eye(root), player:GetCameraState().CFrame.LookVector)
			if place == nil then
				-- It can't go here. It stays in hand, and needs a new click.
				humanoid:SetAttribute("Confirmed", false)
				humanoid:SetAttribute("TriggerLocked", triggerHeld)
				return
			end
		end
		spend(humanoid, ready)
		use(player, humanoid, root, ready, ability.Id, now, place, size)
		putAway(humanoid, root, triggerHeld, now)
	end
end

return Abilities
