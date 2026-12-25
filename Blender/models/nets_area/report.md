# nets_area

**Result:** all automatic checks passed

The nets and steps of boardwalk_blocks, put together from finished pieces. It has no export of its own. It replaces these meshes: `boardwalk_blocks_nets`, `boardwalk_blocks_landmark_nets`, `boardwalk_blocks_cover_cable_spools`, `boardwalk_blocks_steps`, `boardwalk_blocks_landmark_steps`.

| | Result | At most |
|---|---|---|
| Triangles, with all copies counted | 60,030 | 100,000 |
| Different meshes | 40 | 45 |
| Pieces | 193 | |

## How to place the pieces

`nets_area.json` has the place of the **origin** of every piece, in plan coordinates. `CFrame.new(x, height, z) * CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))`. Without rotation the front looks north (−z), which is the front of a model in Roblox. Around the height, 90 looks west, 180 south and 270 east.

`nets_area_pieces.json` has the size of every mesh and `center`: where the middle of the box around it lies, seen from its origin. A MeshPart is placed by that middle:

```lua
part.CFrame = CFrame.new(position) * CFrame.Angles(rotation in radians) * CFrame.new(center)
```

**Example:** `harbor_walls_nets_face_3` at -95.5, 0, 42 with rotation 0, 180, 0 has its center at 0, 8, -0.12 from its origin. Its box in the map then runs from -97, 0, 42 to -94, 16, 42.24.

## Checks

1. **Compared with the plan:** 0 of 2,892 squares differ. Largest difference: floor 0.090, low cover 0.000, high cover 0.140. These pieces hang above the floor and were taken away for it, so no square had to be left out: `nets_crane`, `steps_clock`, `harbor_details_cable`, `harbor_details_sign`, `harbor_details_plant_box`, `quay_details_net`, `nets_details_prize_plug`.
2. **Lines of sight** between random pairs of points in the area, through the pieces and through the collision boxes:

| Eye height | Pairs | See each other | Differ | Of these, right at an edge |
|---|---|---|---|---|
| 4.5 | 4,000 | 1,550 | 8 (0.2%) | 8 |
| 3.2 | 4,000 | 1,550 | 8 (0.2%) | 8 |
| 4.5 | 4,000, one point in this area and one in the finished Quay or the Bakery behind it | 66 | 0 (0.0%) | 0 |
| 3.2 | 4,000, one point in this area and one in the finished Quay or the Bakery behind it | 66 | 0 (0.0%) | 0 |
| 4.5 | 4,000, one point in Steps and one in the square or the basin | 861 | 4 (0.1%) | 4 |
| 3.2 | 4,000, one point in Steps and one in the square or the basin | 780 | 4 (0.1%) | 4 |

   "Right at an edge" means that boxes 0.25 larger and boxes 0.5 smaller already give different answers.
3. **Seams:** 0 holes in 137,900 looks at the seams and around the area, together with the plain blocks. 0 visible overlapping faces. 0 looks met a known fault that may stay: the fold above the cab window of `nets_crane`, see the known problems.
4. **Boxes:** walls and cover stick out at most 0.24 studs. The deepest dent in the walls, measured at 160,888 points over their whole height, is 0.42.
5. **Slits:** below 8 studs, you can see straight through the cover in 0 of 13,650 places.
6. **Unchanged files:** SHA-256 of the uploaded models, written down before this area was built (`uploaded.json`), and now:

| File | SHA-256 now | The same |
|---|---|---|
| `harbor_walls/harbor_walls.glb` | `96d6dc9f1e08ea00e4435d33fe5588a12d62b23efaab29cbad394ec0cdb80dcc` | yes |
| `harbor_walls_cream/harbor_walls_cream.glb` | `910f3b01b67d9ae4c2a6aac9009c57f7daa6219fc400282ae8959d142b4be74f` | yes |
| `harbor_walls_teal/harbor_walls_teal.glb` | `351ae0e1abc532a48a6b512085edd485b85082cf6e92a58fd15ed88ceb3af837` | yes |
| `harbor_walls_cool/harbor_walls_cool.glb` | `bd16d596d5bbca271e0a62182235290cc646e529321c5c7be2e03dc15e969a84` | yes |
| `harbor_ground/harbor_ground.glb` | `eaeb785896bd3e13e289f259ab765d3d0b5540909980fcacb2be56b9a0b6ad23` | yes |
| `harbor_ground_cream/harbor_ground_cream.glb` | `a0ba68973bf46cb17cd8f6e3e3050f2645f0b40493a533df1fe6c30340629be1` | yes |
| `harbor_ground_cool/harbor_ground_cool.glb` | `d1b45e26d0f874bd66b83f2381ba4ac416b00bc6a169da3d2b80af670212718b` | yes |
| `harbor_basin/harbor_basin.glb` | `0590eeab830de6ec1ee639fd65cd3b1da96aa8bbe52aab5bb6b05405b74f0cfd` | yes |
| `harbor_details/harbor_details.glb` | `f6d5fc3e4272195aef692e600205b6d3f73debfe96c0fdbaadea0c2cf2458217` | yes |
| `basin_cover/basin_cover.glb` | `78e42458c535870252ecc6d5c22e2aa8a07461d611574e3ce33f067ecc8d1123` | yes |
| `basin_details/basin_details.glb` | `afd94bc45fde47591fd379d5b3742b89b76eb8806b13a94210259cc80c76d22e` | yes |
| `basin_rest/basin_rest.glb` | `8a07b818ce4a0276ee2594a4e9f38364f5e3a33163063d9494d2d597050d97af` | yes |
| `bakery_oven/bakery_oven.glb` | `c7a84853df529ae0136b42b39c975e8e670aa3fb506d9b4755cd9a9a97d3b823` | yes |
| `bakery_shop/bakery_shop.glb` | `f0a03395f091ab81ce4eed7ca2e978fdca6bfeadaf90cc0587d1ca80c1f8241e` | yes |
| `bakery_cover/bakery_cover.glb` | `e8f2410095473eb6f06e23486bfdb86c4b8b92704581d5f808fd8cc1bc7c91c1` | yes |
| `bakery_rest/bakery_rest.glb` | `1339df6af11e1142c0e959e2c91133de19b33ca0126321ff46640ed88dd7cb8a` | yes |
| `cold_hall_machine/cold_hall_machine.glb` | `4c6f9f5e9661b34d2f04df88c57f67bf179de12b252fa2d95aa5e4fb6d382d11` | yes |
| `cold_hall_cover/cold_hall_cover.glb` | `5a39137792d2d3b831d9247d49ff1fc3cdd9d992528f8e6032f219f894182ced` | yes |
| `cold_hall_store/cold_hall_store.glb` | `4da58af1e14f5047d22d4812bec0cf1a7f4a393ebce8f0e1822b3693b398ed3c` | yes |
| `cold_hall_details/cold_hall_details.glb` | `df4a0203bd17cc406647c8d89487f9a25d30b76a02dd2d9db36ad3eb14ecd6fd` | yes |
| `cold_hall_rest/cold_hall_rest.glb` | `ad6dde5d4b43958a89240da91d76d0baac34a2590032b9df515b576fe1981f53` | yes |
| `crate/crate.glb` | `d1b8b4f041f29ee8021cb56f1e5eb8f9c9834b2ac3608307a3d21e3e787fd6f8` | yes |
| `fan_windmill/fan_windmill.glb` | `552eb568ea1ccb34e7fa3295939fc60e29c5bb7056bdc6f2179628971f799db8` | yes |
| `harbor_walls_sand/harbor_walls_sand.glb` | `6d30a6a62f32f7b9fe817ec30d732854f6a1e2d95a690b594f210e15ea0d67b3` | yes |
| `harbor_ground_sand/harbor_ground_sand.glb` | `169327dde68346b48d0e407e4a6e18bac69908cbb417eff577e86482a98ef5a6` | yes |
| `quay_lighthouse/quay_lighthouse.glb` | `5dfcc1ac655a97be8fddcbc7e7af6388eb68e67387f0040835ed3d0cee7900f7` | yes |
| `quay_cover/quay_cover.glb` | `8dfc654fc75f03113113cd7be6ca6930f30cd53f817af3024f8d1c5ba2d2ca1e` | yes |
| `quay_details/quay_details.glb` | `5762519b21b565ed54e993cbb6a324c71503d317b41b373925fb4746e106a918` | yes |
| `quay_rest/quay_rest.glb` | `084565c65b310a558023631c2b34a49bdbe82d29d54bb19ff2bc4c2651bf6d49` | yes |

7. **Nothing floats:** 0 pieces do. Every piece from 8 studs up was compared with all areas of the plan, not only this one.
   - On a building or cover over its whole footprint, where a roof edge may stick out 0.25: `harbor_walls_cream_roof_8` (9), `harbor_walls_cream_roof_in` (1), `harbor_walls_cream_roof_out` (2), `harbor_walls_nets_roof_4` (8), `harbor_walls_ridge` (12), `harbor_walls_roof_4` (2), `harbor_walls_roof_8` (22), `harbor_walls_roof_in` (2), `harbor_walls_roof_out` (1), `nets_crane` (1)
   - On a wall: `harbor_details_plant_box` (4), `harbor_details_sign` (3), `nets_details_prize_plug` (1), `quay_details_net` (3)
   - From one solid end to another: `harbor_details_cable` (2), `steps_clock` (1)
   - `steps_clock`, below 17.9, is 2 separate legs, and each stands on a building by itself: x -2.45 to 1.594, z 33 to 39, x 14.406 to 18.45, z 33 to 39

| Opening | Plan | Now | Narrower than the boxes, up to the top |
|---|---|---|---|
| M1 Steps into the square | 12 | 12.00 | 0.000 |
| Quay Quay to Nets | 10 | 10.00 | 0.000 |
| Ferry-W Ferry to Nets | 12 | 12.00 | 0.000 |
| Street-W Nets to the street | 10 | 10.00 | 0.000 |
| Street-E The street into Steps | 10 | 10.00 | 0.000 |
| Ferry-E Ferry to Steps | 12 | 12.00 | 0.000 |
| Laundry Laundry to Steps | 10 | 10.00 | 0.000 |

## Meshes

| Mesh | Copies | Triangles each | Together |
|---|---|---|---|
| `harbor_details_cable` | 2 | 444 | 888 |
| `harbor_details_plant_box` | 4 | 452 | 1,808 |
| `harbor_details_sign` | 3 | 376 | 1,128 |
| `harbor_ground_border_corner` | 4 | 88 | 352 |
| `harbor_ground_nets_border_19` | 4 | 176 | 704 |
| `harbor_ground_nets_gate_4` | 2 | 124 | 248 |
| `harbor_ground_nets_steps_6` | 2 | 320 | 640 |
| `harbor_ground_nets_steps_a` | 3 | 388 | 1,164 |
| `harbor_ground_nets_steps_turn` | 2 | 676 | 1,352 |
| `harbor_ground_nets_yard_a` | 14 | 168 | 2,352 |
| `harbor_ground_nets_yard_b` | 2 | 532 | 1,064 |
| `harbor_ground_sand_border_10` | 7 | 100 | 700 |
| `harbor_walls_cream_corner_in` | 1 | 68 | 68 |
| `harbor_walls_cream_corner_out` | 2 | 124 | 248 |
| `harbor_walls_cream_end` | 15 | 176 | 2,640 |
| `harbor_walls_cream_roof_8` | 9 | 224 | 2,016 |
| `harbor_walls_cream_roof_in` | 1 | 56 | 56 |
| `harbor_walls_cream_roof_out` | 2 | 72 | 144 |
| `harbor_walls_cream_upright` | 9 | 308 | 2,772 |
| `harbor_walls_cream_wall_4` | 8 | 216 | 1,728 |
| `harbor_walls_cream_wall_8` | 9 | 280 | 2,520 |
| `harbor_walls_nets_face_3` | 1 | 364 | 364 |
| `harbor_walls_nets_roof_4` | 8 | 132 | 1,056 |
| `harbor_walls_ridge` | 12 | 376 | 4,512 |
| `harbor_walls_roof_4` | 2 | 132 | 264 |
| `harbor_walls_roof_8` | 22 | 224 | 4,928 |
| `harbor_walls_roof_in` | 2 | 56 | 112 |
| `harbor_walls_roof_out` | 1 | 72 | 72 |
| `harbor_walls_sand_corner_in` | 2 | 68 | 136 |
| `harbor_walls_sand_corner_out` | 1 | 124 | 124 |
| `harbor_walls_sand_end` | 10 | 176 | 1,760 |
| `harbor_walls_sand_wall_16` | 5 | 988 | 4,940 |
| `harbor_walls_sand_wall_4` | 2 | 216 | 432 |
| `harbor_walls_sand_wall_8` | 12 | 280 | 3,360 |
| `nets_cover` | 1 | 4,994 | 4,994 |
| `nets_crane` | 1 | 3,592 | 3,592 |
| `nets_details_prize_plug` | 1 | 498 | 498 |
| `nets_rest` | 1 | 502 | 502 |
| `quay_details_net` | 3 | 492 | 1,476 |
| `steps_clock` | 1 | 2,316 | 2,316 |

Delivered but not used in this area: `harbor_details_lamp_post`, `harbor_details_letter_a`, `harbor_details_pipe`, `harbor_details_pipe_corner`, `harbor_details_vent`, `harbor_ground_border_16`, `harbor_ground_quay_16`, `harbor_ground_quay_4`, `harbor_ground_quay_corner`, `harbor_ground_railing_16`, `harbor_ground_railing_4`, `harbor_ground_railing_end`, `harbor_ground_sand_border_18`, `harbor_ground_sand_deck_a`, `harbor_ground_sand_deck_b`, `harbor_ground_tile_a`, `harbor_ground_tile_b`, `harbor_walls_corner_in`, `harbor_walls_corner_out`, `harbor_walls_cream_face_4`, `harbor_walls_cream_face_upright`, `harbor_walls_cream_wall_16`, `harbor_walls_end`, `harbor_walls_nets_face_corner`, `harbor_walls_nets_face_end`, `harbor_walls_roof_16`, `harbor_walls_sand_shop_8`, `harbor_walls_sand_upright`, `harbor_walls_upright`, `harbor_walls_wall_16`, `harbor_walls_wall_4`, `harbor_walls_wall_8`, `quay_details_gull`, `quay_details_life_ring`, `quay_details_mooring_poles`.

## Every piece in plan coordinates

x is east, y is height, z is south, as in Roblox. Center and size are those of the box around the placed piece.

| Piece | Center (x, y, z) | Size (x, y, z) |
|---|---|---|
| `harbor_walls_nets_face_3` | -95.5, 8, 42.12 | 3, 16, 0.24 |
| `harbor_walls_sand_end` | -93.5, 8, 41.62 | 1, 16, 1.24 |
| `harbor_walls_sand_wall_16` | -85, 6, 41.58 | 16, 12, 1.15 |
| `harbor_walls_roof_8` | -89, 14, 41.62 | 8, 4, 1.24 |
| `harbor_walls_roof_8` | -81, 14, 41.62 | 8, 4, 1.24 |
| `harbor_walls_sand_wall_8` | -73, 6, 41.58 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -73, 14, 41.62 | 8, 4, 1.24 |
| `harbor_walls_sand_wall_8` | -65, 6, 41.58 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -65, 14, 41.62 | 8, 4, 1.24 |
| `harbor_walls_sand_corner_in` | -60, 6, 42 | 2, 12, 2 |
| `harbor_walls_roof_in` | -60, 14, 42 | 2, 4, 2 |
| `harbor_walls_sand_wall_8` | -59.58, 6, 47 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -59.62, 14, 47 | 1.24, 4, 8 |
| `harbor_walls_sand_wall_4` | -59.55, 6, 53 | 1.1, 12, 4 |
| `harbor_walls_roof_4` | -59.62, 14, 53 | 1.24, 4, 4 |
| `harbor_walls_sand_wall_8` | -59.58, 6, 59 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -59.62, 14, 59 | 1.24, 4, 8 |
| `harbor_walls_cream_upright` | -59.62, 8, 63.5 | 1.24, 16, 1 |
| `harbor_walls_cream_upright` | -59.62, 8, 74.5 | 1.24, 16, 1 |
| `harbor_walls_sand_wall_8` | -59.58, 6, 79 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -59.62, 14, 79 | 1.24, 4, 8 |
| `harbor_walls_cream_upright` | -59.5, 7.99, 83.38 | 1, 16, 1.24 |
| `harbor_walls_cream_upright` | -72.5, 8, 84.38 | 1, 16, 1.24 |
| `harbor_walls_sand_wall_8` | -77, 6, 84.42 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -77, 14, 84.38 | 8, 4, 1.24 |
| `harbor_walls_sand_wall_4` | -83, 6, 84.45 | 4, 12, 1.1 |
| `harbor_walls_roof_4` | -83, 14, 84.38 | 4, 4, 1.24 |
| `harbor_walls_sand_wall_8` | -89, 6, 84.42 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -89, 14, 84.38 | 8, 4, 1.24 |
| `harbor_walls_sand_corner_in` | -94, 6, 84 | 2, 12, 2 |
| `harbor_walls_roof_in` | -94, 14, 84 | 2, 4, 2 |
| `harbor_walls_sand_end` | -94.38, 8, 82.5 | 1.24, 16, 1 |
| `harbor_walls_sand_wall_8` | -94.42, 6, 78 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -94.38, 14, 78 | 1.24, 4, 8 |
| `harbor_walls_sand_end` | -94.38, 8, 73.5 | 1.24, 16, 1 |
| `harbor_walls_sand_wall_8` | -94.42, 6, 69 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -94.38, 14, 69 | 1.24, 4, 8 |
| `harbor_walls_sand_end` | -94.38, 8, 64.5 | 1.24, 16, 1 |
| `harbor_walls_sand_wall_8` | -94.42, 6, 60 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -94.38, 14, 60 | 1.24, 4, 8 |
| `harbor_walls_sand_end` | -94.38, 8, 55.5 | 1.24, 16, 1 |
| `harbor_walls_sand_corner_out` | -95.43, 6, 53.43 | 3.14, 12, 3.14 |
| `harbor_walls_roof_out` | -95.38, 14, 53.38 | 3.24, 4, 3.24 |
| `harbor_walls_sand_end` | -97.38, 7.99, 52.5 | 1.24, 16, 1 |
| `harbor_walls_sand_wall_16` | -51, 6, 63.58 | 16, 12, 1.15 |
| `harbor_walls_roof_8` | -55, 14, 63.62 | 8, 4, 1.24 |
| `harbor_walls_roof_8` | -47, 14, 63.62 | 8, 4, 1.24 |
| `harbor_walls_sand_end` | -42.5, 8, 63.62 | 1, 16, 1.24 |
| `harbor_walls_sand_wall_8` | -38, 6, 63.58 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -38, 14, 63.62 | 8, 4, 1.24 |
| `harbor_walls_sand_end` | -33.5, 8, 63.62 | 1, 16, 1.24 |
| `harbor_walls_sand_wall_16` | -25, 6, 63.58 | 16, 12, 1.15 |
| `harbor_walls_roof_8` | -29, 14, 63.62 | 8, 4, 1.24 |
| `harbor_walls_roof_8` | -21, 14, 63.62 | 8, 4, 1.24 |
| `harbor_walls_sand_wall_16` | -51, 6, 74.42 | 16, 12, 1.15 |
| `harbor_walls_roof_8` | -55, 14, 74.38 | 8, 4, 1.24 |
| `harbor_walls_roof_8` | -47, 14, 74.38 | 8, 4, 1.24 |
| `harbor_walls_sand_end` | -42.5, 8, 74.38 | 1, 16, 1.24 |
| `harbor_walls_sand_wall_8` | -38, 6, 74.42 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -38, 14, 74.38 | 8, 4, 1.24 |
| `harbor_walls_sand_end` | -33.5, 8, 74.38 | 1, 16, 1.24 |
| `harbor_walls_sand_wall_16` | -25, 6, 74.42 | 16, 12, 1.15 |
| `harbor_walls_roof_8` | -29, 14, 74.38 | 8, 4, 1.24 |
| `harbor_walls_roof_8` | -21, 14, 74.38 | 8, 4, 1.24 |
| `harbor_walls_cream_upright` | -16.38, 8, 63.5 | 1.24, 16, 1 |
| `harbor_walls_cream_upright` | -16.38, 8, 74.5 | 1.24, 16, 1 |
| `harbor_walls_cream_end` | -16.38, 8, 62.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_4` | -16.45, 6, 60 | 1.1, 12, 4 |
| `harbor_walls_nets_roof_4` | -16.38, 14, 60 | 1.24, 4, 4 |
| `harbor_walls_cream_wall_8` | -16.42, 6, 54 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -16.38, 14, 54 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | -16.38, 8, 49.5 | 1.24, 16, 1 |
| `harbor_walls_cream_corner_in` | -16, 6, 48 | 2, 12, 2 |
| `harbor_walls_cream_roof_in` | -16, 14, 48 | 2, 4, 2 |
| `harbor_walls_cream_end` | -14.5, 8, 47.62 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_8` | -10, 6, 47.58 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | -10, 14, 47.62 | 8, 4, 1.24 |
| `harbor_walls_cream_wall_4` | -4, 6, 47.55 | 4, 12, 1.1 |
| `harbor_walls_nets_roof_4` | -4, 14, 47.62 | 4, 4, 1.24 |
| `harbor_walls_cream_end` | -1.5, 8, 47.62 | 1, 16, 1.24 |
| `harbor_walls_cream_corner_out` | 0.57, 6, 46.57 | 3.14, 12, 3.14 |
| `harbor_walls_cream_roof_out` | 0.62, 14, 46.62 | 3.24, 4, 3.24 |
| `harbor_walls_cream_wall_8` | 1.57, 6, 41 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | 1.62, 14, 41 | 1.24, 4, 8 |
| `harbor_walls_cream_wall_4` | 1.55, 6, 35 | 1.1, 12, 4 |
| `harbor_walls_nets_roof_4` | 1.62, 14, 35 | 1.24, 4, 4 |
| `harbor_walls_cream_wall_8` | 1.57, 6, 29 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | 1.62, 14, 29 | 1.24, 4, 8 |
| `harbor_walls_cream_upright` | 1.5, 7.99, 24.62 | 1, 16, 1.24 |
| `harbor_walls_cream_upright` | 14.5, 7.99, 24.62 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_4` | 14.45, 6, 27 | 1.1, 12, 4 |
| `harbor_walls_nets_roof_4` | 14.38, 14, 27 | 1.24, 4, 4 |
| `harbor_walls_cream_wall_8` | 14.43, 6, 33 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | 14.38, 14, 33 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | 14.38, 8, 37.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | 14.43, 6, 42 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | 14.38, 14, 42 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | 13.5, 8, 60.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_4` | 11, 6, 60.45 | 4, 12, 1.1 |
| `harbor_walls_nets_roof_4` | 11, 14, 60.38 | 4, 4, 1.24 |
| `harbor_walls_cream_end` | 8.5, 8, 60.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_8` | 4, 6, 60.42 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | 4, 14, 60.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | -0.5, 8, 60.38 | 1, 16, 1.24 |
| `harbor_walls_cream_corner_out` | -2.57, 6, 61.43 | 3.14, 12, 3.14 |
| `harbor_walls_cream_roof_out` | -2.62, 14, 61.38 | 3.24, 4, 3.24 |
| `harbor_walls_cream_end` | -3.62, 8, 63.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | -3.57, 6, 68 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -3.62, 14, 68 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | -3.62, 8, 72.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_4` | -3.55, 6, 75 | 1.1, 12, 4 |
| `harbor_walls_nets_roof_4` | -3.62, 14, 75 | 1.24, 4, 4 |
| `harbor_walls_cream_end` | -3.62, 8, 77.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | -3.57, 6, 82 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -3.62, 14, 82 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | -3.62, 8, 86.5 | 1.24, 16, 1 |
| `harbor_walls_cream_upright` | -3.5, 8, 87.62 | 1, 16, 1.24 |
| `harbor_walls_cream_end` | -16.38, 8, 75.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_4` | -16.45, 6, 78 | 1.1, 12, 4 |
| `harbor_walls_nets_roof_4` | -16.38, 14, 78 | 1.24, 4, 4 |
| `harbor_walls_cream_end` | -16.38, 8, 80.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_4` | -16.45, 6, 83 | 1.1, 12, 4 |
| `harbor_walls_nets_roof_4` | -16.38, 14, 83 | 1.24, 4, 4 |
| `harbor_walls_cream_end` | -16.38, 8, 85.5 | 1.24, 16, 1 |
| `nets_rest` | -44, 4, 65.5 | 136, 24, 93 |
| `harbor_ground_nets_yard_a` | -87, -0.25, 48.75 | 10, 0.5, 9.5 |
| `harbor_ground_nets_yard_b` | -77, -0.25, 48.75 | 10, 0.5, 9.5 |
| `harbor_ground_nets_yard_a` | -67, -0.25, 48.75 | 10, 0.5, 9.5 |
| `harbor_ground_nets_yard_a` | -87, -0.25, 58.25 | 10, 0.5, 9.5 |
| `harbor_ground_nets_yard_a` | -77, -0.25, 58.25 | 10, 0.5, 9.5 |
| `harbor_ground_nets_yard_a` | -67, -0.25, 58.25 | 10, 0.5, 9.5 |
| `harbor_ground_nets_yard_b` | -87, -0.25, 67.75 | 10, 0.5, 9.5 |
| `harbor_ground_nets_yard_a` | -77, -0.25, 67.75 | 10, 0.5, 9.5 |
| `harbor_ground_nets_yard_a` | -67, -0.25, 67.75 | 10, 0.5, 9.5 |
| `harbor_ground_nets_yard_a` | -87, -0.25, 77.25 | 10, 0.5, 9.5 |
| `harbor_ground_nets_yard_a` | -77, -0.25, 77.25 | 10, 0.5, 9.5 |
| `harbor_ground_nets_yard_a` | -67, -0.25, 77.25 | 10, 0.5, 9.5 |
| `harbor_ground_sand_border_10` | -87, -0.25, 43 | 10, 0.5, 2 |
| `harbor_ground_sand_border_10` | -87, -0.25, 83 | 10, 0.5, 2 |
| `harbor_ground_sand_border_10` | -77, -0.25, 43 | 10, 0.5, 2 |
| `harbor_ground_sand_border_10` | -77, -0.25, 83 | 10, 0.5, 2 |
| `harbor_ground_sand_border_10` | -67, -0.25, 43 | 10, 0.5, 2 |
| `harbor_ground_sand_border_10` | -67, -0.25, 83 | 10, 0.5, 2 |
| `harbor_ground_nets_border_19` | -93, -0.25, 53.5 | 2, 0.5, 19 |
| `harbor_ground_nets_border_19` | -61, -0.25, 53.5 | 2, 0.5, 19 |
| `harbor_ground_nets_border_19` | -93, -0.25, 72.5 | 2, 0.5, 19 |
| `harbor_ground_nets_border_19` | -61, -0.25, 72.5 | 2, 0.5, 19 |
| `harbor_ground_border_corner` | -93, -0.25, 43 | 2, 0.5, 2 |
| `harbor_ground_border_corner` | -61, -0.25, 43 | 2, 0.5, 2 |
| `harbor_ground_border_corner` | -61, -0.25, 83 | 2, 0.5, 2 |
| `harbor_ground_border_corner` | -93, -0.25, 83 | 2, 0.5, 2 |
| `harbor_ground_nets_gate_4` | -96, -0.25, 47 | 4, 0.5, 10 |
| `harbor_ground_nets_yard_a` | -55.25, -0.25, 69 | 9.5, 0.5, 10 |
| `harbor_ground_nets_yard_a` | -45.75, -0.25, 69 | 9.5, 0.5, 10 |
| `harbor_ground_nets_yard_a` | -36.25, -0.25, 69 | 9.5, 0.5, 10 |
| `harbor_ground_nets_yard_a` | -26.75, -0.25, 69 | 9.5, 0.5, 10 |
| `harbor_ground_nets_gate_4` | -20, -0.25, 69 | 4, 0.5, 10 |
| `harbor_ground_sand_border_10` | -17, -0.25, 69 | 2, 0.5, 10 |
| `harbor_ground_nets_steps_turn` | -10, -0.25, 58 | 12, 0.5, 20 |
| `harbor_ground_nets_steps_a` | -10, -0.25, 73 | 12, 0.5, 10 |
| `harbor_ground_nets_steps_a` | -10, -0.25, 83 | 12, 0.5, 10 |
| `harbor_ground_nets_steps_6` | -1, -0.25, 54 | 6, 0.5, 12 |
| `harbor_ground_nets_steps_turn` | 8, -0.25, 50 | 12, 0.5, 20 |
| `harbor_ground_nets_steps_a` | 8, -0.25, 35 | 12, 0.5, 10 |
| `harbor_ground_nets_steps_6` | 8, -0.25, 27 | 12, 0.5, 6 |
| `nets_cover` | -80, 4.07, 60 | 8, 8.14, 8 |
| `nets_crane` | -103.45, 24.4, 74.68 | 15.46, 16.8, 18.87 |
| `steps_clock` | 8, 24.65, 36 | 20.9, 17.3, 6 |
| `harbor_walls_ridge` | -51, 17.75, 59.5 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -51, 17.75, 78.5 | 8, 3.5, 3 |
| `harbor_details_cable` | -51, 16.88, 69 | 1, 2.39, 16 |
| `harbor_walls_ridge` | -37, 17.75, 59.5 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -37, 17.75, 78.5 | 8, 3.5, 3 |
| `harbor_details_cable` | -37, 16.88, 69 | 1, 2.39, 16 |
| `harbor_walls_ridge` | -80, 17.75, 33 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -67, 17.75, 34 | 3, 3.5, 8 |
| `harbor_walls_ridge` | -51, 17.75, 48 | 3, 3.5, 8 |
| `harbor_walls_ridge` | -26, 17.75, 52 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -84, 17.75, 92 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -27, 17.75, 80 | 8, 3.5, 3 |
| `harbor_walls_ridge` | 6, 17.75, 72 | 3, 3.5, 8 |
| `harbor_walls_ridge` | -10, 17.75, 40 | 8, 3.5, 3 |
| `nets_details_prize_plug` | -73.03, 11, 42.44 | 3.84, 3.54, 0.88 |
| `quay_details_net` | -60.22, 9.91, 47 | 0.44, 2.62, 4.96 |
| `quay_details_net` | -93.78, 9.91, 78 | 0.44, 2.62, 4.96 |
| `quay_details_net` | -89, 9.91, 83.78 | 4.96, 2.62, 0.44 |
| `harbor_details_sign` | -61.24, 10.64, 53 | 2.48, 2.7, 0.76 |
| `harbor_details_sign` | -92.76, 10.64, 73.5 | 2.48, 2.7, 0.76 |
| `harbor_details_sign` | -5.24, 10.64, 77.5 | 2.48, 2.7, 0.76 |
| `harbor_details_plant_box` | -77, 9.68, 83.51 | 3, 2.16, 0.99 |
| `harbor_details_plant_box` | -15.51, 9.68, 54 | 0.99, 2.16, 3 |
| `harbor_details_plant_box` | 13.51, 9.68, 33 | 0.99, 2.16, 3 |
| `harbor_details_plant_box` | -4.5, 9.68, 82 | 0.99, 2.16, 3 |

## Files

- `nets_area.json`
- `nets_area_pieces.json`
- `preview_1_above.png`
- `preview_2_angled.png`
- `preview_3_eyes.png`
- `preview_4_gray.png`
- `preview_5_walls.png`
- `preview_6_long.png`
- `preview_7_agents.png`
- `preview_8_crane_outline.png`
- `preview_9_crane.png`
- `preview_10_clock_outline.png`
- `preview_11_clock.png`

## Notes

- The north side of the passage to the Quay partly belongs to a neighbor that stays. `harbor_walls_nets_face_3` lies on it, at most 0.25 thick.
- Changed for request 013: the four thin pieces on the plain walls of Laundry are gone, two `harbor_walls_nets_face_end` and two `harbor_walls_cream_face_upright`. The finished walls there belong to `laundry_area`.
- Changed for request 014: `harbor_walls_nets_face_corner` on the plain corner of Ferry is gone. The finished walls there, at x -17 to -16 and z 86 to 88, belong to `ferry_area`. Nothing else in `nets_area.json` changed, so use it together with the new `ferry_area.json`.
- Some posts stand 0.01 lower than the others: their hidden front lies inside the next piece, and otherwise two tops would lie in one plane.
- Every roof edge of 16 is made of two of 8. That saves a different mesh per color.
- Pieces that need no collision: `nets_crane`, `steps_clock`, everything of `nets_details`, `quay_details` and `harbor_details`, `harbor_walls_ridge` and `nets_rest`. The collision list of `boardwalk_blocks` stays as it is.
- The windmill is not in `nets_area.json`. In the pictures and checks it stands at 0, -4, -4.

## Known problems

- A small fault in the uploaded `nets_crane`, that stays. The frame of the cab window is also cut into the two narrow slanted edges above and below the window, and folds over itself there. In the space of the model (Blender axes) the upper place runs from -3.64, 0.14, 7.24 to -2.62, 0.95, 7.30: 1.3 long and 0.1 high. The lower one runs from -3.68, 0.16, 5.85 to -2.55, 0.97, 6.04. Add 16 for the height above the street. Seen from 264 places on the floor of the area and its neighbors, another surface of the crane always lies behind it, so nobody looks through the crane. The check makes an exception for the upper place only, because only that one turned up in it. The lower one still counts as an error if it ever does. The corrected line for `nets_crane.py`, tested on a copy but not applied: `cab.panel(lambda c, n: (n.x > 0.99 or abs(n.x - 0.765) < 0.02) and abs(n.y) < 0.01 and abs(c.y + 2.15) < 0.01, 0.16, 0.08, "Gunmetal", "Gunmetal")`. It only takes the window itself and the slope under it. The copy passed all checks with 3,560 triangles instead of 3,592, without a fold.
- From the middle of the Quay you only see the top half of the crane. A roof ridge of the finished Quay, at -104, 16, 57, hides the rest. It is not essential: without it the whole boom and the spool would show.
- You see the clock from the bend, the way into the square and the square itself. In the long part of Steps it only shows from the northwest, above the roofs.
- The flat border of the floor of Steps runs across the openings to the street and to Laundry. It lies level with the floor.

## Not checked

- How it looks in Roblox Studio, and how fast it runs there.
