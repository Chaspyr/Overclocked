# 022: The standing wall of Patch's Barrier

**Needed for:** the wall that Patch puts down with Barrier. The game builds it from plain blocks now. The project owner asked for this on 2026-12-26: "Request the Barrier wall model from the Blender session".

**Read first:** "Barrier", "Abilities you can see" and "Colors" in `Docs/agent-patch.md`, "Interface and effects" in `Docs/art-direction.md`, and your own `barrier_panels` from request 021, because this is that object, folded out.

## What it does in the game

- It stops players, sight and bullets of both teams, from both sides. It has 500 health and everyone can shoot it down.
- Patch places it on the floor, also in doorways and across openings of 10 to 14 studs. It unfolds in 1 second.
- It breaks in three steps that everyone must be able to see: **whole** (above two thirds of its health), **damaged** (above one third) and **nearly broken** (below that). After that it bursts, and the game makes that effect itself.
- The game stops bullets and players with one invisible box of exactly 6 × 0.8 × 10 studs. The model has to match that box, or players would shoot at something they can't see.

## barrier_wall

- **Kind:** large object, seen from right in front of it up to about 100 studs
- **What it is:** the folded panels from Patch's hand, folded out into a wall. Solid and homemade, by someone who repairs everything.
- **Size (studs):** 6 wide × 0.8 deep × 10 high. 8 studs are above the floor and 2 studs are below it.
- **Origin:** in the middle of the wall, at the height of the floor. So the model goes from z = −2 to z = 8.
- **Colors:** the agent palette (`palette="agent"`), which must not change. Gunmetal and Gunmetal Light in turn, as on the folded panels, with Ink, and small parts in the Patch accent, Cream and Leather.

### Shape

- **Four panels** next to each other, each 1.5 wide, with the visible hinges of `barrier_panels` between them.
- **It fills the whole rectangle.** The top is straight at z = 8 and the corners are not cut away, because the invisible box also stops bullets there. The cut corners of the folded panels can come back as relief: a raised frame or a sunken field with cut corners.
- **Nothing sticks out** of the 6 × 0.8 × 10 box, not even a hinge or a stitch. Between the floor and the top, the surface lies at most 0.15 inside the front and the back of the box. Only narrow grooves may go deeper.
- **Nobody can look through it,** not in a straight line and not at an angle, also not at the hinges and between the panels.
- **Both sides are equally good.** Attackers and defenders see the same design, so neither side gets extra information. A mirrored back is fine.
- **Below the floor** (z = −2 to 0) it is plain, without detail. On most floors it isn't visible, but on a ramp up to 1.5 studs of it can be seen at one end. So it has the same color and thickness as the panels above it.
- **Calm between 3 and 6 studs high,** because the heads of players appear in front of it there: large plain surfaces, no accent and no small detail.
- **The band** in the Patch accent, with Cream stitches, runs across all panels above that, around 6.4 to 7 studs high. The accent covers at most 10% of each side. It comes close to enemy red, so there is no other large pink part.
- **Must read as:** a wall that someone just put there, and that can break. It must not look like a part of the map, such as the cover, the doors or the harbor walls.
- **Must not have:** orange, enemy red, any glow, text, letters, numbers or brands. Watch out with buckles and cracks, because those can look like numbers or letters.

### The three steps

Make every panel three times: whole, damaged and nearly broken. The game shows one of the three.

- **The same outline and size** in all three, and still nothing to look through. It only looks weaker: the health decides when it opens, not a hole.
- **Damaged:** clear dents and some large cracks in at least three panels, and stitches that have come loose.
- **Nearly broken:** clearly worse at a glance. Cracks over all four panels, bent plates, a loose hinge and a torn band.
- **Recognizable from 50 studs** and by shape and brightness, without color. Use large, chunky cracks and dents, at least 0.1 wide, with Ink inside and a lighter edge. Many thin lines disappear at that distance.
- **On both sides,** because everyone has to see it.
- **Calm between 3 and 6 studs** counts less here: cracks may cross that height, but a head in front of it must still stand out.

### Separate parts

One GLB with 12 meshes, all in the place where they stand in the finished wall:

| Meshes | What |
|---|---|
| `barrier_wall_whole_1` to `_4` | The four whole panels, from −X to +X |
| `barrier_wall_damaged_1` to `_4` | The same panels, damaged |
| `barrier_wall_broken_1` to `_4` | The same panels, nearly broken |

- **Why separate panels:** the game folds them out like a harmonica. Give the line that each fold turns around in the report, as x and y. The folds turn to the front and to the back in turn, as in `barrier_panels`.
- **Each hinge belongs to one panel,** so nothing has to be split while it moves.
- **Triangles:** at most 600 per mesh, so at most 2,400 for the wall that is visible. Below the average of that is welcome for the whole panels.

## Checks

Besides the usual ones:

1. **Outline:** from the front, all three steps fill the rectangle of 6 × 10. Compare it with a plain box.
2. **Looking through:** send lines through the wall from many points and angles, for all three steps. None may pass.
3. **The box:** no point of any mesh lies outside 6 × 0.8 × 10.

## Previews

- The usual sheets, with the outline view, for all three steps
- **The three steps next to each other,** from the front and from behind, from 10, 50 and 100 studs, with the pixels of a 1080p screen, and once in gray only
- Next to Patch and next to an enemy with dark clothes, such as Haze, standing in front of it
- In front of a Cream, a Sand and a light gray wall of the harbor, and in a doorway of 6 × 8
- The unfolding at 0, 25, 50, 75 and 100%, to show that the folds work. While it moves, the panels may stick out of the box.
- Next to `barrier_panels` in Patch's hand, to show that it is the same object

## Delivery

`Blender/models/barrier_wall/barrier_wall.glb` with the preview sheets and `report.md`.
