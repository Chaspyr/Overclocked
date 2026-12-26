--!strict
-- The map from above at the top left, turned so our own side is at the bottom. It shows us, our teammates, the bomb as
-- far as our team knows where it is, and the enemies our team sees. The server's Spotting decides who is seen.

local GuiService = game:GetService("GuiService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local MapConfig = require(Shared:WaitForChild("Config"):WaitForChild("MapConfig"))
local MapPlan = require(Shared:WaitForChild("Config"):WaitForChild("MapPlan"))
local MatchState = require(Shared:WaitForChild("Match"):WaitForChild("MatchState"))
local Device = require(script.Parent:WaitForChild("Device"))
local Marks = require(script.Parent:WaitForChild("Marks"))
local OpenMenu = require(script.Parent:WaitForChild("OpenMenu"))
local OtherPlayers = require(script.Parent:WaitForChild("OtherPlayers"))
local Settings = require(script.Parent:WaitForChild("Settings"))
local Spectator = require(script.Parent:WaitForChild("Spectator"))
local Style = require(script.Parent:WaitForChild("Style"))
local TouchControls = require(script.Parent:WaitForChild("TouchControls"))

-- Pixels per stud. Low is for small windows and handhelds. On touch it grows with the buttons.
local SCALE, LOW_SCALE, TOUCH_SCALE = 1, 0.8, 0.45
local LEFT, GAP = 24, 6
local EDGE = 1
local TRANSPARENCY = 0.35
-- Between the floor and the white of the letters and our own dot.
local COVER_COLOR = Color3.fromHex("6E7686")
local DOT, NOSE = 8, 4
-- Around the player who carries the bomb, a corner sticks out on every side.
local BOMB, CARRIED_BOMB = 9, 12
-- An enemy stays where they were last seen for this long, and fades. The server tells ten times per second.
local FRESH_TIME, MEMORY_TIME = 0.25, 1
local FOLLOW_SPEED = 20

type Marker = { Frame: Frame, Dot: Frame, Stroke: UIStroke }
type Sighting = { Position: Vector3, Shown: Vector3, At: number }

local Minimap = {}

local min, max = Vector2.one * math.huge, Vector2.one * -math.huge
for _, r in MapPlan.Floors do
	min = min:Min(Vector2.new(r[1], r[2]))
	max = max:Max(Vector2.new(r[3], r[4]))
end
local middle = (min + max) / 2

local function createBox(parent: Instance, size: number, color: Color3, zIndex: number): (Frame, UIStroke)
	local box = Instance.new("Frame")
	box.AnchorPoint = Vector2.new(0.5, 0.5)
	box.BackgroundColor3 = color
	box.BorderSizePixel = 0
	box.Position = UDim2.fromScale(0.5, 0.5)
	box.Size = UDim2.fromOffset(size, size)
	box.ZIndex = zIndex
	local stroke = Instance.new("UIStroke")
	stroke.Color = Color3.new(0, 0, 0)
	stroke.Parent = box
	box.Parent = parent
	return box, stroke
end

-- A dot with a nose that shows where a player looks.
local function createPlayer(parent: Instance, zIndex: number): Marker
	local frame = Instance.new("Frame")
	frame.AnchorPoint = Vector2.new(0.5, 0.5)
	frame.BackgroundTransparency = 1
	frame.Size = UDim2.fromOffset(DOT, DOT)
	frame.ZIndex = zIndex
	local nose = createBox(frame, NOSE, Style.White, zIndex)
	nose.Position = UDim2.new(0.5, 0, 0, -NOSE / 2)
	local dot, stroke = createBox(frame, DOT, Style.White, zIndex)
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(1, 0)
	corner.Parent = dot
	frame.Parent = parent
	return { Frame = frame, Dot = dot, Stroke = stroke }
end

-- The floors with a light edge around all of them together, and the cover. Everything is solid in here and the whole
-- picture is see-through, because floors lie partly on top of each other.
local function drawMap(picture: CanvasGroup, scale: number)
	picture:ClearAllChildren()
	local function draw(r: { number }, grow: number, color: Color3, zIndex: number)
		local x0, y0 = math.round((r[1] - min.X) * scale), math.round((r[2] - min.Y) * scale)
		local x1, y1 = math.round((r[3] - min.X) * scale), math.round((r[4] - min.Y) * scale)
		local box = Instance.new("Frame")
		box.BackgroundColor3 = color
		box.BorderSizePixel = 0
		box.Position = UDim2.fromOffset(x0 + EDGE - grow, y0 + EDGE - grow)
		box.Size = UDim2.fromOffset(x1 - x0 + 2 * grow, y1 - y0 + 2 * grow)
		box.ZIndex = zIndex
		box.Parent = picture
	end
	for _, floor in MapPlan.Floors do
		draw(floor, EDGE, Style.HudGrey, 1)
		draw(floor, 0, Style.Ink, 2)
	end
	for _, cover in MapPlan.Cover do
		draw(cover, 0, COVER_COLOR, 3)
	end
	local size = (max - min) * scale
	picture.Size = UDim2.fromOffset(math.round(size.X) + 2 * EDGE, math.round(size.Y) + 2 * EDGE)
end

local function livingRoot(player: Player): BasePart?
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart") :: BasePart?
	return if root and (root:GetAttribute("Health") or 0) > 0 then root else nil
end

function Minimap.Start()
	local own = Players.LocalPlayer
	local gui, screen = Style.Screen("Minimap")
	-- Everything on the map stays above everything in the picture of it.
	gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
	local map = Instance.new("Frame")
	map.Name = "Map"
	map.BackgroundTransparency = 1
	map.Parent = screen
	local picture = Instance.new("CanvasGroup")
	picture.BackgroundTransparency = 1
	picture.GroupTransparency = TRANSPARENCY
	picture.Parent = map

	local letters: { [string]: TextLabel } = {}
	for name in MapConfig.BombSites do
		local letter = Style.HudLabel(map, 14)
		letter.AnchorPoint = Vector2.new(0.5, 0.5)
		letter.Size = UDim2.fromOffset(20, 20)
		letter.Text = name
		letter.ZIndex = 2
		letters[name] = letter
	end
	local bomb = createBox(map, BOMB, Style.Orange, 3)
	bomb.Name = "Bomb"
	local mates: { [Player]: Marker } = {}
	local enemies: { [Player]: { Frame: Frame, Stroke: UIStroke } } = {}
	local viewer = createPlayer(map, 6)
	viewer.Frame.Name = "Viewer"
	gui.Parent = own:WaitForChild("PlayerGui")

	local scale = 0
	local flipped = false
	local function place(item: GuiObject, position: Vector3)
		local offset = (Vector2.new(position.X, position.Z) - middle) * (if flipped then -scale else scale)
		item.Position = UDim2.new(0.5, offset.X, 0.5, offset.Y)
	end
	local function placePlayer(marker: Marker, position: Vector3, look: Vector3)
		place(marker.Frame, position)
		marker.Frame.Rotation = math.deg(math.atan2(look.X, -look.Z)) + if flipped then 180 else 0
	end

	local sightings: { [Player]: Sighting } = {}
	local remote = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("Spotted") :: RemoteEvent
	remote.OnClientEvent:Connect(function(seen: { { Player: Player?, Position: Vector3 } })
		for _, enemy in seen do
			-- Someone who already left arrives as nil.
			if enemy.Player then
				local before = sightings[enemy.Player]
				sightings[enemy.Player] = {
					Position = enemy.Position,
					Shown = if before then before.Shown else enemy.Position,
					At = os.clock(),
				}
			end
		end
	end)

	local function updateEnemies(deltaTime: number)
		local color = Settings.EnemyColors().Outline
		for player, sighting in sightings do
			local age = os.clock() - sighting.At
			if age > MEMORY_TIME or player.Parent == nil or not OtherPlayers.IsEnemy(player) or not livingRoot(player) then
				sightings[player] = nil
				if enemies[player] then
					enemies[player].Frame:Destroy()
					enemies[player] = nil
				end
				continue
			end
			local marker = enemies[player]
			if marker == nil then
				-- A diamond, so it doesn't depend on the color.
				local frame, stroke = createBox(map, DOT, color, 5)
				frame.Name = "Enemy"
				frame.Rotation = 45
				marker = { Frame = frame, Stroke = stroke }
				enemies[player] = marker
			end
			sighting.Shown = sighting.Shown:Lerp(sighting.Position, 1 - math.exp(-FOLLOW_SPEED * deltaTime))
			local faded = math.clamp((age - FRESH_TIME) / (MEMORY_TIME - FRESH_TIME), 0, 1)
			marker.Frame.BackgroundColor3 = color
			marker.Frame.BackgroundTransparency = faded
			marker.Stroke.Transparency = faded
			place(marker.Frame, sighting.Shown)
		end
	end

	-- Where enemies stood when a scanner or a tripwire caught them: the same diamond, but open.
	local markFrames: { { Frame: Frame, Stroke: UIStroke } } = {}
	local function updateMarks()
		local color = Settings.EnemyColors().Outline
		for index, mark in Marks.List do
			local marker = markFrames[index]
			if marker == nil then
				local frame, stroke = createBox(map, DOT, color, 5)
				frame.Name = "Mark"
				frame.Rotation = 45
				frame.BackgroundTransparency = 1
				stroke.Thickness = 2
				marker = { Frame = frame, Stroke = stroke }
				markFrames[index] = marker
			end
			marker.Frame.Visible = true
			marker.Stroke.Color = color
			marker.Stroke.Transparency = mark.Transparency
			place(marker.Frame, mark.Position)
		end
		for index = #Marks.List + 1, #markFrames do
			markFrames[index].Frame.Visible = false
		end
	end

	local function updateMates(viewed: Player)
		for player, marker in mates do
			if player.Parent == nil then
				marker.Frame:Destroy()
				mates[player] = nil
			end
		end
		for _, player in Players:GetPlayers() do
			local root = if player ~= viewed and OtherPlayers.IsTeammate(player) then livingRoot(player) else nil
			local marker = mates[player]
			if root and marker == nil then
				marker = createPlayer(map, 4)
				marker.Frame.Name = "Teammate"
				for _, part in marker.Frame:GetChildren() do
					(part :: Frame).BackgroundColor3 = OtherPlayers.AllyColor
				end
				mates[player] = marker
			end
			if marker then
				marker.Frame.Visible = root ~= nil
				if root then
					placePlayer(marker, root.Position, root.CFrame.LookVector)
				end
			end
		end
	end

	-- The same rules as the marker of BombHud, and attackers also see who carries it.
	local function updateBomb(state: Instance, attacking: boolean)
		local bombState = state:GetAttribute("BombState")
		local position: Vector3? = nil
		if bombState == "Carried" and attacking then
			local holder = Players:GetPlayerByUserId(state:GetAttribute("BombHolder"))
			local root = if holder then livingRoot(holder) else nil
			position = if root then root.Position else nil
		elseif bombState == "Planted" or (bombState == "Dropped" and attacking) then
			position = state:GetAttribute("BombPosition")
		end
		bomb.Visible = position ~= nil
		if position then
			local size = if bombState == "Carried" then CARRIED_BOMB else BOMB
			bomb.Size = UDim2.fromOffset(size, size)
			place(bomb, position)
		end
		for name, letter in letters do
			local here = bombState == "Planted" and state:GetAttribute("BombSite") == name
			letter.TextColor3 = if here then Style.Orange else Style.White
		end
	end

	-- After the camera and everyone else have moved.
	RunService:BindToRenderStep("Minimap", Enum.RenderPriority.Last.Value, function(deltaTime)
		local state = MatchState.Get()
		local phase = MatchState.Phase()
		local touch = Device.Kind() == "Touch"
		local low = Style.IsLowScreen()
		-- In warmup, the long text about the menus needs the room on small screens.
		local crowded = (low and OpenMenu.Any()) or (phase == "Warmup" and (low or touch))
		gui.Enabled = state ~= nil and phase ~= "MatchEnd" and not crowded
		if state == nil or not gui.Enabled then
			return
		end

		local wanted = if touch then TOUCH_SCALE * TouchControls.Growth elseif low then LOW_SCALE else SCALE
		if wanted ~= scale then
			scale = wanted
			drawMap(picture, scale)
			map.Size = picture.Size
		end
		-- Below the buttons of Roblox, and on touch next to ours.
		local top = GuiService.TopbarInset.Max.Y / Device.Scale()
		map.Position = UDim2.fromOffset(if touch then TouchControls.LeftWidth + GAP else LEFT, top + GAP)

		local attacking = own.Team ~= nil and own.Team.Name == state:GetAttribute("Attacker")
		-- Attackers start in the south, which is at the bottom. Someone without a team sees it that way too.
		flipped = own.Team ~= nil and not attacking
		picture.Rotation = if flipped then 180 else 0
		for name, site in MapConfig.BombSites do
			place(letters[name], site.Center)
		end

		local viewed = Spectator.Target or own
		local root = livingRoot(viewed)
		viewer.Frame.Visible = root ~= nil
		if root then
			placePlayer(viewer, root.Position, Workspace.CurrentCamera.CFrame.LookVector)
		end
		updateMates(viewed)
		updateEnemies(deltaTime)
		updateMarks()
		updateBomb(state, attacking)
	end)
end

return Minimap
