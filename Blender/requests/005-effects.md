# 005: Smoke and bomb blast

**Needed for:** replacing the plain shapes of Haze's two smokes and Roblox's standard explosion. The project owner asked for this on 2026-12-24.

**Goal:** solid low poly shapes with flat colors, as "Interface and effects" in `Docs/art-direction.md` describes. Chunky cartoon clouds with visible facets, never realistic smoke or fire.

## For all models

- **Color:** the whole mesh in one palette cell, the one named below. The main session removes the texture in Studio and colors the parts itself, so the shape has to do all the work.
- **Shading:** flat. Every facet has its own normal.
- **Mesh:** one closed surface per mesh. No loose balls pushed into each other, because their hidden insides cost triangles and can flicker.
- **Origin:** the **center** of the full size given below, not the bottom. This differs from the usual rule.
- **No collision** and no moving parts.

## Why the smoke has strict limits

The game calculates with a perfect sphere and a perfect box. A player whose camera is inside those sees only gray.

- **Sticking out is unfair:** a player could stand inside a puff that sticks out, look out through it, and not be seen. So nothing may stick out of the sphere or box, not even a little.
- **Deep grooves are unfair too:** a player in a groove sees only gray, while everyone sees them. So the grooves have a largest depth.
- A plain core goes inside each smoke in Studio, for the moment before the model has loaded. It must never show through the grooves.

## smoke_vapor

- **Kind:** effect
- **What it is:** a round cloud made of big puffs, like a cauliflower. It stands on the ground and hides players for 15 seconds.
- **Size (studs):** fits in a sphere with a radius of 10, so 20 × 20 × 20
- **Surface:** everywhere between **8.8 and 10.0** studs from the center, also in the middle of flat facets and at the bottom of grooves
- **Triangles:** at most 1,500
- **Color:** Mist
- **Must have:** puffs in two or three sizes, about 4 to 8 studs wide, with clear grooves between them. It looks like a cloud from every side, and the outline is bumpy. The lowest 6 studs are below the ground, so no detail is needed there, but the limits still apply.
- **Must not have:** a pattern that looks like a golf ball or a football, or anything that looks like a head or a person

## smoke_blackout

- **Kind:** effect
- **What it is:** a long, thin wall of the same puffs, from Haze's Overclock. It lasts 20 seconds.
- **Size (studs):** 4 thick (Blender X) × 120 long (Blender Y) × 40 high (Blender Z), as one mesh
- **Surface:**
  - Both long sides: everywhere between **1.45 and 2.0** studs from the middle plane
  - Top, bottom and both ends: at most **1.5** studs inside the box
  - Close to the edges, where the sides curve towards the top and ends, stay outside a plain box of 2.8 × 117 × 37 in the center
- **Triangles:** at most 6,000
- **Color:** Mist
- **Must have:** puffs in several sizes, about 5 to 12 studs wide, irregular enough that no repetition shows over the 120 studs. A bumpy top edge and rounded ends, because players see one end from close by. The lowest 13 studs are usually below the ground.

## bomb_blast

One file with four separate small meshes. The code places many copies, scales them up and moves them, so each one has to look good both small and at 10 to 40 times its size.

| Mesh | What it is | Size (studs) | Triangles | Color |
|---|---|---|---|---|
| `bomb_blast_burst` | The heart of the blast: a chunky ball with blunt points on all sides, like a cartoon explosion | 2 × 2 × 2 | at most 200 | Bomb `#FF7A1A` |
| `bomb_blast_puff` | One lumpy smoke puff, different from every side, so turned copies don't look the same | 2 × 2 × 2 | at most 200 | Graphite |
| `bomb_blast_spark` | A sharp spark: long, faceted, thickest at one third, with a point at both ends. The long front point is to −Y | 0.4 × 2 × 0.4 | at most 40 | Bomb `#FF7A1A` |
| `bomb_blast_ring` | A flat ring for the shock wave along the ground, with a wedge profile: high at the inside, sharp at the outside. At least 32 sides | 2 × 2 × 0.2, the hole 1.6 wide | at most 400 | Cream Light `#F5EDDC` |

- The bomb's orange is reserved, but allowed here, because the blast belongs to the bomb.
- If the palette has no cell for that orange, use the closest one and say so in the report. Don't change the palette texture.
- In the file the four stand next to each other, each with its origin in its own center.

## Extra checks

1. **smoke_vapor:** at least 10,000 rays from the center in evenly spread directions. Report the smallest and largest distance, and that each ray crosses the surface exactly once.
2. **smoke_blackout:** rays from the middle plane to both sides, on a grid of at most 0.5 studs. Report the smallest and largest distance, and that nothing enters the 2.8 × 117 × 37 box or leaves the 4 × 120 × 40 box.
3. Measure both in the exported file, not only in the original.

## Previews

- Both smokes on a Sand floor, at the height they stand in the game: the center of `smoke_vapor` is 4 studs above the floor, that of `smoke_blackout` 6.7. With a dark 5.15-stud player dummy (Ink) in front of them.
- Both from eye height (4.5 studs), from about 15 and 50 studs away
- `smoke_blackout` also from the end, 8 studs away
- The four blast meshes from the front, side and top, and the outline view

## Delivery

`Blender/models/smoke_vapor/smoke_vapor.glb`, `Blender/models/smoke_blackout/smoke_blackout.glb` and `Blender/models/bomb_blast/bomb_blast.glb`.

If a limit makes the clouds look bad, ask a `QUESTION` with a picture instead of changing the limit.

## Changes, 2026-12-24: no smoke_blackout

The project owner decided that Blackout becomes a straight void wall instead of smoke. The main session builds that in Studio, without a model. `smoke_blackout` is cancelled. `smoke_vapor` and `bomb_blast` stay as requested.
