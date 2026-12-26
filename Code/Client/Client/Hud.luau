--!strict
-- Prototype interface: crosshair, hit marker, health, shield, ammo and view lag. Only reads the simulation.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Abilities = require(Shared:WaitForChild("Simulation"):WaitForChild("Abilities"))
local Gunplay = require(Shared:WaitForChild("Simulation"):WaitForChild("Gunplay"))
local MovementConfig = require(Shared:WaitForChild("Config"):WaitForChild("MovementConfig"))
local Dropped = require(Shared:WaitForChild("Combat"):WaitForChild("Dropped"))
local Loadout = require(Shared:WaitForChild("Combat"):WaitForChild("Loadout"))
local AbilityPreview = require(script.Parent:WaitForChild("AbilityPreview"))
local Controls = require(script.Parent:WaitForChild("Controls"))
local Device = require(script.Parent:WaitForChild("Device"))
local Style = require(script.Parent:WaitForChild("Style"))
local ViewLag = require(script.Parent:WaitForChild("ViewLag"))

local HIT_MARKER_TIME = 0.15
local CROUCH_CAMERA_SPEED = 14
local SLOT_ACTIONS = { "PrimaryAction", "SidearmAction", "KnifeAction" }

local Hud = {}

local function bar(parent: Instance, size: UDim2, color: Color3): Frame
	local frame = Instance.new("Frame")
	frame.AnchorPoint = Vector2.new(0.5, 0.5)
	frame.Position = UDim2.fromScale(0.5, 0.5)
	frame.Size = size
	frame.BackgroundColor3 = color
	frame.BorderSizePixel = 0
	frame.Parent = parent
	return frame
end

local function text(parent: Instance, position: UDim2, anchor: Vector2, size: number): TextLabel
	local label = Instance.new("TextLabel")
	label.AnchorPoint = anchor
	label.Position = position
	label.Size = UDim2.fromOffset(320, size + 6)
	label.BackgroundTransparency = 1
	label.Font = Style.Font
	label.TextColor3 = Color3.new(1, 1, 1)
	label.TextStrokeTransparency = Style.HudStroke
	label.TextSize = size
	label.TextXAlignment = if anchor.X == 0 then Enum.TextXAlignment.Left else Enum.TextXAlignment.Right
	label.Parent = parent
	return label
end

-- Where shots go on the screen. That is the middle of the whole screen, which on a phone with a notch is not the middle
-- of the part without it.
local function aimPoint(camera: Camera): UDim2
	local point = camera:WorldToViewportPoint(camera.CFrame.Position + camera.CFrame.LookVector)
	-- Rounded to half pixels, or tiny errors would make the crosshair tremble.
	return Style.FromViewport(Vector2.new(math.round(point.X * 2) / 2, math.round(point.Y * 2) / 2))
end

function Hud.Start()
	local player = Players.LocalPlayer
	local gui, screen = Style.Screen("Hud")

	-- Everything about our own character, hidden while we are eliminated.
	local own = Instance.new("Frame")
	own.Size = UDim2.fromScale(1, 1)
	own.BackgroundTransparency = 1
	own.Visible = false
	own.Parent = screen

	local green = Color3.fromRGB(120, 255, 170)
	local lines = {
		{ Frame = bar(own, UDim2.fromOffset(2, 7), green), X = 0, Y = -1 },
		{ Frame = bar(own, UDim2.fromOffset(2, 7), green), X = 0, Y = 1 },
		{ Frame = bar(own, UDim2.fromOffset(7, 2), green), X = -1, Y = 0 },
		{ Frame = bar(own, UDim2.fromOffset(7, 2), green), X = 1, Y = 0 },
	}
	local marks = {
		bar(screen, UDim2.fromOffset(26, 2), Color3.new(1, 1, 1)),
		bar(screen, UDim2.fromOffset(26, 2), Color3.new(1, 1, 1)),
	}
	marks[1].Rotation = 45
	marks[2].Rotation = -45

	local vitals = text(own, UDim2.new(0, 24, 1, -18), Vector2.new(0, 1), 22)
	local ammo = text(own, UDim2.new(1, -24, 1, -18), Vector2.new(1, 1), 22)
	-- One line per carried weapon, above the ammo.
	local slotLabels = {}
	for slot = 1, 3 do
		slotLabels[slot] = text(own, UDim2.new(1, -24, 1, -48 - (3 - slot) * 16), Vector2.new(1, 1), 12)
	end
	local pickup = text(own, UDim2.fromScale(0.5, 0.72), Vector2.new(0.5, 0), 14)
	pickup.TextXAlignment = Enum.TextXAlignment.Center
	-- While an ability is in hand.
	local confirm = text(own, UDim2.new(), Vector2.new(0.5, 1), 12)
	confirm.TextXAlignment = Enum.TextXAlignment.Center
	confirm.TextColor3 = Style.Projection
	local debugText = text(screen, UDim2.new(1, -24, 0, 48), Vector2.new(1, 0), 11)
	-- The corners of a touch screen are for the thumbs, so everything is just above the abilities there.
	Device.Watch(function()
		local touch = Device.Kind() == "Touch"
		vitals.AnchorPoint = Vector2.new(if touch then 0.5 else 0, 1)
		vitals.Position = if touch then Style.AboveAbilities(0) else UDim2.new(0, 24, 1, -18)
		vitals.TextXAlignment = if touch then Enum.TextXAlignment.Center else Enum.TextXAlignment.Left
		vitals.TextSize = if touch then 18 else 22
		ammo.Visible = not touch
		for _, label in slotLabels do
			label.Visible = not touch
		end
		debugText.Visible = not touch
		confirm.Position = Style.AboveAbilities(if touch then 2 else 1)
	end)
	gui.Parent = player:WaitForChild("PlayerGui")

	local hitUntil = 0
	local remotes = ReplicatedStorage:WaitForChild("Remotes")
	local hitConfirmed = remotes:WaitForChild("HitConfirmed") :: RemoteEvent
	hitConfirmed.OnClientEvent:Connect(function(zone: string, _damage: number, killed: boolean)
		hitUntil = os.clock() + HIT_MARKER_TIME
		local color = if killed
			then Color3.fromRGB(255, 70, 70)
			elseif zone == "Head" then Color3.fromRGB(255, 210, 80)
			else Color3.new(1, 1, 1)
		for _, mark in marks do
			mark.BackgroundColor3 = color
		end
	end)

	RunService.RenderStepped:Connect(function(deltaTime)
		local camera = Workspace.CurrentCamera
		local center = aimPoint(camera)
		for _, mark in marks do
			mark.Position = center
			mark.Visible = os.clock() < hitUntil
		end
		debugText.Text = string.format("view lag %.0f ms", ViewLag.Current * 1000)

		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		own.Visible = root ~= nil and humanoid ~= nil and (root:GetAttribute("Health") or 0) > 0
		if root == nil or humanoid == nil or not own.Visible then
			return
		end

		local slot = Loadout.HeldSlot(root)
		local weapon = Loadout.Held(root)
		local ability, abilitySlot = Loadout.Ability(root)
		local now = time()

		-- The gap shows the real spread cone in pixels. Abilities always go exactly where the player aims.
		local spread = if ability
			then 0
			else Gunplay.CurrentSpread(humanoid, root, weapon, Gunplay.CurrentSpray(root, weapon, now))
		local pixelsPerUnit = camera.ViewportSize.Y / 2 / math.tan(math.rad(camera.FieldOfView / 2))
		local gap = 6 + math.tan(math.rad(spread)) * pixelsPerUnit / Device.Scale()
		for _, line in lines do
			line.Frame.Position = center + UDim2.fromOffset(line.X * gap, line.Y * gap)
		end

		local crouchOffset = if root:GetAttribute("Crouching")
			then MovementConfig.CrouchEye - MovementConfig.StandEye
			else 0
		local offset = humanoid.CameraOffset
		humanoid.CameraOffset =
			offset:Lerp(Vector3.new(0, crouchOffset, 0), 1 - math.exp(-CROUCH_CAMERA_SPEED * deltaTime))

		local extra = Abilities.ExtraShield(humanoid, now)
		vitals.Text = `{root:GetAttribute("Health")} HP  {root:GetAttribute("Shield")} SH`
			.. (if extra > 0 then `  +{extra}` else "")
		-- Loading shells one by one, the number tells enough.
		local reloading = (root:GetAttribute("ReloadEndsAt") or 0) > 0 and not weapon.SingleReload
		ammo.Text = if ability
			then ability.Name
			elseif weapon.Melee then weapon.Name
			else `{weapon.Name}  {if reloading then "RELOADING" else root:GetAttribute("Ammo" .. slot)}`
		if Device.Kind() == "Touch" then
			vitals.Text ..= `  ·  {ammo.Text}`
		end
		for index, label in slotLabels do
			local carried = Loadout.InSlot(root, index)
			local key = if index == Loadout.Slots.Knife or Device.Kind() ~= "Gamepad"
				then Controls.Name(SLOT_ACTIONS[index])
				else Controls.SwitchName()
			label.Text = if carried then `{carried.Name}  {key}` else ""
			label.TextColor3 = if index == slot and not ability then Color3.new(1, 1, 1) else Style.HudGrey
		end
		local use = if AbilityPreview.Possible
			then Controls.Hint(`%s to {string.lower(if ability then ability.Verb or ability.Aim or "" else "")}  ·  `, "FireAction", "")
			else "Not possible here  ·  "
		confirm.Text = if ability and abilitySlot
			then use .. Controls.Hint("%s to cancel", abilitySlot .. "Action", `Tap {ability.Name} again to cancel`)
			else ""
		local near = Dropped.Nearest(root.Position)
		-- Touch has a button for it, see TouchControls.
		pickup.Text = if near
			then Controls.Hint(`Press %s to pick up {near:GetAttribute("Weapon")}`, "PickupAction", "")
			else ""
	end)
end

return Hud
