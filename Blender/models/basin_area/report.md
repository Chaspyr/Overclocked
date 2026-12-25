# basin_area

**Result:** all automatic checks passed

The basin of boardwalk_blocks, put together from finished pieces. It has no export of its own. It replaces these meshes: `boardwalk_blocks_basin`, `boardwalk_blocks_cover_pipe_valve_west`, `boardwalk_blocks_cover_pipe_valve_east`, `boardwalk_blocks_cover_ice_boxes`.

| | Result | At most |
|---|---|---|
| Triangles, with all copies counted | 87,484 | 150,000 |
| Different meshes | 44 | 45 |
| Pieces | 311 | |

## How to place the pieces

`basin_area.json` has the place of the **origin** of every piece, in plan coordinates. `CFrame.new(x, height, z) * CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))`. Without rotation the front looks north (−z), which is the front of a model in Roblox. Around the height, 90 looks west, 180 south and 270 east.

`basin_area_pieces.json` has the size of every mesh and `center`: where the middle of the box around it lies, seen from its origin. A MeshPart is placed by that middle:

```lua
part.CFrame = CFrame.new(position) * CFrame.Angles(rotation in radians) * CFrame.new(center)
```

**Example:** `harbor_walls_cream_end` at -32.5, 0, -30.5 with rotation 0, 270, 0 has its center at 0, 8, -0.12 from its origin. Its box in the map then runs from -33, 0, -31 to -31.76, 16, -30.

## Checks

1. **Compared with the plan:** 0 of 5,040 squares differ. Largest difference: floor 0.090, low cover 0.060, high cover 0.230. These pieces hang above the floor and were taken away for it, so no square had to be left out: `harbor_details_cable`, `harbor_details_vent`, `harbor_details_plant_box`, `harbor_details_sign`, `basin_details_swim_ring`, `basin_details_frost_pipe`. Both floor levels and the ramps count. Only the 64 squares of Windmill tower were left out.
2. **Lines of sight** between random pairs of points in the area, through the pieces and through the collision boxes:

| Eye height | Pairs | Differ | Of these, right at an edge |
|---|---|---|---|
| 4.5 | 4,000 | 13 (0.3%) | 13 |
| 3.2 | 4,000 | 16 (0.4%) | 16 |

   "Right at an edge" means that boxes 0.25 larger and boxes 0.5 smaller already give different answers. For floors and ramps that is 0.1. The eyes are that high above the floor of each point. In 2,896 pairs, one point lies on the lowest floor and the other on the street. Counted in both versions: `fan_windmill`.
3. **Seams:** 0 holes in 173,300 looks at the seams and around the area, together with the plain blocks. 0 visible overlapping faces.
4. **Boxes:** walls and cover stick out at most 0.24 studs. The deepest dent in the walls, measured at 223,356 points over their whole height, is 0.42.
5. **Slits:** below 8 studs, you can see straight through the cover in 0 of 19,400 places.
6. **Rim:** between -0.045 and 0.000, measured at 30,238 points on all 180 squares of the street along the lower floor.
7. **Unchanged files:** SHA-256 of the uploaded models, written down before this area was built (`uploaded.json`), and now:

| File | SHA-256 now | The same |
|---|---|---|
| `harbor_walls/harbor_walls.glb` | `96d6dc9f1e08ea00e4435d33fe5588a12d62b23efaab29cbad394ec0cdb80dcc` | yes |
| `harbor_ground/harbor_ground.glb` | `eaeb785896bd3e13e289f259ab765d3d0b5540909980fcacb2be56b9a0b6ad23` | yes |
| `harbor_details/harbor_details.glb` | `f6d5fc3e4272195aef692e600205b6d3f73debfe96c0fdbaadea0c2cf2458217` | yes |
| `bakery_rest/bakery_rest.glb` | `1339df6af11e1142c0e959e2c91133de19b33ca0126321ff46640ed88dd7cb8a` | yes |
| `crate/crate.glb` | `d1b8b4f041f29ee8021cb56f1e5eb8f9c9834b2ac3608307a3d21e3e787fd6f8` | yes |
| `fan_windmill/fan_windmill.glb` | `552eb568ea1ccb34e7fa3295939fc60e29c5bb7056bdc6f2179628971f799db8` | yes |

8. **Nothing floats:** 0 pieces do. Every piece from 8 studs up was compared with all areas of the plan, not only this one.
   - On a building or cover over its whole footprint, where a roof edge may stick out 0.25: `harbor_walls_cream_roof_8` (18), `harbor_walls_cream_roof_in` (4), `harbor_walls_cream_roof_out` (4), `harbor_walls_ridge` (9), `harbor_walls_roof_4` (2), `harbor_walls_roof_8` (12), `harbor_walls_roof_in` (2), `harbor_walls_roof_out` (1), `harbor_walls_teal_ridge` (12), `harbor_walls_teal_roof_4` (1), `harbor_walls_teal_roof_8` (17), `harbor_walls_teal_roof_in` (2), `harbor_walls_teal_roof_out` (1)
   - On a wall: `basin_details_frost_pipe` (4), `basin_details_swim_ring` (1), `harbor_details_plant_box` (3), `harbor_details_sign` (2), `harbor_details_vent` (3)
   - From one solid end to another: `harbor_details_cable` (5)

| Opening | Plan | Now | Narrower than the boxes, up to the top |
|---|---|---|---|
| A2 West Drain into Bakery | 10 | 10.00 | 0.000 |
| B2 East Drain into Cold Hall | 10 | 10.00 | 0.000 |
| M1 Steps into the square | 12 | 12.00 | 0.000 |
| M2 Post Office into the square | 12 | 12.00 | 0.000 |

## Meshes

| Mesh | Copies | Triangles each | Together |
|---|---|---|---|
| `basin_cover_ice_boxes` | 1 | 1,496 | 1,496 |
| `basin_cover_pipe_valve_east` | 1 | 2,156 | 2,156 |
| `basin_cover_pipe_valve_west` | 1 | 2,656 | 2,656 |
| `basin_details_flour` | 3 | 208 | 624 |
| `basin_details_frost_pipe` | 4 | 500 | 2,000 |
| `basin_details_swim_ring` | 1 | 452 | 452 |
| `basin_rest` | 1 | 654 | 654 |
| `harbor_basin_edge_4` | 16 | 84 | 1,344 |
| `harbor_basin_edge_8` | 22 | 104 | 2,288 |
| `harbor_basin_edge_post` | 20 | 116 | 2,320 |
| `harbor_basin_floor` | 12 | 404 | 4,848 |
| `harbor_basin_grate` | 4 | 452 | 1,808 |
| `harbor_basin_ramp` | 2 | 272 | 544 |
| `harbor_details_cable` | 5 | 444 | 2,220 |
| `harbor_details_plant_box` | 3 | 452 | 1,356 |
| `harbor_details_sign` | 2 | 376 | 752 |
| `harbor_details_vent` | 3 | 406 | 1,218 |
| `harbor_ground_cream_side_11` | 4 | 384 | 1,536 |
| `harbor_ground_cream_sill` | 2 | 220 | 440 |
| `harbor_ground_cream_street_16` | 8 | 396 | 3,168 |
| `harbor_ground_cream_turn_a` | 8 | 320 | 2,560 |
| `harbor_ground_cream_turn_b` | 4 | 580 | 2,320 |
| `harbor_walls_cream_corner_in` | 8 | 68 | 544 |
| `harbor_walls_cream_corner_out` | 6 | 124 | 744 |
| `harbor_walls_cream_end` | 34 | 176 | 5,984 |
| `harbor_walls_cream_face_4` | 3 | 404 | 1,212 |
| `harbor_walls_cream_face_upright` | 3 | 304 | 912 |
| `harbor_walls_cream_roof_8` | 18 | 224 | 4,032 |
| `harbor_walls_cream_roof_in` | 4 | 56 | 224 |
| `harbor_walls_cream_roof_out` | 4 | 72 | 288 |
| `harbor_walls_cream_upright` | 5 | 308 | 1,540 |
| `harbor_walls_cream_wall_16` | 10 | 988 | 9,880 |
| `harbor_walls_cream_wall_4` | 3 | 216 | 648 |
| `harbor_walls_cream_wall_8` | 27 | 280 | 7,560 |
| `harbor_walls_ridge` | 9 | 376 | 3,384 |
| `harbor_walls_roof_4` | 2 | 132 | 264 |
| `harbor_walls_roof_8` | 12 | 224 | 2,688 |
| `harbor_walls_roof_in` | 2 | 56 | 112 |
| `harbor_walls_roof_out` | 1 | 72 | 72 |
| `harbor_walls_teal_ridge` | 12 | 376 | 4,512 |
| `harbor_walls_teal_roof_4` | 1 | 132 | 132 |
| `harbor_walls_teal_roof_8` | 17 | 224 | 3,808 |
| `harbor_walls_teal_roof_in` | 2 | 56 | 112 |
| `harbor_walls_teal_roof_out` | 1 | 72 | 72 |

Delivered but not used in this area: `harbor_details_lamp_post`, `harbor_details_letter_a`, `harbor_details_pipe`, `harbor_details_pipe_corner`, `harbor_walls_corner_in`, `harbor_walls_corner_out`, `harbor_walls_end`, `harbor_walls_roof_16`, `harbor_walls_teal_roof_16`, `harbor_walls_upright`, `harbor_walls_wall_16`, `harbor_walls_wall_4`, `harbor_walls_wall_8`.

## Every piece in plan coordinates

x is east, y is height, z is south, as in Roblox. Center and size are those of the box around the placed piece.

| Piece | Center (x, y, z) | Size (x, y, z) |
|---|---|---|
| `harbor_walls_cream_end` | -32.38, 8, -30.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | -32.43, 6, -26 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -32.38, 14, -26 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | -32.38, 8, -21.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | -32.43, 6, -17 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -32.38, 14, -17 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | -32.38, 8, -12.5 | 1.24, 16, 1 |
| `harbor_walls_cream_end` | -32.38, 8, 4.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | -32.43, 6, 9 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -32.38, 14, 9 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | -32.38, 8, 13.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | -32.43, 6, 18 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | -32.38, 14, 18 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | -32.38, 8, 22.5 | 1.24, 16, 1 |
| `harbor_walls_cream_corner_out` | -33.43, 6, -10.43 | 3.14, 12, 3.14 |
| `harbor_walls_cream_roof_out` | -33.38, 14, -10.38 | 3.24, 4, 3.24 |
| `harbor_walls_cream_corner_out` | -33.43, 6, 2.43 | 3.14, 12, 3.14 |
| `harbor_walls_cream_roof_out` | -33.38, 14, 2.38 | 3.24, 4, 3.24 |
| `harbor_walls_cream_end` | 32.38, 8, -30.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | 32.43, 6, -26 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | 32.38, 14, -26 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | 32.38, 8, -21.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | 32.43, 6, -17 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | 32.38, 14, -17 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | 32.38, 8, -12.5 | 1.24, 16, 1 |
| `harbor_walls_cream_end` | 32.38, 8, 4.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | 32.43, 6, 9 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | 32.38, 14, 9 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | 32.38, 8, 13.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | 32.43, 6, 18 | 1.15, 12, 8 |
| `harbor_walls_cream_roof_8` | 32.38, 14, 18 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | 32.38, 8, 22.5 | 1.24, 16, 1 |
| `harbor_walls_cream_corner_out` | 33.43, 6, -10.43 | 3.14, 12, 3.14 |
| `harbor_walls_cream_roof_out` | 33.38, 14, -10.38 | 3.24, 4, 3.24 |
| `harbor_walls_cream_corner_out` | 33.43, 6, 2.43 | 3.14, 12, 3.14 |
| `harbor_walls_cream_roof_out` | 33.38, 14, 2.38 | 3.24, 4, 3.24 |
| `harbor_walls_cream_corner_in` | -32, 6, -32 | 2, 12, 2 |
| `harbor_walls_cream_roof_in` | -32, 14, -32 | 2, 4, 2 |
| `harbor_walls_cream_corner_in` | 32, 6, -32 | 2, 12, 2 |
| `harbor_walls_cream_roof_in` | 32, 14, -32 | 2, 4, 2 |
| `harbor_walls_cream_corner_in` | -32, 6, 24 | 2, 12, 2 |
| `harbor_walls_cream_roof_in` | -32, 14, 24 | 2, 4, 2 |
| `harbor_walls_cream_corner_in` | 32, 6, 24 | 2, 12, 2 |
| `harbor_walls_cream_roof_in` | 32, 14, 24 | 2, 4, 2 |
| `harbor_walls_cream_wall_16` | -23, 6, -32.42 | 16, 12, 1.15 |
| `harbor_walls_cream_roof_8` | -27, 14, -32.38 | 8, 4, 1.24 |
| `harbor_walls_cream_roof_8` | -19, 14, -32.38 | 8, 4, 1.24 |
| `harbor_walls_cream_upright` | -14.5, 8, -32.38 | 1, 16, 1.24 |
| `harbor_walls_cream_upright` | -1.5, 8, -32.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_16` | 7, 6, -32.42 | 16, 12, 1.15 |
| `harbor_walls_cream_roof_8` | 3, 14, -32.38 | 8, 4, 1.24 |
| `harbor_walls_cream_roof_8` | 11, 14, -32.38 | 8, 4, 1.24 |
| `harbor_walls_cream_wall_16` | 23, 6, -32.42 | 16, 12, 1.15 |
| `harbor_walls_cream_roof_8` | 19, 14, -32.38 | 8, 4, 1.24 |
| `harbor_walls_cream_roof_8` | 27, 14, -32.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | -30.5, 8, 24.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_8` | -26, 6, 24.43 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | -26, 14, 24.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | -21.5, 8, 24.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_8` | -17, 6, 24.43 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | -17, 14, 24.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | -12.5, 8, 24.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_8` | -8, 6, 24.43 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | -8, 14, 24.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | -3.5, 8, 24.38 | 1, 16, 1.24 |
| `harbor_walls_cream_face_4` | -1, 8, 23.88 | 4, 16, 0.24 |
| `harbor_walls_cream_face_upright` | 1.5, 8, 23.88 | 1, 16, 0.24 |
| `harbor_walls_cream_face_upright` | 14.5, 8, 23.88 | 1, 16, 0.24 |
| `harbor_walls_cream_face_4` | 17, 8, 23.88 | 4, 16, 0.24 |
| `harbor_walls_cream_face_4` | 21, 8, 23.88 | 4, 16, 0.24 |
| `harbor_walls_cream_wall_8` | 27, 6, 24.43 | 8, 12, 1.15 |
| `harbor_walls_cream_roof_8` | 27, 14, 24.38 | 8, 4, 1.24 |
| `harbor_walls_cream_face_upright` | -62.5, 8, -43.88 | 1, 16, 0.24 |
| `harbor_walls_cream_upright` | -62.38, 8, -33.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_16` | -62.42, 6, -25 | 1.15, 12, 16 |
| `harbor_walls_roof_8` | -62.38, 14, -29 | 1.24, 4, 8 |
| `harbor_walls_roof_8` | -62.38, 14, -21 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | -62.38, 8, -16.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_16` | -62.42, 6, -8 | 1.15, 12, 16 |
| `harbor_walls_roof_8` | -62.38, 14, -12 | 1.24, 4, 8 |
| `harbor_walls_roof_8` | -62.38, 14, -4 | 1.24, 4, 8 |
| `harbor_walls_cream_corner_in` | -62, 6, 1 | 2, 12, 2 |
| `harbor_walls_roof_in` | -62, 14, 1 | 2, 4, 2 |
| `harbor_walls_cream_wall_8` | -57, 6, 1.43 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -57, 14, 1.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | -52.5, 8, 1.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_8` | -48, 6, 1.43 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -48, 14, 1.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | -43.5, 8, 1.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_8` | -39, 6, 1.43 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -39, 14, 1.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | -61.5, 8, -44.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_8` | -57, 6, -44.42 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -57, 14, -44.38 | 8, 4, 1.24 |
| `harbor_walls_cream_corner_in` | -52, 6, -44 | 2, 12, 2 |
| `harbor_walls_roof_in` | -52, 14, -44 | 2, 4, 2 |
| `harbor_walls_cream_wall_16` | -51.58, 6, -35 | 1.15, 12, 16 |
| `harbor_walls_roof_8` | -51.62, 14, -39 | 1.24, 4, 8 |
| `harbor_walls_roof_8` | -51.62, 14, -31 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | -51.62, 8, -26.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_4` | -51.55, 6, -24 | 1.1, 12, 4 |
| `harbor_walls_roof_4` | -51.62, 14, -24 | 1.24, 4, 4 |
| `harbor_walls_cream_end` | -51.62, 8, -21.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | -51.58, 6, -17 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -51.62, 14, -17 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | -51.62, 8, -12.5 | 1.24, 16, 1 |
| `harbor_walls_cream_corner_out` | -50.57, 6, -10.43 | 3.14, 12, 3.14 |
| `harbor_walls_roof_out` | -50.62, 14, -10.38 | 3.24, 4, 3.24 |
| `harbor_walls_cream_end` | -48.5, 8, -9.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_8` | -44, 6, -9.43 | 8, 12, 1.15 |
| `harbor_walls_roof_8` | -44, 14, -9.38 | 8, 4, 1.24 |
| `harbor_walls_cream_wall_4` | -38, 6, -9.45 | 4, 12, 1.1 |
| `harbor_walls_roof_4` | -38, 14, -9.38 | 4, 4, 1.24 |
| `harbor_walls_cream_end` | -35.5, 8, -9.38 | 1, 16, 1.24 |
| `harbor_walls_cream_corner_in` | 52, 6, -62 | 2, 12, 2 |
| `harbor_walls_teal_roof_in` | 52, 14, -62 | 2, 4, 2 |
| `harbor_walls_cream_wall_8` | 57, 6, -62.42 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 57, 14, -62.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | 61.5, 8, -62.38 | 1, 16, 1.24 |
| `harbor_walls_cream_upright` | 62.5, 8, -62.38 | 1, 16, 1.24 |
| `harbor_walls_cream_upright` | 62.38, 8, -51.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_16` | 62.42, 6, -43 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 62.38, 14, -47 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 62.38, 14, -39 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | 62.38, 8, -34.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | 62.42, 6, -30 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 62.38, 14, -30 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | 62.38, 8, -25.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | 62.42, 6, -21 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 62.38, 14, -21 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | 62.38, 8, -16.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_16` | 62.42, 6, -8 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 62.38, 14, -12 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 62.38, 14, -4 | 1.24, 4, 8 |
| `harbor_walls_cream_corner_in` | 62, 6, 1 | 2, 12, 2 |
| `harbor_walls_teal_roof_in` | 62, 14, 1 | 2, 4, 2 |
| `harbor_walls_cream_wall_8` | 39, 6, 1.43 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 39, 14, 1.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | 43.5, 8, 1.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_8` | 48, 6, 1.43 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 48, 14, 1.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | 52.5, 8, 1.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_8` | 57, 6, 1.43 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 57, 14, 1.38 | 8, 4, 1.24 |
| `harbor_walls_cream_wall_16` | 51.58, 6, -53 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 51.62, 14, -57 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 51.62, 14, -49 | 1.24, 4, 8 |
| `harbor_walls_cream_wall_8` | 51.58, 6, -41 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 51.62, 14, -41 | 1.24, 4, 8 |
| `harbor_walls_cream_end` | 51.62, 8, -36.5 | 1.24, 16, 1 |
| `harbor_walls_cream_wall_8` | 51.58, 6, -32 | 1.15, 12, 8 |
| `harbor_walls_teal_roof_8` | 51.62, 14, -32 | 1.24, 4, 8 |
| `harbor_walls_cream_wall_16` | 51.58, 6, -20 | 1.15, 12, 16 |
| `harbor_walls_teal_roof_8` | 51.62, 14, -24 | 1.24, 4, 8 |
| `harbor_walls_teal_roof_8` | 51.62, 14, -16 | 1.24, 4, 8 |
| `harbor_walls_cream_corner_out` | 50.57, 6, -10.43 | 3.14, 12, 3.14 |
| `harbor_walls_teal_roof_out` | 50.62, 14, -10.38 | 3.24, 4, 3.24 |
| `harbor_walls_cream_end` | 35.5, 8, -9.38 | 1, 16, 1.24 |
| `harbor_walls_cream_wall_4` | 38, 6, -9.45 | 4, 12, 1.1 |
| `harbor_walls_teal_roof_4` | 38, 14, -9.38 | 4, 4, 1.24 |
| `harbor_walls_cream_wall_8` | 44, 6, -9.43 | 8, 12, 1.15 |
| `harbor_walls_teal_roof_8` | 44, 14, -9.38 | 8, 4, 1.24 |
| `harbor_walls_cream_end` | 48.5, 8, -9.38 | 1, 16, 1.24 |
| `basin_rest` | -9.5, 4, -11.5 | 147, 24, 109 |
| `harbor_ground_cream_street_16` | -24, -0.25, -27.5 | 16, 0.5, 9 |
| `harbor_ground_cream_street_16` | -24, -0.25, 19.5 | 16, 0.5, 9 |
| `harbor_ground_cream_street_16` | -8, -0.25, -27.5 | 16, 0.5, 9 |
| `harbor_ground_cream_street_16` | -8, -0.25, 19.5 | 16, 0.5, 9 |
| `harbor_ground_cream_street_16` | 8, -0.25, -27.5 | 16, 0.5, 9 |
| `harbor_ground_cream_street_16` | 8, -0.25, 19.5 | 16, 0.5, 9 |
| `harbor_ground_cream_street_16` | 24, -0.25, -27.5 | 16, 0.5, 9 |
| `harbor_ground_cream_street_16` | 24, -0.25, 19.5 | 16, 0.5, 9 |
| `harbor_ground_cream_side_11` | -26.5, -0.25, -16.5 | 11, 0.5, 13 |
| `harbor_ground_cream_side_11` | -26.5, -0.25, 8.5 | 11, 0.5, 13 |
| `harbor_ground_cream_side_11` | 26.5, -0.25, -16.5 | 11, 0.5, 13 |
| `harbor_ground_cream_side_11` | 26.5, -0.25, 8.5 | 11, 0.5, 13 |
| `harbor_ground_cream_turn_a` | -57, -0.25, -39.5 | 10, 0.5, 9 |
| `harbor_ground_cream_turn_b` | -57, -0.25, -30.5 | 10, 0.5, 9 |
| `harbor_ground_cream_turn_a` | -57, -0.25, -21.5 | 10, 0.5, 9 |
| `harbor_ground_cream_turn_a` | -57, -0.25, -12.5 | 10, 0.5, 9 |
| `harbor_ground_cream_turn_b` | -57, -0.25, -3.5 | 10, 0.5, 9 |
| `harbor_ground_cream_turn_a` | 57, -0.25, -57.5 | 10, 0.5, 9 |
| `harbor_ground_cream_turn_a` | 57, -0.25, -48.5 | 10, 0.5, 9 |
| `harbor_ground_cream_turn_b` | 57, -0.25, -39.5 | 10, 0.5, 9 |
| `harbor_ground_cream_turn_a` | 57, -0.25, -30.5 | 10, 0.5, 9 |
| `harbor_ground_cream_turn_a` | 57, -0.25, -21.5 | 10, 0.5, 9 |
| `harbor_ground_cream_turn_b` | 57, -0.25, -12.5 | 10, 0.5, 9 |
| `harbor_ground_cream_turn_a` | 57, -0.25, -3.5 | 10, 0.5, 9 |
| `harbor_ground_cream_sill` | -63, -0.25, -39 | 2, 0.5, 10 |
| `harbor_ground_cream_sill` | 63, -0.25, -57 | 2, 0.5, 10 |
| `harbor_basin_floor` | -15, -4.25, -16 | 10, 0.5, 12 |
| `harbor_basin_floor` | -15, -4.25, -4 | 10, 0.5, 12 |
| `harbor_basin_floor` | -15, -4.25, 8 | 10, 0.5, 12 |
| `harbor_basin_floor` | -5, -4.25, -16 | 10, 0.5, 12 |
| `harbor_basin_floor` | -5, -4.25, -4 | 10, 0.5, 12 |
| `harbor_basin_floor` | -5, -4.25, 8 | 10, 0.5, 12 |
| `harbor_basin_floor` | 5, -4.25, -16 | 10, 0.5, 12 |
| `harbor_basin_floor` | 5, -4.25, -4 | 10, 0.5, 12 |
| `harbor_basin_floor` | 5, -4.25, 8 | 10, 0.5, 12 |
| `harbor_basin_floor` | 15, -4.25, -16 | 10, 0.5, 12 |
| `harbor_basin_floor` | 15, -4.25, -4 | 10, 0.5, 12 |
| `harbor_basin_floor` | 15, -4.25, 8 | 10, 0.5, 12 |
| `harbor_basin_grate` | -26, -4.25, -4 | 12, 0.5, 10 |
| `harbor_basin_grate` | -38, -4.25, -4 | 12, 0.5, 10 |
| `harbor_basin_ramp` | -48, -2.28, -4 | 8, 4.44, 10 |
| `harbor_basin_edge_post` | -20.5, -2.25, -9.5 | 1, 4.5, 1 |
| `harbor_basin_edge_post` | -21.5, -2.25, -9.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | -24, -2.25, -9.5 | 4, 4.5, 1 |
| `harbor_basin_edge_post` | -26.5, -2.25, -9.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | -29, -2.25, -9.5 | 4, 4.5, 1 |
| `harbor_basin_edge_post` | -31.5, -2.25, -9.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | -34, -2.25, -9.5 | 4, 4.5, 1 |
| `harbor_basin_edge_8` | -40, -2.25, -9.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | -48, -2.25, -9.5 | 8, 4.5, 1 |
| `harbor_basin_edge_post` | -20.5, -2.25, 1.5 | 1, 4.5, 1 |
| `harbor_basin_edge_post` | -21.5, -2.25, 1.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | -24, -2.25, 1.5 | 4, 4.5, 1 |
| `harbor_basin_edge_post` | -26.5, -2.25, 1.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | -29, -2.25, 1.5 | 4, 4.5, 1 |
| `harbor_basin_edge_post` | -31.5, -2.25, 1.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | -34, -2.25, 1.5 | 4, 4.5, 1 |
| `harbor_basin_edge_8` | -40, -2.25, 1.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | -48, -2.25, 1.5 | 8, 4.5, 1 |
| `harbor_basin_edge_post` | -20.5, -2.25, -22.5 | 1, 4.5, 1 |
| `harbor_basin_edge_8` | -20.5, -2.25, -18 | 1, 4.5, 8 |
| `harbor_basin_edge_4` | -20.5, -2.25, -12 | 1, 4.5, 4 |
| `harbor_basin_edge_post` | -20.5, -2.25, 14.5 | 1, 4.5, 1 |
| `harbor_basin_edge_8` | -20.5, -2.25, 10 | 1, 4.5, 8 |
| `harbor_basin_edge_4` | -20.5, -2.25, 4 | 1, 4.5, 4 |
| `harbor_basin_grate` | 26, -4.25, -4 | 12, 0.5, 10 |
| `harbor_basin_grate` | 38, -4.25, -4 | 12, 0.5, 10 |
| `harbor_basin_ramp` | 48, -2.28, -4 | 8, 4.44, 10 |
| `harbor_basin_edge_post` | 20.5, -2.25, -9.5 | 1, 4.5, 1 |
| `harbor_basin_edge_post` | 21.5, -2.25, -9.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | 24, -2.25, -9.5 | 4, 4.5, 1 |
| `harbor_basin_edge_post` | 26.5, -2.25, -9.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | 29, -2.25, -9.5 | 4, 4.5, 1 |
| `harbor_basin_edge_post` | 31.5, -2.25, -9.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | 34, -2.25, -9.5 | 4, 4.5, 1 |
| `harbor_basin_edge_8` | 40, -2.25, -9.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | 48, -2.25, -9.5 | 8, 4.5, 1 |
| `harbor_basin_edge_post` | 20.5, -2.25, 1.5 | 1, 4.5, 1 |
| `harbor_basin_edge_post` | 21.5, -2.25, 1.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | 24, -2.25, 1.5 | 4, 4.5, 1 |
| `harbor_basin_edge_post` | 26.5, -2.25, 1.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | 29, -2.25, 1.5 | 4, 4.5, 1 |
| `harbor_basin_edge_post` | 31.5, -2.25, 1.5 | 1, 4.5, 1 |
| `harbor_basin_edge_4` | 34, -2.25, 1.5 | 4, 4.5, 1 |
| `harbor_basin_edge_8` | 40, -2.25, 1.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | 48, -2.25, 1.5 | 8, 4.5, 1 |
| `harbor_basin_edge_post` | 20.5, -2.25, -22.5 | 1, 4.5, 1 |
| `harbor_basin_edge_8` | 20.5, -2.25, -18 | 1, 4.5, 8 |
| `harbor_basin_edge_4` | 20.5, -2.25, -12 | 1, 4.5, 4 |
| `harbor_basin_edge_post` | 20.5, -2.25, 14.5 | 1, 4.5, 1 |
| `harbor_basin_edge_8` | 20.5, -2.25, 10 | 1, 4.5, 8 |
| `harbor_basin_edge_4` | 20.5, -2.25, 4 | 1, 4.5, 4 |
| `harbor_basin_edge_8` | -16, -2.25, -22.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | -16, -2.25, 14.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | -8, -2.25, -22.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | -8, -2.25, 14.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | 0, -2.25, -22.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | 0, -2.25, 14.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | 8, -2.25, -22.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | 8, -2.25, 14.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | 16, -2.25, -22.5 | 8, 4.5, 1 |
| `harbor_basin_edge_8` | 16, -2.25, 14.5 | 8, 4.5, 1 |
| `basin_cover_pipe_valve_west` | -59.88, 4.1, -22 | 4.24, 8.2, 6.46 |
| `basin_cover_pipe_valve_east` | 59.88, 4.11, -18 | 4.24, 8.23, 6.48 |
| `basin_cover_ice_boxes` | 54.08, 2, -39 | 4.15, 4, 6.38 |
| `harbor_walls_ridge` | -39, 17.75, -13.5 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -39, 17.75, 5.5 | 8, 3.5, 3 |
| `harbor_details_cable` | -39, 16.88, -4 | 1, 2.39, 16 |
| `harbor_walls_ridge` | -66.5, 17.75, -17 | 3, 3.5, 8 |
| `harbor_walls_ridge` | -47.5, 17.75, -17 | 3, 3.5, 8 |
| `harbor_details_cable` | -57, 16.88, -17 | 16, 2.39, 1 |
| `harbor_walls_teal_ridge` | 39, 17.75, -13.5 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 39, 17.75, 5.5 | 8, 3.5, 3 |
| `harbor_details_cable` | 39, 16.88, -4 | 1, 2.39, 16 |
| `harbor_walls_teal_ridge` | 45.25, 17.75, -14 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 64.25, 17.75, -14 | 3, 3.5, 8 |
| `harbor_details_cable` | 54.75, 16.88, -14 | 16, 2.39, 1 |
| `harbor_walls_teal_ridge` | 45.25, 17.75, -30 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 64.25, 17.75, -30 | 3, 3.5, 8 |
| `harbor_details_cable` | 54.75, 16.88, -30 | 16, 2.39, 1 |
| `harbor_walls_ridge` | -38, 17.75, -30 | 3, 3.5, 8 |
| `harbor_walls_ridge` | -38, 17.75, 14 | 3, 3.5, 8 |
| `harbor_walls_ridge` | -22, 17.75, -36 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -14, 17.75, 28.5 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -46, 17.75, 13 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 38, 17.75, -30 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 38, 17.75, 14 | 3, 3.5, 8 |
| `harbor_walls_teal_ridge` | 8, 17.75, -36 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 24, 17.75, -36 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 27, 17.75, 28.5 | 8, 3.5, 3 |
| `harbor_walls_teal_ridge` | 46, 17.75, 13 | 8, 3.5, 3 |
| `basin_details_swim_ring` | -31.5, 11.48, 9.14 | 1.07, 3.95, 3.05 |
| `basin_details_frost_pipe` | 44, 9.55, -8.59 | 7.93, 1.97, 0.9 |
| `basin_details_frost_pipe` | 48, 9.55, 0.59 | 7.93, 1.97, 0.9 |
| `basin_details_frost_pipe` | 61.59, 9.55, -30 | 0.9, 1.97, 7.93 |
| `basin_details_frost_pipe` | 52.41, 9.55, -32 | 0.9, 1.97, 7.93 |
| `basin_details_flour` | -61.88, 0.26, -12 | 0.25, 0.52, 5.9 |
| `basin_details_flour` | -52.12, 0.26, -31 | 0.25, 0.52, 5.9 |
| `basin_details_flour` | -57, 0.26, 0.88 | 5.9, 0.52, 0.25 |
| `harbor_details_vent` | 31.7, 9.4, -17 | 0.6, 2.2, 3 |
| `harbor_details_vent` | -31.7, 9.4, -26 | 0.6, 2.2, 3 |
| `harbor_details_vent` | 27, 9.4, 23.7 | 3, 2.2, 0.6 |
| `harbor_details_plant_box` | -31.51, 9.68, -17 | 0.99, 2.16, 3 |
| `harbor_details_plant_box` | 31.51, 9.68, 18 | 0.99, 2.16, 3 |
| `harbor_details_plant_box` | -26, 9.68, 23.51 | 3, 2.16, 0.99 |
| `harbor_details_sign` | -53.24, 10.64, -26.5 | 2.48, 2.7, 0.76 |
| `harbor_details_sign` | 53.24, 10.64, -36.5 | 2.48, 2.7, 0.76 |

## Files

- `basin_area.json`
- `basin_area_pieces.json`
- `preview_1_above.png`
- `preview_2_angled.png`
- `preview_3_eyes.png`
- `preview_4_gray.png`
- `preview_5_roof.png`
- `preview_6_agents.png`
- `preview_7_cover.png`

## Notes

- Beside M1, 5 studs of the southern wall on each side belong to `boardwalk_blocks_steps`, which stays. `harbor_walls_cream_face_4` and `harbor_walls_cream_face_upright` lie flat on that wall, at most 0.25 thick, so the square has one finished wall. They may stay when Steps is finished. The same thin upright stands north of A2, on a square of `bakery_rest`.
- The edge along the ramps is the straight `harbor_basin_edge_8`. The ramp hides its lower part, so what you see follows the slope, and no sloped piece is needed.
- Every roof edge of 16 is made of two of 8. That saves a different mesh per color.
- Pieces that need no collision: everything of `harbor_details` and `basin_details`, both ridges, `harbor_walls_cream_face_4`, `harbor_walls_cream_face_upright` and `basin_rest`. The collision list of `boardwalk_blocks` stays as it is.
- The windmill is not in `basin_area.json`. In the pictures and checks it stands at 0, -4, -4.

## Known problems

None.

## Not checked

- How it looks in Roblox Studio, and how fast it runs there.
