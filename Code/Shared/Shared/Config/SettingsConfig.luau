--!strict
-- Everything a player can choose in the settings menu. The menu, the checks on the server and saving all follow
-- this list. The ids are saved, so don't rename them.

export type Option = { Id: string, Name: string, Color: Color3? }
-- Without Options, a setting is a slider from 0 to 100. Its value is also a string, such as "70".
export type Setting = { Id: string, Name: string, Detail: string, Default: string, Options: { Option }? }

local SettingsConfig = {}

SettingsConfig.SliderStep = 5

-- Outline: around enemies. Text: for the enemy team on the screen.
SettingsConfig.EnemyColors = {
	Red = { Outline = Color3.fromHex("F02E3C"), Text = Color3.fromRGB(255, 120, 100) },
	Yellow = { Outline = Color3.fromHex("FFE100"), Text = Color3.fromHex("FFE100") },
}

SettingsConfig.List = {
	{
		Id = "EnemyColor",
		Name = "Enemy color",
		Detail = "For the outline around enemies and the enemy score. Yellow is easier to see with red-green color blindness.",
		Default = "Red",
		Options = {
			{ Id = "Red", Name = "Red", Color = SettingsConfig.EnemyColors.Red.Outline },
			{ Id = "Yellow", Name = "Yellow", Color = SettingsConfig.EnemyColors.Yellow.Outline },
		},
	},
	{
		Id = "Volume",
		Name = "Volume",
		Detail = "For all sounds in the game.",
		Default = "100",
	},
	{
		Id = "LookSpeed",
		Name = "Look speed",
		Detail = "For a controller and touch. The mouse follows the setting in the Roblox menu.",
		Default = "50",
	},
	{
		Id = "ViewShake",
		Name = "Shaking view",
		Detail = "While Ping's Jolt affects you. Switch it off if it makes you feel sick. Your shots stay just as inaccurate.",
		Default = "On",
		Options = {
			{ Id = "On", Name = "On" },
			{ Id = "Off", Name = "Off" },
		},
	},
} :: { Setting }

local function isSliderValue(value: unknown): boolean
	local number = if typeof(value) == "string" then tonumber(value) else nil
	-- The comparison with the text also refuses other ways to write the number, such as "1e2".
	return number ~= nil
		and number >= 0
		and number <= 100
		and number % SettingsConfig.SliderStep == 0
		and value == string.format("%d", number)
end

function SettingsConfig.IsValid(id: unknown, option: unknown): boolean
	for _, setting in SettingsConfig.List do
		if setting.Id == id then
			if setting.Options == nil then
				return isSliderValue(option)
			end
			for _, candidate in setting.Options do
				if candidate.Id == option then
					return true
				end
			end
		end
	end
	return false
end

return SettingsConfig
