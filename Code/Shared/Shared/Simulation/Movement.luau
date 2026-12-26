--!strict
-- Run, silent walk, crouch, jump, dash and being pushed by a Kick. Runs inside the simulation.
-- Attributes on the root: Crouching, AimPitch (vertical aim in degrees, for teammates who spectate)

local Abilities = require(script.Parent.Abilities)
local AbilityConfig = require(script.Parent.Parent.Config.AbilityConfig)
local HoldUse = require(script.Parent.HoldUse)
local Loadout = require(script.Parent.Parent.Combat.Loadout)
local MovementConfig = require(script.Parent.Parent.Config.MovementConfig)
local Zones = require(script.Parent.Parent.Combat.Zones)

local Movement = {}

-- Controllers and touch switch these on and off instead of holding them. See the client's Controls.
Movement.Actions = {
	{ Name = "WalkAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.LeftShift } },
	{ Name = "CrouchAction", Type = Enum.InputActionType.Bool, Keys = { Enum.KeyCode.LeftControl } },
}

local function isHeld(context: Instance, name: string): boolean
	local action = context:FindFirstChild(name) :: InputAction?
	return action ~= nil and action:GetState() == true
end

-- Holds the dash speed until it ends, then drops back to running speed at once, so nobody slides past cover.
local function dash(humanoid: Humanoid, root: BasePart, runSpeed: number, now: number)
	local endsAt = humanoid:GetAttribute("DashEndsAt") or 0
	if endsAt == 0 then
		return
	end
	local direction = humanoid:GetAttribute("DashDirection") :: Vector3
	local vertical = root.AssemblyLinearVelocity.Y
	if now < endsAt then
		root.AssemblyLinearVelocity = direction * AbilityConfig.Dash.Speed + Vector3.new(0, math.max(vertical, 0), 0)
	else
		root.AssemblyLinearVelocity = direction * runSpeed + Vector3.new(0, vertical, 0)
		humanoid:SetAttribute("DashEndsAt", 0)
	end
end

-- The blast of a Kick decides where the player goes, until it ends.
local function push(humanoid: Humanoid, root: BasePart, now: number)
	local endsAt = humanoid:GetAttribute("PushEndsAt") or 0
	if endsAt == 0 then
		return
	end
	local falling = Vector3.new(0, root.AssemblyLinearVelocity.Y, 0)
	if now < endsAt then
		root.AssemblyLinearVelocity = humanoid:GetAttribute("PushVelocity") + falling
	else
		root.AssemblyLinearVelocity = falling
		humanoid:SetAttribute("PushEndsAt", 0)
	end
end

function Movement.SimulatePlayer(player: Player, humanoid: Humanoid, root: BasePart, context: Instance, _dt: number)
	-- Roblox treats other characters as ladders, which let teammates climb over walls and barriers. This setting
	-- isn't replicated, so the client and the server both turn it off.
	if humanoid:GetStateEnabled(Enum.HumanoidStateType.Climbing) then
		humanoid:SetStateEnabled(Enum.HumanoidStateType.Climbing, false)
	end
	local crouching = isHeld(context, "CrouchAction")
	local now = time()
	local frozen = HoldUse.IsBusy(root) or Abilities.IsHeld(humanoid, now)
	local runSpeed = Loadout.Held(root).RunSpeed

	local speed = runSpeed
	if frozen then
		speed = 0
	elseif crouching then
		speed = MovementConfig.CrouchSpeed
	elseif isHeld(context, "WalkAction") then
		speed = MovementConfig.WalkSpeed
	elseif Abilities.IsRedlining(humanoid, now) then
		speed *= AbilityConfig.Redline.SpeedFactor
	end
	humanoid.WalkSpeed = speed * math.min(Zones.SpeedFactor(root.Position, now), Abilities.SpeedFactor(humanoid, now))
	humanoid.JumpHeight = if frozen then 0 else MovementConfig.JumpHeight
	dash(humanoid, root, runSpeed, now)
	push(humanoid, root, now)

	root:SetAttribute("Crouching", crouching)
	local look = player:GetCameraState().CFrame.LookVector
	root:SetAttribute("AimPitch", math.round(math.deg(math.asin(math.clamp(look.Y, -1, 1)))))
end

return Movement
