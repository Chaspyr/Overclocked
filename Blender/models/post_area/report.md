# post_area

**Result:** all automatic checks passed

The post_office of boardwalk_blocks, put together from finished pieces. It has no export of its own. It replaces these meshes: `boardwalk_blocks_post_office`, `boardwalk_blocks_landmark_post_office`, `boardwalk_blocks_cover_sorting_kiosk`.

| | Result | At most |
|---|---|---|
| Triangles, with all copies counted | 59,408 | 60,000 |
| Different meshes | 30 | 45 |
| Pieces | 176 | |

## How to place the pieces

`post_area.json` has the place of the **origin** of every piece, in plan coordinates. `CFrame.new(x, height, z) * CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))`. Without rotation the front looks north (−z), which is the front of a model in Roblox. Around the height, 90 looks west, 180 south and 270 east.

`post_area_pieces.json` has the size of every mesh and `center`: where the middle of the box around it lies, seen from its origin. A MeshPart is placed by that middle:

```lua
part.CFrame = CFrame.new(position) * CFrame.Angles(rotation in radians) * CFrame.new(center)
```

**Example:** `harbor_walls_mist_corner_in` at -28, 0, -100 with rotation 0, 270, 0 has its center at 0, 6, 0 from its origin. Its box in the map then runs from -29, 0, -101 to -27, 12, -99.

## Checks

1. **Compared with the plan:** 0 of 3,368 squares differ. Largest difference: floor 0.090, low cover 0.000, high cover 0.100. These pieces hang above the floor and were taken away for it, so no square had to be left out: `post_parcels`, `harbor_details_cable`, `harbor_details_sign`, `harbor_details_plant_box`, `harbor_details_vent`, `start_details_paper_plane`.
2. **Lines of sight** between random pairs of points in the area, through the pieces and through the collision boxes:

| Eye height | Pairs | See each other | Differ | Of these, right at an edge |
|---|---|---|---|---|
| 4.5 | 4,000 | 1,348 | 9 (0.2%) | 9 |
| 3.2 | 4,000 | 1,348 | 9 (0.2%) | 9 |
| 4.5 | 4,000, one point in this area and one in the finished Bakery, the square or the Cold Hall | 143 | 3 (0.1%) | 3 |
| 3.2 | 4,000, one point in this area and one in the finished Bakery, the square or the Cold Hall | 131 | 1 (0.0%) | 1 |
| 4.5 | 4,000, one point in this area and one in the finished Steps | 13 | 0 (0.0%) | 0 |
| 3.2 | 4,000, one point in this area and one in the finished Steps | 13 | 0 (0.0%) | 0 |

   "Right at an edge" means that boxes 0.25 larger and boxes 0.5 smaller already give different answers.
3. **Seams:** 0 holes in 132,800 looks at the seams and around the area, together with the plain blocks. 0 visible overlapping faces.
4. **Boxes:** walls and cover stick out at most 0.24 studs. The deepest dent in the walls, measured at 162,139 points over their whole height, is 0.42.
5. **Slits:** below 8 studs, you can see straight through the cover in 0 of 45,000 places.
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
| `harbor_walls_sage/harbor_walls_sage.glb` | `36248ee5e5ca1160ae12c5a9a613dad3dbe08db4fae28b9facb759139bd06337` | yes |
| `harbor_ground_laundry/harbor_ground_laundry.glb` | `b7b484bd3076eaa50e73e55d27db1bbf8796a4efc365a620a36f44ec9d251a60` | yes |
| `laundry_line/laundry_line.glb` | `3ad4f608fcb43be9eb7221a7374fb561033fe090abf96ceb899ac6cfc1f23ff5` | yes |
| `alley_doors/alley_doors.glb` | `5c0161263f50b2d190b592043df7b59ed2c47b31e8b8fe6ac18fd349913961df` | yes |
| `laundry_cover/laundry_cover.glb` | `e8fb4167f77bf8811067bcf62bafe903cbe9c7f2b26c138df1432990807c6de7` | yes |
| `laundry_details/laundry_details.glb` | `c1e22626441d73680f7569faf26abe85ee131dcd6ee7c84b8dfb481cdc654c2d` | yes |
| `laundry_rest/laundry_rest.glb` | `6134cbb51ddaeac651be8bad85e421fd11e82fd24b15e67ef88eeae849495fba` | yes |

7. **Nothing floats:** 0 pieces do. Every piece from 8 studs up was compared with all areas of the plan, not only this one.
   - On a building or cover over its whole footprint, where a roof edge may stick out 0.25: `harbor_walls_cream_roof_8` (21), `harbor_walls_cream_roof_in` (4), `harbor_walls_nets_roof_4` (4), `harbor_walls_ridge` (5), `harbor_walls_roof_8` (8), `harbor_walls_teal_ridge` (6), `harbor_walls_teal_roof_8` (8), `harbor_walls_teal_roof_in` (1), `post_parcels` (1)
   - On a wall: `harbor_details_plant_box` (3), `harbor_details_sign` (2), `harbor_details_vent` (2), `start_details_paper_plane` (1)
   - From one solid end to another: `harbor_details_cable` (2)

| Opening | Plan | Now | Narrower than the boxes, up to the top |
|---|---|---|---|
| A3 Post Office to Bakery | 10 | 10.00 | 0.000 |
| B3 Post Office to Cold Hall | 10 | 10.00 | 0.000 |
| M2 Post Office into the square | 12 | 12.00 | 0.000 |
| Middle The Post Office into the street to the square | 12 | 12.00 | 0.000 |
| West The Post Office into the street to the Bakery | 10 | 10.00 | 0.000 |
| East The Post Office into the street to the Cold Hall | 12 | 12.00 | 0.000 |

## Meshes

| Mesh | Copies | Triangles each | Together |
|---|---|---|---|
| `harbor_details_cable` | 2 | 444 | 888 |
| `harbor_details_plant_box` | 3 | 452 | 1,356 |
| `harbor_details_sign` | 2 | 376 | 752 |
| `harbor_details_vent` | 2 | 406 | 812 |
| `harbor_ground_mist_border_18` | 4 | 252 | 1,008 |
| `harbor_ground_mist_border_26` | 4 | 252 | 1,008 |
| `harbor_ground_mist_border_corner` | 4 | 88 | 352 |
| `harbor_ground_mist_lane_9` | 4 | 320 | 1,280 |
| `harbor_ground_mist_street_10` | 4 | 468 | 1,872 |
| `harbor_ground_mist_street_8` | 3 | 320 | 960 |
| `harbor_ground_mist_yard_a` | 14 | 352 | 4,928 |
| `harbor_ground_mist_yard_b` | 2 | 456 | 912 |
| `harbor_walls_cream_roof_8` | 21 | 224 | 4,704 |
| `harbor_walls_cream_roof_in` | 4 | 56 | 224 |
| `harbor_walls_mist_corner_in` | 5 | 68 | 340 |
| `harbor_walls_mist_end` | 20 | 176 | 3,520 |
| `harbor_walls_mist_upright` | 7 | 308 | 2,156 |
| `harbor_walls_mist_wall_16` | 6 | 988 | 5,928 |
| `harbor_walls_mist_wall_4` | 4 | 216 | 864 |
| `harbor_walls_mist_wall_8` | 25 | 280 | 7,000 |
| `harbor_walls_nets_roof_4` | 4 | 132 | 528 |
| `harbor_walls_ridge` | 5 | 376 | 1,880 |
| `harbor_walls_roof_8` | 8 | 224 | 1,792 |
| `harbor_walls_teal_ridge` | 6 | 376 | 2,256 |
| `harbor_walls_teal_roof_8` | 8 | 224 | 1,792 |
| `harbor_walls_teal_roof_in` | 1 | 56 | 56 |
| `post_parcels` | 1 | 2,952 | 2,952 |
| `post_rest` | 1 | 424 | 424 |
| `start_cover_sorting_kiosk` | 1 | 6,608 | 6,608 |
| `start_details_paper_plane` | 1 | 256 | 256 |

Delivered but not used in this area: `harbor_details_lamp_post`, `harbor_details_letter_a`, `harbor_details_pipe`, `harbor_details_pipe_corner`, `harbor_ground_mist_border_20`, `harbor_ground_mist_quay_a`, `harbor_ground_mist_quay_b`, `harbor_ground_mist_street_turn`, `harbor_walls_corner_in`, `harbor_walls_corner_out`, `harbor_walls_cream_corner_in`, `harbor_walls_cream_corner_out`, `harbor_walls_cream_end`, `harbor_walls_cream_face_4`, `harbor_walls_cream_face_upright`, `harbor_walls_cream_roof_out`, `harbor_walls_cream_upright`, `harbor_walls_cream_wall_16`, `harbor_walls_cream_wall_4`, `harbor_walls_cream_wall_8`, `harbor_walls_end`, `harbor_walls_mist_corner_out`, `harbor_walls_mist_face_4`, `harbor_walls_mist_face_end`, `harbor_walls_nets_face_3`, `harbor_walls_nets_face_corner`, `harbor_walls_nets_face_end`, `harbor_walls_roof_16`, `harbor_walls_roof_4`, `harbor_walls_roof_in`, `harbor_walls_roof_out`, `harbor_walls_teal_roof_16`, `harbor_walls_teal_roof_4`, `harbor_walls_teal_roof_out`, `harbor_walls_upright`, `harbor_walls_wall_16`, `harbor_walls_wall_4`, `harbor_walls_wall_8`, `start_cover_ticket_booth`, `start_details_loading_board`.

## Every piece in plan coordinates

x is east, y is height, z is south, as in Roblox. Center and size are those of the box around the placed piece.

| Piece | Center (x, y, z) | Size (x, y, z) |
|---|---|---|
| `harbor_walls_mist_corner_in` | -28, 6, -100 | 2, 12, 2 |
| `harbor_walls_cream_roof_in` | -28, 14, -100 | 2, 4, 2 |
| `harbor_walls_mist_corner_in` | 28, 6, -100 | 2, 12, 2 |
| `harbor_walls_cream_roof_in` | 28, 14, -100 | 2, 4, 2 |
| `harbor_walls_mist_corner_in` | 28, 6, -60 | 2, 12, 2 |
| `harbor_walls_cream_roof_in` | 28, 14, -60 | 2, 4, 2 |
| `harbor_walls_mist_corner_in` | -28, 6, -60 | 2, 12, 2 |
| `harbor_walls_cream_roof_in` | -28, 14, -60 | 2, 4, 2 |
| `harbor_walls_mist_wall_8` | -23, 6, -100.42 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | -23, 14, -100.38 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | -18.5, 8, -100.38 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_16` | -10, 6, -100.42 | 16, 12, 1.15 |
| `harbor_walls_cream_roof_8` | -14, 14, -100.38 | 8, 4, 1.24 |
| `harbor_walls_cream_roof_8` | -6, 14, -100.38 | 8, 4, 1.24 |
| `harbor_walls_mist_wall_4` | 0, 6, -100.45 | 4, 12, 1.1 |
| `harbor_walls_nets_roof_4` | 0, 14, -100.38 | 4, 4, 1.24 |
| `harbor_walls_mist_wall_16` | 10, 6, -100.42 | 16, 12, 1.15 |
| `harbor_walls_cream_roof_8` | 6, 14, -100.38 | 8, 4, 1.24 |
| `harbor_walls_cream_roof_8` | 14, 14, -100.38 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | 18.5, 8, -100.38 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_8` | 23, 6, -100.42 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | 23, 14, -100.38 | 8, 4, 1.24 |
| `harbor_walls_mist_wall_8` | -28.43, 6, -95 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -28.38, 14, -95 | 1.24, 4, 8 |
| `harbor_walls_mist_end` | -28.38, 8, -90.5 | 1.24, 16, 1 |
| `harbor_walls_mist_wall_4` | -28.45, 6, -88 | 1.1, 12, 4 |
| `harbor_walls_nets_roof_4` | -28.38, 14, -88 | 1.24, 4, 4 |
| `harbor_walls_mist_end` | -28.38, 8, -85.5 | 1.24, 16, 1 |
| `harbor_walls_mist_wall_8` | -28.43, 6, -81 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -28.38, 14, -81 | 1.24, 4, 8 |
| `harbor_walls_mist_wall_4` | -28.45, 6, -63 | 1.1, 12, 4 |
| `harbor_walls_nets_roof_4` | -28.38, 14, -63 | 1.24, 4, 4 |
| `harbor_walls_mist_wall_8` | 28.43, 6, -95 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | 28.38, 14, -95 | 1.24, 4, 8 |
| `harbor_walls_mist_wall_8` | 28.43, 6, -87 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | 28.38, 14, -87 | 1.24, 4, 8 |
| `harbor_walls_mist_wall_8` | 28.43, 6, -65 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | 28.38, 14, -65 | 1.24, 4, 8 |
| `harbor_walls_mist_wall_8` | -23, 6, -59.58 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | -23, 14, -59.62 | 8, 4, 1.24 |
| `harbor_walls_mist_wall_4` | -17, 6, -59.55 | 4, 12, 1.1 |
| `harbor_walls_nets_roof_4` | -17, 14, -59.62 | 4, 4, 1.24 |
| `harbor_walls_mist_end` | -0.5, 8, -59.62 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_8` | 4, 6, -59.58 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | 4, 14, -59.62 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | 8.5, 8, -59.62 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_8` | 13, 6, -59.58 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | 13, 14, -59.62 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | 17.5, 8, -59.62 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_8` | 22, 6, -59.58 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | 22, 14, -59.62 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | 26.5, 8, -59.62 | 1, 16, 1.24 |
| `harbor_walls_mist_upright` | -28.38, 8, -76.5 | 1.24, 16, 1 |
| `harbor_walls_mist_upright` | -28.38, 8, -65.5 | 1.24, 16, 1 |
| `harbor_walls_mist_upright` | 28.38, 8, -82.5 | 1.24, 16, 1 |
| `harbor_walls_mist_upright` | 28.38, 8, -69.5 | 1.24, 16, 1 |
| `harbor_walls_mist_upright` | -14.5, 8, -59.62 | 1, 16, 1.24 |
| `harbor_walls_mist_upright` | -1.5, 8, -59.62 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_8` | -14.43, 6, -55 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -14.38, 14, -55 | 1.24, 4, 8 |
| `harbor_walls_mist_end` | -14.38, 8, -50.5 | 1.24, 16, 1 |
| `harbor_walls_mist_wall_8` | -14.43, 6, -46 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -14.38, 14, -46 | 1.24, 4, 8 |
| `harbor_walls_mist_end` | -14.38, 8, -41.5 | 1.24, 16, 1 |
| `harbor_walls_mist_wall_8` | -14.43, 6, -37 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -14.38, 14, -37 | 1.24, 4, 8 |
| `harbor_walls_mist_wall_8` | -1.57, 6, -55 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -1.62, 14, -55 | 1.24, 4, 8 |
| `harbor_walls_mist_end` | -1.62, 8, -50.5 | 1.24, 16, 1 |
| `harbor_walls_mist_wall_8` | -1.57, 6, -46 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -1.62, 14, -46 | 1.24, 4, 8 |
| `harbor_walls_mist_end` | -1.62, 8, -41.5 | 1.24, 16, 1 |
| `harbor_walls_mist_wall_8` | -1.57, 6, -37 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -1.62, 14, -37 | 1.24, 4, 8 |
| `harbor_walls_mist_upright` | -63.38, 7.99, -76.5 | 1.24, 16, 1 |
| `harbor_walls_mist_wall_8` | -59, 6, -76.42 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -59, 14, -76.38 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | -54.5, 8, -76.38 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_16` | -46, 6, -76.42 | 16, 12, 1.15 |
| `harbor_walls_roof_8` | -50, 14, -76.38 | 8, 4, 1.24 |
| `harbor_walls_roof_8` | -42, 14, -76.38 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | -37.5, 8, -76.38 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_8` | -33, 6, -76.42 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -33, 14, -76.38 | 8, 4, 1.24 |
| `harbor_walls_mist_wall_8` | -59, 6, -65.58 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -59, 14, -65.62 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | -54.5, 8, -65.62 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_16` | -46, 6, -65.58 | 16, 12, 1.15 |
| `harbor_walls_roof_8` | -50, 14, -65.62 | 8, 4, 1.24 |
| `harbor_walls_roof_8` | -42, 14, -65.62 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | -37.5, 8, -65.62 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_8` | -33, 6, -65.58 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -33, 14, -65.62 | 8, 4, 1.24 |
| `harbor_walls_mist_wall_8` | 33, 6, -82.42 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 33, 14, -82.38 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | 37.5, 8, -82.38 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_16` | 46, 6, -82.42 | 16, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 42, 14, -82.38 | 8, 4, 1.24 |
| `harbor_walls_teal_roof_8` | 50, 14, -82.38 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | 54.5, 8, -82.38 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_8` | 59, 6, -82.42 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 59, 14, -82.38 | 8, 4, 1.24 |
| `harbor_walls_mist_corner_in` | 64, 6, -82 | 2, 12, 2 |
| `harbor_walls_teal_roof_in` | 64, 14, -82 | 2, 4, 2 |
| `harbor_walls_mist_wall_8` | 33, 6, -69.58 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 33, 14, -69.62 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | 37.5, 8, -69.62 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_16` | 46, 6, -69.58 | 16, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 42, 14, -69.62 | 8, 4, 1.24 |
| `harbor_walls_teal_roof_8` | 50, 14, -69.62 | 8, 4, 1.24 |
| `harbor_walls_mist_end` | 54.5, 8, -69.62 | 1, 16, 1.24 |
| `harbor_walls_mist_wall_8` | 59, 6, -69.58 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 59, 14, -69.62 | 8, 4, 1.24 |
| `post_rest` | 4.5, 4, -74.5 | 137, 24, 83 |
| `harbor_ground_mist_yard_a` | -19.5, -0.25, -93.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | -6.5, -0.25, -93.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | 6.5, -0.25, -93.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | 19.5, -0.25, -93.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_b` | -19.5, -0.25, -84.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | -6.5, -0.25, -84.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | 6.5, -0.25, -84.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | 19.5, -0.25, -84.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | -19.5, -0.25, -75.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | -6.5, -0.25, -75.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | 6.5, -0.25, -75.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_b` | 19.5, -0.25, -75.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | -19.5, -0.25, -66.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | -6.5, -0.25, -66.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | 6.5, -0.25, -66.5 | 13, 0.5, 9 |
| `harbor_ground_mist_yard_a` | 19.5, -0.25, -66.5 | 13, 0.5, 9 |
| `harbor_ground_mist_border_26` | -13, -0.25, -99 | 26, 0.5, 2 |
| `harbor_ground_mist_border_26` | -13, -0.25, -61 | 26, 0.5, 2 |
| `harbor_ground_mist_border_26` | 13, -0.25, -99 | 26, 0.5, 2 |
| `harbor_ground_mist_border_26` | 13, -0.25, -61 | 26, 0.5, 2 |
| `harbor_ground_mist_border_18` | -27, -0.25, -89 | 2, 0.5, 18 |
| `harbor_ground_mist_border_18` | 27, -0.25, -89 | 2, 0.5, 18 |
| `harbor_ground_mist_border_18` | -27, -0.25, -71 | 2, 0.5, 18 |
| `harbor_ground_mist_border_18` | 27, -0.25, -71 | 2, 0.5, 18 |
| `harbor_ground_mist_border_corner` | -27, -0.25, -99 | 2, 0.5, 2 |
| `harbor_ground_mist_border_corner` | 27, -0.25, -99 | 2, 0.5, 2 |
| `harbor_ground_mist_border_corner` | 27, -0.25, -61 | 2, 0.5, 2 |
| `harbor_ground_mist_border_corner` | -27, -0.25, -61 | 2, 0.5, 2 |
| `harbor_ground_mist_street_10` | -8, -0.25, -55 | 12, 0.5, 10 |
| `harbor_ground_mist_street_8` | -8, -0.25, -46 | 12, 0.5, 8 |
| `harbor_ground_mist_street_10` | -8, -0.25, -37 | 12, 0.5, 10 |
| `harbor_ground_mist_lane_9` | -59.5, -0.25, -71 | 9, 0.5, 10 |
| `harbor_ground_mist_lane_9` | -50.5, -0.25, -71 | 9, 0.5, 10 |
| `harbor_ground_mist_lane_9` | -41.5, -0.25, -71 | 9, 0.5, 10 |
| `harbor_ground_mist_lane_9` | -32.5, -0.25, -71 | 9, 0.5, 10 |
| `harbor_ground_mist_street_8` | 32, -0.25, -76 | 8, 0.5, 12 |
| `harbor_ground_mist_street_10` | 41, -0.25, -76 | 10, 0.5, 12 |
| `harbor_ground_mist_street_10` | 51, -0.25, -76 | 10, 0.5, 12 |
| `harbor_ground_mist_street_8` | 60, -0.25, -76 | 8, 0.5, 12 |
| `start_cover_sorting_kiosk` | -4, 6.05, -76.5 | 24, 12.1, 23 |
| `post_parcels` | -4.36, 23.1, -76.64 | 15.75, 22.2, 13.34 |
| `harbor_walls_ridge` | -46, 17.75, -80.5 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -46, 17.75, -61.5 | 8, 3.5, 3 |
| `harbor_details_cable` | -46, 16.88, -71 | 1, 2.39, 16 |
| `harbor_walls_teal_ridge` | 46, 17.75, -85.5 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 46, 17.75, -66.5 | 8, 3.5, 3 |
| `harbor_details_cable` | 46, 16.88, -76 | 1, 2.39, 16 |
| `harbor_walls_ridge` | -36, 17.75, -88 | 3, 3.5, 8 |
| `harbor_walls_ridge` | -12, 17.75, -106 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 12, 17.75, -106 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 37, 17.75, -92 | 3, 3.5, 8 |
| `harbor_walls_ridge` | -24, 17.75, -52 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 10, 17.75, -52 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 36, 17.75, -60 | 3, 3.5, 8 |
| `start_details_paper_plane` | 23, 10.53, -98.87 | 2.94, 1.8, 2.26 |
| `harbor_details_sign` | -26.76, 10.64, -84 | 2.48, 2.7, 0.76 |
| `harbor_details_sign` | 35, 10.64, -80.76 | 0.76, 2.7, 2.48 |
| `harbor_details_vent` | 27.7, 9.4, -95 | 0.6, 2.2, 3 |
| `harbor_details_vent` | -58, 9.4, -66.3 | 3, 2.2, 0.6 |
| `harbor_details_plant_box` | -21, 9.68, -99.51 | 3, 2.16, 0.99 |
| `harbor_details_plant_box` | 27.51, 9.68, -65 | 0.99, 2.16, 3 |
| `harbor_details_plant_box` | 58, 9.68, -70.49 | 3, 2.16, 0.99 |

## Files

- `post_area.json`
- `post_area_pieces.json`
- `preview_1_above.png`
- `preview_2_angled.png`
- `preview_3_eyes.png`
- `preview_4_gray.png`
- `preview_5_walls.png`
- `preview_6_long.png`
- `preview_7_agents.png`
- `preview_8_parcels_outline.png`
- `preview_9_parcels.png`

## Notes

- Pieces that need no collision: `post_parcels`, `start_details`, everything of `harbor_details`, the roof ridges and `post_rest`. The collision list of `boardwalk_blocks` stays as it is.
- The uprights of the openings A3, B3 and M2 belong to the Bakery, the Cold Hall and the square. This area ends against them and adds none.
- The parcels stand on the flat middle of the kiosk, at exactly 12. The thin plates on its roof lie outside that spot.
- The paper airplane hangs in the northeast corner, because there players see it from the start and from the street to the Cold Hall.

## Known problems

- From the start of the defenders players look up steeply at the parcels, over the edge of the kiosk: only the top parcels and a slanted antenna show. From the yard, the square, the Bakery and the Cold Hall the whole pile or its upper half shows. From Steps the windmill hides most of it.
- On the longest lines an agent stands partly behind the edge of a building: in the pictures from 108 and 116 studs about half of the body shows. The longest line with a whole agent is 102 studs, from Steps to the kiosk.
- In the sun the gray floor is only a small step darker than the Mist walls (brightness 164 and 173 out of 255). In the shade the step is clear.

## Not checked

- How it looks in Roblox Studio, and how fast it runs there.
