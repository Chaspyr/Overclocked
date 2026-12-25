# 017: Bomb

**Needed for:** the bomb that attackers plant and defenders defuse. In the game it is still a plain orange block of 1.8 × 1.2 × 0.8 studs. The project owner asked for the model on 2026-12-25.

Players only see it lying on the ground: dropped after the carrier is eliminated, or planted on a site for 45 seconds. A defender stands next to it for up to 7 seconds to defuse it. The main session places it and makes the light blink.

**Read first:** "Reserved for gameplay", "What was checked" and "Three rules, in order" in `Docs/art-direction.md`.

## bomb

- **Kind:** gameplay object in the world, seen from 2 to 60 studs away, mostly from above (eye height is 4.5 studs)
- **What it is:** an overcharged power pack from a world made of computer parts. A low, heavy case with cut corners, three or four short, thick capacitors on top that are packed too tightly, and one or two fat cables that run from them back into the case. In the middle, higher than everything else, sits a chunky warning light. A thick handle on one short side shows that someone carried it here.
- **Export:** one file `bomb.glb` with two separate meshes:

| Mesh | What it is | Size (studs) | Triangles | Origin |
|---|---|---|---|---|
| `bomb_body` | Everything except the light itself, with a dark socket for the light | about 1.8 wide × 1.2 deep × 0.9 high, handle included | at most 1,500 | bottom center |
| `bomb_glow` | The warning light, plus a small light window on each of the four sides. It fits exactly on `bomb_body` | its top at about 1.1 high | at most 300 | the same point as `bomb_body` |

- **Colors:** Bomb (`#FF7A1A`) for most of the case, with wide Ink stripes. Cream Light for `bomb_glow`. Graphite and Gunmetal, with Gunmetal Light edges, for the capacitors, cables, handle and socket. All from the shared palette, which must not change.
- **`bomb_glow`:** give it Cream Light in the file. The main session makes it glow white and blink in Studio. Show both states in the preview sheets: on (white and glowing) and off (dark, for example Graphite), because it is off half of the time and after a defuse.
- **Never by color alone.** Orange comes close to enemy red for many colorblind players. The outline, the stripes and the light must make clear what it is.
- **Stripes are shapes or separate faces,** not a texture. They are wide enough to see from 20 studs, and visible from above and from all four sides.
- **From every side:** at least part of the light is visible from every direction, from eye height and from the ground.
- **Flat bottom,** resting on a flat floor. The attacker who plants it stands right on top of it, so nothing thin or pointed sticks up.
- **Must not look like:** a real explosive (no sticks of dynamite, no blocks with wires and a clock), a crate or other cover, a pickup for ammo or health, the orb, or the Strobe and Vapor canisters.
- **Must not have:** text, numbers, symbols, a timer or a screen, yellow, blue, green or purple parts, a face, or loose parts that float.

## Extra check

- Next to Surge on the ground, seen from a standing player's eyes at 3, 6, 20 and 60 studs.
- On the finished floors of both sites, Bakery (A) around (−91, 0, −53) and Cold Hall (B) around (89, 0, −57), in sun and in shade. These are positions in the game, with Y up.
- The same pictures in gray, to check that it stands out without its color.
- With the light on and off.

## Delivery

`Blender/models/bomb/bomb.glb` with the usual preview sheets and `report.md`.
