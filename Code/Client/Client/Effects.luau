--!strict
-- The bomb blast, the flash of a Strobe, the ring of a scan or a Jolt, the air of a Kick, the sparks of a captured orb, and the squares of an
-- eliminated player or a broken wall, built from the shapes in ReplicatedStorage.EffectModels.
-- Only a picture: the server decides who is hit or blinded.

local ContentProvider = game:GetService("ContentProvider")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local MatchConfig = require(Shared:WaitForChild("Config"):WaitForChild("MatchConfig"))
local Style = require(script.Parent:WaitForChild("Style"))

-- After this, nothing is left of them.
local BLAST_TIME = 1.6
local FLASH_TIME = 0.5
local ORB_TIME = 0.6
local ELIMINATED_TIME = 0.7
local RIPPLE_TIME = 0.45
local SPARKS_TIME = 0.5
local KICK_TIME = 0.4

local ORANGE = Color3.fromHex("FF7A1A")
local LIGHT_ORANGE = Color3.fromHex("FFB561")
local CREAM = Color3.fromHex("F5EDDC")
-- Darker than it looks, because the glow makes it lighter.
local YELLOW = Color3.fromHex("D9AE55")
local PUFF_COLORS = { Color3.fromHex("3B4152"), Color3.fromHex("555B6A"), Color3.fromHex("6B7180"), ORANGE }

local PUFFS = 20
local SPARKS = 28
local FLASH_SPARKS = 14
local ORB_SPARKS = 10
local ELIMINATED_SPARKS = 10
local SMALL_SPARKS = 10
local KICK_PUFFS = 16
local WALL_SQUARES = 60
-- For every part of the body, and one more per this many cubic studs.
local STUDS_PER_SQUARE = 0.35
local ACCENT_EVERY = 5 -- one of this many squares has the accent color
local SQUARE_GRAVITY = 25
local SPARK_GRAVITY = 70
-- How far below the bomb to look for the ground.
local GROUND_REACH = 12
-- Roblox doesn't allow a size of zero.
local SMALLEST = 0.05

type Update = (part: BasePart, age: number) -> ()
type Add = (shape: string, color: Color3, update: Update) -> BasePart
-- A part of the body of an eliminated player.
export type Piece = { At: CFrame, Size: Vector3, Color: Color3 }

local Effects = {}

local models = ReplicatedStorage:WaitForChild("EffectModels")
local random = Random.new()

-- The only shape without a model.
local square = Instance.new("Part")
square.Anchored = true
square.CanCollide = false
square.CanQuery = false
square.CanTouch = false
square.CastShadow = false
square.Material = Enum.Material.SmoothPlastic

-- Goes from 0 to 1 until `grown`, fast at first. Stays there until `shrinks`, then goes back to 0 at `gone`.
local function pop(age: number, grown: number, shrinks: number, gone: number): number
	if age < grown then
		return 1 - (1 - age / grown) ^ 3
	end
	local left = math.clamp((gone - age) / (gone - shrinks), 0, 1)
	return left * left * (3 - 2 * left)
end

local function resize(part: BasePart, size: Vector3)
	part.Size = size:Max(Vector3.one * SMALLEST)
end

local function randomTurn(): CFrame
	return CFrame.Angles(random:NextNumber(0, math.pi * 2), random:NextNumber(0, math.pi * 2), 0)
end

-- Away from the ground, at least `lowest` and at most `highest` degrees up.
local function randomDirection(lowest: number, highest: number): Vector3
	local up = math.rad(random:NextNumber(lowest, highest))
	local around = random:NextNumber(0, math.pi * 2)
	return Vector3.new(math.cos(around) * math.cos(up), math.sin(up), math.sin(around) * math.cos(up))
end

local function burst(center: Vector3, size: number, grown: number, gone: number): Update
	local turn = randomTurn()
	return function(part, age)
		resize(part, Vector3.one * size * pop(age, grown, grown * 1.4, gone))
		part.CFrame = CFrame.new(center) * turn * CFrame.Angles(0, age * 2, 0)
	end
end

-- Grows to exactly the radius in which players are eliminated.
local function ring(ground: Vector3): Update
	return function(part, age)
		local width = 2 * MatchConfig.BlastRadius * math.min(1, pop(age, 0.4, 2, 3))
		local height = 3.5 * (1 - math.clamp((age - 0.2) / 0.5, 0, 1))
		resize(part, Vector3.new(width, height, width))
		part.CFrame = CFrame.new(ground + Vector3.new(0, height / 2, 0))
		part.Transparency = if height > 0 then 0 else 1
	end
end

local function puff(center: Vector3): Update
	local direction, turn = randomDirection(5, 70), randomTurn()
	local distance, size = random:NextNumber(5, 20), random:NextNumber(7, 14)
	local spin, gone = random:NextNumber(-1, 1), random:NextNumber(1.1, BLAST_TIME)
	return function(part, age)
		local out = distance * (1 - math.exp(-age * 7))
		resize(part, Vector3.one * size * pop(age, 0.25, 0.5, gone))
		part.CFrame = CFrame.new(center + direction * out + Vector3.new(0, age * 3, 0))
			* turn
			* CFrame.Angles(0, age * spin, 0)
	end
end

local function spark(center: Vector3, direction: Vector3, power: number, size: number, gone: number): Update
	local speed = direction * random:NextNumber(0.5, 1) * power
	return function(part, age)
		local velocity = speed - Vector3.new(0, SPARK_GRAVITY * age, 0)
		local position = center + speed * age - Vector3.new(0, SPARK_GRAVITY / 2 * age * age, 0)
		local scale = size * pop(age, 0.05, 0.3, gone)
		resize(part, Vector3.new(0.4, 0.4, 2) * scale)
		part.CFrame = CFrame.lookAlong(position, velocity)
	end
end

-- Starts somewhere in the piece of the body, and drifts away from the middle of the player.
local function fragment(piece: Piece, middle: Vector3): Update
	local inside = Vector3.new(random:NextNumber(-0.5, 0.5), random:NextNumber(-0.5, 0.5), random:NextNumber(-0.5, 0.5))
	local start = piece.At * CFrame.new(inside * piece.Size)
	local out = (start.Position - middle) * Vector3.new(1, 0.5, 1)
	local speed = out * random:NextNumber(3, 7) + Vector3.new(0, random:NextNumber(1, 6), 0)
	local size, gone = random:NextNumber(0.25, 0.5), random:NextNumber(0.35, ELIMINATED_TIME)
	local spin = Vector3.new(random:NextNumber(-6, 6), random:NextNumber(-6, 6), 0)
	return function(part, age)
		resize(part, Vector3.new(1, 1, 0.4) * size * pop(age, 0, 0.1, gone))
		part.CFrame = CFrame.new(speed * age - Vector3.new(0, SQUARE_GRAVITY / 2 * age * age, 0))
			* start
			* CFrame.Angles(spin.X * age, spin.Y * age, 0)
	end
end

local function groundBelow(position: Vector3): Vector3
	local hit = Workspace:Raycast(position + Vector3.yAxis, Vector3.new(0, -GROUND_REACH, 0))
	return if hit then hit.Position else position
end

-- Makes the parts and moves them every frame, until duration has passed.
local function play(name: string, duration: number, build: (add: Add) -> ())
	local folder = Instance.new("Folder")
	folder.Name = name
	local updates: { [BasePart]: Update } = {}
	build(function(shape, color, update)
		local part = if shape == "Square" then square:Clone() else (models:WaitForChild(shape) :: BasePart):Clone()
		part.Color = color
		update(part, 0)
		part.Parent = folder
		updates[part] = update
		return part
	end)
	folder.Parent = Workspace

	local start = os.clock()
	local connection: RBXScriptConnection
	connection = RunService.PreRender:Connect(function()
		local age = os.clock() - start
		if age >= duration then
			connection:Disconnect()
			folder:Destroy()
			return
		end
		for part, update in updates do
			update(part, age)
		end
	end)
end

function Effects.Blast(position: Vector3)
	local ground = groundBelow(position)
	local center = ground + Vector3.new(0, 4, 0)
	play("Blast", BLAST_TIME, function(add)
		add("Ring", CREAM, ring(ground))
		-- The smaller, lighter one sticks out between the points of the other.
		add("Burst", ORANGE, burst(center, 30, 0.14, 0.6))
		add("Burst", LIGHT_ORANGE, burst(center, 25, 0.14, 0.5))
		for index = 1, PUFFS do
			add("Puff", PUFF_COLORS[index % #PUFF_COLORS + 1], puff(center))
		end
		for index = 1, SPARKS do
			local size, gone = random:NextNumber(1.5, 3), random:NextNumber(0.6, 1.1)
			add("Spark", if index % 2 == 0 then ORANGE else LIGHT_ORANGE, spark(center, randomDirection(10, 80), 90, size, gone))
		end
	end)
end

function Effects.Flash(position: Vector3)
	play("Flash", FLASH_TIME, function(add)
		-- Everything glows, or the flash would look brown in the shade.
		local function glow(shape: string, color: Color3, update: Update)
			add(shape, color, update).Material = Enum.Material.Neon
		end
		glow("Burst", CREAM, burst(position, 5.6, 0.05, 0.3))
		glow("Burst", YELLOW, burst(position, 6, 0.07, 0.35))
		for _ = 1, FLASH_SPARKS do
			local size, gone = random:NextNumber(0.6, 1.2), random:NextNumber(0.3, FLASH_TIME)
			glow("Spark", YELLOW, spark(position, randomDirection(-20, 90), 45, size, gone))
		end
	end)
end

-- Small, because the player who captured it stands right in front of it.
function Effects.OrbTaken(position: Vector3)
	play("OrbTaken", ORB_TIME, function(add)
		add("Burst", Style.GlowingGreen, burst(position, 1.6, 0.06, 0.2)).Material = Enum.Material.Neon
		for _ = 1, ORB_SPARKS do
			local size, gone = random:NextNumber(0.15, 0.3), random:NextNumber(0.35, ORB_TIME)
			add("Spark", Style.GlowingGreen, spark(position, randomDirection(0, 80), 16, size, gone)).Material = Enum.Material.Neon
		end
	end)
end

-- Small and short, so it never hides another player.
function Effects.Eliminated(middle: Vector3, pieces: { Piece }, accent: Color3, sparkColor: Color3)
	play("Eliminated", ELIMINATED_TIME, function(add)
		local count = 0
		for _, piece in pieces do
			local volume = piece.Size.X * piece.Size.Y * piece.Size.Z
			for _ = 1, 1 + volume // STUDS_PER_SQUARE do
				count += 1
				add("Square", if count % ACCENT_EVERY == 0 then accent else piece.Color, fragment(piece, middle))
			end
		end
		for _ = 1, ELIMINATED_SPARKS do
			local size, gone = random:NextNumber(0.3, 0.55), random:NextNumber(0.3, 0.55)
			add("Spark", sparkColor, spark(middle, randomDirection(-10, 80), 26, size, gone)).Material = Enum.Material.Neon
		end
	end)
end

-- A thin glowing ring that grows to adius around the up direction of t.
function Effects.Ripple(at: CFrame, radius: number, color: Color3)
	play("Ripple", RIPPLE_TIME, function(add)
		add("Ring", color, function(part, age)
			local grown = 1 - (1 - age / RIPPLE_TIME) ^ 3
			resize(part, Vector3.new(2 * radius * grown, 0.5 * (1 - grown), 2 * radius * grown))
			part.CFrame = at
			part.Transparency = grown ^ 4
		end).Material = Enum.Material.Neon
	end)
end

-- Small puffs of air that fly over the area a Kick reaches. They stay low, so nobody loses sight of anyone.
-- `lines` are where they start and end.
function Effects.Kick(lines: { { From: Vector3, To: Vector3 } }, color: Color3)
	play("Kick", KICK_TIME, function(add)
		for index = 1, KICK_PUFFS do
			local line = lines[(index - 1) % #lines + 1]
			local above = Vector3.new(0, random:NextNumber(0.4, 2), 0)
			local reach, size, turn = random:NextNumber(0.5, 1), random:NextNumber(0.8, 1.6), randomTurn()
			add("Puff", if index % 3 == 0 then color else CREAM, function(part, age)
				local gone = age / KICK_TIME
				resize(part, Vector3.one * size * pop(gone, 0.3, 0.4, 1))
				part.CFrame = CFrame.new(line.From:Lerp(line.To, reach * (1 - (1 - gone) ^ 2)) + above) * turn
			end)
		end
	end)
end

function Effects.Sparks(position: Vector3, color: Color3)
	play("Sparks", SPARKS_TIME, function(add)
		for _ = 1, SMALL_SPARKS do
			local size, gone = random:NextNumber(0.3, 0.6), random:NextNumber(0.3, SPARKS_TIME)
			add("Spark", color, spark(position, randomDirection(0, 85), 24, size, gone)).Material = Enum.Material.Neon
		end
	end)
end

-- A wall that falls apart into squares.
function Effects.Broken(at: CFrame, size: Vector3, color: Color3, accent: Color3)
	play("Broken", ELIMINATED_TIME, function(add)
		local piece = { At = at, Size = size, Color = color }
		for index = 1, WALL_SQUARES do
			add("Square", if index % ACCENT_EVERY == 0 then accent else color, fragment(piece, at.Position))
		end
	end)
end

function Effects.Start()
	-- Without this, the first smoke or blast of a match could appear late.
	task.spawn(function()
		ContentProvider:PreloadAsync(models:GetChildren())
	end)
end

return Effects
