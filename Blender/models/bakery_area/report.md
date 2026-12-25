# bakery_area

**Result:** all automatic checks passed

The bakery of boardwalk_blocks, put together from finished pieces. It has no export of its own. It replaces these meshes: `boardwalk_blocks_bakery`, `boardwalk_blocks_landmark_bakery`, `boardwalk_blocks_cover_bakery_shop`, `boardwalk_blocks_cover_oven`, `boardwalk_blocks_cover_bread_van`, `boardwalk_blocks_cover_flour_silo`, `boardwalk_blocks_cover_flour_sacks`, `boardwalk_blocks_cover_bread_racks`, `boardwalk_blocks_cover_crates`.

| | Result | At most |
|---|---|---|
| Triangles, with all copies counted | 68,090 | 150,000 |
| Different meshes | 41 | 45 |
| Pieces | 109 | |

## How to place the pieces

`bakery_area.json` has the place of the **origin** of every piece, in plan coordinates. `CFrame.new(x, height, z) * CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))`. Without rotation the front looks north (−z), which is the front of a model in Roblox. Around the height, 90 looks west, 180 south and 270 east.

`bakery_area_pieces.json` has the size of every mesh and `center`: where the middle of the box around it lies, seen from its origin. A MeshPart is placed by that middle:

```lua
part.CFrame = CFrame.new(position) * CFrame.Angles(rotation in radians) * CFrame.new(center)
```

**Example:** `harbor_walls_corner_out` at -110.5, 0, -77.5 with rotation 0, 90, 0 has its center at -0.07, 6, -0.07 from its origin. Its box in the map then runs from -112.14, 0, -79 to -109, 12, -75.86.

## Checks

1. **Compared with the plan:** 0 of 2,704 squares differ. Largest difference: floor 0.090, low cover 0.060, high cover 0.230. These pieces hang above the floor and were taken away for it, so no square had to be left out: `bakery_oven_chimney`, `harbor_details_cable`, `harbor_details_lamp_post`, `harbor_details_sign`, `harbor_details_plant_box`, `harbor_details_vent`, `harbor_details_pipe`, `harbor_details_pipe_corner`.
2. **Lines of sight** between random pairs of points in the area, through the pieces and through the collision boxes:

| Eye height | Pairs | Differ | Of these, right at an edge |
|---|---|---|---|
| 4.5 | 4,000 | 50 (1.2%) | 50 |
| 3.2 | 4,000 | 41 (1.0%) | 41 |

   "Right at an edge" means that boxes 0.25 larger and boxes 0.5 smaller already give different answers.
3. **Seams:** 0 holes in 112,700 looks at the seams and around the area, together with the plain blocks. 0 visible overlapping faces.
4. **Boxes:** walls and cover stick out at most 0.25 studs. The deepest dent in the walls, measured at 61,380 points over their whole height, is 0.42.
5. **Slits:** below 8 studs, you can see straight through the cover in 0 of 96,850 places.

| Opening | Plan | Now | Narrower than the boxes, up to the top |
|---|---|---|---|
| A1 Quay into Bakery | 14 | 14.00 | 0.000 |
| A2 West Drain into Bakery | 10 | 10.00 | 0.000 |
| A3 Post Office to Bakery | 10 | 10.00 | 0.000 |

## Meshes

| Mesh | Copies | Triangles each | Together |
|---|---|---|---|
| `bakery_cover_bread_racks` | 1 | 3,972 | 3,972 |
| `bakery_cover_bread_van` | 1 | 4,210 | 4,210 |
| `bakery_cover_crate_half` | 1 | 912 | 912 |
| `bakery_cover_flour_sacks` | 1 | 1,480 | 1,480 |
| `bakery_cover_flour_silo` | 1 | 2,322 | 2,322 |
| `bakery_oven_chimney` | 1 | 2,696 | 2,696 |
| `bakery_oven_oven` | 1 | 6,424 | 6,424 |
| `bakery_rest` | 1 | 204 | 204 |
| `bakery_shop` | 1 | 5,176 | 5,176 |
| `crate` | 1 | 1,756 | 1,756 |
| `harbor_details_cable` | 2 | 444 | 888 |
| `harbor_details_lamp_post` | 2 | 828 | 1,656 |
| `harbor_details_letter_a` | 1 | 72 | 72 |
| `harbor_details_pipe` | 2 | 240 | 480 |
| `harbor_details_pipe_corner` | 1 | 208 | 208 |
| `harbor_details_plant_box` | 1 | 452 | 452 |
| `harbor_details_sign` | 2 | 376 | 752 |
| `harbor_details_vent` | 1 | 406 | 406 |
| `harbor_ground_border_16` | 12 | 308 | 3,696 |
| `harbor_ground_border_corner` | 4 | 88 | 352 |
| `harbor_ground_quay_16` | 5 | 612 | 3,060 |
| `harbor_ground_quay_4` | 5 | 172 | 860 |
| `harbor_ground_quay_corner` | 2 | 80 | 160 |
| `harbor_ground_railing_16` | 3 | 1,124 | 3,372 |
| `harbor_ground_railing_4` | 2 | 320 | 640 |
| `harbor_ground_railing_end` | 1 | 208 | 208 |
| `harbor_ground_tile_a` | 6 | 288 | 1,728 |
| `harbor_ground_tile_b` | 3 | 776 | 2,328 |
| `harbor_walls_corner_in` | 1 | 68 | 68 |
| `harbor_walls_corner_out` | 1 | 124 | 124 |
| `harbor_walls_end` | 1 | 176 | 176 |
| `harbor_walls_ridge` | 10 | 376 | 3,760 |
| `harbor_walls_roof_16` | 7 | 408 | 2,856 |
| `harbor_walls_roof_4` | 3 | 132 | 396 |
| `harbor_walls_roof_8` | 2 | 224 | 448 |
| `harbor_walls_roof_in` | 1 | 56 | 56 |
| `harbor_walls_roof_out` | 1 | 72 | 72 |
| `harbor_walls_upright` | 5 | 308 | 1,540 |
| `harbor_walls_wall_16` | 7 | 988 | 6,916 |
| `harbor_walls_wall_4` | 3 | 216 | 648 |
| `harbor_walls_wall_8` | 2 | 280 | 560 |

## Every piece in plan coordinates

x is east, y is height, z is south, as in Roblox. Center and size are those of the box around the placed piece.

| Piece | Center (x, y, z) | Size (x, y, z) |
|---|---|---|
| `harbor_walls_corner_out` | -110.57, 6, -77.43 | 3.14, 12, 3.14 |
| `harbor_walls_roof_out` | -110.62, 14, -77.38 | 3.24, 4, 3.24 |
| `harbor_walls_wall_4` | -107, 6, -76.45 | 4, 12, 1.1 |
| `harbor_walls_wall_16` | -97, 6, -76.42 | 16, 12, 1.15 |
| `harbor_walls_wall_16` | -81, 6, -76.42 | 16, 12, 1.15 |
| `harbor_walls_wall_8` | -69, 6, -76.42 | 8, 12, 1.15 |
| `harbor_walls_roof_4` | -107, 14, -76.38 | 4, 4, 1.24 |
| `harbor_walls_roof_16` | -97, 14, -76.38 | 16, 4, 1.24 |
| `harbor_walls_roof_16` | -81, 14, -76.38 | 16, 4, 1.24 |
| `harbor_walls_roof_8` | -69, 14, -76.38 | 8, 4, 1.24 |
| `harbor_walls_upright` | -64.5, 8, -76.38 | 1, 16, 1.24 |
| `harbor_walls_wall_16` | -111.58, 6, -87 | 1.15, 12, 16 |
| `harbor_walls_wall_16` | -111.58, 6, -103 | 1.15, 12, 16 |
| `harbor_walls_wall_4` | -111.55, 6, -113 | 1.1, 12, 4 |
| `harbor_walls_roof_16` | -111.62, 14, -87 | 1.24, 4, 16 |
| `harbor_walls_roof_16` | -111.62, 14, -103 | 1.24, 4, 16 |
| `harbor_walls_roof_4` | -111.62, 14, -113 | 1.24, 4, 4 |
| `harbor_walls_end` | -111.62, 8, -115.5 | 1.24, 16, 1 |
| `harbor_walls_upright` | -63.62, 8, -65.5 | 1.24, 16, 1 |
| `harbor_walls_wall_16` | -63.58, 6, -57 | 1.15, 12, 16 |
| `harbor_walls_wall_4` | -63.55, 6, -47 | 1.1, 12, 4 |
| `harbor_walls_roof_16` | -63.62, 14, -57 | 1.24, 4, 16 |
| `harbor_walls_roof_4` | -63.62, 14, -47 | 1.24, 4, 4 |
| `harbor_walls_upright` | -63.62, 8, -44.5 | 1.24, 16, 1 |
| `harbor_walls_upright` | -63.62, 8, -33.5 | 1.24, 16, 1 |
| `harbor_walls_wall_8` | -63.58, 6, -29 | 1.15, 12, 8 |
| `harbor_walls_roof_8` | -63.62, 14, -29 | 1.24, 4, 8 |
| `harbor_walls_corner_in` | -64, 6, -24 | 2, 12, 2 |
| `harbor_walls_roof_in` | -64, 14, -24 | 2, 4, 2 |
| `harbor_walls_wall_16` | -73, 6, -23.57 | 16, 12, 1.15 |
| `harbor_walls_wall_16` | -89, 6, -23.57 | 16, 12, 1.15 |
| `harbor_walls_roof_16` | -73, 14, -23.62 | 16, 4, 1.24 |
| `harbor_walls_roof_16` | -89, 14, -23.62 | 16, 4, 1.24 |
| `harbor_walls_upright` | -97.5, 8, -23.62 | 1, 16, 1.24 |
| `bakery_rest` | -82, 4, -62 | 60, 24, 108 |
| `harbor_ground_tile_a` | -106, -0.25, -66 | 16, 0.5, 16 |
| `harbor_ground_tile_a` | -90, -0.25, -66 | 16, 0.5, 16 |
| `harbor_ground_tile_b` | -74, -0.25, -66 | 16, 0.5, 16 |
| `harbor_ground_tile_a` | -106, -0.25, -50 | 16, 0.5, 16 |
| `harbor_ground_tile_a` | -90, -0.25, -50 | 16, 0.5, 16 |
| `harbor_ground_tile_a` | -74, -0.25, -50 | 16, 0.5, 16 |
| `harbor_ground_tile_b` | -106, -0.25, -34 | 16, 0.5, 16 |
| `harbor_ground_tile_a` | -90, -0.25, -34 | 16, 0.5, 16 |
| `harbor_ground_tile_b` | -74, -0.25, -34 | 16, 0.5, 16 |
| `harbor_ground_border_16` | -106, -0.25, -75 | 16, 0.5, 2 |
| `harbor_ground_border_16` | -106, -0.25, -25 | 16, 0.5, 2 |
| `harbor_ground_border_16` | -115, -0.25, -66 | 2, 0.5, 16 |
| `harbor_ground_border_16` | -65, -0.25, -66 | 2, 0.5, 16 |
| `harbor_ground_border_16` | -90, -0.25, -75 | 16, 0.5, 2 |
| `harbor_ground_border_16` | -90, -0.25, -25 | 16, 0.5, 2 |
| `harbor_ground_border_16` | -115, -0.25, -50 | 2, 0.5, 16 |
| `harbor_ground_border_16` | -65, -0.25, -50 | 2, 0.5, 16 |
| `harbor_ground_border_16` | -74, -0.25, -75 | 16, 0.5, 2 |
| `harbor_ground_border_16` | -74, -0.25, -25 | 16, 0.5, 2 |
| `harbor_ground_border_16` | -115, -0.25, -34 | 2, 0.5, 16 |
| `harbor_ground_border_16` | -65, -0.25, -34 | 2, 0.5, 16 |
| `harbor_ground_border_corner` | -115, -0.25, -75 | 2, 0.5, 2 |
| `harbor_ground_border_corner` | -65, -0.25, -75 | 2, 0.5, 2 |
| `harbor_ground_border_corner` | -65, -0.25, -25 | 2, 0.5, 2 |
| `harbor_ground_border_corner` | -115, -0.25, -25 | 2, 0.5, 2 |
| `harbor_ground_quay_16` | -116.3, -3.25, -68 | 0.6, 6.5, 16 |
| `harbor_ground_railing_16` | -116.25, 1.5, -68 | 0.5, 3, 16 |
| `harbor_ground_quay_16` | -116.3, -3.25, -52 | 0.6, 6.5, 16 |
| `harbor_ground_railing_16` | -116.25, 1.5, -52 | 0.5, 3, 16 |
| `harbor_ground_quay_16` | -116.3, -3.25, -36 | 0.6, 6.5, 16 |
| `harbor_ground_railing_16` | -116.25, 1.5, -36 | 0.5, 3, 16 |
| `harbor_ground_quay_4` | -116.3, -3.25, -26 | 0.6, 6.5, 4 |
| `harbor_ground_railing_4` | -116.25, 1.5, -26 | 0.5, 3, 4 |
| `harbor_ground_quay_corner` | -116.25, -1.75, -76.25 | 0.5, 9.5, 0.5 |
| `harbor_ground_quay_corner` | -116.25, -1.75, -23.75 | 0.5, 9.5, 0.5 |
| `harbor_ground_quay_4` | -114, -3.25, -76.3 | 4, 6.5, 0.6 |
| `harbor_ground_railing_4` | -114, 1.5, -76.25 | 4, 3, 0.5 |
| `harbor_ground_quay_4` | -114, -3.25, -23.7 | 4, 6.5, 0.6 |
| `harbor_ground_railing_end` | -114.25, 1.5, -23.75 | 3.5, 3, 0.5 |
| `harbor_ground_quay_16` | -112.3, -3.25, -84.01 | 0.6, 6.5, 16 |
| `harbor_ground_quay_16` | -112.3, -3.25, -100.01 | 0.6, 6.5, 16 |
| `harbor_ground_quay_4` | -112.3, -3.25, -110.01 | 0.6, 6.5, 4 |
| `harbor_ground_quay_4` | -112.3, -3.25, -114.01 | 0.6, 6.5, 4 |
| `bakery_shop` | -73.12, 7.07, -28.12 | 18.24, 14.15, 8.24 |
| `bakery_oven_oven` | -92.02, 7, -56 | 12.43, 14, 12.5 |
| `bakery_cover_bread_van` | -100, 4.12, -39.02 | 12.44, 8.23, 6.42 |
| `bakery_cover_flour_silo` | -74.03, 7.11, -50.02 | 8.42, 14.23, 8.4 |
| `bakery_cover_flour_sacks` | -83, 2.04, -40 | 6.28, 4.07, 4.38 |
| `bakery_cover_bread_racks` | -73, 4.04, -70.88 | 6.38, 8.08, 10.23 |
| `bakery_oven_chimney` | -92, 22.76, -56 | 10.6, 17.52, 10.6 |
| `crate` | -110, 2, -58 | 4, 4, 4 |
| `bakery_cover_crate_half` | -106.95, 2, -58 | 2.11, 4, 4.08 |
| `harbor_details_letter_a` | -68, 12.5, -75.88 | 4.8, 6, 0.25 |
| `harbor_details_lamp_post` | -117.76, 2.61, -64.12 | 1.81, 18.16, 1.58 |
| `harbor_details_lamp_post` | -117.76, 2.61, -36.12 | 1.81, 18.16, 1.58 |
| `harbor_details_cable` | -94.6, 16.88, -69.4 | 1, 2.39, 16 |
| `harbor_details_cable` | -89.4, 16.88, -69.4 | 1, 2.39, 16 |
| `harbor_walls_ridge` | -104, 17.75, -78.9 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -92, 17.75, -78.9 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -80, 17.75, -78.9 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -70, 17.75, -78.9 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -106, 17.75, -92.9 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -92, 17.75, -92.9 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -78, 17.75, -92.9 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -88, 17.75, -19 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -76, 17.75, -19 | 8, 3.5, 3 |
| `harbor_walls_ridge` | -58, 17.75, -54 | 3, 3.5, 8 |
| `harbor_details_vent` | -107, 9.2, -75.7 | 3, 2.2, 0.6 |
| `harbor_details_pipe` | -107, 12.2, -75.56 | 0.7, 4, 0.88 |
| `harbor_details_pipe` | -107, 16.2, -75.56 | 0.7, 4, 0.88 |
| `harbor_details_pipe_corner` | -106.67, 18.87, -75.6 | 1.35, 1.35, 0.8 |
| `harbor_details_plant_box` | -64.49, 9.18, -47 | 0.99, 2.16, 3 |
| `harbor_details_sign` | -89, 10.64, -74.76 | 0.76, 2.7, 2.48 |
| `harbor_details_sign` | -96.4, 10.64, -25.24 | 0.76, 2.7, 2.48 |

## Files

- `bakery_area.json`
- `bakery_area_pieces.json`
- `preview_1_above.png`
- `preview_2_angled.png`
- `preview_3_eyes.png`
- `preview_4_gray.png`
- `preview_5_agents.png`

## Notes

- `bakery_rest` is an extra model that the request doesn't name. It holds the plain roofs behind the finished walls, the plain walls that other areas see, and the ground below them. It also closes the slit between the two crates. Without it there would be holes in the roofs, and players could look between the crates.
- The walls are 1 stud deep, not 2, because the plain blocks of the Post Office, the West Drain and the Quay begin 1 stud behind the front. All openings and collision boxes stay the same.
- The railing is a closed panel, because its collision is a solid wall of 3 high.
- Pieces that need no collision: everything of `harbor_details`, `harbor_walls_ridge`, `bakery_oven_chimney` and `bakery_rest`. The collision list of `boardwalk_blocks` stays as it is.
- In the bread racks, the shelves between 3 and 6 studs are closed drawers, so agents stand out in front of them.

## Known problems

None.

## Not checked

- How it looks in Roblox Studio, and how fast it runs there.
