--!strict
-- The map in Workspace.Map: Boardwalk. Values come from Docs/maps/boardwalk.json, in studs.
-- Code/Tools/build_map.luau builds the map and checks that these values still match that file.

return table.freeze({
	Name = "Boardwalk",

	-- Each team starts in a slanted line, so nobody has a teammate in the middle of the screen. `Center` is the
	-- center of the character in the middle, standing on the floor. `Step` goes from one player to the next.
	-- `Facing` points at open space: the way to Laundry for attackers, the way to Cold Hall for defenders.
	Spawns = {
		Attack = { Center = Vector3.new(17, 3.2, 98), Step = Vector3.new(2.5, 0, 2.5), Facing = Vector3.new(1, 0, 0) },
		Defense = {
			Center = Vector3.new(-4, 3.2, -94),
			Step = Vector3.new(2.5, 0, 2),
			Facing = Vector3.new(1, 0, 0.1),
		},
	},

	-- Ferry and Post Office, where the teams start: x and z of two corners. Nobody can place a Barrier here.
	StartAreas = { { -28, 88, 28, 112 }, { -28, -100, 28, -60 } },

	-- Where the bomb can be planted. `Center` is at ground level.
	BombSites = {
		A = { Center = Vector3.new(-91, 0, -53), Size = Vector2.new(26, 26) },
		B = { Center = Vector3.new(89, 0, -57), Size = Vector2.new(22, 26) },
	},

	-- The orbs, at ground level.
	Orbs = {
		Quay = Vector3.new(-102, 0, 26),
		Alley = Vector3.new(90, 0, 8),
	},
})
