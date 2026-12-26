--!strict
-- Holding the use key to plant, defuse or capture an orb. Runs inside the simulation, before movement and gunplay.
-- The client predicts the hold, which keeps the player still. Only the server acts on a finished one.
-- Attributes on the root: UseKind ("" or a Kind), UseStartedAt, UseLocked

local RunService = game:GetService("RunService")

local MatchConfig = require(script.Parent.Parent.Config.MatchConfig)
local MatchState = require(script.Parent.Parent.Match.MatchState)
local Orbs = require(script.Parent.Parent.Match.Orbs)
local Sites = require(script.Parent.Parent.Match.Sites)

export type Kind = "Plant" | "Defuse" | "Orb"

local DURATIONS: { [Kind]: number } = {
	Plant = MatchConfig.PlantTime,
	Defuse = MatchConfig.DefuseTime,
	Orb = MatchConfig.OrbTime,
}

local HoldUse = {}

-- Set by the server's Bomb and OrbCaptures modules before the simulation starts.
HoldUse.OnServerComplete = {} :: { [Kind]: (player: Player) -> () }

HoldUse.Actions = {
	{ Name = "UseAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.E, Enum.KeyCode.DPadDown } },
}

function HoldUse.Duration(kind: Kind): number
	return DURATIONS[kind]
end

function HoldUse.IsBusy(root: BasePart): boolean
	return (root:GetAttribute("UseKind") or "") ~= ""
end

-- What this player could do right now.
function HoldUse.Available(player: Player, humanoid: Humanoid, root: BasePart): Kind?
	local state = MatchState.Get()
	if state == nil or humanoid.FloorMaterial == Enum.Material.Air then
		return nil
	end
	local phase = state:GetAttribute("Phase")
	local bomb = state:GetAttribute("BombState")
	if phase == "Live" and bomb == "Carried" and state:GetAttribute("BombHolder") == player.UserId then
		if Sites.At(root.Position) then
			return "Plant"
		end
	elseif phase == "Planted" and bomb == "Planted" then
		local defending = player.Team ~= nil and player.Team.Name ~= state:GetAttribute("Attacker")
		local distance = (root.Position - state:GetAttribute("BombPosition")).Magnitude
		if defending and distance <= MatchConfig.DefuseReach then
			return "Defuse"
		end
	end
	-- With a full Overclock the point would be wasted, so the orb stays for a teammate.
	local canUseOrb = humanoid:GetAttribute("OverclockReady") ~= true
	return if canUseOrb and Orbs.At(root.Position) then "Orb" else nil
end

function HoldUse.SimulatePlayer(player: Player, humanoid: Humanoid, root: BasePart, context: Instance, _dt: number)
	local now = time()
	local action = context:FindFirstChild("UseAction") :: InputAction?
	local held = action ~= nil and action:GetState() == true and (root:GetAttribute("Health") or 0) > 0
	local kind = root:GetAttribute("UseKind") or ""
	local locked = held and root:GetAttribute("UseLocked") == true
	-- The blast of a Kick ends it, see Movement. The key must be released before it can start again.
	if held and now < (humanoid:GetAttribute("PushEndsAt") or 0) then
		locked = true
		kind = ""
	end

	if not held then
		kind = ""
	elseif not locked then
		local available = HoldUse.Available(player, humanoid, root)
		if available == nil then
			kind = ""
		elseif kind ~= available then
			kind = available
			local state = MatchState.Get()
			local saved = if available == "Defuse" and state then state:GetAttribute("DefuseCheckpoint") else 0
			root:SetAttribute("UseStartedAt", now - saved)
		elseif now - root:GetAttribute("UseStartedAt") >= HoldUse.Duration(available) then
			kind = ""
			-- The key must be released before it can start something new.
			locked = true
			local onComplete = HoldUse.OnServerComplete[available]
			if RunService:IsServer() and onComplete then
				onComplete(player)
			end
		end
	end

	root:SetAttribute("UseKind", kind)
	root:SetAttribute("UseLocked", locked)
end

return HoldUse
