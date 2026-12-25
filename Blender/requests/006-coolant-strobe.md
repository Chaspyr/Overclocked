# 006: Coolant and Strobe

**Needed for:** replacing the last two abilities that are still plain shapes: Haze's slowing field and Surge's thrown flash. The project owner asked for this on 2026-12-24.

**Read first:** "Reserved for gameplay" and "Interface and effects" in `Docs/art-direction.md`.

## strobe_canister

- **Kind:** effect, a small thrown object
- **What it is:** the flash canister from Surge's belt, thrown through the air. It bounces, and after 1.1 seconds it goes off and blinds players who look at it.
- **Size (studs):** 0.7 × 0.7 × 1.25. That is larger than on the belt, so players can see it coming.
- **Triangles:** at most 400 for both meshes together
- **Meshes:**
  - `strobe_canister`: the body. Same shape and colors as the canisters in `Blender/models/surge/surge.py`: 8 sides, Gunmetal body, a Surge yellow band, and a Gunmetal Light cap with a narrower neck. Because it is larger, it can have a little more detail, such as a pull ring or ribs on the cap.
  - `strobe_canister_Glow`: small windows around the body, in Cream Light. They glow in the game. They must be easy to see from every side while it tumbles.
- **Origin:** the center of the full size, because it turns around that point. Both meshes share it.
- **Must not have:** orange, or anything that makes it look like the bomb

## coolant_field

One file with three small meshes. The code places about 85 plates and 24 edge pieces for one round field with a radius of 12 studs. Each piece is laid on the ground below it, so the field follows steps and ramps.

| Mesh | What it is | Size (studs) | Triangles |
|---|---|---|---|
| `coolant_field_plate_a` | A flat six-sided ice plate, with a small bevel along the top and a few shallow facets on it, like cut ice | 2.4 between two flat sides, 0.15 high | at most 60 |
| `coolant_field_plate_b` | The same plate with a different pattern of facets | the same | at most 60 |
| `coolant_field_edge` | A piece of the white border: an arc of exactly 15 degrees, with a small bevel along the top. 24 of them make a closed circle | inner radius 11.5, outer radius 12, 0.2 high | at most 80 |

- **Colors:** both plates in Slowing field `#35C4FF`, the edge in Cream Light. As in request 005, the whole mesh is in one palette cell and the main session colors it in Studio. If the palette has no cell for that blue, use the closest one and say so in the report. Don't change the palette texture.
- **Shading:** flat.
- **Origin:** the center of each mesh's own bounding box.
- **Direction:** the plates have two flat sides facing −Y and +Y. The middle of the arc points to −Y, with the outside of the circle on that side.
- **Exact edge:** the outer corners of the edge lie at exactly 12 studs, because players judge from it where they get slowed. Both ends are cut straight along the radius, so two pieces meet without a gap or overlap.
- **Flat:** nothing is higher than the sizes above. The field must never hide a player's feet or a dropped weapon.
- **Bottom:** flat and closed.

## Extra checks

1. The three `coolant_field` meshes: exact sizes in the exported file, and the smallest and largest radius of the edge's outer corners.
2. Put 24 copies of the edge in a circle and report the largest gap or overlap between two neighbors.

## Previews

- `strobe_canister` from the usual sides, next to a player dummy, and at 15 studs in front of a Sand and a Cream wall
- One assembled field: 24 edge pieces, and plates in a six-sided grid with 2.5 studs between their centers, as far as they fit inside the border. On a Sand floor, with a player dummy standing in it, from eye height (4.5 studs) at about 15 and 40 studs, and straight from above.
- A close-up of both plates and the edge

## Delivery

`Blender/models/strobe_canister/strobe_canister.glb` and `Blender/models/coolant_field/coolant_field.glb`.
