# boardwalk_blocks

**Result:** all automatic checks passed

**Request:** `Blender/requests/004-boardwalk-blocks.md`

| | Result | Request |
|---|---|---|
| Size (width × depth × height, studs) | 400.00 × 400.00 × 43.00 | 400 × 400 × 43 |
| Triangles | 7,534 | at most 10,000 |
| Kind | map | |
| Origin | custom | |
| Build rounds | 5 | |

## Meshes

Positions are in Blender: +Z is up and the front faces −Y.

| Mesh | Triangles | Origin | |
|---|---|---|---|
| `boardwalk_blocks_ferry` | 408 | 0, 0, 0 |  |
| `boardwalk_blocks_nets` | 382 | 0, 0, 0 |  |
| `boardwalk_blocks_quay` | 182 | 0, 0, 0 |  |
| `boardwalk_blocks_bakery` | 438 | 0, 0, 0 |  |
| `boardwalk_blocks_steps` | 360 | 0, 0, 0 |  |
| `boardwalk_blocks_basin` | 1,014 | 0, 0, 0 |  |
| `boardwalk_blocks_laundry` | 344 | 0, 0, 0 |  |
| `boardwalk_blocks_alley` | 270 | 0, 0, 0 |  |
| `boardwalk_blocks_cold_hall` | 400 | 0, 0, 0 |  |
| `boardwalk_blocks_post_office` | 548 | 0, 0, 0 |  |
| `boardwalk_blocks_water` | 48 | 0, 0, 0 |  |
| `boardwalk_blocks_cover_sorting_kiosk` | 12 | 4, -76.5, 0 |  |
| `boardwalk_blocks_cover_ticket_booth` | 12 | -1, 97, 0 |  |
| `boardwalk_blocks_cover_bakery_shop` | 12 | 73, -28, 0 |  |
| `boardwalk_blocks_cover_oven` | 12 | 92, -56, 0 |  |
| `boardwalk_blocks_cover_bread_van` | 12 | 100, -39, 0 |  |
| `boardwalk_blocks_cover_flour_silo` | 12 | 74, -50, 0 |  |
| `boardwalk_blocks_cover_flour_sacks` | 12 | 83, -40, 0 |  |
| `boardwalk_blocks_cover_bread_racks` | 12 | 73, -71, 0 |  |
| `boardwalk_blocks_cover_crates` | 12 | 109, -58, 0 |  |
| `boardwalk_blocks_cover_fish_stall` | 12 | 109, 14, 0 |  |
| `boardwalk_blocks_cover_bollard_crates` | 12 | 100, -8, 0 |  |
| `boardwalk_blocks_cover_cable_spools` | 12 | 80, 60, 0 |  |
| `boardwalk_blocks_cover_ice_machine` | 12 | -91, -58, 0 |  |
| `boardwalk_blocks_cover_freezer_row` | 12 | -75, -60, 0 |  |
| `boardwalk_blocks_cover_stacked_freezers` | 12 | -73, -75, 0 |  |
| `boardwalk_blocks_cover_shelf` | 12 | -74, -46, 0 |  |
| `boardwalk_blocks_cover_cold_store` | 12 | -104, -40, 0 |  |
| `boardwalk_blocks_cover_cool_boxes` | 12 | -85, -46, 0 |  |
| `boardwalk_blocks_cover_counter` | 12 | -104, -65, 0 |  |
| `boardwalk_blocks_cover_washing_machines` | 12 | -75, 63, 0 |  |
| `boardwalk_blocks_cover_laundry_cart` | 12 | -86, 22, 0 |  |
| `boardwalk_blocks_cover_pipe_valve_west` | 12 | 60, -22, 0 |  |
| `boardwalk_blocks_cover_pipe_valve_east` | 12 | -60, -18, 0 |  |
| `boardwalk_blocks_cover_ice_boxes` | 12 | -54, -39, 0 |  |
| `boardwalk_blocks_landmark_ferry` | 136 | 0, 0, 0 |  |
| `boardwalk_blocks_landmark_nets` | 192 | 0, 0, 0 |  |
| `boardwalk_blocks_landmark_quay` | 204 | 0, 0, 0 |  |
| `boardwalk_blocks_landmark_bakery` | 144 | 0, 0, 0 |  |
| `boardwalk_blocks_landmark_steps` | 176 | 0, 0, 0 |  |
| `boardwalk_blocks_landmark_laundry` | 244 | 0, 0, 0 |  |
| `boardwalk_blocks_landmark_alley` | 1,428 | 0, 0, 0 |  |
| `boardwalk_blocks_landmark_cold_hall` | 216 | 0, 0, 0 |  |
| `boardwalk_blocks_landmark_post_office` | 112 | 0, 0, 0 |  |

## Compared with the plan

The playable part is 228 × 212 studs. Measured on the exported file, opened again, and on the collision list as it was written. Landmarks were taken away for this measurement, so no square had to be left out. Not built, so the bare floor is measured there: Windmill tower.

| | Squares | More than 0.05 off in the middle | Points 0.05 from the edges of squares | More than 0.05 off | Largest difference |
|---|---|---|---|---|---|
| visible model | 22,966 | 0 | 183,600 | 0 | 0.0000 |
| collision list | 22,966 | 0 | 183,600 | 0 | 0.0000 |

| Opening | Plan | Visible model | Collision list |
|---|---|---|---|
| A1 Quay into Bakery | 14 | 14.00 | 14.00 |
| A2 West Drain into Bakery | 10 | 10.00 | 10.00 |
| A3 Post Office to Bakery | 10 | 10.00 | 10.00 |
| B1 Alley into Cold Hall | 12 | 12.00 | 12.00 |
| B2 East Drain into Cold Hall | 10 | 10.00 | 10.00 |
| B3 Post Office to Cold Hall | 10 | 10.00 | 10.00 |
| M1 Steps into the square | 12 | 12.00 | 12.00 |
| M2 Post Office into the square | 12 | 12.00 | 12.00 |

| Landmark | Top | Squares of the playable part below it | Lowest point above a floor |
|---|---|---|---|
| alley | 33.9 | 0 |  |
| bakery | 31.3 | 0 |  |
| cold_hall | 34.0 | 0 |  |
| ferry | 32.1 | 0 |  |
| laundry | 28.5 | 12 | 18.4 |
| nets | 33.0 | 0 |  |
| post_office | 34.4 | 0 |  |
| quay | 35.0 | 0 |  |
| steps | 33.5 | 80 | 22.0 |

| Letter | Underside above the floor | Seen from, at the best place in the opening |
|---|---|---|
| A | 9.5 | A1 Quay into Bakery: 100%, A2 West Drain into Bakery: 100% |
| B | 8.0 | B1 Alley into Cold Hall: 100%, B2 East Drain into Cold Hall: 100% |

## Meshes in plan coordinates

x is east, y is height, z is south, as in Roblox.

| Mesh | Center (x, y, z) | Size (x, y, z) |
|---|---|---|
| `boardwalk_blocks_alley` | 92, 4, 4 | 72, 24, 80 |
| `boardwalk_blocks_bakery` | -84.25, 4, -62 | 64.5, 24, 108 |
| `boardwalk_blocks_basin` | -9.5, 4, -11.5 | 147, 24, 109 |
| `boardwalk_blocks_cold_hall` | 95, 4, -62.5 | 66, 24, 107 |
| `boardwalk_blocks_cover_bakery_shop` | -73, 7, -28 | 18, 14, 8 |
| `boardwalk_blocks_cover_bollard_crates` | -100, 2, -8 | 4, 4, 4 |
| `boardwalk_blocks_cover_bread_racks` | -73, 4, -71 | 6, 8, 10 |
| `boardwalk_blocks_cover_bread_van` | -100, 4, -39 | 12, 8, 6 |
| `boardwalk_blocks_cover_cable_spools` | -80, 4, 60 | 8, 8, 8 |
| `boardwalk_blocks_cover_cold_store` | 104, 7, -40 | 16, 14, 8 |
| `boardwalk_blocks_cover_cool_boxes` | 85, 2, -46 | 6, 4, 4 |
| `boardwalk_blocks_cover_counter` | 104, 2, -65 | 4, 4, 10 |
| `boardwalk_blocks_cover_crates` | -109, 2, -58 | 6, 4, 4 |
| `boardwalk_blocks_cover_fish_stall` | -109, 4, 14 | 6, 8, 8 |
| `boardwalk_blocks_cover_flour_sacks` | -83, 2, -40 | 6, 4, 4 |
| `boardwalk_blocks_cover_flour_silo` | -74, 7, -50 | 8, 14, 8 |
| `boardwalk_blocks_cover_freezer_row` | 75, 4, -60 | 6, 8, 8 |
| `boardwalk_blocks_cover_ice_boxes` | 54, 2, -39 | 4, 4, 6 |
| `boardwalk_blocks_cover_ice_machine` | 91, 7, -58 | 10, 14, 12 |
| `boardwalk_blocks_cover_laundry_cart` | 86, 2, 22 | 4, 4, 6 |
| `boardwalk_blocks_cover_oven` | -92, 7, -56 | 12, 14, 12 |
| `boardwalk_blocks_cover_pipe_valve_east` | 60, 4, -18 | 4, 8, 6 |
| `boardwalk_blocks_cover_pipe_valve_west` | -60, 4, -22 | 4, 8, 6 |
| `boardwalk_blocks_cover_shelf` | 74, 4, -46 | 6, 8, 6 |
| `boardwalk_blocks_cover_sorting_kiosk` | -4, 6, -76.5 | 24, 12, 23 |
| `boardwalk_blocks_cover_stacked_freezers` | 73, 4, -75 | 6, 8, 10 |
| `boardwalk_blocks_cover_ticket_booth` | 1, 5, 97 | 14, 10, 14 |
| `boardwalk_blocks_cover_washing_machines` | 75, 4, 63 | 10, 8, 6 |
| `boardwalk_blocks_ferry` | -1, 4, 93.25 | 194, 24, 38.5 |
| `boardwalk_blocks_landmark_alley` | 78, 24.91, 9.5 | 8.3, 17.92, 8.3 |
| `boardwalk_blocks_landmark_bakery` | -92, 22.62, -56 | 10.8, 17.35, 10.8 |
| `boardwalk_blocks_landmark_cold_hall` | 91, 23.98, -58 | 8.94, 20.05, 9.4 |
| `boardwalk_blocks_landmark_ferry` | 28, 23.53, 75.52 | 20.64, 17.11, 13.91 |
| `boardwalk_blocks_landmark_laundry` | 61, 22.2, 52.31 | 25.6, 12.5, 26.97 |
| `boardwalk_blocks_landmark_nets` | -103.97, 24.45, 74.7 | 16.5, 17, 19.48 |
| `boardwalk_blocks_landmark_post_office` | -4, 23.15, -76.5 | 16.66, 22.6, 14.96 |
| `boardwalk_blocks_landmark_quay` | -91, 25.47, 10 | 10.4, 19.05, 9.89 |
| `boardwalk_blocks_landmark_steps` | 8, 24.71, 36 | 21, 17.53, 8.6 |
| `boardwalk_blocks_laundry` | 71, 4, 68 | 114, 24, 88 |
| `boardwalk_blocks_nets` | -64, 4, 65.5 | 96, 24, 93 |
| `boardwalk_blocks_post_office` | 4.5, 4, -74 | 137, 24, 84 |
| `boardwalk_blocks_quay` | -92.25, 4, 20 | 40.5, 24, 88 |
| `boardwalk_blocks_steps` | -7, 4, 56 | 62, 24, 64 |
| `boardwalk_blocks_water` | 0, -6.5, 0 | 400, 1, 400 |

## Collision list

77 boxes in plan coordinates. The rotation is in degrees and only used by the ramps, each around one axis: `CFrame.new(center) * CFrame.Angles(math.rad(x), math.rad(y), math.rad(z))`. A positive turn around z lifts the eastern end, a positive turn around x lowers the southern end. The top of a ramp's box runs exactly from one floor edge to the other. Water has no collision.

## Colors

| Color | Hex | Share of the surface |
|---|---|---|
| Teal Dark | `#86A19E` | 34% |
| Clay | `#C9AE9C` | 23% |
| Cream | `#E9DDC6` | 8% |
| Mist | `#C3C9CF` | 8% |
| Sage | `#B4BFA6` | 6% |
| Sand | `#D9C4A0` | 4% |
| Cream Light | `#F5EDDC` | 3% |
| Teal | `#A3BDBA` | 3% |
| Sand Dark | `#BDA682` | 2% |
| Stone Dark | `#8E9197` | 2% |
| Clay Dark | `#AD9180` | 1% |
| Stone | `#A3A6AB` | 1% |
| Cream Dark | `#CFC0A3` | 1% |
| Mist Dark | `#A6ADB5` | 1% |
| Gunmetal Light | `#6B7180` | 0% |
| Sage Dark | `#98A389` | 0% |
| Ink | `#262B40` | 0% |
| Mist Light | `#DADFE3` | 0% |
| Hair Light Brown Light | `#946B49` | 0% |
| Pine Light | `#3A7464` | 0% |
| Plum Light | `#6E4A71` | 0% |
| Skin Olive Dark | `#A47C56` | 0% |
| Hair Blonde Dark | `#AD853B` | 0% |
| Hair Auburn | `#743223` | 0% |
| Teal Light | `#BCD1CE` | 0% |
| Hair Light Brown | `#7A5538` | 0% |
| Graphite | `#3B4152` | 0% |
| Plum | `#5B3A5E` | 0% |
| Skin Tan Dark | `#946347` | 0% |
| Hair Blonde | `#D0A552` | 0% |
| Skin Brown | `#8A5640` | 0% |
| Skin Fair Light | `#E8BCA1` | 0% |
| Surge | `#FFC21F` | 0% |
| Patch | `#E0568F` | 0% |

## Files

- `boardwalk_blocks_cover.glb`: opened again in an empty scene, the same as the original
- `boardwalk_blocks.glb`: opened again in an empty scene, the same as the original
- `boardwalk_blocks_collision.json`: written and read back
- `preview_1_above.png`
- `preview_2_angled.png`
- `preview_3_eyes.png`
- `preview_4_cover.png`
- `preview_5_landmarks.png`
- `preview_6_collision.png`

## Warnings

- Could not read size from the request. Compare it by hand

## Notes

- Changed on 2026-12-24: full cover went from Stone to Cream Light and the two Pipe valves to Teal Light. Compared byte by byte with the approved file: 17 of the 44 meshes differ, only in their colors, and the collision list is identical. `boardwalk_blocks_cover.glb` holds those 17 meshes at the same place in the map.
- Three landmarks stand on cover: `landmark_bakery` on `cover_oven`, `landmark_cold_hall` on `cover_ice_machine` and `landmark_post_office` on `cover_sorting_kiosk`. Move them together. Every cover has its origin at the middle of its own underside, every landmark at 0, 0, 0 of the map.
- The place for `fan_windmill` is the middle of its square in the plan, on the floor of the Basin: 0, -4, -4 in plan coordinates.
- The windmill is missing in the pictures at eye height. It will show up in M1, M2 and the one from the bottom of the Basin, but its square is never between the camera and the player.

## Known problems

- Full cover has the same Cream Light as the frames of the openings. Where the two overlap in view, as at B2, only the light and shadow keep them apart.

## Not checked

- How it looks, and which way it faces, in Roblox Studio. The main session checks that after importing.
