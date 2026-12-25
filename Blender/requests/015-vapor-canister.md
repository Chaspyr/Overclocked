# 015: Vapor canister

**Needed for:** Haze's ability Vapor. From now on, players take an ability in their hand before they use it. The project owner asked for this on 2026-12-25: "make the users equip their abilities in these confirmation fases, so when using Strobe you hold the grenade".

Haze holds this canister in the right hand, in first person and in the hands of others. A click then places the smoke. Strobe already has a model, and for Coolant Haze raises the arm with the nozzle, so this is the only one missing.

**Read first:** "Agents" and "Interface and effects" in `Docs/art-direction.md`, and "Abilities you can see" in `Docs/agent-haze.md`.

## vapor_canister

- **Kind:** small object held in the hand, seen from very close
- **What it is:** one of the two round canisters with a purple band from Haze's belt, taken in the hand
- **Size (studs):** about 0.62 × 0.62 × 0.95. Larger than on the belt, but slightly shorter and rounder than `strobe_canister` (0.7 × 0.7 × 1.25).
- **Triangles:** at most 900. It is seen from up close, so it can have more than the Strobe.
- **Mesh:** one, `vapor_canister`
- **Shape:** the same design as on the belt in `Blender/models/haze/haze.py`, soft and round, like a small gas bottle: rounded shoulders, a short neck, and a valve with a small round knob on top. A few details that show how it works, such as a small outlet on the side of the valve and a rim at the bottom.
- **Colors:** Gunmetal body with Gunmetal Light edges, a band in Haze `#7B5CF0`, and an Ink valve. All from the shared palette, which must not change.
- **Origin:** the center of the full size. The valve points up (+Z), and the outlet points to −Y.
- **Easy to tell apart:** from 20 studs, enemies must see that this is not a Strobe. The Strobe is tall and angular with a yellow band and light windows. This one is round with a purple band.
- **Must not have:** yellow, orange, anything that glows, text or symbols, or anything that makes it look like the bomb

## Extra check

Show it in the right hand of Haze, in the pose of the preview sheets, with the palm around the middle of the body. The fingers may sink into it a little, but must not disappear.

## Delivery

`Blender/models/vapor_canister/vapor_canister.glb` with the usual preview sheets and `report.md`.
