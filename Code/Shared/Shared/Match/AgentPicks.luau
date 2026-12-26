--!strict
-- Each agent can be in a team once. Reads the attributes that the server's Agents sets on every Player: Agent,
-- AgentChosen and AgentLocked. The server decides with it, and the agent menu shows it.
-- Someone who hasn't chosen yet has an agent too, but a teammate can still choose that one.

local Players = game:GetService("Players")

local AbilityConfig = require(script.Parent.Parent.Config.AbilityConfig)

local AgentPicks = {}

-- Whether nobody can take this player's agent away.
function AgentPicks.IsKept(player: Player): boolean
	return player:GetAttribute("AgentChosen") == true or player:GetAttribute("AgentLocked") == true
end

-- The teammates who have this agent now. Someone without a team has none.
function AgentPicks.TeammatesWith(player: Player, id: string): { Player }
	local found = {}
	for _, other in Players:GetPlayers() do
		if other ~= player and player.Team and other.Team == player.Team and other:GetAttribute("Agent") == id then
			table.insert(found, other)
		end
	end
	return found
end

-- The teammate who keeps `player` from choosing this agent.
function AgentPicks.TakenBy(player: Player, id: string): Player?
	for _, other in AgentPicks.TeammatesWith(player, id) do
		if AgentPicks.IsKept(other) then
			return other
		end
	end
	return nil
end

-- The first agent that no teammate has. There are more agents than places in a team.
function AgentPicks.FirstFree(player: Player): string
	for _, id in AbilityConfig.AgentOrder do
		if #AgentPicks.TeammatesWith(player, id) == 0 then
			return id
		end
	end
	return AbilityConfig.DefaultAgent
end

return AgentPicks