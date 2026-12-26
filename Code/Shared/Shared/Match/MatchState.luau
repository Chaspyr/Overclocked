--!strict
-- Reads the match state that the server publishes as attributes on Workspace.Match:
--   Phase, PhaseStartedAt, PhaseEndsAt (0 = no end), Round, Attacker, AlphaScore, BravoScore, AlphaAlive, BravoAlive,
--   LastWinner, LastReason
--   BombState, BombHolder (UserId, 0 = nobody), BombPosition (once dropped or planted), BombSite,
--   DefuseCheckpoint (seconds of defusing already saved)
--   OrbQuay, OrbAlley (UserId of who captured it this round, 0 = nobody)

local Workspace = game:GetService("Workspace")

-- Planted is the part of a round after the bomb is planted. It ends when the bomb detonates.
export type Phase = "Warmup" | "Buy" | "Live" | "Planted" | "RoundEnd" | "MatchEnd"
export type BombState = "None" | "Carried" | "Dropped" | "Planted" | "Defused" | "Detonated"

-- Around the start of a round or a warmup, in seconds, what disappears was cleared away.
local CLEAR_BEFORE, CLEAR_AFTER = 0.1, 1

local MatchState = {}

MatchState.FolderName = "Match"

function MatchState.Get(): Folder?
	return Workspace:FindFirstChild(MatchState.FolderName) :: Folder?
end

function MatchState.Phase(): Phase
	local state = MatchState.Get()
	return (state and state:GetAttribute("Phase") or "Warmup") :: Phase
end

-- During the buy phase, barriers hold both teams and nobody can shoot. Comparing with the end time, instead of
-- waiting for the phase to change, ends it on the same simulation step on the client and the server.
function MatchState.IsBuying(now: number): boolean
	local state = MatchState.Get()
	return state ~= nil and state:GetAttribute("Phase") == "Buy" and now < state:GetAttribute("PhaseEndsAt")
end

-- Whether the map is being cleared for a new round or warmup, so what disappears now was not shot. On a client,
-- things can disappear a frame before the phase changes, or after it.
function MatchState.IsClearing(now: number): boolean
	local state = MatchState.Get()
	local phase = MatchState.Phase()
	if state == nil or phase == "Live" or phase == "Planted" then
		return false
	elseif phase == "Buy" or (phase == "Warmup" and now < state:GetAttribute("PhaseStartedAt") + CLEAR_AFTER) then
		return true
	end
	local endsAt = state:GetAttribute("PhaseEndsAt")
	return endsAt > 0 and now >= endsAt - CLEAR_BEFORE
end

return MatchState
