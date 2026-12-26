--!strict
-- The tapes of Loop, which his Undo takes him back to. The simulation moves him, see Shared/Simulation/Abilities. A tape
-- that breaks cancels that. The client's LoopView draws them.
-- Attributes on the part: EndsAt, and Returned once Loop has gone back to it.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage.Shared
local Abilities = require(Shared.Simulation.Abilities)
local AbilityConfig = require(Shared.Config.AbilityConfig)
local AbilityParts = require(script.Parent.AbilityParts)

type Tape = { Part: Part, Owner: Player, Root: BasePart, State: Humanoid, RemoveAt: number? }

-- A little larger than it looks, so it can be hit on a small screen too.
local SIZE = Vector3.new(1.4, 1, 1.4)
-- A used tape stays this long, so every client knows why it disappears.
local USED_TIME = 0.3
-- A Barrier this close to the middle of a tape breaks it, or Loop would end up inside the wall.
local BARRIER_ROOM = 1.6

local Tapes = {}

local tapes: { Tape } = {}

local function remove(tape: Tape)
	tape.Part:Destroy()
	table.remove(tapes, table.find(tapes, tape))
end

function Tapes.Create(use: Abilities.Use)
	local character = use.Player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
	local state = if root then Abilities.State(root) else nil
	if root == nil or state == nil then
		return
	end
	for index = #tapes, 1, -1 do
		if tapes[index].Owner == use.Player then
			remove(tapes[index])
		end
	end
	local part = AbilityParts.Invisible(SIZE, (use.Place :: CFrame) * CFrame.new(0, SIZE.Y / 2, 0))
	part:SetAttribute("EndsAt", use.Time + AbilityConfig.Undo.Time)
	AbilityParts.MakeFragile(part, use.Player)
	AbilityParts.AddObject(part, "Undo")
	table.insert(tapes, { Part = part, Owner = use.Player, Root = root, State = state, RemoveAt = nil })
end

local function isUnderBarrier(position: Vector3): boolean
	for _, zone in AbilityParts.Zones() do
		if zone:GetAttribute("Kind") == "Barrier" then
			local offset, half = zone.CFrame:PointToObjectSpace(position), zone.Size / 2
			local beside = math.abs(offset.X) < half.X + BARRIER_ROOM and math.abs(offset.Z) < half.Z + BARRIER_ROOM
			if beside and math.abs(offset.Y) < half.Y then
				return true
			end
		end
	end
	return false
end

function Tapes.Update(now: number)
	for index = #tapes, 1, -1 do
		local tape = tapes[index]
		local state = tape.State
		local endsAt = state:GetAttribute("UndoEndsAt") or 0
		if tape.RemoveAt then
			if now >= tape.RemoveAt then
				remove(tape)
			end
		elseif not tape.Root:IsDescendantOf(workspace) or (tape.Root:GetAttribute("Health") or 0) <= 0 then
			remove(tape)
		elseif endsAt == 0 then
			tape.Part:SetAttribute("Returned", true)
			tape.Part.CanQuery = false
			tape.RemoveAt = now + USED_TIME
		elseif AbilityParts.IsBroken(tape.Part) or isUnderBarrier(tape.Part.Position) then
			state:SetAttribute("UndoEndsAt", 0)
			state:SetAttribute("UndoReturnAt", 0)
			remove(tape)
		elseif now >= endsAt and state:GetAttribute("UndoReturnAt") == 0 then
			remove(tape)
		end
	end
end

function Tapes.Reset()
	table.clear(tapes)
end

return Tapes
