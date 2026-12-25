--!strict
-- Where one target was, and in which pose, over the last moments.
-- The server looks back in it to check shots. A client looks back in it to draw other players.

local BodyShape = require(script.Parent.BodyShape)

-- Further than this between two moments is a new place, not movement. A Dash covers about 6 studs in 5 steps.
local JUMP_DISTANCE = 12

export type Pose = { Time: number, CFrame: CFrame, Shape: BodyShape.State }
export type History = { Poses: { Pose }, Tracker: BodyShape.Tracker }

local PoseHistory = {}

function PoseHistory.New(at: CFrame): History
	return { Poses = {}, Tracker = BodyShape.Track(at) }
end

-- Adds the pose of `root` at `at`. `keep` is how many seconds to remember.
function PoseHistory.Add(history: History, root: BasePart, at: CFrame, now: number, keep: number)
	local poses = history.Poses
	local last = poses[#poses]
	if last and now <= last.Time then
		return
	end
	BodyShape.Update(history.Tracker, root, at, if last then now - last.Time else 0)
	table.insert(poses, { Time = now, CFrame = at, Shape = table.clone(history.Tracker.State) })
	-- The oldest pose may be older than `keep`, so there is always one to blend from.
	while #poses > 2 and poses[2].Time < now - keep do
		table.remove(poses, 1)
	end
end

-- The pose at `at`, blended between the two nearest moments.
function PoseHistory.At(history: History, at: number): Pose?
	local poses = history.Poses
	for index = #poses, 1, -1 do
		local before = poses[index]
		if before.Time <= at then
			local after = poses[index + 1]
			if after == nil or (after.CFrame.Position - before.CFrame.Position).Magnitude > JUMP_DISTANCE then
				return before
			end
			local alpha = (at - before.Time) / (after.Time - before.Time)
			return {
				Time = at,
				CFrame = before.CFrame:Lerp(after.CFrame, alpha),
				Shape = BodyShape.Blend(before.Shape, after.Shape, alpha),
			}
		end
	end
	return poses[1]
end

return PoseHistory
