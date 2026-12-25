# laundry_area

**Result:** all automatic checks passed

The laundry and alley of boardwalk_blocks, put together from finished pieces. It has no export of its own. It replaces these meshes: `boardwalk_blocks_laundry`, `boardwalk_blocks_landmark_laundry`, `boardwalk_blocks_cover_washing_machines`, `boardwalk_blocks_alley`, `boardwalk_blocks_landmark_alley`, `boardwalk_blocks_cover_laundry_cart`.

| | Result | At most |
|---|---|---|
| Triangles, with all copies counted | 71,776 | 80,000 |
| Different meshes | 34 | 45 |
| Pieces | 196 | |

## How to place the pieces

`laundry_area.json` has the place of the **origin** of every piece, in plan coordinates. `CFrame.new(x, height, z) * CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))`. Without rotation the front looks north (−z), which is the front of a model in Roblox. Around the height, 90 looks west, 180 south and 270 east.

`laundry_area_pieces.json` has the size of every mesh and `center`: where the middle of the box around it lies, seen from its origin. A MeshPart is placed by that middle:

```lua
part.CFrame = CFrame.new(position) * CFrame.Angles(rotation in radians) * CFrame.new(center)
```

**Example:** `harbor_walls_cream_end` at 14.5, 0, 46.5 with rotation 0, 90, 0 has its center at 0, 8, -0.12 from its origin. Its box in the map then runs from 13.76, 0, 46 to 15, 16, 47.

## Checks

1. **Compared with the plan:** 0 of 3,178 squares differ. Largest difference: floor 0.090, low cover 0.050, high cover 0.005. These pieces hang above the floor and were taken away for it, so no square had to be left out: `laundry_line`, `alley_doors`, `harbor_details_cable`, `harbor_details_sign`, `harbor_details_vent`, `harbor_details_plant_box`, `laundry_details_drying_floppy`.
2. **Lines of sight** between random pairs of points in the area, through the pieces and through the collision boxes:

| Eye height | Pairs | See each other | Differ | Of these, right at an edge |
|---|---|---|---|---|
| 4.5 | 4,000 | 1,671 | 14 (0.4%) | 14 |
| 3.2 | 4,000 | 1,607 | 19 (0.5%) | 19 |
| 4.5 | 4,000, one point in this area and one in the finished Cold Hall | 201 | 7 (0.2%) | 7 |
| 3.2 | 4,000, one point in this area and one in the finished Cold Hall | 189 | 5 (0.1%) | 5 |
| 4.5 | 4,000, one point in this area and one in the finished Steps | 452 | 7 (0.2%) | 7 |
| 3.2 | 4,000, one point in this area and one in the finished Steps | 452 | 5 (0.1%) | 5 |

   "Right at an edge" means that boxes 0.25 larger and boxes 0.5 smaller already give different answers.
3. **Seams:** 0 holes in 138,800 looks at the seams and around the area, together with the plain blocks. 0 visible overlapping faces.
4. **Boxes:** walls and cover stick out at most 0.24 studs. The deepest dent in the walls, measured at 185,716 points over their whole height, is 0.42.
5. **Slits:** below 8 studs, you can see straight through the cover in 0 of 17,450 places.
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
| `harbor_walls_nets/harbor_walls_nets.glb` | `218bea6db1c171618e655145c207b758ff4d2d985dab999051d38babb320085b` | yes |
| `harbor_ground_nets/harbor_ground_nets.glb` | `8335aa8c9b98f652c6b9425aef5f3ec1073dd13acf6f818e20c724530605f42d` | yes |
| `nets_crane/nets_crane.glb` | `a1aa8951559c6eb019f1b731ada1443be5b0c94b77e8c4386642419e88f4ed2c` | yes |
| `steps_clock/steps_clock.glb` | `13acf1f6aee158ced81137779b07c03725ea432c4970e49c69f0fbd80aaee462` | yes |
| `nets_cover/nets_cover.glb` | `813aabdfffd6b7851f890511d2da9d344687416a700a3e511cc2436e236c3968` | yes |
| `nets_details/nets_details.glb` | `980487dd7bb089d3c13b6802a569237f91404e61f2f7eaa9ee31cd9829b7c601` | yes |
| `nets_rest/nets_rest.glb` | `2620bce9cd3a315f19f3ef2db4d4f4aacb362195c9cd9ae70a5e705060c2ea4b` | yes |

7. **Nothing floats:** 0 pieces do. Every piece from 8 studs up was compared with all areas of the plan, not only this one.
   - On a building or cover over its whole footprint, where a roof edge may stick out 0.25: `alley_doors` (1), `harbor_walls_teal_ridge` (12), `harbor_walls_teal_roof_4` (6), `harbor_walls_teal_roof_8` (40), `harbor_walls_teal_roof_in` (4), `harbor_walls_teal_roof_out` (2)
   - On a wall: `harbor_details_plant_box` (3), `harbor_details_sign` (3), `harbor_details_vent` (3), `laundry_details_drying_floppy` (1)
   - From one solid end to another: `harbor_details_cable` (1), `laundry_line` (1)
   - `laundry_line`, below 18.1, is 3 separate legs, and each stands on a building by itself: x 49.8 to 52.2, z 39.1 to 41.5, x 48.5 to 50.9, z 63 to 65.4, x 71.2 to 73.6, z 39.1 to 41.5

| Opening | Plan | Now | Narrower than the boxes, up to the top |
|---|---|---|---|
| B1 Alley into Cold Hall | 12 | 12.00 | 0.000 |
| Ferry Ferry to Laundry | 12 | 12.00 | 0.000 |
| Street-W Steps to the street | 10 | 10.00 | 0.000 |
| Street-E The street into the yard | 10 | 10.00 | 0.000 |
| Alley Laundry to the Alley | 12 | 12.00 | 0.000 |

## Meshes

| Mesh | Copies | Triangles each | Together |
|---|---|---|---|
| `alley_doors` | 1 | 4,860 | 4,860 |
| `harbor_details_cable` | 1 | 444 | 444 |
| `harbor_details_plant_box` | 3 | 452 | 1,356 |
| `harbor_details_sign` | 3 | 376 | 1,128 |
| `harbor_details_vent` | 3 | 406 | 1,218 |
| `harbor_ground_cool_tile_a` | 3 | 144 | 432 |
| `harbor_ground_laundry_alley_10` | 6 | 276 | 1,656 |
| `harbor_ground_laundry_alley_6` | 1 | 188 | 188 |
| `harbor_ground_laundry_alley_9` | 1 | 276 | 276 |
| `harbor_ground_laundry_alley_turn` | 2 | 476 | 952 |
| `harbor_ground_laundry_border_18` | 8 | 176 | 1,408 |
| `harbor_ground_laundry_border_corner` | 4 | 88 | 352 |
| `harbor_ground_laundry_gate` | 2 | 100 | 200 |
| `harbor_ground_laundry_yard_a` | 10 | 144 | 1,440 |
| `harbor_ground_laundry_yard_b` | 2 | 380 | 760 |
| `harbor_walls_cream_end` | 2 | 176 | 352 |
| `harbor_walls_cream_upright` | 2 | 308 | 616 |
| `harbor_walls_sage_corner_in` | 4 | 68 | 272 |
| `harbor_walls_sage_corner_out` | 2 | 124 | 248 |
| `harbor_walls_sage_end` | 29 | 176 | 5,104 |
| `harbor_walls_sage_upright` | 7 | 308 | 2,156 |
| `harbor_walls_sage_wall_16` | 15 | 988 | 14,820 |
| `harbor_walls_sage_wall_4` | 6 | 216 | 1,296 |
| `harbor_walls_sage_wall_8` | 10 | 280 | 2,800 |
| `harbor_walls_teal_ridge` | 12 | 376 | 4,512 |
| `harbor_walls_teal_roof_4` | 6 | 132 | 792 |
| `harbor_walls_teal_roof_8` | 40 | 224 | 8,960 |
| `harbor_walls_teal_roof_in` | 4 | 56 | 224 |
| `harbor_walls_teal_roof_out` | 2 | 72 | 144 |
| `laundry_cover_laundry_cart` | 1 | 1,180 | 1,180 |
| `laundry_cover_washing_machines` | 1 | 4,968 | 4,968 |
| `laundry_details_drying_floppy` | 1 | 486 | 486 |
| `laundry_line` | 1 | 5,728 | 5,728 |
| `laundry_rest` | 1 | 448 | 448 |

Delivered but not used in this area: `harbor_details_lamp_post`, `harbor_details_letter_a`, `harbor_details_pipe`, `harbor_details_pipe_corner`, `harbor_ground_cool_border_10`, `harbor_ground_cool_border_11`, `harbor_ground_cool_border_corner`, `harbor_ground_cool_tile_b`, `harbor_walls_cream_corner_in`, `harbor_walls_cream_corner_out`, `harbor_walls_cream_face_4`, `harbor_walls_cream_face_upright`, `harbor_walls_cream_roof_8`, `harbor_walls_cream_roof_in`, `harbor_walls_cream_roof_out`, `harbor_walls_cream_wall_16`, `harbor_walls_cream_wall_4`, `harbor_walls_cream_wall_8`, `harbor_walls_teal_roof_16`.

## Every piece in plan coordinates

x is east, y is height, z is south, as in Roblox. Center and size are those of the box around the placed piece.

| Piece | Center (x, y, z) | Size (x, y, z) |
|---|---|---|
| `harbor_walls_cream_end` | 14.38, 8, 46.5 | 1.24, 16, 1 |
| `harbor_walls_cream_upright` | 14.38, 8, 47.5 | 1.24, 16, 1 |
| `harbor_walls_cream_upright` | 14.38, 8, 58.5 | 1.24, 16, 1 |
| `harbor_walls_cream_end` | 14.38, 7.99, 59.5 | 1.24, 16, 1 |
| `harbor_walls_sage_end` | 15.5, 8, 47.62 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_16` | 24, 6, 47.58 | 16, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 20, 14, 47.62 | 8, 4, 1.24 |
| `harbor_walls_teal_roof_8` | 28, 14, 47.62 | 8, 4, 1.24 |
| `harbor_walls_sage_end` | 32.5, 8, 47.62 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_4` | 35, 6, 47.55 | 4, 12, 1.1 |
| `harbor_walls_teal_roof_4` | 35, 14, 47.62 | 4, 4, 1.24 |
| `harbor_walls_sage_end` | 37.5, 8, 47.62 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_16` | 46, 6, 47.58 | 16, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 42, 14, 47.62 | 8, 4, 1.24 |
| `harbor_walls_teal_roof_8` | 50, 14, 47.62 | 8, 4, 1.24 |
| `harbor_walls_sage_end` | 54.5, 8, 47.62 | 1, 16, 1.24 |
| `harbor_walls_sage_end` | 15.5, 8, 58.38 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_16` | 24, 6, 58.42 | 16, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 20, 14, 58.38 | 8, 4, 1.24 |
| `harbor_walls_teal_roof_8` | 28, 14, 58.38 | 8, 4, 1.24 |
| `harbor_walls_sage_end` | 32.5, 8, 58.38 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_4` | 35, 6, 58.45 | 4, 12, 1.1 |
| `harbor_walls_teal_roof_4` | 35, 14, 58.38 | 4, 4, 1.24 |
| `harbor_walls_sage_end` | 37.5, 8, 58.38 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_16` | 46, 6, 58.42 | 16, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 42, 14, 58.38 | 8, 4, 1.24 |
| `harbor_walls_teal_roof_8` | 50, 14, 58.38 | 8, 4, 1.24 |
| `harbor_walls_sage_end` | 54.5, 8, 58.38 | 1, 16, 1.24 |
| `harbor_walls_sage_upright` | 55.62, 8, 47.5 | 1.24, 16, 1 |
| `harbor_walls_sage_upright` | 55.62, 8, 58.5 | 1.24, 16, 1 |
| `harbor_walls_sage_end` | 55.62, 8, 46.5 | 1.24, 16, 1 |
| `harbor_walls_sage_end` | 55.62, 8, 45.5 | 1.24, 16, 1 |
| `harbor_walls_sage_corner_in` | 56, 6, 44 | 2, 12, 2 |
| `harbor_walls_teal_roof_in` | 56, 14, 44 | 2, 4, 2 |
| `harbor_walls_sage_wall_8` | 61, 6, 43.58 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 61, 14, 43.62 | 8, 4, 1.24 |
| `harbor_walls_sage_end` | 65.5, 8, 43.62 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_16` | 74, 6, 43.58 | 16, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 70, 14, 43.62 | 8, 4, 1.24 |
| `harbor_walls_teal_roof_8` | 78, 14, 43.62 | 8, 4, 1.24 |
| `harbor_walls_sage_end` | 82.5, 8, 43.62 | 1, 16, 1.24 |
| `harbor_walls_sage_upright` | 83.5, 8, 43.62 | 1, 16, 1.24 |
| `harbor_walls_sage_upright` | 96.5, 7.99, 43.62 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_16` | 96.42, 6, 52 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 96.38, 14, 48 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 96.38, 14, 56 | 1.24, 4, 8 |
| `harbor_walls_sage_end` | 96.38, 8, 60.5 | 1.24, 16, 1 |
| `harbor_walls_sage_wall_16` | 96.42, 6, 69 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 96.38, 14, 65 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 96.38, 14, 73 | 1.24, 4, 8 |
| `harbor_walls_sage_end` | 96.38, 8, 77.5 | 1.24, 16, 1 |
| `harbor_walls_sage_wall_4` | 96.45, 6, 80 | 1.1, 12, 4 |
| `harbor_walls_teal_roof_4` | 96.38, 14, 80 | 1.24, 4, 4 |
| `harbor_walls_sage_end` | 96.38, 8, 82.5 | 1.24, 16, 1 |
| `harbor_walls_sage_corner_in` | 96, 6, 84 | 2, 12, 2 |
| `harbor_walls_teal_roof_in` | 96, 14, 84 | 2, 4, 2 |
| `harbor_walls_sage_wall_16` | 87, 6, 84.42 | 16, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 91, 14, 84.38 | 8, 4, 1.24 |
| `harbor_walls_teal_roof_8` | 83, 14, 84.38 | 8, 4, 1.24 |
| `harbor_walls_sage_end` | 78.5, 8, 84.38 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_8` | 74, 6, 84.42 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 74, 14, 84.38 | 8, 4, 1.24 |
| `harbor_walls_sage_end` | 69.5, 8, 84.38 | 1, 16, 1.24 |
| `harbor_walls_sage_upright` | 68.5, 8, 84.38 | 1, 16, 1.24 |
| `harbor_walls_sage_upright` | 55.5, 7.99, 83.38 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_8` | 55.58, 6, 79 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 55.62, 14, 79 | 1.24, 4, 8 |
| `harbor_walls_sage_wall_16` | 55.58, 6, 67 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 55.62, 14, 71 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 55.62, 14, 63 | 1.24, 4, 8 |
| `harbor_walls_sage_wall_8` | 96.42, 6, 39 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 96.38, 14, 39 | 1.24, 4, 8 |
| `harbor_walls_sage_wall_16` | 96.42, 6, 27 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 96.38, 14, 31 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 96.38, 14, 23 | 1.24, 4, 8 |
| `harbor_walls_sage_end` | 96.38, 8, 18.5 | 1.24, 16, 1 |
| `harbor_walls_sage_wall_8` | 96.42, 6, 14 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 96.38, 14, 14 | 1.24, 4, 8 |
| `harbor_walls_sage_wall_16` | 96.42, 6, 2 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 96.38, 14, 6 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 96.38, 14, -2 | 1.24, 4, 8 |
| `harbor_walls_sage_end` | 83.62, 8, 42.5 | 1.24, 16, 1 |
| `harbor_walls_sage_wall_8` | 83.58, 6, 38 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 83.62, 14, 38 | 1.24, 4, 8 |
| `harbor_walls_sage_end` | 83.62, 8, 33.5 | 1.24, 16, 1 |
| `harbor_walls_sage_wall_16` | 83.58, 6, 25 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 83.62, 14, 29 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 83.62, 14, 21 | 1.24, 4, 8 |
| `harbor_walls_sage_end` | 83.62, 8, 16.5 | 1.24, 16, 1 |
| `harbor_walls_sage_wall_8` | 83.58, 6, 12 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 83.62, 14, 12 | 1.24, 4, 8 |
| `harbor_walls_sage_end` | 83.62, 8, 7.5 | 1.24, 16, 1 |
| `harbor_walls_sage_corner_out` | 82.57, 6, 5.43 | 3.14, 12, 3.14 |
| `harbor_walls_teal_roof_out` | 82.62, 14, 5.38 | 3.24, 4, 3.24 |
| `harbor_walls_sage_end` | 80.5, 8, 4.38 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_8` | 76, 6, 4.42 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 76, 14, 4.38 | 8, 4, 1.24 |
| `harbor_walls_sage_wall_4` | 70, 6, 4.45 | 4, 12, 1.1 |
| `harbor_walls_teal_roof_4` | 70, 14, 4.38 | 4, 4, 1.24 |
| `harbor_walls_sage_end` | 67.5, 8, 4.38 | 1, 16, 1.24 |
| `harbor_walls_sage_corner_in` | 66, 6, 4 | 2, 12, 2 |
| `harbor_walls_teal_roof_in` | 66, 14, 4 | 2, 4, 2 |
| `harbor_walls_sage_corner_in` | 96, 6, -7 | 2, 12, 2 |
| `harbor_walls_teal_roof_in` | 96, 14, -7 | 2, 4, 2 |
| `harbor_walls_sage_end` | 94.5, 8, -7.38 | 1, 16, 1.24 |
| `harbor_walls_sage_wall_8` | 90, 6, -7.43 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 90, 14, -7.38 | 8, 4, 1.24 |
| `harbor_walls_sage_wall_4` | 84, 6, -7.45 | 4, 12, 1.1 |
| `harbor_walls_teal_roof_4` | 84, 14, -7.38 | 4, 4, 1.24 |
| `harbor_walls_sage_end` | 81.5, 8, -7.38 | 1, 16, 1.24 |
| `harbor_walls_sage_corner_out` | 79.43, 6, -8.43 | 3.14, 12, 3.14 |
| `harbor_walls_teal_roof_out` | 79.38, 14, -8.38 | 3.24, 4, 3.24 |
| `harbor_walls_sage_wall_8` | 78.42, 6, -14 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 78.38, 14, -14 | 1.24, 4, 8 |
| `harbor_walls_sage_end` | 78.38, 8, -18.5 | 1.24, 16, 1 |
| `harbor_walls_sage_wall_16` | 78.42, 6, -27 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 78.38, 14, -23 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 78.38, 14, -31 | 1.24, 4, 8 |
| `harbor_walls_sage_end` | 65.62, 8, 2.5 | 1.24, 16, 1 |
| `harbor_walls_sage_wall_16` | 65.58, 6, -6 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 65.62, 14, -2 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 65.62, 14, -10 | 1.24, 4, 8 |
| `harbor_walls_sage_wall_4` | 65.55, 6, -16 | 1.1, 12, 4 |
| `harbor_walls_teal_roof_4` | 65.62, 14, -16 | 1.24, 4, 4 |
| `harbor_walls_sage_wall_16` | 65.58, 6, -26 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 65.62, 14, -22 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 65.62, 14, -30 | 1.24, 4, 8 |
| `harbor_walls_sage_end` | 65.62, 8, -34.5 | 1.24, 16, 1 |
| `harbor_walls_sage_upright` | 65.5, 7.99, -35.38 | 1, 16, 1.24 |
| `laundry_rest` | 71, 4, 38 | 114, 24, 148 |
| `harbor_ground_laundry_yard_a` | 64, -0.25, 50.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_yard_a` | 76, -0.25, 50.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_yard_a` | 88, -0.25, 50.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_yard_a` | 64, -0.25, 59.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_yard_b` | 76, -0.25, 59.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_yard_a` | 88, -0.25, 59.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_yard_a` | 64, -0.25, 68.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_yard_a` | 76, -0.25, 68.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_yard_b` | 88, -0.25, 68.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_yard_a` | 64, -0.25, 77.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_yard_a` | 76, -0.25, 77.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_yard_a` | 88, -0.25, 77.5 | 12, 0.5, 9 |
| `harbor_ground_laundry_border_18` | 67, -0.25, 45 | 18, 0.5, 2 |
| `harbor_ground_laundry_border_18` | 67, -0.25, 83 | 18, 0.5, 2 |
| `harbor_ground_laundry_border_18` | 57, -0.25, 55 | 2, 0.5, 18 |
| `harbor_ground_laundry_border_18` | 95, -0.25, 55 | 2, 0.5, 18 |
| `harbor_ground_laundry_border_18` | 85, -0.25, 45 | 18, 0.5, 2 |
| `harbor_ground_laundry_border_18` | 85, -0.25, 83 | 18, 0.5, 2 |
| `harbor_ground_laundry_border_18` | 57, -0.25, 73 | 2, 0.5, 18 |
| `harbor_ground_laundry_border_18` | 95, -0.25, 73 | 2, 0.5, 18 |
| `harbor_ground_laundry_border_corner` | 57, -0.25, 45 | 2, 0.5, 2 |
| `harbor_ground_laundry_border_corner` | 95, -0.25, 45 | 2, 0.5, 2 |
| `harbor_ground_laundry_border_corner` | 95, -0.25, 83 | 2, 0.5, 2 |
| `harbor_ground_laundry_border_corner` | 57, -0.25, 83 | 2, 0.5, 2 |
| `harbor_ground_laundry_gate` | 16.25, -0.25, 53 | 4.5, 0.5, 10 |
| `harbor_ground_laundry_gate` | 53.75, -0.25, 53 | 4.5, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 24, -0.25, 53 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 35, -0.25, 53 | 11, 0.5, 10 |
| `harbor_ground_cool_tile_a` | 46, -0.25, 53 | 11, 0.5, 10 |
| `harbor_ground_laundry_alley_10` | 90, -0.25, 9 | 12, 0.5, 10 |
| `harbor_ground_laundry_alley_10` | 90, -0.25, 19 | 12, 0.5, 10 |
| `harbor_ground_laundry_alley_10` | 90, -0.25, 29 | 12, 0.5, 10 |
| `harbor_ground_laundry_alley_10` | 90, -0.25, 39 | 12, 0.5, 10 |
| `harbor_ground_laundry_alley_turn` | 90, -0.25, -1.5 | 12, 0.5, 11 |
| `harbor_ground_laundry_alley_6` | 81, -0.25, -1.5 | 6, 0.5, 11 |
| `harbor_ground_laundry_alley_turn` | 72, -0.25, -1.5 | 12, 0.5, 11 |
| `harbor_ground_laundry_alley_10` | 72, -0.25, -12 | 12, 0.5, 10 |
| `harbor_ground_laundry_alley_10` | 72, -0.25, -22 | 12, 0.5, 10 |
| `harbor_ground_laundry_alley_9` | 72, -0.25, -31.5 | 12, 0.5, 9 |
| `laundry_cover_washing_machines` | 74.99, 4, 63 | 10.22, 7.99, 6.26 |
| `laundry_cover_laundry_cart` | 86.12, 2, 22 | 4.24, 4, 6.32 |
| `laundry_line` | 61, 23.09, 52.14 | 25.19, 14.17, 26.52 |
| `alley_doors` | 77.99, 24.51, 9.82 | 8.13, 17.01, 7.6 |
| `harbor_walls_teal_ridge` | 80.5, 17.75, 39.5 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 99.5, 17.75, 39.5 | 3, 3.5, 8 |
| `harbor_details_cable` | 90, 16.88, 39.5 | 16, 2.39, 1 |
| `harbor_walls_teal_ridge` | 30, 17.75, 37 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 60, 17.75, 27 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 27, 17.75, 64 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 46, 17.75, 72 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 105, 17.75, 54 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 105, 17.75, 70 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 105, 17.75, 12 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 104, 17.75, -6 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 84, 17.75, -20 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 82, 17.75, 92 | 8, 3.5, 3 |
| `laundry_details_drying_floppy` | 61, 11.05, 44.38 | 3.98, 2.79, 0.76 |
| `harbor_details_sign` | 94.76, 10.64, 69 | 2.48, 2.7, 0.76 |
| `harbor_details_sign` | 76.76, 10.64, -14 | 2.48, 2.7, 0.76 |
| `harbor_details_sign` | 35, 10.64, 49.24 | 0.76, 2.7, 2.48 |
| `harbor_details_vent` | 56.3, 9.4, 79 | 0.6, 2.2, 3 |
| `harbor_details_vent` | 95.7, 9.4, 14 | 0.6, 2.2, 3 |
| `harbor_details_vent` | 74, 9.4, 83.7 | 3, 2.2, 0.6 |
| `harbor_details_plant_box` | 95.51, 9.68, 80 | 0.99, 2.16, 3 |
| `harbor_details_plant_box` | 84.49, 9.68, 12 | 0.99, 2.16, 3 |
| `harbor_details_plant_box` | 35, 9.68, 57.5 | 3, 2.16, 0.99 |

## Files

- `laundry_area.json`
- `laundry_area_pieces.json`
- `preview_1_above.png`
- `preview_2_angled.png`
- `preview_3_eyes.png`
- `preview_4_gray.png`
- `preview_5_walls.png`
- `preview_6_long.png`
- `preview_7_agents.png`
- `preview_8_line_outline.png`
- `preview_9_line.png`
- `preview_10_doors_outline.png`
- `preview_11_doors.png`

## Notes

- The order matters: use this list together with the new `nets_area.json`, without the four thin pieces at x 14. With the old list those would lie inside the finished corners.
- The two sides of the opening to Ferry belong to Ferry, which stays plain. The Cream Light uprights stand on the side of this area.
- The turn of the Alley is not among the measured openings, because its walls have a plinth, a band and a guard at the foot of each outer corner. The collision boxes keep it at exactly 11.
- The street uses `harbor_ground_cool_tile_a` of the Cold Hall between the two new `gate` pieces, so its floor needs no mesh of its own.
- Pieces that need no collision: `laundry_line`, `alley_doors`, `laundry_details`, everything of `harbor_details` and `quay_details`, the roof ridges and `laundry_rest`. The collision list of `boardwalk_blocks` stays as it is.
- The floppy disk hangs west of the middle of the north wall. Further east the washing machines hide it from the opening to Ferry.

## Known problems

- From the yard you only see the top of the doors, and only along the south side and the east side. The roofs of 16 hide the rest: the place and the height are those of the block version.
- From the street nobody sees the doors. The washing line does the work there.
- In the sun the gray floor is about as light as the Sage walls. The color and the Sage Dark border separate them. In the shade it is a step darker.

## Not checked

- How it looks in Roblox Studio, and how fast it runs there.
