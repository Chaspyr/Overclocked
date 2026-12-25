# quay_area

**Result:** all automatic checks passed

The quay of boardwalk_blocks, put together from finished pieces. It has no export of its own. It replaces these meshes: `boardwalk_blocks_quay`, `boardwalk_blocks_landmark_quay`, `boardwalk_blocks_cover_fish_stall`, `boardwalk_blocks_cover_bollard_crates`.

| | Result | At most |
|---|---|---|
| Triangles, with all copies counted | 36,136 | 80,000 |
| Different meshes | 31 | 35 |
| Pieces | 91 | |

## How to place the pieces

`quay_area.json` has the place of the **origin** of every piece, in plan coordinates. `CFrame.new(x, height, z) * CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))`. Without rotation the front looks north (−z), which is the front of a model in Roblox. Around the height, 90 looks west, 180 south and 270 east.

`quay_area_pieces.json` has the size of every mesh and `center`: where the middle of the box around it lies, seen from its origin. A MeshPart is placed by that middle:

```lua
part.CFrame = CFrame.new(position) * CFrame.Angles(rotation in radians) * CFrame.new(center)
```

**Example:** `harbor_walls_sand_upright` at -97.5, 0, -22.5 with rotation 0, 90, 0 has its center at 0, 8, -0.12 from its origin. Its box in the map then runs from -98.24, 0, -23 to -97, 16, -22.

## Checks

1. **Compared with the plan:** 0 of 1,064 squares differ. Largest difference: floor 0.070, low cover 0.070, high cover 0.100. These pieces hang above the floor and were taken away for it, so no square had to be left out: `quay_lighthouse`, `quay_details_gull`, `quay_details_net`, `harbor_details_lamp_post`, `harbor_details_vent`, `harbor_details_plant_box`, `harbor_details_sign`.
2. **Lines of sight** between random pairs of points in the area, through the pieces and through the collision boxes:

| Eye height | Pairs | Differ | Of these, right at an edge |
|---|---|---|---|
| 4.5 | 4,000 | 6 (0.1%) | 6 |
| 3.2 | 4,000 | 10 (0.2%) | 10 |
| 4.5 | 4,000, from the quay to the finished bakery | 22 (0.5%) | 22 |
| 3.2 | 4,000, from the quay to the finished bakery | 12 (0.3%) | 12 |

   "Right at an edge" means that boxes 0.25 larger and boxes 0.5 smaller already give different answers.
3. **Seams:** 0 holes in 107,300 looks at the seams and around the area, together with the plain blocks. 0 visible overlapping faces.
4. **Boxes:** walls and cover stick out at most 0.24 studs. The deepest dent in the walls, measured at 41,724 points over their whole height, is 0.42.
5. **Slits:** below 8 studs, you can see straight through the cover in 0 of 14,550 places.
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

7. **Nothing floats:** 0 pieces do. Every piece from 8 studs up was compared with all areas of the plan, not only this one.
   - On a building or cover over its whole footprint, where a roof edge may stick out 0.25: `harbor_walls_ridge` (6), `harbor_walls_roof_4` (1), `harbor_walls_roof_8` (9), `harbor_walls_roof_out` (1), `quay_lighthouse` (1)
   - On a wall: `harbor_details_plant_box` (2), `harbor_details_sign` (2), `harbor_details_vent` (1), `quay_details_net` (1)
   - From one solid end to another: none
   - Fixed to a piece on a wall or to a pole in the water, and going on from there: `quay_details_gull` (1)

| Opening | Plan | Now | Narrower than the boxes, up to the top |
|---|---|---|---|
| A1 Quay into Bakery | 14 | 14.00 | 0.000 |
| Nets Quay to Nets | 10 | 10.00 | 0.000 |

## Meshes

| Mesh | Copies | Triangles each | Together |
|---|---|---|---|
| `harbor_details_lamp_post` | 2 | 828 | 1,656 |
| `harbor_details_plant_box` | 2 | 452 | 904 |
| `harbor_details_sign` | 2 | 376 | 752 |
| `harbor_details_vent` | 1 | 406 | 406 |
| `harbor_ground_border_corner` | 2 | 88 | 176 |
| `harbor_ground_quay_16` | 4 | 612 | 2,448 |
| `harbor_ground_quay_4` | 6 | 172 | 1,032 |
| `harbor_ground_railing_16` | 4 | 1,124 | 4,496 |
| `harbor_ground_railing_4` | 3 | 320 | 960 |
| `harbor_ground_sand_border_10` | 1 | 100 | 100 |
| `harbor_ground_sand_border_18` | 8 | 176 | 1,408 |
| `harbor_ground_sand_deck_a` | 5 | 124 | 620 |
| `harbor_ground_sand_deck_b` | 3 | 284 | 852 |
| `harbor_walls_ridge` | 6 | 376 | 2,256 |
| `harbor_walls_roof_4` | 1 | 132 | 132 |
| `harbor_walls_roof_8` | 9 | 224 | 2,016 |
| `harbor_walls_roof_out` | 1 | 72 | 72 |
| `harbor_walls_sand_corner_out` | 1 | 124 | 124 |
| `harbor_walls_sand_end` | 6 | 176 | 1,056 |
| `harbor_walls_sand_shop_8` | 2 | 476 | 952 |
| `harbor_walls_sand_upright` | 3 | 308 | 924 |
| `harbor_walls_sand_wall_4` | 1 | 216 | 216 |
| `harbor_walls_sand_wall_8` | 7 | 280 | 1,960 |
| `quay_cover_bollard_crates` | 1 | 1,412 | 1,412 |
| `quay_cover_fish_stall` | 1 | 3,968 | 3,968 |
| `quay_details_gull` | 1 | 498 | 498 |
| `quay_details_life_ring` | 2 | 340 | 680 |
| `quay_details_mooring_poles` | 3 | 338 | 1,014 |
| `quay_details_net` | 1 | 492 | 492 |
| `quay_lighthouse` | 1 | 2,444 | 2,444 |
| `quay_rest` | 1 | 110 | 110 |

Delivered but not used in this area: `harbor_details_cable`, `harbor_details_letter_a`, `harbor_details_pipe`, `harbor_details_pipe_corner`, `harbor_ground_border_16`, `harbor_ground_quay_corner`, `harbor_ground_railing_end`, `harbor_ground_tile_a`, `harbor_ground_tile_b`, `harbor_walls_corner_in`, `harbor_walls_corner_out`, `harbor_walls_end`, `harbor_walls_roof_16`, `harbor_walls_roof_in`, `harbor_walls_sand_corner_in`, `harbor_walls_sand_wall_16`, `harbor_walls_upright`, `harbor_walls_wall_16`, `harbor_walls_wall_4`, `harbor_walls_wall_8`.

## Every piece in plan coordinates

x is east, y is height, z is south, as in Roblox. Center and size are those of the box around the placed piece.

| Piece | Center (x, y, z) | Size (x, y, z) |
|---|---|---|
| `harbor_walls_sand_upright` | -97.62, 8, -22.5 | 1.24, 16, 1 |
| `harbor_walls_sand_shop_8` | -97.56, 6, -18 | 1.13, 12, 8 |
| `harbor_walls_roof_8` | -97.62, 14, -18 | 1.24, 4, 8 |
| `harbor_walls_sand_wall_8` | -97.58, 6, -10 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -97.62, 14, -10 | 1.24, 4, 8 |
| `harbor_walls_sand_end` | -97.62, 8, -5.5 | 1.24, 16, 1 |
| `harbor_walls_sand_wall_8` | -97.58, 6, -1 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -97.62, 14, -1 | 1.24, 4, 8 |
| `harbor_walls_sand_wall_8` | -97.58, 6, 7 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -97.62, 14, 7 | 1.24, 4, 8 |
| `harbor_walls_sand_end` | -97.62, 8, 11.5 | 1.24, 16, 1 |
| `harbor_walls_sand_wall_8` | -97.58, 6, 16 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -97.62, 14, 16 | 1.24, 4, 8 |
| `harbor_walls_sand_shop_8` | -97.56, 6, 24 | 1.13, 12, 8 |
| `harbor_walls_roof_8` | -97.62, 14, 24 | 1.24, 4, 8 |
| `harbor_walls_sand_end` | -97.62, 8, 28.5 | 1.24, 16, 1 |
| `harbor_walls_sand_wall_4` | -97.55, 6, 31 | 1.1, 12, 4 |
| `harbor_walls_roof_4` | -97.62, 14, 31 | 1.24, 4, 4 |
| `harbor_walls_sand_wall_8` | -97.58, 6, 37 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -97.62, 14, 37 | 1.24, 4, 8 |
| `harbor_walls_sand_upright` | -97.62, 8, 41.5 | 1.24, 16, 1 |
| `harbor_walls_sand_upright` | -98.5, 8, 52.38 | 1, 16, 1.24 |
| `harbor_walls_sand_end` | -99.5, 8, 52.38 | 1, 16, 1.24 |
| `harbor_walls_sand_wall_8` | -104, 6, 52.42 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -104, 14, 52.38 | 8, 4, 1.24 |
| `harbor_walls_sand_end` | -108.5, 8, 52.38 | 1, 16, 1.24 |
| `harbor_walls_sand_corner_out` | -110.57, 6, 53.43 | 3.14, 12, 3.14 |
| `harbor_walls_roof_out` | -110.62, 14, 53.38 | 3.24, 4, 3.24 |
| `harbor_walls_sand_wall_8` | -111.58, 6, 59 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -111.62, 14, 59 | 1.24, 4, 8 |
| `harbor_walls_sand_end` | -111.62, 8, 63.5 | 1.24, 16, 1 |
| `quay_rest` | -92, 4, 20.5 | 40, 24, 87 |
| `harbor_ground_sand_deck_a` | -105, -0.25, -19.38 | 10, 0.5, 9.25 |
| `harbor_ground_sand_deck_b` | -105, -0.25, -10.12 | 10, 0.5, 9.25 |
| `harbor_ground_sand_deck_a` | -105, -0.25, -0.88 | 10, 0.5, 9.25 |
| `harbor_ground_sand_deck_a` | -105, -0.25, 8.38 | 10, 0.5, 9.25 |
| `harbor_ground_sand_deck_b` | -105, -0.25, 17.62 | 10, 0.5, 9.25 |
| `harbor_ground_sand_deck_a` | -105, -0.25, 26.88 | 10, 0.5, 9.25 |
| `harbor_ground_sand_deck_a` | -105, -0.25, 36.12 | 10, 0.5, 9.25 |
| `harbor_ground_sand_deck_b` | -105, -0.25, 45.38 | 10, 0.5, 9.25 |
| `harbor_ground_sand_border_18` | -111, -0.25, -14.75 | 2, 0.5, 18.5 |
| `harbor_ground_sand_border_18` | -99, -0.25, -14.75 | 2, 0.5, 18.5 |
| `harbor_ground_sand_border_18` | -111, -0.25, 3.75 | 2, 0.5, 18.5 |
| `harbor_ground_sand_border_18` | -99, -0.25, 3.75 | 2, 0.5, 18.5 |
| `harbor_ground_sand_border_18` | -111, -0.25, 22.25 | 2, 0.5, 18.5 |
| `harbor_ground_sand_border_18` | -99, -0.25, 22.25 | 2, 0.5, 18.5 |
| `harbor_ground_sand_border_18` | -111, -0.25, 40.75 | 2, 0.5, 18.5 |
| `harbor_ground_sand_border_18` | -99, -0.25, 40.75 | 2, 0.5, 18.5 |
| `harbor_ground_sand_border_10` | -105, -0.25, 51 | 10, 0.5, 2 |
| `harbor_ground_border_corner` | -111, -0.25, 51 | 2, 0.5, 2 |
| `harbor_ground_border_corner` | -99, -0.25, 51 | 2, 0.5, 2 |
| `harbor_ground_quay_16` | -112.29, -3.25, -15.99 | 0.6, 6.5, 16 |
| `harbor_ground_railing_16` | -112.25, 1.5, -16 | 0.5, 3, 16 |
| `harbor_ground_quay_16` | -112.29, -3.25, 0.01 | 0.6, 6.5, 16 |
| `harbor_ground_railing_16` | -112.25, 1.5, 0 | 0.5, 3, 16 |
| `harbor_ground_quay_16` | -112.29, -3.25, 16.01 | 0.6, 6.5, 16 |
| `harbor_ground_railing_16` | -112.25, 1.5, 16 | 0.5, 3, 16 |
| `harbor_ground_quay_16` | -112.29, -3.25, 32.01 | 0.6, 6.5, 16 |
| `harbor_ground_railing_16` | -112.25, 1.5, 32 | 0.5, 3, 16 |
| `harbor_ground_quay_4` | -112.29, -3.25, 42.01 | 0.6, 6.5, 4 |
| `harbor_ground_railing_4` | -112.25, 1.5, 42 | 0.5, 3, 4 |
| `harbor_ground_quay_4` | -112.29, -3.25, 46.01 | 0.6, 6.5, 4 |
| `harbor_ground_railing_4` | -112.25, 1.5, 46 | 0.5, 3, 4 |
| `harbor_ground_quay_4` | -112.29, -3.25, 50.01 | 0.6, 6.5, 4 |
| `harbor_ground_railing_4` | -112.25, 1.5, 50 | 0.5, 3, 4 |
| `harbor_ground_quay_4` | -112.29, -3.25, 54.01 | 0.6, 6.5, 4 |
| `harbor_ground_quay_4` | -112.29, -3.25, 58.01 | 0.6, 6.5, 4 |
| `harbor_ground_quay_4` | -112.29, -3.25, 62.01 | 0.6, 6.5, 4 |
| `quay_cover_fish_stall` | -109.06, 4.09, 13.95 | 6.19, 8.17, 8.11 |
| `quay_cover_bollard_crates` | -100, 2, -8 | 4, 4, 4 |
| `quay_lighthouse` | -90.68, 25.42, 9.12 | 10.26, 18.84, 9.05 |
| `harbor_walls_ridge` | -91.5, 17.75, -10 | 3, 3.5, 8 |
| `harbor_walls_ridge` | -90, 17.75, 0.5 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -79.5, 17.75, 16.5 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -91, 17.75, 23 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -90, 17.75, 30 | 3, 3.5, 8 |
| `harbor_walls_ridge` | -104, 17.75, 57 | 8, 3.5, 3 |
| `harbor_details_lamp_post` | -114.36, 2.61, 27.88 | 1.81, 18.16, 1.58 |
| `harbor_details_lamp_post` | -114.36, 2.61, 45.88 | 1.81, 18.16, 1.58 |
| `quay_details_gull` | -114.13, 12.47, 27.56 | 2.46, 2.09, 1.46 |
| `quay_details_net` | -98.22, 9.91, 7 | 0.44, 2.62, 4.96 |
| `harbor_details_vent` | -98.3, 9.4, -10 | 0.6, 2.2, 3 |
| `harbor_details_plant_box` | -98.49, 9.68, 16 | 0.99, 2.16, 3 |
| `harbor_details_plant_box` | -98.49, 9.68, 37 | 0.99, 2.16, 3 |
| `harbor_details_sign` | -99.24, 10.64, -5.5 | 2.48, 2.7, 0.76 |
| `harbor_details_sign` | -99.24, 10.64, 28.5 | 2.48, 2.7, 0.76 |
| `quay_details_life_ring` | -112.74, -2.62, -4 | 0.48, 1.88, 1.68 |
| `quay_details_life_ring` | -112.74, -2.62, 36 | 0.48, 1.88, 1.68 |
| `quay_details_mooring_poles` | -116.65, -3.95, 4.08 | 2.21, 7.02, 2.28 |
| `quay_details_mooring_poles` | -116.65, -3.95, 22.08 | 2.21, 7.02, 2.28 |
| `quay_details_mooring_poles` | -116.65, -3.95, 58.08 | 2.21, 7.02, 2.28 |

## Files

- `quay_area.json`
- `quay_area_pieces.json`
- `preview_1_above.png`
- `preview_2_angled.png`
- `preview_3_eyes.png`
- `preview_4_gray.png`
- `preview_5_long.png`
- `preview_6_agents.png`
- `preview_7_lighthouse.png`
- `preview_8_roof.png`

## Notes

- The railing and the quay wall fit without a filler piece: 16 + 16 + 16 + 16 + 4 + 4 + 4 is exactly 76. The posts stand 4 studs apart in one rhythm with those of the Bakery.
- North of the opening to Nets, the plain wall in `quay_rest` between x -97 and -94 faces the passage. It stays plain until Nets is finished.
- `harbor_walls_sand_wall_16` and `harbor_walls_sand_corner_in` are not used here. They are in the file because Nets will need them, and an uploaded file can't change.
- Pieces that need no collision: everything of `quay_details` and `harbor_details`, `harbor_walls_ridge`, `quay_lighthouse` and `quay_rest`. The collision list of `boardwalk_blocks` stays as it is.

## Known problems

None.

## Not checked

- How it looks in Roblox Studio, and how fast it runs there.
