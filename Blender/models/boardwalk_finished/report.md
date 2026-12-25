# boardwalk_finished

**Result:** all automatic checks passed

The whole finished map at once: the lists of all eight areas as they are, `fan_windmill` at (0, -4, -4), and only `water` of the block version. This folder has no model and no list of its own.

| Area | Pieces | Triangles | Different meshes |
|---|---|---|---|
| `quay_area` | 91 | 36,136 | 31 |
| `bakery_area` | 109 | 68,090 | 41 |
| `nets_area` | 193 | 60,030 | 40 |
| `basin_area` | 311 | 87,484 | 44 |
| `cold_hall_area` | 118 | 56,646 | 33 |
| `laundry_area` | 196 | 71,776 | 34 |
| `ferry_area` | 163 | 55,684 | 44 |
| `post_area` | 176 | 59,408 | 30 |
| `fan_windmill` | 2 | 5,820 | 2 |
| `water` | 1 | 48 | 1 |
| **Whole map** | **1,360** | **501,122** | **189** |

## Checks

1. **Holes:** 0 in 487,100 looks from places where a player can stand, at every seam and all around. 0 looks met the known fault of `nets_crane` that may stay.
2. **Floor:** 114,510 of 114,510 points, five in every square, have exactly one piece as their floor. 0 have none, 0 have two or more.
3. **Compared with the plan:** 0 of 22,902 squares differ. Largest difference: floor 0.090, low cover 0.070, high cover 0.230.
4. **Overlapping faces** that can be seen, also between pieces of different areas: 0.
5. **Nothing floats:** 0 pieces do.
6. **Boxes:** walls and cover stick out at most 0.25. The deepest dent in the walls is 0.42, at 1,028,608 points.
7. **Lines of sight** between random pairs of points anywhere on the map, through the pieces and through the collision boxes:

| Eye height | Pairs | See each other | Differ | Of these, right at an edge |
|---|---|---|---|---|
| 4.5 | 4,000 | 433 | 2 | 2 |
| 3.2 | 4,000 | 382 | 3 | 3 |

| Opening | Plan | Now | Narrower than the boxes |
|---|---|---|---|
| A1 Quay into Bakery | 14 | 14.00 | 0.000 |
| A2 West Drain into Bakery | 10 | 10.00 | 0.000 |
| A3 Post Office to Bakery | 10 | 10.00 | 0.000 |
| B1 Alley into Cold Hall | 12 | 12.00 | 0.000 |
| B2 East Drain into Cold Hall | 10 | 10.00 | 0.000 |
| B3 Post Office to Cold Hall | 10 | 10.00 | 0.000 |
| M1 Steps into the square | 12 | 12.00 | 0.000 |
| M2 Post Office into the square | 12 | 12.00 | 0.000 |
| Quay Quay to Nets | 10 | 10.00 | 0.000 |
| Nets Ferry to Nets | 12 | 12.00 | 0.000 |
| Street-W Nets to the street | 10 | 10.00 | 0.000 |
| Street-E The street into Steps | 10 | 10.00 | 0.000 |
| Steps Ferry to Steps | 12 | 12.00 | 0.000 |
| Street-W Steps to the street | 10 | 10.00 | 0.000 |
| Laundry Ferry to Laundry | 12 | 12.00 | 0.000 |
| Street-E The street into the yard | 10 | 10.00 | 0.000 |
| Alley Laundry to the Alley | 12 | 12.00 | 0.000 |
| West Ferry into the street to Nets | 12 | 12.00 | 0.000 |
| East Ferry into the street to Laundry | 12 | 12.00 | 0.000 |
| Middle The Post Office into the street to the square | 12 | 12.00 | 0.000 |
| West The Post Office into the street to the Bakery | 10 | 10.00 | 0.000 |
| East The Post Office into the street to the Cold Hall | 12 | 12.00 | 0.000 |

## Files

- `preview_1_above.png`
- `preview_2_angled.png`

## Not checked

- How it looks in Roblox Studio, and how fast it runs there.
