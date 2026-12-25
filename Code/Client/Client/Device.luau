--!strict
-- What the player uses at this moment, and how large the interface has to be on this screen. See Docs/devices.md.

local GuiService = game:GetService("GuiService")
local UserInputService = game:GetService("UserInputService")
local Workspace = game:GetService("Workspace")

export type Kind = "Keyboard" | "Gamepad" | "Touch"

-- TVs are far away from the player.
local TV_SCALE = 1.5
-- Some TVs cut off the edges.
local TV_MARGIN = 0.04
-- Handhelds have a small screen with as many pixels as a monitor. Phones and tablets already count in larger units.
local HANDHELD_SCALE = 1.4
local HANDHELD_MIN_HEIGHT = 600

local Device = {}

function Device.Kind(): Kind
	local input = UserInputService.PreferredInput
	return if input == Enum.PreferredInput.Touch
		then "Touch"
		elseif input == Enum.PreferredInput.Gamepad then "Gamepad"
		else "Keyboard"
end

local function isTV(): boolean
	return GuiService.ViewportDisplaySize == Enum.DisplaySize.Large
end

function Device.Scale(): number
	if isTV() then
		return TV_SCALE
	end
	local small = GuiService.ViewportDisplaySize == Enum.DisplaySize.Small
	local handheld = small and Device.Kind() == "Gamepad" and Workspace.CurrentCamera.ViewportSize.Y >= HANDHELD_MIN_HEIGHT
	return if handheld then HANDHELD_SCALE else 1
end

-- The part of the screen to keep free along every edge.
function Device.Margin(): number
	return if isTV() then TV_MARGIN else 0
end

-- Calls `callback` now, and again whenever the device or the size of the screen changes.
function Device.Watch(callback: () -> ())
	callback()
	UserInputService:GetPropertyChangedSignal("PreferredInput"):Connect(callback)
	GuiService:GetPropertyChangedSignal("ViewportDisplaySize"):Connect(callback)
	Workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(callback)
end

return Device
