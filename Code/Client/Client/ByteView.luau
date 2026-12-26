--!strict
-- Draws the wind-up mice and the speakers of Byte, and plays their sounds. Everyone hears the fake sounds of a speaker as
-- if they were real. His team sees a sign above it, also through walls, so they aren't fooled.
-- The server decides what a mouse finds, see Mice. The thrown speaker is drawn by ThrownView.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Weapons = require(Shared:WaitForChild("Config"):WaitForChild("Weapons"))
local Zones = require(Shared:WaitForChild("Combat"):WaitForChild("Zones"))
local Effects = require(script.Parent:WaitForChild("Effects"))
local GunSounds = require(script.Parent:WaitForChild("GunSounds"))
local MoveSounds = require(script.Parent:WaitForChild("MoveSounds"))
local OtherPlayers = require(script.Parent:WaitForChild("OtherPlayers"))
local Sounds = require(script.Parent:WaitForChild("Sounds"))
local Style = require(script.Parent:WaitForChild("Style"))

-- Darker than the accent of Byte, because the glow makes it lighter.
local SPARK_COLOR = Color3.fromHex("C483BE")
-- Something that disappears this long before its end was shot.
local END_MARGIN = 0.15
local FOLLOW_SPEED = 20 -- how quickly a mouse follows the server's part, which moves in small jumps
-- The key on its back turns while it drives.
local KEY_TURNS_PER_STUD = 0.08
-- A mouse that holds on sits against a foot.
local AT_FOOT = Vector3.new(0.7, -3, -0.9)
-- Together, the five mice of a Multitask are about as loud as one mouse and a little more. Each starts somewhere else in
-- the sound, or they would tick as one.
local ONE_OF_FIVE = 0.55
local DRIVE_LENGTH = 2
local DRIVE_FADE = 0.1
local SIGN_ABOVE = Vector3.new(0, 1.6, 0)
local SIGN_SIZE = 12

-- A fake shot comes from as high as that of a player.
local SHOT_HEIGHT = Vector3.new(0, 3, 0)
-- How many shots or steps follow each other, and the seconds until the next ones.
local BURST, BURST_PAUSE = NumberRange.new(3, 8), NumberRange.new(0.5, 1.1)
local SINGLES, SINGLES_PAUSE = NumberRange.new(2, 4), NumberRange.new(0.6, 1.2)
local STEPS, STEPS_PAUSE = NumberRange.new(5, 10), NumberRange.new(0.3, 0.9)
-- Nobody fires single shots as fast as the gun can.
local SINGLE_DELAY = NumberRange.new(1.1, 1.8)
-- We hear of a speaker a moment after it started. If it skipped or squeezed the first sounds, they would give it away, so
-- it starts when we first see it. Someone who joined much later doesn't hear what is over.
local JUST_STARTED = 1
local TOO_LATE = 0.2

type Mouse = {
	Part: BasePart,
	Model: Model,
	At: CFrame,
	Key: BasePart,
	KeyAt: CFrame,
	KeyTurn: number,
	Drive: Sounds.Playing?,
}
type Speaker = {
	Part: BasePart,
	Model: Model,
	Sign: TextLabel,
	Weapon: Weapons.Weapon,
	StartedAt: number,
	Cues: { number }, -- seconds after StartedAt
	Next: number,
}

local ByteView = {}

local models = ReplicatedStorage:WaitForChild("EffectModels")
local mice: { [Instance]: Mouse } = {}
local speakers: { [Instance]: Speaker } = {}
local screen: Frame

local function between(random: Random, range: NumberRange): number
	return random:NextNumber(range.Min, range.Max)
end

-- When a speaker makes a sound, in seconds after it starts. The same for everyone, because they have the same seed.
local function plan(weapon: Weapons.Weapon, seed: number, length: number): { number }
	local random = Random.new(seed)
	local count, pause = if weapon.Automatic then BURST else SINGLES, if weapon.Automatic then BURST_PAUSE else SINGLES_PAUSE
	if weapon.Melee then
		count, pause = STEPS, STEPS_PAUSE
	end
	local cues: { number } = {}
	local at = 0
	while true do
		for _ = 1, random:NextInteger(count.Min, count.Max) do
			if at >= length then
				return cues
			end
			table.insert(cues, at)
			if weapon.Melee then
				at += MoveSounds.Stride / weapon.RunSpeed
			else
				at += (if weapon.Automatic then 1 else between(random, SINGLE_DELAY)) / weapon.FireRate
			end
		end
		at += between(random, pause)
	end
end

local function wasShot(part: BasePart): boolean
	return time() < (part:GetAttribute("EndsAt") or math.huge) - END_MARGIN and not MatchState.IsClearing(time())
end

local function added(part: Instance)
	local kind = part:GetAttribute("Kind")
	if not part:IsA("BasePart") or mice[part] or speakers[part] then
		return
	elseif kind == "Mouse" then
		local model = (models:WaitForChild("Mouse") :: Model):Clone()
		model.Name = "WindUpMouse"
		local key = model:WaitForChild("Key") :: BasePart
		local keyAt = model:GetPivot():ToObjectSpace(key.CFrame)
		model:PivotTo(part.CFrame)
		model.Parent = Workspace
		mice[part] = {
			Part = part,
			Model = model,
			At = part.CFrame,
			Key = key,
			KeyAt = keyAt,
			KeyTurn = 0,
			Drive = nil,
		}
	elseif kind == "Speaker" then
		local model = (models:WaitForChild("Playback") :: Model):Clone()
		model.Name = "Speaker"
		local below = (part.Size.Y - model:GetExtentsSize().Y) / 2
		model:PivotTo(part.CFrame * CFrame.new(0, -below, 0))
		model.Parent = Workspace

		local sign = Instance.new("TextLabel")
		sign.Name = "SpeakerSign"
		sign.AnchorPoint = Vector2.new(0.5, 1)
		sign.AutomaticSize = Enum.AutomaticSize.XY
		sign.BackgroundTransparency = 1
		sign.Font = Style.Font
		sign.Text = "FAKE SOUND"
		sign.TextColor3 = OtherPlayers.AllyTextColor
		sign.TextSize = SIGN_SIZE
		sign.TextStrokeTransparency = Style.HudStroke
		sign.Visible = false
		sign.Parent = screen

		local startsAt, endsAt = part:GetAttribute("StartsAt"), part:GetAttribute("EndsAt")
		local weapon = Weapons[part:GetAttribute("Weapon")] or Weapons.Bayonet
		speakers[part] = {
			Part = part,
			Model = model,
			Sign = sign,
			Weapon = weapon,
			StartedAt = if time() - startsAt < JUST_STARTED then time() else startsAt,
			Cues = plan(weapon, part:GetAttribute("Seed"), endsAt - startsAt),
			Next = 1,
		}
	end
end

-- Where a mouse that holds on to someone sits, on the body that we see.
local function atFoot(part: BasePart): CFrame?
	local player = Players:GetPlayerByUserId(part:GetAttribute("HolderId") or 0)
	local root = player and player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	return if root then root.CFrame * CFrame.new(AT_FOOT + Vector3.new(0, part.Size.Y / 2, 0)) else nil
end

-- It has an end once it stands still or holds on to someone. One that drives on after an enemy loses its end again.
local function updateDrive(mouse: Mouse)
	local part = mouse.Part
	local drives = part.Parent ~= nil and part:GetAttribute("EndsAt") == nil
	if drives and mouse.Drive == nil then
		mouse.Drive = Sounds.Play("MouseDrive", function()
			return mouse.At.Position
		end, {
			Loop = true,
			Skip = math.random() * DRIVE_LENGTH,
			Volume = if part:GetAttribute("Ability") == "Multitask" then ONE_OF_FIVE else 1,
		})
	elseif not drives and mouse.Drive then
		Sounds.Stop(mouse.Drive, DRIVE_FADE)
		mouse.Drive = nil
	end
end

local function updateMouse(mouse: Mouse, deltaTime: number)
	local part = mouse.Part
	updateDrive(mouse)
	if part.Parent == nil then
		mice[part] = nil
		mouse.Model:Destroy()
		if wasShot(part) then
			Effects.Sparks(part.Position, SPARK_COLOR)
			Sounds.Play("MouseBroken", part.Position)
		end
		return
	end
	local foot, before = atFoot(part), mouse.At
	mouse.At = foot or before:Lerp(part.CFrame, 1 - math.exp(-FOLLOW_SPEED * deltaTime))
	mouse.Model:PivotTo(mouse.At)
	if foot == nil then
		mouse.KeyTurn += (mouse.At.Position - before.Position).Magnitude * KEY_TURNS_PER_STUD * 2 * math.pi
	end
	mouse.Key.CFrame = mouse.At * mouse.KeyAt * CFrame.Angles(0, mouse.KeyTurn, 0)
end

local function updateSpeaker(speaker: Speaker)
	local part = speaker.Part
	if part.Parent == nil then
		speakers[part] = nil
		speaker.Model:Destroy()
		speaker.Sign:Destroy()
		if wasShot(part) then
			Effects.Sparks(part.Position, SPARK_COLOR)
			Sounds.Play("PlaybackBroken", part.Position)
		end
		return
	end

	local owner = Players:GetPlayerByUserId(part:GetAttribute("OwnerId"))
	local isOurs = owner ~= nil and (owner == Players.LocalPlayer or OtherPlayers.IsTeammate(owner))
	local point = Workspace.CurrentCamera:WorldToViewportPoint(part.Position + SIGN_ABOVE)
	speaker.Sign.Visible = isOurs and point.Z > 0
	speaker.Sign.Position = Style.FromViewport(Vector2.new(point.X, point.Y))

	local age = time() - speaker.StartedAt
	while speaker.Cues[speaker.Next] and speaker.Cues[speaker.Next] <= age do
		local late = age - speaker.Cues[speaker.Next]
		speaker.Next += 1
		if late < TOO_LATE then
			local floor = part.Position - Vector3.new(0, part.Size.Y / 2, 0)
			if speaker.Weapon.Melee then
				MoveSounds.Fake(floor)
			else
				GunSounds.Fake(speaker.Weapon, floor + SHOT_HEIGHT)
			end
		end
	end
end

function ByteView.Start()
	local gui, frame = Style.Screen("SpeakerSigns")
	screen = frame
	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")

	local objects = Workspace:WaitForChild(Zones.ObjectsFolderName)
	objects.ChildAdded:Connect(added)
	for _, part in objects:GetChildren() do
		added(part)
	end
	-- After the camera has moved, or a sign would trail behind.
	RunService:BindToRenderStep("ByteView", Enum.RenderPriority.Last.Value, function(deltaTime)
		for _, mouse in mice do
			updateMouse(mouse, deltaTime)
		end
		for _, speaker in speakers do
			updateSpeaker(speaker)
		end
	end)
end

return ByteView
