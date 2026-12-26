--!strict
-- What holding the use key does now: the prompt, the progress bar and a short message when it is done.
-- For planting and defusing the bomb, and for capturing an orb.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local HoldUse = require(Shared:WaitForChild("Simulation"):WaitForChild("HoldUse"))
local Orbs = require(Shared:WaitForChild("Match"):WaitForChild("Orbs"))
local Controls = require(script.Parent:WaitForChild("Controls"))
local Device = require(script.Parent:WaitForChild("Device"))
local Style = require(script.Parent:WaitForChild("Style"))

local BAR_WIDTH = 160
local BAR_HEIGHT = 8
local BAR_CUT = 3
-- Keeps the fill away from the cut corners.
local BAR_PADDING = 2
local MESSAGE_TIME = 2

type Texts = { Prompt: string, Busy: string, Color: Color3 }

local TEXTS: { [HoldUse.Kind]: Texts } = {
	Plant = { Prompt = "Hold %s to plant", Busy = "Planting", Color = Style.Orange },
	Defuse = { Prompt = "Hold %s to defuse", Busy = "Defusing", Color = Style.Orange },
	Orb = { Prompt = "Hold %s to capture the orb", Busy = "Capturing", Color = Style.Green },
}

local UseHud = {}

local message = ""
local messageEndsAt = 0
local messageColor = Style.Green

-- warning is for something bad that happened to us. seconds is for a longer text.
function UseHud.Show(text: string, warning: boolean?, seconds: number?)
	message = text
	messageColor = if warning then Style.White else Style.Green
	messageEndsAt = os.clock() + (seconds or MESSAGE_TIME)
end

function UseHud.Start()
	local player = Players.LocalPlayer

	local gui, screen = Style.Screen("UseHud")

	local prompt = Style.HudLabel(screen, 14)
	prompt.AnchorPoint = Vector2.new(0.5, 0)
	prompt.Size = UDim2.fromOffset(500, 18)

	local bar = Style.HudPanel(screen, BAR_WIDTH, BAR_HEIGHT, BAR_CUT)
	bar.AnchorPoint = Vector2.new(0.5, 0)
	local fill = Instance.new("Frame")
	fill.BorderSizePixel = 0
	fill.Position = UDim2.fromOffset(BAR_PADDING, BAR_PADDING)
	fill.Parent = bar
	Device.Watch(function()
		-- Higher on touch, with room for the button of TouchControls below it.
		local height = if Device.Kind() == "Touch" then Style.TouchUseHeight else 0.62
		prompt.Position = UDim2.new(0.5, 0, height, 0)
		bar.Position = UDim2.new(0.5, 0, height, 20)
	end)
	gui.Parent = player:WaitForChild("PlayerGui")

	RunService.PreRender:Connect(function()
		prompt.Text = ""
		prompt.TextColor3 = Style.White
		bar.Visible = false

		local character = player.Character
		local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
		local humanoid = character and character:FindFirstChildOfClass("Humanoid")
		if root == nil or humanoid == nil or (root:GetAttribute("Health") or 0) <= 0 then
			return
		end

		local kind = root:GetAttribute("UseKind") or ""
		if kind ~= "" then
			local texts = TEXTS[kind]
			prompt.Text = texts.Busy
			local progress = (time() - root:GetAttribute("UseStartedAt")) / HoldUse.Duration(kind)
			bar.Visible = true
			fill.BackgroundColor3 = texts.Color
			local fullWidth = BAR_WIDTH - 2 * BAR_PADDING
			fill.Size = UDim2.fromOffset(math.clamp(progress, 0, 1) * fullWidth, BAR_HEIGHT - 2 * BAR_PADDING)
			return
		end
		if os.clock() < messageEndsAt then
			prompt.Text = message
			prompt.TextColor3 = messageColor
			return
		end
		-- Still holding the key after it is done.
		if root:GetAttribute("UseLocked") then
			return
		end
		local available = HoldUse.Available(player, humanoid, root)
		if available then
			prompt.Text = Controls.Hint(TEXTS[available].Prompt, "UseAction", "")
		elseif humanoid:GetAttribute("OverclockReady") and Orbs.At(root.Position) then
			prompt.Text = "Your Overclock is already full"
		end
	end)
end

return UseHud
