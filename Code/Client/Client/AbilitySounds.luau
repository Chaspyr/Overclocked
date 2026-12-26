--!strict
-- Decides when the sounds of abilities play. Only reads the simulation, so it changes nothing for anyone.
-- What we do ourselves sounds at once: a Dash, Redline, Refresh and going back to a tape. That of others sounds at the
-- moment we see it, see ViewLag. ThrownView plays the sounds of thrown abilities, WallView that of a breaking Barrier,
-- LoopView those of the tape, ByteView those of mice and speakers, BranchView those of plants and cables, and Marks those of
-- being caught.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local AbilityAim = require(Shared:WaitForChild("Combat"):WaitForChild("AbilityAim"))
local Abilities = require(Shared:WaitForChild("Simulation"):WaitForChild("Abilities"))
local AbilityConfig = require(Shared:WaitForChild("Config"):WaitForChild("AbilityConfig"))
local Loadout = require(Shared:WaitForChild("Combat"):WaitForChild("Loadout"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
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
-- A Safe Mode ends for several players at about the same time. That is one sound, from the closest of them.
local SAME_SAFE_MODE = 0.5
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
	Refreshing: boolean,
	RefreshEndsAt: number,
	RefreshedAt: number,
	ReturnStartedAt: number,
	Return: Sounds.Playing?,
	Protected: boolean, -- by a Safe Mode
}
type Zone = { Part: BasePart, Kind: string, StartsAt: number, EndsAt: number, Lies: boolean, Loop: Sounds.Playing? }

local AbilitySounds = {}

local watched: { [Humanoid]: Watched } = {}
local zones: { [Instance]: Zone } = {}
local safeModeEndedAt = -math.huge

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

local function updateRefresh(state: Humanoid, seen: Watched, where: Sounds.Where?, now: number)
	local endsAt = state:GetAttribute("RefreshEndsAt") or 0
	local alive = isAlive(seen.Root)
	if endsAt > seen.RefreshEndsAt + SAME then
		if now >= endsAt - AbilityConfig.Refresh.Time and now < endsAt and alive then
			seen.Refreshing = true
			seen.RefreshEndsAt = endsAt
			Sounds.Play("Refresh", where)
		end
	elseif endsAt < seen.RefreshEndsAt - SAME then
		-- The server decided it never started.
		seen.Refreshing = false
	elseif seen.Refreshing and (now >= endsAt or not alive) then
		seen.Refreshing = false
		Sounds.Play("RefreshEnd", if where and not alive then seen.Root.Position else where)
	end
	-- The server sets this for every elimination that refreshes him.
	local refreshedAt = state:GetAttribute("RefreshedAt") or 0
	if refreshedAt > seen.RefreshedAt and now >= refreshedAt then
		seen.RefreshedAt = refreshedAt
		if now < refreshedAt + TOO_LATE then
			Sounds.Play("RefreshHeal", where)
		end
	end
end

-- It comes from the tape, so whoever waits there hears that Loop is on his way. He lands during the sound.
local function updateReturn(state: Humanoid, seen: Watched, isOwn: boolean, now: number)
	local returnAt = state:GetAttribute("UndoReturnAt") or 0
	if returnAt == 0 then
		-- He started to plant or defuse, or his tape broke.
		Sounds.Stop(seen.Return, FADE)
		seen.Return = nil
		return
	end
	local startsAt = returnAt - AbilityConfig.Undo.ReturnDelay
	if startsAt > seen.ReturnStartedAt + SAME and now >= startsAt then
		seen.ReturnStartedAt = startsAt
		if now < startsAt + TOO_LATE then
			seen.Return = Sounds.Play("UndoReturn", if isOwn then nil else state:GetAttribute("UndoAt"))
		end
	end
end

-- Whether the extra protection of this player ends now, because its time is over or because it is shot away.
local function losesProtection(state: Humanoid, seen: Watched, now: number): boolean
	local before = seen.Protected
	seen.Protected = isAlive(seen.Root) and Abilities.ExtraShield(state, now) > 0
	return before and not seen.Protected
end

local function updatePlayers()
	local ears = Workspace.CurrentCamera.CFrame.Position
	local closest, endedAt: Vector3? = math.huge, nil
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
				Refreshing = false,
				RefreshEndsAt = state:GetAttribute("RefreshEndsAt") or 0,
				RefreshedAt = state:GetAttribute("RefreshedAt") or 0,
				ReturnStartedAt = -math.huge,
				Return = nil,
				Protected = false,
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
		updateRefresh(state, seen, where, now)
		updateReturn(state, seen, isOwn, now)
		if losesProtection(state, seen, now) then
			local away = if isOwn then 0 else (root.Position - ears).Magnitude
			if away < closest then
				closest, endedAt = away, root.Position
			end
		end
	end
	-- Our own is the closest, and has no place.
	if endedAt and time() > safeModeEndedAt + SAME_SAFE_MODE and not MatchState.IsClearing(time()) then
		safeModeEndedAt = time()
		Sounds.Play("SafeModeEnd", if closest == 0 then nil else endedAt)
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
	if kind == "Coolant" or kind == "Mute" then
		-- The largest crack belongs at the moment the slowing starts, and the end of the chord at the moment the felt
		-- starts to silence. So leave out what we are late.
		local age = late + AbilityConfig[kind].Delay
		if age < TOO_LATE then
			local id = if kind == "Coolant" then "CoolantStart" else kind
			Sounds.Play(id, part.Position + ABOVE_GROUND, { Skip = math.max(age, 0) })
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
	elseif kind == "PacketLoss" then
		if late < TOO_LATE then
			-- It moves along with the front of the wave.
			Sounds.Play(kind, function()
				local front = (time() - zone.StartsAt) * AbilityConfig.PacketLoss.Speed
				return if part.Parent then part.CFrame * Vector3.new(0, 2, part.Size.Z / 2 - front) else nil
			end)
		end
	elseif kind == "Barrier" then
		-- It starts to stop things once it has unfolded, but the sound belongs to the unfolding.
		if late + AbilityConfig.Barrier.UnfoldTime < TOO_LATE then
			Sounds.Play(kind, part.Position)
		end
	elseif kind == "Firewall" or kind == "Tripwire" or kind == "PopUp" then
		if late < TOO_LATE then
			Sounds.Play(kind, part.Position)
		end
	elseif kind == "Kick" or kind == "Incognito" then
		if late < TOO_LATE then
			Sounds.Play(kind, part.Position + ABOVE_GROUND)
		end
	elseif kind == "Multitask" or kind == "SafeMode" then
		if late < TOO_LATE then
			Sounds.Play(kind, part.Position)
		end
	end
end

local function updateZone(zone: Zone, now: number)
	local part = zone.Part
	local kind = zone.Kind
	if kind == "Coolant" and not zone.Lies and now >= zone.StartsAt then
		zone.Lies = true
		zone.Loop = Sounds.Play("CoolantLies", part.Position + ABOVE_GROUND, { Skip = now - zone.StartsAt })
	end
	-- FieldView also hides the ice and the felt at their end, without waiting for the server to remove the part.
	local removed = part.Parent == nil
	if not removed and not ((kind == "Coolant" or kind == "Mute") and now >= zone.EndsAt) then
		return
	end
	zones[part] = nil
	Sounds.Stop(zone.Loop, FADE)
	-- Someone can close a sign before its end. A new round starts with buying, and removes it without a sound.
	local closed = kind == "PopUp" and not MatchState.IsClearing(time())
	if now < zone.EndsAt - END_MARGIN and not closed then
		return
	end
	if kind == "Coolant" then
		Sounds.Play("CoolantEnd", part.Position + ABOVE_GROUND)
	elseif kind == "Vapor" then
		Sounds.Play("VaporEnd", part.Position)
	elseif kind == "Blackout" then
		Sounds.Play("BlackoutEnd", closestPoint(part))
	elseif kind == "Firewall" then
		Sounds.Play("FirewallEnd", part.Position)
	elseif kind == "PopUp" then
		Sounds.Play("PopUpClosed", part.Position)
	elseif kind == "Mute" or kind == "Incognito" then
		Sounds.Play(kind .. "End", part.Position + ABOVE_GROUND)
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

-- Trying to place the ability in hand where that is not possible.
local function confirmed()
	local root = rootOf(Players.LocalPlayer)
	local ability = if root and isAlive(root) then Loadout.Ability(root) else nil
	if root and ability and ability.Aim == "Place" then
		if AbilityAim.Place(ability.Id, AbilityAim.Eye(root), Workspace.CurrentCamera.CFrame.LookVector) == nil then
			Sounds.Play("CantUse")
		end
	end
end

function AbilitySounds.Start()
	local context = Players.LocalPlayer:WaitForChild("GameplayContext")
	local fire = context:WaitForChild("FireAction") :: InputAction
	fire.Pressed:Connect(confirmed)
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
