# cold_hall_area

**Result:** all automatic checks passed

The cold_hall of boardwalk_blocks, put together from finished pieces. It has no export of its own. It replaces these meshes: `boardwalk_blocks_cold_hall`, `boardwalk_blocks_landmark_cold_hall`, `boardwalk_blocks_cover_ice_machine`, `boardwalk_blocks_cover_freezer_row`, `boardwalk_blocks_cover_stacked_freezers`, `boardwalk_blocks_cover_shelf`, `boardwalk_blocks_cover_cold_store`, `boardwalk_blocks_cover_cool_boxes`, `boardwalk_blocks_cover_counter`.

| | Result | At most |
|---|---|---|
| Triangles, with all copies counted | 56,646 | 150,000 |
| Different meshes | 33 | 45 |
| Pieces | 118 | |

## How to place the pieces

`cold_hall_area.json` has the place of the **origin** of every piece, in plan coordinates. `CFrame.new(x, height, z) * CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))`. Without rotation the front looks north (−z), which is the front of a model in Roblox. Around the height, 90 looks west, 180 south and 270 east.

`cold_hall_area_pieces.json` has the size of every mesh and `center`: where the middle of the box around it lies, seen from its origin. A MeshPart is placed by that middle:

```lua
part.CFrame = CFrame.new(position) * CFrame.Angles(rotation in radians) * CFrame.new(center)
```

**Example:** `harbor_walls_cool_upright` at 64.5, 0, -80.5 with rotation 0, 90, 0 has its center at 0, 8, -0.12 from its origin. Its box in the map then runs from 63.76, 0, -81 to 65, 16, -80.

## Checks

1. **Compared with the plan:** 0 of 2,112 squares differ. Largest difference: floor 0.090, low cover 0.050, high cover 0.200. These pieces hang above the floor and were taken away for it, so no square had to be left out: `cold_hall_machine_cone`, `cold_hall_details_beam`, `cold_hall_details_beam_high`, `cold_hall_details_snowman`, `harbor_details_vent`, `harbor_details_sign`, `basin_details_frost_pipe`.
2. **Lines of sight** between random pairs of points in the area, through the pieces and through the collision boxes:

| Eye height | Pairs | Differ | Of these, right at an edge |
|---|---|---|---|
| 4.5 | 4,000 | 36 (0.9%) | 36 |
| 3.2 | 4,000 | 34 (0.9%) | 34 |

   "Right at an edge" means that boxes 0.25 larger and boxes 0.5 smaller already give different answers.
3. **Seams:** 0 holes in 115,400 looks at the seams and around the area, together with the plain blocks. 0 visible overlapping faces.
4. **Boxes:** walls and cover stick out at most 0.25 studs. The deepest dent in the walls, measured at 62,983 points over their whole height, is 0.42.
5. **Slits:** below 8 studs, you can see straight through the cover in 0 of 86,600 places.
6. **Unchanged files:** SHA-256 of the uploaded models, written down before this area was built (`uploaded.json`), and now:

| File | SHA-256 now | The same |
|---|---|---|
| `harbor_walls/harbor_walls.glb` | `96d6dc9f1e08ea00e4435d33fe5588a12d62b23efaab29cbad394ec0cdb80dcc` | yes |
| `harbor_walls_cream/harbor_walls_cream.glb` | `910f3b01b67d9ae4c2a6aac9009c57f7daa6219fc400282ae8959d142b4be74f` | yes |
| `harbor_walls_teal/harbor_walls_teal.glb` | `351ae0e1abc532a48a6b512085edd485b85082cf6e92a58fd15ed88ceb3af837` | yes |
| `harbor_ground/harbor_ground.glb` | `eaeb785896bd3e13e289f259ab765d3d0b5540909980fcacb2be56b9a0b6ad23` | yes |
| `harbor_ground_cream/harbor_ground_cream.glb` | `a0ba68973bf46cb17cd8f6e3e3050f2645f0b40493a533df1fe6c30340629be1` | yes |
| `harbor_basin/harbor_basin.glb` | `0590eeab830de6ec1ee639fd65cd3b1da96aa8bbe52aab5bb6b05405b74f0cfd` | yes |
| `harbor_details/harbor_details.glb` | `f6d5fc3e4272195aef692e600205b6d3f73debfe96c0fdbaadea0c2cf2458217` | yes |
| `basin_cover/basin_cover.glb` | `78e42458c535870252ecc6d5c22e2aa8a07461d611574e3ce33f067ecc8d1123` | yes |
| `basin_details/basin_details.glb` | `afd94bc45fde47591fd379d5b3742b89b76eb8806b13a94210259cc80c76d22e` | yes |
| `basin_rest/basin_rest.glb` | `8a07b818ce4a0276ee2594a4e9f38364f5e3a33163063d9494d2d597050d97af` | yes |
| `bakery_rest/bakery_rest.glb` | `1339df6af11e1142c0e959e2c91133de19b33ca0126321ff46640ed88dd7cb8a` | yes |
| `crate/crate.glb` | `d1b8b4f041f29ee8021cb56f1e5eb8f9c9834b2ac3608307a3d21e3e787fd6f8` | yes |
| `fan_windmill/fan_windmill.glb` | `552eb568ea1ccb34e7fa3295939fc60e29c5bb7056bdc6f2179628971f799db8` | yes |

7. **Nothing floats:** 0 pieces do. Every piece from 8 studs up was compared with all areas of the plan, not only this one.
   - On a building or cover over its whole footprint, where a roof edge may stick out 0.25: `cold_hall_details_letter_b` (1), `cold_hall_details_snowman` (1), `cold_hall_machine_cone` (1), `harbor_walls_teal_ridge` (8), `harbor_walls_teal_roof_16` (4), `harbor_walls_teal_roof_4` (6), `harbor_walls_teal_roof_8` (5), `harbor_walls_teal_roof_in` (3)
   - On a wall: `basin_details_frost_pipe` (2), `harbor_details_sign` (1), `harbor_details_vent` (3)
   - From one solid end to another: `cold_hall_details_beam` (2), `cold_hall_details_beam_high` (1)

| Opening | Plan | Now | Narrower than the boxes, up to the top |
|---|---|---|---|
| B1 Alley into Cold Hall | 12 | 12.00 | 0.000 |
| B2 East Drain into Cold Hall | 10 | 10.00 | 0.000 |
| B3 Post Office to Cold Hall | 10 | 10.00 | 0.000 |

## Meshes

| Mesh | Copies | Triangles each | Together |
|---|---|---|---|
| `basin_details_frost_pipe` | 2 | 500 | 1,000 |
| `cold_hall_cover_cool_boxes` | 1 | 1,492 | 1,492 |
| `cold_hall_cover_counter` | 1 | 1,762 | 1,762 |
| `cold_hall_cover_freezer_row` | 1 | 3,624 | 3,624 |
| `cold_hall_cover_shelf` | 1 | 3,956 | 3,956 |
| `cold_hall_cover_stacked_freezers` | 1 | 2,040 | 2,040 |
| `cold_hall_details_beam` | 2 | 496 | 992 |
| `cold_hall_details_beam_high` | 1 | 496 | 496 |
| `cold_hall_details_letter_b` | 1 | 130 | 130 |
| `cold_hall_details_snowman` | 1 | 494 | 494 |
| `cold_hall_machine_cone` | 1 | 3,836 | 3,836 |
| `cold_hall_machine_machine` | 1 | 7,478 | 7,478 |
| `cold_hall_rest` | 1 | 196 | 196 |
| `cold_hall_store` | 1 | 4,372 | 4,372 |
| `harbor_details_sign` | 1 | 376 | 376 |
| `harbor_details_vent` | 3 | 406 | 1,218 |
| `harbor_ground_cool_border_10` | 8 | 100 | 800 |
| `harbor_ground_cool_border_11` | 8 | 208 | 1,664 |
| `harbor_ground_cool_border_corner` | 4 | 88 | 352 |
| `harbor_ground_cool_tile_a` | 14 | 144 | 2,016 |
| `harbor_ground_cool_tile_b` | 2 | 412 | 824 |
| `harbor_walls_cool_corner_in` | 3 | 68 | 204 |
| `harbor_walls_cool_end` | 12 | 176 | 2,112 |
| `harbor_walls_cool_upright` | 5 | 308 | 1,540 |
| `harbor_walls_cool_wall_16` | 4 | 988 | 3,952 |
| `harbor_walls_cool_wall_4` | 6 | 216 | 1,296 |
| `harbor_walls_cool_wall_8` | 5 | 280 | 1,400 |
| `harbor_walls_cream_face_upright` | 1 | 304 | 304 |
| `harbor_walls_teal_ridge` | 8 | 376 | 3,008 |
| `harbor_walls_teal_roof_16` | 4 | 408 | 1,632 |
| `harbor_walls_teal_roof_4` | 6 | 132 | 792 |
| `harbor_walls_teal_roof_8` | 5 | 224 | 1,120 |
| `harbor_walls_teal_roof_in` | 3 | 56 | 168 |

Delivered but not used in this area: `basin_details_flour`, `basin_details_swim_ring`, `harbor_details_cable`, `harbor_details_lamp_post`, `harbor_details_letter_a`, `harbor_details_pipe`, `harbor_details_pipe_corner`, `harbor_details_plant_box`, `harbor_walls_cream_corner_in`, `harbor_walls_cream_corner_out`, `harbor_walls_cream_end`, `harbor_walls_cream_face_4`, `harbor_walls_cream_roof_8`, `harbor_walls_cream_roof_in`, `harbor_walls_cream_roof_out`, `harbor_walls_cream_upright`, `harbor_walls_cream_wall_16`, `harbor_walls_cream_wall_4`, `harbor_walls_cream_wall_8`, `harbor_walls_teal_roof_out`.

## Every piece in plan coordinates

x is east, y is height, z is south, as in Roblox. Center and size are those of the box around the placed piece.

| Piece | Center (x, y, z) | Size (x, y, z) |
|---|---|---|
| `harbor_walls_cool_upright` | 64.38, 8, -80.5 | 1.24, 16, 1 |
| `harbor_walls_cool_wall_4` | 67, 6, -80.45 | 4, 12, 1.1 |
| `harbor_walls_teal_roof_4` | 67, 14, -80.38 | 4, 4, 1.24 |
| `harbor_walls_cool_end` | 69.5, 8, -80.38 | 1, 16, 1.24 |
| `harbor_walls_cool_wall_8` | 74, 6, -80.42 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 74, 14, -80.38 | 8, 4, 1.24 |
| `harbor_walls_cool_end` | 78.5, 8, -80.38 | 1, 16, 1.24 |
| `harbor_walls_cool_wall_4` | 81, 6, -80.45 | 4, 12, 1.1 |
| `harbor_walls_teal_roof_4` | 81, 14, -80.38 | 4, 4, 1.24 |
| `harbor_walls_cool_end` | 83.5, 8, -80.38 | 1, 16, 1.24 |
| `harbor_walls_cool_wall_8` | 88, 6, -80.42 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 88, 14, -80.38 | 8, 4, 1.24 |
| `harbor_walls_cool_end` | 92.5, 8, -80.38 | 1, 16, 1.24 |
| `harbor_walls_cool_wall_4` | 95, 6, -80.45 | 4, 12, 1.1 |
| `harbor_walls_teal_roof_4` | 95, 14, -80.38 | 4, 4, 1.24 |
| `harbor_walls_cool_end` | 97.5, 8, -80.38 | 1, 16, 1.24 |
| `harbor_walls_cool_wall_8` | 102, 6, -80.42 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 102, 14, -80.38 | 8, 4, 1.24 |
| `harbor_walls_cool_end` | 106.5, 8, -80.38 | 1, 16, 1.24 |
| `harbor_walls_cool_wall_4` | 109, 6, -80.45 | 4, 12, 1.1 |
| `harbor_walls_teal_roof_4` | 109, 14, -80.38 | 4, 4, 1.24 |
| `harbor_walls_cool_corner_in` | 112, 6, -80 | 2, 12, 2 |
| `harbor_walls_teal_roof_in` | 112, 14, -80 | 2, 4, 2 |
| `harbor_walls_cool_wall_16` | 112.42, 6, -71 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_16` | 112.38, 14, -71 | 1.24, 4, 16 |
| `harbor_walls_cool_end` | 112.38, 8, -62.5 | 1.24, 16, 1 |
| `harbor_walls_cool_wall_8` | 112.42, 6, -58 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 112.38, 14, -58 | 1.24, 4, 8 |
| `harbor_walls_cool_end` | 112.38, 8, -53.5 | 1.24, 16, 1 |
| `harbor_walls_cool_wall_16` | 112.42, 6, -45 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_16` | 112.38, 14, -45 | 1.24, 4, 16 |
| `harbor_walls_cool_corner_in` | 112, 6, -36 | 2, 12, 2 |
| `harbor_walls_teal_roof_in` | 112, 14, -36 | 2, 4, 2 |
| `harbor_walls_cool_wall_16` | 103, 6, -35.58 | 16, 12, 1.15 |
| `harbor_walls_teal_roof_16` | 103, 14, -35.62 | 16, 4, 1.24 |
| `harbor_walls_cool_wall_16` | 87, 6, -35.58 | 16, 12, 1.15 |
| `harbor_walls_teal_roof_16` | 87, 14, -35.62 | 16, 4, 1.24 |
| `harbor_walls_cool_upright` | 78.5, 8, -35.62 | 1, 16, 1.24 |
| `harbor_walls_cream_face_upright` | 65.5, 8, -36.12 | 1, 16, 0.24 |
| `harbor_walls_cool_corner_in` | 64, 6, -36 | 2, 12, 2 |
| `harbor_walls_teal_roof_in` | 64, 14, -36 | 2, 4, 2 |
| `harbor_walls_cool_wall_4` | 63.55, 6, -39 | 1.1, 12, 4 |
| `harbor_walls_teal_roof_4` | 63.62, 14, -39 | 1.24, 4, 4 |
| `harbor_walls_cool_end` | 63.62, 8, -41.5 | 1.24, 16, 1 |
| `harbor_walls_cool_wall_8` | 63.58, 6, -46 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 63.62, 14, -46 | 1.24, 4, 8 |
| `harbor_walls_cool_end` | 63.62, 8, -50.5 | 1.24, 16, 1 |
| `harbor_walls_cool_upright` | 63.62, 8, -51.5 | 1.24, 16, 1 |
| `harbor_walls_cool_upright` | 63.62, 8, -62.5 | 1.24, 16, 1 |
| `harbor_walls_cool_end` | 63.62, 8, -63.5 | 1.24, 16, 1 |
| `harbor_walls_cool_wall_4` | 63.55, 6, -66 | 1.1, 12, 4 |
| `harbor_walls_teal_roof_4` | 63.62, 14, -66 | 1.24, 4, 4 |
| `harbor_walls_cool_end` | 63.62, 8, -68.5 | 1.24, 16, 1 |
| `harbor_walls_cool_upright` | 63.62, 8, -69.5 | 1.24, 16, 1 |
| `cold_hall_rest` | 95, 4, -62.5 | 66, 24, 107 |
| `harbor_ground_cool_tile_a` | 71.5, -0.25, -73 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 82.5, -0.25, -73 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 93.5, -0.25, -73 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_b` | 104.5, -0.25, -73 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 71.5, -0.25, -63 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 82.5, -0.25, -63 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 93.5, -0.25, -63 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 104.5, -0.25, -63 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_b` | 71.5, -0.25, -53 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 82.5, -0.25, -53 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 93.5, -0.25, -53 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 104.5, -0.25, -53 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 71.5, -0.25, -43 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 82.5, -0.25, -43 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 93.5, -0.25, -43 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 104.5, -0.25, -43 | 11, 0.5, 10 |
| `harbor_ground_cool_border_11` | 71.5, -0.25, -79 | 11, 0.5, 2 |
| `harbor_ground_cool_border_11` | 71.5, -0.25, -37 | 11, 0.5, 2 |
| `harbor_ground_cool_border_10` | 65, -0.25, -73 | 2, 0.5, 10 |
| `harbor_ground_cool_border_10` | 111, -0.25, -73 | 2, 0.5, 10 |
| `harbor_ground_cool_border_11` | 82.5, -0.25, -79 | 11, 0.5, 2 |
| `harbor_ground_cool_border_11` | 82.5, -0.25, -37 | 11, 0.5, 2 |
| `harbor_ground_cool_border_10` | 65, -0.25, -63 | 2, 0.5, 10 |
| `harbor_ground_cool_border_10` | 111, -0.25, -63 | 2, 0.5, 10 |
| `harbor_ground_cool_border_11` | 93.5, -0.25, -79 | 11, 0.5, 2 |
| `harbor_ground_cool_border_11` | 93.5, -0.25, -37 | 11, 0.5, 2 |
| `harbor_ground_cool_border_10` | 65, -0.25, -53 | 2, 0.5, 10 |
| `harbor_ground_cool_border_10` | 111, -0.25, -53 | 2, 0.5, 10 |
| `harbor_ground_cool_border_11` | 104.5, -0.25, -79 | 11, 0.5, 2 |
| `harbor_ground_cool_border_11` | 104.5, -0.25, -37 | 11, 0.5, 2 |
| `harbor_ground_cool_border_10` | 65, -0.25, -43 | 2, 0.5, 10 |
| `harbor_ground_cool_border_10` | 111, -0.25, -43 | 2, 0.5, 10 |
| `harbor_ground_cool_border_corner` | 65, -0.25, -79 | 2, 0.5, 2 |
| `harbor_ground_cool_border_corner` | 111, -0.25, -79 | 2, 0.5, 2 |
| `harbor_ground_cool_border_corner` | 111, -0.25, -37 | 2, 0.5, 2 |
| `harbor_ground_cool_border_corner` | 65, -0.25, -37 | 2, 0.5, 2 |
| `cold_hall_cover_freezer_row` | 75, 4.1, -60.03 | 6.48, 8.2, 8.37 |
| `cold_hall_cover_stacked_freezers` | 73, 4.07, -74.9 | 6.49, 8.14, 10.2 |
| `cold_hall_cover_shelf` | 74, 4.11, -46 | 6.48, 8.22, 6.48 |
| `cold_hall_cover_cool_boxes` | 85, 2, -46 | 6.32, 4, 4.3 |
| `cold_hall_cover_counter` | 104, 2.01, -65 | 4.4, 4.02, 10.4 |
| `cold_hall_machine_machine` | 91.02, 7.1, -57.99 | 10.44, 14.2, 12.47 |
| `cold_hall_machine_cone` | 91, 23.82, -58 | 9.89, 19.63, 9.89 |
| `cold_hall_store` | 103.88, 7.09, -40.12 | 16.24, 14.18, 8.24 |
| `cold_hall_details_letter_b` | 88.05, 11, -79.88 | 4.1, 6, 0.25 |
| `cold_hall_details_snowman` | 100, 15.22, -42.8 | 2.74, 2.44, 1.57 |
| `cold_hall_details_beam` | 103, 17.23, -58 | 1, 2.46, 50 |
| `cold_hall_details_beam` | 109, 17.23, -58 | 1, 2.46, 50 |
| `cold_hall_details_beam_high` | 88, 17.99, -39.5 | 50, 3.99, 1 |
| `basin_details_frost_pipe` | 102, 9.55, -79.59 | 7.93, 1.97, 0.9 |
| `basin_details_frost_pipe` | 111.59, 9.55, -58 | 0.9, 1.97, 7.93 |
| `harbor_details_vent` | 81, 9.4, -79.7 | 3, 2.2, 0.6 |
| `harbor_details_vent` | 95, 9.4, -79.7 | 3, 2.2, 0.6 |
| `harbor_details_vent` | 64.3, 9.4, -39 | 0.6, 2.2, 3 |
| `harbor_details_sign` | 65.24, 10.64, -66 | 2.48, 2.7, 0.76 |
| `harbor_walls_teal_ridge` | 76, 17.75, -87 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 90, 17.75, -87 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 106, 17.75, -87 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 118, 17.75, -70 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 118, 17.75, -58 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 118, 17.75, -46 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 92, 17.75, -29 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 106, 17.75, -29 | 8, 3.5, 3 |

## Files

- `cold_hall_area.json`
- `cold_hall_area_pieces.json`
- `preview_1_above.png`
- `preview_2_angled.png`
- `preview_3_eyes.png`
- `preview_4_gray.png`
- `preview_5_roof.png`
- `preview_6_coolant.png`
- `preview_7_agents.png`

## Notes

- West of B1, 1 stud of the wall belongs to `boardwalk_blocks_alley`, which stays. `harbor_walls_cream_face_upright` lies flat on it, at most 0.25 thick, as beside M1 in the Basin. It may stay when the Alley is finished.
- At B3 the wall north of the opening stands on this side of the line and the wall south of it on the side of the Post Office, as in the plan. Both uprights stand on their own wall, and the opening is 10 wide between them.
- The cold store is a model of its own, `cold_hall_store`, because it is a small building with its own walls, door and roof.
- Two beams run from north to south over the east side, and one from west to east near the south wall, on taller feet, so it crosses over the other two. None of them lies above the plant area.
- Pieces that need no collision: everything of `cold_hall_details`, `harbor_details` and `basin_details`, `harbor_walls_teal_ridge`, `cold_hall_machine_cone`, `harbor_walls_cream_face_upright` and `cold_hall_rest`. The collision list of `boardwalk_blocks` stays as it is.

## Known problems

- Haze stands out from the Teal walls a little less than Surge. Average difference in color (CIELAB) between the clothes and the wall, measured in `preview_7_agents.png`: in the sun Haze 40 and Surge 42, in the shade Haze 34 and Surge 38. Haze's green is lighter than Surge's navy, so a lighter wall helps both and does not close the gap. The walls can be made lighter with `WALL` in `harbor_walls_cool.py`, but then the light cover stands out less.

## Not checked

- How it looks in Roblox Studio, and how fast it runs there.
