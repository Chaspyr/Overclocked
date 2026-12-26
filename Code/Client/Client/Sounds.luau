--!strict
-- Plays the sounds of SoundConfig: at a place in the world, or straight in our own ears.
-- We hear from the camera, so a spectator hears what the watched player hears. Everything goes through one volume.
-- Buildings and high cover muffle sounds, which still come from their real place. Roblox can do this itself, but it
-- bends sound around corners with almost no loss, and lets us hear it from the corner.
-- What happens on the felt of a Mute is silent for everyone, also for whoever does it.
-- The objects of a sound that ended are kept and used again, because a fight plays many short sounds.

local ContentProvider = game:GetService("ContentProvider")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local SoundService = game:GetService("SoundService")
local Workspace = game:GetService("Workspace")

local SoundConfig = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"):WaitForChild("SoundConfig"))
local Zones = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Combat"):WaitForChild("Zones"))
local Settings = require(script.Parent:WaitForChild("Settings"))

-- Up to this many studs, or a quarter of the range if that is less, a sound has its full volume.
local NEAR = 8
local CURVE_STEPS = 20
-- Higher makes sounds fade sooner with distance.
local CURVE_POWER = 1.5
-- Without a short fade, a sound that starts halfway or stops early clicks.
local SHORT_FADE = 0.05
-- Behind a wall, in decibels.
local MUFFLED_LOW = -3
local MUFFLED_MID = -9
local MUFFLED_HIGH = -24
-- So a sound doesn't jump when we walk past a corner.
local MUFFLE_TIME = 0.15
-- A second look this many studs higher, so low cover doesn't muffle.
local OVER_COVER = Vector3.new(0, 6, 0)
-- A file that hasn't loaded would otherwise keep its objects forever.
local MAX_WAIT = 20
-- With more shots of others than this at once, the quietest are left out.
local MAX_SHOTS = 24
-- A sound that starts this many studs outside its range isn't played, unless it loops.
local OUT_OF_RANGE = 10
-- How fast a shot gets quieter by itself, per second. Only to choose the quietest.
local SHOT_DECAY = 6
-- Many loud sounds at once would distort. This turns such peaks down, in decibels and seconds.
local LIMIT_LEVEL = -1
local LIMIT_RELEASE = 0.1

-- A place, or a function that tells it every frame. Nil from the function means: stay where it was.
export type Where = Vector3 | () -> Vector3?
export type Options = {
	Loop: boolean?,
	Skip: number?, -- seconds to leave out at the start
	Volume: number?, -- multiplies the volume of SoundConfig
	Speed: number?, -- 1 is normal. Higher also sounds higher
}
type Nodes = {
	Key: string,
	Player: AudioPlayer,
	Place: Attachment?,
	Muffler: AudioEqualizer?,
	Sound: Playing?, -- what these objects play now
}
export type Playing = {
	Config: SoundConfig.Sound,
	Nodes: Nodes,
	Muffled: number, -- from 0 to 1
	Audible: number, -- from 0 on the felt of a Mute to 1
	Where: Where?,
	Volume: number,
	Level: number, -- from 0 to 1, for fading
	FadeSpeed: number, -- per second, negative while it fades out
	CreatedAt: number,
}

local Sounds = {}

local playing: { [Playing]: true } = {}
local unused: { [string]: { Nodes } } = {}
local lastVersions: { [string]: number } = {}
local master: AudioFader
local wallParams: RaycastParams

local function wire(from: Instance, to: Instance)
	local new = Instance.new("Wire")
	new.SourceInstance = from
	new.TargetInstance = to
	new.Parent = to
end

local function nearOf(config: SoundConfig.Sound): number
	return math.min(NEAR, config.Range :: number / 4)
end

-- `part` goes from 0 close by to 1 at the end of the range.
local function loudnessAt(config: SoundConfig.Sound, part: number): number
	return math.max((1 - math.clamp(part, 0, 1)) ^ CURVE_POWER, config.Floor or 0)
end

local function distanceCurve(config: SoundConfig.Sound): { [number]: number }
	local near = nearOf(config)
	local curve = {}
	for step = 0, CURVE_STEPS do
		local part = step / CURVE_STEPS
		curve[near + (config.Range :: number - near) * part] = loudnessAt(config, part)
	end
	return curve
end

local function isBehindWall(position: Vector3): boolean
	local from = Workspace.CurrentCamera.CFrame.Position
	local offset = position - from
	return Workspace:Raycast(from, offset, wallParams) ~= nil
		and Workspace:Raycast(from + OVER_COVER, offset, wallParams) ~= nil
end

local function setMuffled(sound: Playing, muffled: number)
	if muffled == sound.Muffled then
		return
	end
	local muffler = sound.Nodes.Muffler :: AudioEqualizer
	sound.Muffled = muffled
	muffler.LowGain = MUFFLED_LOW * muffled
	muffler.MidGain = MUFFLED_MID * muffled
	muffler.HighGain = MUFFLED_HIGH * muffled
end

-- 0 on the felt of a Mute, and otherwise 1. Our own sounds without a place come from us.
local function audibleNow(config: SoundConfig.Sound, at: Vector3?): number
	if config.Range == nil or config.ThroughWalls or config.NeverMuted then
		return 1
	end
	return if Zones.IsMuted(at or Workspace.CurrentCamera.CFrame.Position, time()) then 0 else 1
end

local function release(sound: Playing)
	playing[sound] = nil
	local nodes = sound.Nodes
	nodes.Sound = nil
	nodes.Player:Stop()
	table.insert(unused[nodes.Key], nodes)
end

local function createNodes(id: string, key: string, config: SoundConfig.Sound, placed: boolean): Nodes
	local player = Instance.new("AudioPlayer")
	player.Name = id
	player.Asset = config.Asset
	local nodes: Nodes = { Key = key, Player = player, Place = nil, Muffler = nil, Sound = nil }
	if placed then
		local place = Instance.new("Attachment")
		place.Name = id
		place.Parent = Workspace.Terrain
		local emitter = Instance.new("AudioEmitter")
		emitter:SetDistanceAttenuation(distanceCurve(config))
		emitter.Parent = place
		if config.ThroughWalls then
			wire(player, emitter)
		else
			local muffler = Instance.new("AudioEqualizer")
			muffler.LowGain, muffler.MidGain, muffler.HighGain = 0, 0, 0
			muffler.Parent = place
			wire(player, muffler)
			wire(muffler, emitter)
			nodes.Muffler = muffler
		end
		nodes.Place = place
	else
		wire(player, master)
	end
	player.Ended:Connect(function()
		-- This event can arrive after the player has already started its next sound.
		if nodes.Sound and not player.IsPlaying then
			release(nodes.Sound)
		end
	end)
	player.Parent = SoundService
	return nodes
end

local function takeNodes(id: string, config: SoundConfig.Sound, placed: boolean): Nodes
	local key = if placed then id .. " placed" else id
	local ready = unused[key]
	if ready == nil then
		ready = {}
		unused[key] = ready
	end
	return table.remove(ready) or createNodes(id, key, config, placed)
end

-- About how loud a sound at a place is for us now.
local function heardVolume(config: SoundConfig.Sound, volume: number, at: Vector3, age: number): number
	local near = nearOf(config)
	local distance = (at - Workspace.CurrentCamera.CFrame.Position).Magnitude
	return volume * loudnessAt(config, (distance - near) / (config.Range :: number - near)) * math.exp(-SHOT_DECAY * age)
end

-- Stops the quietest shot if there are too many. False if the new one is the quietest itself.
local function makeRoomForShot(config: SoundConfig.Sound, volume: number, at: Vector3): boolean
	local count = 0
	local quietest: Playing? = nil
	local lowest = heardVolume(config, volume, at, 0)
	for sound in playing do
		local place = sound.Nodes.Place
		if sound.Config.Shot and place and sound.FadeSpeed >= 0 then
			count += 1
			local heard = heardVolume(sound.Config, sound.Volume, place.WorldPosition, os.clock() - sound.CreatedAt)
			if heard < lowest then
				quietest, lowest = sound, heard
			end
		end
	end
	if count < MAX_SHOTS then
		return true
	end
	Sounds.Stop(quietest)
	return quietest ~= nil
end

-- Without `where`, only we hear it. Returns nil if nothing plays.
function Sounds.Play(id: string, where: Where?, options: Options?): Playing?
	local config = SoundConfig[id]
	assert(config, `No sound is called {id}`)
	if config.Asset == "" then
		return nil
	end
	local chosen: Options = options or {}
	local skip = chosen.Skip or 0
	local volume = config.Volume * (chosen.Volume or 1)
	local at = if typeof(where) == "function" then where() or Vector3.zero else where
	if at then
		local distance = (at - Workspace.CurrentCamera.CFrame.Position).Magnitude
		local canHear = chosen.Loop or config.Floor or distance < config.Range :: number + OUT_OF_RANGE
		if not canHear or (config.Shot and not makeRoomForShot(config, volume, at)) then
			return nil
		end
	end

	local nodes = takeNodes(id, config, at ~= nil)
	local softStart = chosen.Loop == true or skip > 0
	local sound: Playing = {
		Config = config,
		Nodes = nodes,
		Muffled = -1, -- not set yet
		Audible = audibleNow(config, at),
		Where = where,
		Volume = volume,
		Level = if softStart then 0 else 1,
		FadeSpeed = if softStart then 1 / SHORT_FADE else 0,
		CreatedAt = os.clock(),
	}
	nodes.Sound = sound
	playing[sound] = true
	if nodes.Place and at then
		nodes.Place.WorldPosition = at
		if nodes.Muffler then
			setMuffled(sound, if isBehindWall(at) then 1 else 0)
		end
	end
	local player = nodes.Player
	player.Looping = chosen.Loop == true
	player.PlaybackSpeed = chosen.Speed or 1
	player.Volume = sound.Volume * sound.Level * sound.Audible
	player.TimePosition = skip
	player:Play()
	return sound
end

-- Plays one of the versions of a sound (`name` with a number behind it), but never the same one twice in a row.
function Sounds.PlayVersion(name: string, where: Where?, options: Options?): Playing?
	local count = 0
	while SoundConfig[name .. count + 1] do
		count += 1
	end
	if count < 2 then
		return Sounds.Play(if count == 1 then name .. 1 else name, where, options)
	end
	local last = lastVersions[name]
	local version = if last then (last + math.random(0, count - 2)) % count + 1 else math.random(count)
	lastVersions[name] = version
	return Sounds.Play(name .. version, where, options)
end

-- Fades out in `duration` seconds. Does nothing for a sound that is already gone.
function Sounds.Stop(sound: Playing?, duration: number?)
	if sound and playing[sound] then
		sound.FadeSpeed = -1 / math.max(duration or 0, SHORT_FADE)
	end
end

local function update(deltaTime: number)
	-- Hearing isn't linear, so half on the slider also sounds like about half.
	master.Volume = ((tonumber(Settings.Get("Volume")) or 100) / 100) ^ 2
	for sound in playing do
		local nodes = sound.Nodes
		local late = os.clock() - sound.CreatedAt > MAX_WAIT
		if sound.FadeSpeed ~= 0 then
			sound.Level = math.clamp(sound.Level + sound.FadeSpeed * deltaTime, 0, 1)
		end
		if (sound.Level == 0 and sound.FadeSpeed < 0) or (late and not nodes.Player.Looping) then
			release(sound)
			continue
		end
		local place = nodes.Place
		local position = if typeof(sound.Where) == "function" then sound.Where() else nil
		if place and position then
			place.WorldPosition = position
		end
		local audible = audibleNow(sound.Config, if place then place.WorldPosition else nil)
		local fade = deltaTime / SHORT_FADE
		sound.Audible += math.clamp(audible - sound.Audible, -fade, fade)
		nodes.Player.Volume = sound.Volume * sound.Level * sound.Audible
		if place and nodes.Muffler then
			local goal = if isBehindWall(place.WorldPosition) then 1 else 0
			local step = deltaTime / MUFFLE_TIME
			setMuffled(sound, sound.Muffled + math.clamp(goal - sound.Muffled, -step, step))
		end
	end
end

local function listenFromCamera(listener: AudioListener)
	listener.Parent = Workspace.CurrentCamera
end

function Sounds.Start()
	-- Like a bullet, a sound ignores the walls that only stop players, because of the collision group.
	wallParams = RaycastParams.new()
	wallParams.FilterType = Enum.RaycastFilterType.Include
	wallParams.FilterDescendantsInstances = { Workspace:WaitForChild("Map") }
	master = Instance.new("AudioFader")
	master.Name = "MasterVolume"
	local limiter = Instance.new("AudioLimiter")
	limiter.MaxLevel = LIMIT_LEVEL
	limiter.Release = LIMIT_RELEASE
	local output = Instance.new("AudioDeviceOutput")
	-- SoundService.DefaultListenerLocation is None, because Roblox's own listener would skip our volume.
	local listener = Instance.new("AudioListener")
	wire(listener, master)
	wire(master, limiter)
	wire(limiter, output)
	output.Parent = SoundService
	limiter.Parent = SoundService
	master.Parent = SoundService
	listenFromCamera(listener)
	Workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(function()
		listenFromCamera(listener)
	end)

	RunService.PreRender:Connect(update)

	-- These stay, so every sound is ready the moment it is needed.
	local loaded = Instance.new("Folder")
	loaded.Name = "LoadedSounds"
	for id, sound in SoundConfig do
		if sound.Asset ~= "" then
			local player = Instance.new("AudioPlayer")
			player.Name = id
			player.Asset = sound.Asset
			player.Parent = loaded
		end
	end
	loaded.Parent = SoundService
	task.spawn(function()
		ContentProvider:PreloadAsync(loaded:GetChildren())
	end)
end

return Sounds
