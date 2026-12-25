--!strict
-- Decides when the sounds of abilities play. Only reads the simulation, so it changes nothing for anyone.
-- Our own Dash and Redline sound at once. Those of others sound at the moment we see them, see ViewLag.
-- StrobeView plays the sounds of a thrown Strobe, because it already follows the canister.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Abilities = require(Shared:WaitForChild("Simulation"):WaitForChild("Abilities"))
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))
local ViewLag = require(script.Parent:WaitForChild("ViewLag"))

-- The server can correct when our Dash or Redline started. Closer together than this, it is the same one.
local SAME = 0.3
-- Something that started longer ago, such as when we just joined, no longer gets its first sound.
local TOO_LATE = 1
-- The hum takes over while the first sound of Redline winds down.
local HUM_AFTER = 1.1
local FADE = 0.2
-- A zone that disappears this long before its end was removed by a new round, so it makes no sound.
local END_MARGIN = 0.15
local BLINDED_LENGTH = AbilityConfig.Strobe.FullTime
-- A shorter blink of the attribute comes from the client and server disagreeing for a moment.
local READY_AFTER = 0.2
-- The simulation needs a step or two to handle a key.
local KEY_TIME = 0.06
-- Just above the ground, or the floor would muffle it.
local ABOVE_GROUND = Vector3.new(0, 1, 0)

type Watched = {
	Root: BasePart,
	DashAt: number,
	DashWaits: boolean,
	Redlining: boolean,
	RedlineEndsAt: number,
	HumAt: number,
	Hum: Sounds.Playing?,
}
type Zone = { Part: BasePart, Kind: string, StartsAt: number, EndsAt: number, Lies: boolean, Loop: Sounds.Playing? }

local AbilitySounds = {}

local watched: { [Humanoid]: Watched } = {}
local zones: { [Instance]: Zone } = {}

local function rootOf(player: Player): BasePart?
	return player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
end

local function isAlive(root: BasePart): boolean
	return (root:GetAttribute("Health") or 0) > 0
end

local function updateDash(state: Humanoid, seen: Watched, where: Sounds.Where?, now: number)
	-- The simulation clears this after a dash, so remember when it started.
	local endsAt = state:GetAttribute("DashEndsAt") or 0
	local startsAt = endsAt - AbilityConfig.Dash.Time
	if endsAt > 0 and startsAt > seen.DashAt + SAME then
		seen.DashAt = startsAt
		seen.DashWaits = true
	end
	if seen.DashWaits and now >= seen.DashAt then
		seen.DashWaits = false
		if now < seen.DashAt + TOO_LATE then
			Sounds.Play("Dash", where)
		end
	end
end

local function stopRedline(seen: Watched)
	seen.Redlining = false
	Sounds.Stop(seen.Hum, FADE)
	seen.Hum = nil
end

local function updateRedline(state: Humanoid, seen: Watched, where: Sounds.Where?, now: number)
	local endsAt = state:GetAttribute("RedlineEndsAt") or 0
	if not seen.Redlining then
		local isNew = endsAt > seen.RedlineEndsAt + SAME and now >= endsAt - AbilityConfig.Redline.Time
		if isNew and now < endsAt and isAlive(seen.Root) then
			seen.Redlining = true
			seen.RedlineEndsAt = endsAt
			seen.HumAt = now + HUM_AFTER
			Sounds.Play("RedlineStart", where)
		end
		return
	end
	if endsAt < seen.RedlineEndsAt - SAME then
		-- The server decided it never started.
		stopRedline(seen)
		return
	end
	local alive = isAlive(seen.Root)
	if now >= endsAt or not alive then
		stopRedline(seen)
		-- An eliminated player falls into the floor, which would muffle it.
		Sounds.Play("RedlineEnd", if where and not alive then seen.Root.Position else where)
		return
	end
	if endsAt > seen.RedlineEndsAt + SAME then
		Sounds.Play("RedlineLonger", where)
	end
	seen.RedlineEndsAt = endsAt
	if seen.Hum == nil and now >= seen.HumAt then
		seen.Hum = Sounds.Play("RedlineLoop", where, { Loop = true })
	end
end

local function updatePlayers()
	for _, player in Players:GetPlayers() do
		local root = rootOf(player)
		local state = if root then Abilities.State(root) else nil
		if root == nil or state == nil then
			continue
		end
		local isOwn = player == Players.LocalPlayer
		local now = if isOwn then time() else ViewLag.Time
		local seen = watched[state]
		if seen == nil then
			local endsAt = state:GetAttribute("RedlineEndsAt") or 0
			seen = {
				Root = root,
				DashAt = -math.huge,
				DashWaits = false,
				-- Whoever is in the middle of Redline when we first see them only hums.
				Redlining = now < endsAt,
				RedlineEndsAt = endsAt,
				HumAt = now,
				Hum = nil,
			}
			watched[state] = seen
		end
		-- Our own sounds don't come from a place, or they would move around while we turn.
		local where: Sounds.Where? = if isOwn
			then nil
			else function()
				return if root.Parent then root.Position else nil
			end
		updateDash(state, seen, where, now)
		updateRedline(state, seen, where, now)
	end
	for state, seen in watched do
		if not state:IsDescendantOf(Workspace) then
			stopRedline(seen)
			watched[state] = nil
		end
	end
end

-- The closest point of a wall to where we listen, at which its hum is loudest.
local function closestPoint(part: BasePart): Vector3
	local half = part.Size / 2
	local offset = part.CFrame:PointToObjectSpace(Workspace.CurrentCamera.CFrame.Position)
	return part.CFrame * offset:Max(-half):Min(half)
end

local function zoneAdded(part: Instance)
	local kind = part:GetAttribute("Kind")
	if not part:IsA("BasePart") or kind == nil or zones[part] then
		return
	end
	local zone: Zone = {
		Part = part,
		Kind = kind,
		StartsAt = part:GetAttribute("StartsAt"),
		EndsAt = part:GetAttribute("EndsAt"),
		Lies = false,
		Loop = nil,
	}
	zones[part] = zone
	local late = time() - zone.StartsAt
	if kind == "Coolant" then
		-- Its largest crack belongs at the moment the slowing starts, so leave out what we are late.
		local age = late + AbilityConfig.Coolant.Delay
		if age < TOO_LATE then
			Sounds.Play("CoolantStart", part.Position + ABOVE_GROUND, { Skip = math.max(age, 0) })
		end
	elseif kind == "Vapor" then
		if late < TOO_LATE then
			Sounds.Play("Vapor", part.Position)
		end
	elseif kind == "Blackout" then
		if late < TOO_LATE then
			-- The end closest to the player who made it, at about eye height.
			local offset = Vector3.new(0, 5 - part.Size.Y / 6, part.Size.Z / 2)
			Sounds.Play("Blackout", part.CFrame * offset)
		end
		zone.Loop = Sounds.Play("BlackoutHum", function()
			return closestPoint(part)
		end, { Loop = true })
	end
end

local function updateZone(zone: Zone, now: number)
	local part = zone.Part
	local kind = zone.Kind
	if kind == "Coolant" and not zone.Lies and now >= zone.StartsAt then
		zone.Lies = true
		zone.Loop = Sounds.Play("CoolantLies", part.Position + ABOVE_GROUND, { Skip = now - zone.StartsAt })
	end
	-- FieldView also hides the ice at its end, without waiting for the server to remove the part.
	local removed = part.Parent == nil
	if not removed and not (kind == "Coolant" and now >= zone.EndsAt) then
		return
	end
	zones[part] = nil
	Sounds.Stop(zone.Loop, FADE)
	if now < zone.EndsAt - END_MARGIN then
		return
	end
	if kind == "Coolant" then
		Sounds.Play("CoolantEnd", part.Position + ABOVE_GROUND)
	elseif kind == "Vapor" then
		Sounds.Play("VaporEnd", part.Position)
	elseif kind == "Blackout" then
		Sounds.Play("BlackoutEnd", closestPoint(part))
	end
end

local inside: Sounds.Playing? = nil
local function updateInside()
	local isInside = Zones.SmokeAt(Workspace.CurrentCamera.CFrame.Position) == "Vapor"
	if isInside and inside == nil then
		inside = Sounds.Play("VaporInside", nil, { Loop = true })
	elseif not isInside and inside then
		Sounds.Stop(inside, FADE)
		inside = nil
	end
end

-- A spectator hears the ringing of the watched player, just like they see the white screen.
local ringing: Sounds.Playing? = nil
local ringingFor: BasePart? = nil
local ringingEndsAt = 0
local function updateBlinded(now: number)
	local root = rootOf(Spectator.Target or Players.LocalPlayer)
	local state = if root then Abilities.State(root) else nil
	local endsAt = if state and root and isAlive(root) then state:GetAttribute("FlashEndsAt") or 0 else 0
	if root == ringingFor and endsAt == ringingEndsAt then
		return
	end
	ringingFor, ringingEndsAt = root, endsAt
	Sounds.Stop(ringing, FADE)
	ringing = nil
	local left = endsAt - now
	if left > 0 then
		-- It ends together with the white screen. A shorter flash leaves out the start.
		ringing = Sounds.Play("Blinded", nil, { Skip = math.max(BLINDED_LENGTH - left, 0) })
	end
end

-- Remembered between rounds, or an Overclock we kept would sound again in every round.
local wasReady: boolean? = nil
local readySince: number? = nil
local function updateReady(now: number)
	local root = rootOf(Players.LocalPlayer)
	local state = if root then Abilities.State(root) else nil
	if state == nil or state:GetAttribute("Agent") == nil then
		return
	end
	local ready = state:GetAttribute("OverclockReady") == true
	if not ready or wasReady == nil then
		wasReady, readySince = ready, nil
	elseif not wasReady then
		local since = readySince or now
		readySince = since
		if now >= since + READY_AFTER then
			wasReady = true
			Sounds.Play("OverclockReady")
		end
	end
end

local function pressed()
	local root = rootOf(Players.LocalPlayer)
	local state = if root then Abilities.State(root) else nil
	if root == nil or state == nil or not isAlive(root) then
		return
	end
	local usedBefore, readiedBefore = state:GetAttribute("AbilityReadyAt"), Abilities.Readied(state)
	task.delay(KEY_TIME, function()
		-- Using an ability always moves this time. Taking one in hand or putting it away changes the other.
		local same = state:GetAttribute("AbilityReadyAt") == usedBefore and Abilities.Readied(state) == readiedBefore
		if isAlive(root) and same then
			Sounds.Play("CantUse")
		end
	end)
end

function AbilitySounds.Start()
	local context = Players.LocalPlayer:WaitForChild("GameplayContext")
	for _, spec in Abilities.Actions do
		local action = context:WaitForChild(spec.Name) :: InputAction
		action.Pressed:Connect(pressed)
	end

	local folder = Workspace:WaitForChild(Zones.FolderName)
	folder.ChildAdded:Connect(zoneAdded)
	for _, part in folder:GetChildren() do
		zoneAdded(part)
	end
	RunService.PreRender:Connect(function()
		local now = time()
		updatePlayers()
		for _, zone in zones do
			updateZone(zone, now)
		end
		updateInside()
		updateBlinded(now)
		updateReady(now)
	end)
end

return AbilitySounds
