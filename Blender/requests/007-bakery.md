# 007: Bakery, the first finished area

**Needed for:** seeing whether our style works on a full-size part of the map. The project owner approved requesting the Bakery on 2026-12-24, before the playtest with real players.

**Goal:** the Bakery of Boardwalk, finished in our style, at exactly the sizes of the plan. It takes the place of the plain blocks in Overclocked DEV.

**Walls can still move after the playtest.** So:

- Scripts read sizes and positions from `boardwalk.json` where they can, and never copy them by hand.
- Walls, ground and street details are loose pieces that are used again in the other areas.
- Only the Bakery is made. Nothing for the other areas yet.

**Read first:**

- `Docs/art-direction.md`: the whole document, with extra attention to "What highly detailed low poly means here", "Environment" and "Maps"
- `Docs/map-design.md`: "Connection with the art direction" and "Checklist for a finished area"
- `Docs/maps/boardwalk.md`: "The place" and "What has to be made"
- `Docs/maps/boardwalk.json`: **the source for every size and position**. When a text and this file differ, the file wins.
- `Blender/requests/004-boardwalk-blocks.md`: the coordinates. They are the same here.

## What the Bakery is

Site A: warm and open. The baker bakes on the heat of the circuit board. A big oven stands in the middle, with a chimney shaped like a heat sink. Around it are the shop, a bread van, a flour silo and racks full of bread. The west side is open to the harbor.

It should feel like a sunny morning in a small harbor town, with computer parts in the places where a real town has roofs, chimneys and pipes.

## What it replaces

Together, the new pieces replace exactly these nine meshes of `boardwalk_blocks`:

`bakery`, `landmark_bakery`, `cover_bakery_shop`, `cover_oven`, `cover_bread_van`, `cover_flour_silo`, `cover_flour_sacks`, `cover_bread_racks` and `cover_crates`

- Everything else on the map stays as plain blocks. The new area must meet those blocks **without holes, steps or overlapping faces**.
- Parts of the `bakery` mesh that can only be seen from other areas stay simple and plain.
- **Collision doesn't change.** The game keeps the boxes from `boardwalk_blocks_collision.json`, so no collision is needed. The new shapes must fit those boxes.

## Models

Every model gets its own folder and script. Split a folder differently if that builds better, and say so in the delivery.

### 1. harbor_walls

- **Kind:** building pieces, used again in every area
- **What it is:** a wall 12 high, with a roof edge of 4 on top. Together they are 16, like the buildings in the plan.
- **Pieces:** walls 16, 8 and 4 wide, an inner and an outer corner, a finished end, a light upright for the sides of an opening, a flat roof edge with its corner, and a heat sink ridge for on the roof. Add a filler piece if the plan needs a width that these don't make.
- **Triangles:** at most 2,500 per piece
- **Colors:** Clay walls with Clay Dark and Cream trim. The upright is Cream Light. The other areas need other wall colors later, so the wall color is one setting in the script.
- **Must have:** detail at the foot, along the edges and above 6 studs. **Calm between 3 and 6 studs,** because heads appear there.
- **Reference:** `wall_doorway` for the style. The piece itself isn't used here, because the plan has no 6-wide doorway in the Bakery.
- **Roofs** may go up to 20 studs with ridges and vents, so the landmarks of other areas stay visible.

### 2. harbor_ground

- **Kind:** building pieces, used again
- **Pieces:** street tiles, a flat border along the walls, and the quay wall with its railing
- **Triangles:** at most 1,500 per piece
- **Colors:** one step darker than the walls. Sand Dark and Clay Dark, with Stone for small parts. Calm, without a checker pattern.
- **Circuit board:** some seams between the tiles may run like the lines on a circuit board. Keep it quiet: it is a floor first.
- **Must have:** the top is **exactly at street height, 0**. Relief only goes down, at most 0.1. No raised curbs.
- **Railing:** 3 high and 0.5 thick, just outside the floor, as in the block version. The quay wall goes down to the water at −6.

### 3. bakery_oven

- **Kind:** landmark, on cover
- **What it is:** a large baking oven built from machine parts, with a chimney shaped like a heat sink: a stack of wide, flat fins
- **Size (studs):** the oven is 12 × 12 × 14 as in the plan. The chimney stands on top, stays inside 10.8 × 10.8, and ends between 30 and 32 studs above the street.
- **Triangles:** at most 12,000 together
- **Separate meshes:** oven and chimney
- **Colors:** the oven light, mostly Cream Light, with Clay and Mist. The chimney may be dark (Gunmetal, Stone Dark), because it stands far above the players.
- **Must have:** recognizable by its outline alone, from the whole map. All four sides of the oven look finished, because players walk around it.
- **Must not have:** glowing fire, or anything orange or red. The oven doors are closed.

### 4. bakery_shop

- **Kind:** cover in the shape of a small building
- **Size (studs):** 18 × 8 × 14. Its north and west sides are visible from the site.
- **Triangles:** at most 6,000
- **Colors:** Cream Light and Cream, with a striped awning in Clay and Cream Light, and Teal shutters
- **Must have:** an awning, a hand-painted sign that hangs a little crooked, and a closed door that nobody mistakes for a way through. So no light frame around the door.
- **The joke of this area:** a bread shaped like a computer mouse, in the upper part of the shop window, above 6.5 studs.

### 5. bakery_cover

Separate meshes, one per item. Sizes are width × depth × height, with width along the plan's x.

| Item | Size | Triangles | What it is |
|---|---|---|---|
| `bread_van` | 12 × 6 × 8 | 5,000 | A chunky, boxy delivery van, parked for good. Its sides reach the ground |
| `flour_silo` | 8 × 8 × 14 | 4,000 | A square silo with small cut corners, a ladder and a filling pipe. Not a round one, see below |
| `bread_racks` | 6 × 10 × 8 | 4,000 | Racks full of bread against a solid back, so nobody can see through |
| `flour_sacks` | 6 × 4 × 4 | 1,500 | Tightly stacked sacks, with a flat top |
| `crate_half` | 2 × 4 × 4 | 1,000 | A narrow brother of the existing `crate`. Together they fill the 6 × 4 of "Crates" in the plan |

- **Colors:** high cover mostly Cream Light, low cover mostly light Mist or Sand Light, as tested on the map. Bread in Hair Blonde and Skin Tan tones, never orange.

### 6. harbor_details

- **Kind:** small props, used again
- **Pieces:** a lamp post, a bundle of cables to hang between roofs, a vent, a wall pipe with a corner piece, a plant box, a blank hanging sign and the letter A
- **Triangles:** at most 500 each, the lamp post 1,000
- **Letter A:** 6 high, at most 0.25 thick, in Ink, at the same place as in the block version
- **Where:** on walls above 6 studs, on roofs, or outside the railing. Nothing stands on the floor where players walk, because it would have no collision.
- **Cables** over the playable part hang at least 14 studs above the street.

### 7. bakery_area

The assembled area, made from models 1 to 6 and the existing `crate`. It has no export of its own.

- **Deliver `bakery_area.json`:** a list of every piece in the area with its place, so the main session can put copies in Studio.

```json
{"piece": "harbor_walls_wall_16", "position": [-88, 0, -77], "rotation": [0, 180, 0]}
```

- In **plan coordinates**: x, height, z of the piece's origin, and the rotation in degrees around x, y and z. Write in the report how the rotation is meant, with one piece as an example.
- Walls stand inside the building, so their front is level with the side of the collision box. The wall in the example is 2 deep.
- No scaling and no mirroring in the list. Make a separate piece if a mirrored one is needed.
- **Total for the area:** at most 150,000 triangles with all copies counted, and at most 45 different meshes

## Must have

- **Fits the collision boxes.** Walls and cover never stick out of their box by more than 0.25 studs, and never leave a dent deeper than 0.5 below 8 studs. Otherwise bullets hit thin air, or pass through something that looks solid. This is why the silo isn't round.
- **Tops of low cover** are flat, within 0.1 of 4 studs. Whether you can see over something never changes.
- **Every cover looks heavy,** because bullets stop at all of it.
- **Openings** A1, A2 and A3 keep their exact width and stay open at the top. The light uprights stand on the wall ends and may not make the opening narrower.
- **Site mark:** the main session lays the lines of the plant area on the floor. Leave the floor calm there.
- **Colors:** only the existing palette, so the palette picture on Roblox can stay. If you miss a color, ask first.
- **The usual rules** from `Docs/blender-workflow.md`: closed meshes, one material, clear and unique names, names starting with the model's name.

## Must not have

- Reserved colors: enemy red, enemy yellow, ally blue, the bomb's orange or the slowing field's blue
- Dolls, statues or posters with the size and height of a player
- Moving or glowing parts
- Ledges or props that look as if you can stand or hide there, outside the cover in the plan
- Readable names of real brands

## Extra checks

1. **Compare with the plan:** for the middle of every square stud in the Bakery, the height of the floor and of the cover against the plan. Floor within 0.1, cover within 0.25. Leave out the squares below the chimney, the cables and the roof edges. Report how many differ. It should be 0.
2. **Lines of sight:** at least 2,000 random pairs of points in the Bakery, at eye heights 4.5 and 3.2. Compare whether they see each other through the new models and through the collision boxes. Report the share that differs, and explain or fix every difference that isn't right at an edge.
3. **Seams:** no holes or overlapping faces between pieces, or with the plain blocks around the area.
4. **Direction:** the report lists the place and size of every placed piece in plan coordinates, so mirroring shows up at once.

## Previews

- The usual sheets for each model
- **For the area,** together with the plain blocks around it:
  - Straight from above, with north up, next to the block version
  - From an angle, from the southwest and the northeast
  - At eye height, 4.5 studs: from A1, A2 and A3 looking inward, from the oven toward each of them, and along the railing
  - The three pictures from the openings again in black and white. Every opening and every cover must still be easy to find.
  - **Surge and Haze** in front of every wall and high cover that ends a line of sight, at 30 and 70 studs where there is room
- Use sunlight from the southeast, as in the game.

If something can't be built as written, or two rules conflict, ask a `QUESTION` instead of changing the plan.
