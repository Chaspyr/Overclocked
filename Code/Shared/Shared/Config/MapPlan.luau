--!strict
-- The floors and the cover of the map as rectangles { x0, z0, x1, z1 }, in studs, for the minimap. Copied from
-- Docs/maps/boardwalk.json. Code/Tools/build_map.luau checks that they still match that file.

return table.freeze({
	Floors = {
		{ -28, 88, 28, 112 }, -- ferry
		{ -72, 92, -28, 104 }, -- nets_road
		{ -72, 84, -60, 104 }, -- nets_road_n
		{ -94, 42, -60, 84 }, -- nets
		{ -98, 42, -94, 52 }, -- nets_gate
		{ 28, 92, 68, 104 }, -- laundry_road
		{ 56, 84, 68, 104 }, -- laundry_road_n
		{ 56, 44, 96, 84 }, -- laundry
		{ -60, 64, -16, 74 }, -- nets_link
		{ 14, 48, 56, 58 }, -- laundry_link
		{ -16, 48, -4, 88 }, -- steps
		{ -16, 48, 14, 60 }, -- steps_turn
		{ 2, 24, 14, 60 }, -- steps_n
		{ -112, -24, -98, 52 }, -- quay
		{ -116, -76, -64, -24 }, -- bakery
		{ -32, -32, 32, 24 }, -- square
		{ -20, -22, 20, 14 }, -- basin
		{ -44, -9, -20, 1 }, -- west_drain
		{ -52, -9, -44, 1 }, -- west_ramp
		{ -62, -44, -52, 1 }, -- west_turn
		{ -64, -44, -52, -34 }, -- west_door
		{ 20, -9, 44, 1 }, -- east_drain
		{ 44, -9, 52, 1 }, -- east_ramp
		{ 52, -62, 62, 1 }, -- east_turn
		{ 52, -62, 64, -52 }, -- east_door
		{ 84, 4, 96, 44 }, -- alley_s
		{ 66, -7, 96, 4 }, -- alley_turn
		{ 66, -36, 78, 4 }, -- alley_n
		{ 64, -80, 112, -36 }, -- cold_hall
		{ -28, -100, 28, -60 }, -- post
		{ -14, -60, -2, -32 }, -- post_mid
		{ -64, -76, -28, -66 }, -- post_a
		{ 28, -82, 64, -70 }, -- post_b
	},
	Cover = {
		{ -4, -8, 4, 0 }, -- Windmill tower
		{ -16, -88, 8, -65 }, -- Sorting kiosk
		{ -6, 90, 8, 104 }, -- Ticket booth
		{ -82, -32, -64, -24 }, -- Bakery shop
		{ -98, -62, -86, -50 }, -- Oven
		{ -106, -42, -94, -36 }, -- Bread van
		{ -78, -54, -70, -46 }, -- Flour silo
		{ -86, -42, -80, -38 }, -- Flour sacks
		{ -76, -76, -70, -66 }, -- Bread racks
		{ -112, -60, -106, -56 }, -- Crates
		{ -112, 10, -106, 18 }, -- Fish stall
		{ -102, -10, -98, -6 }, -- Bollard crates
		{ -84, 56, -76, 64 }, -- Cable spools
		{ 86, -64, 96, -52 }, -- Ice machine
		{ 72, -64, 78, -56 }, -- Freezer row
		{ 70, -80, 76, -70 }, -- Stacked freezers
		{ 71, -49, 77, -43 }, -- Shelf
		{ 96, -44, 112, -36 }, -- Cold store
		{ 82, -48, 88, -44 }, -- Cool boxes
		{ 102, -70, 106, -60 }, -- Counter
		{ 70, 60, 80, 66 }, -- Washing machines
		{ 84, 19, 88, 25 }, -- Laundry cart
		{ -62, -25, -58, -19 }, -- Pipe valve
		{ 58, -21, 62, -15 }, -- Pipe valve
		{ 52, -42, 56, -36 }, -- Ice boxes
	},
})
