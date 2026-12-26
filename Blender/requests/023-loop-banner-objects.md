# 023: The ability models of Loop and Banner

**Needed for:** what Loop and Banner hold in the right hand, and what their abilities leave on the map. Plain blocks stand in for all of it now. The project owner asked for this on 2026-12-26: "Yes, request the ability models and make the trial sounds".

| Model | Ability | Agent | Where it is seen |
|---|---|---|---|
| `undo_tape` | Undo | Loop | In the hand, and lying on the ground |
| `popup_folded` | Pop-up | Banner | In the hand |
| `mute_felt` | Mute | Banner | In the hand |
| `incognito_small` | Incognito | Banner | Above the open hand |
| `popup_sign` | Pop-up | Banner | Standing on the map, 14 studs wide |
| `mute_field` | Mute | Banner | On the ground, as loose pieces |
| `incognito_dome` | Incognito | Banner | Around players, 40 studs wide |

**Not part of this request:** Kick, because the piston is already on Loop's arm, and Refresh, because he holds nothing for it.

**Read first:** "Interface and effects" in `Docs/art-direction.md`, "In hand", "Abilities you can see" and "Colors" in `Docs/agent-loop.md` and `Docs/agent-banner.md`, and the requests 021 (objects in the hand), 022 (the wall) and 006 (`coolant_field`), because these are the same kinds of models.

## Rules for all seven

- **Colors:** the agent palette (`palette="agent"`), which must not change
- **Must not have:** orange, enemy red, anything that glows, or text, letters, numbers or brands. Banner paints signs, so watch out here: her lettering style shows in curls, rays and borders, never in a letter. Also no painted people or faces, because those could be mistaken for a player.
- **Closed meshes,** as always. Nobody may look through the sign or the dome, not even through a narrow gap.

# In the hand

The rules of request 021 count here in full for these four: the same object as on the body but with more detail, one mesh without moving parts, at most 900 triangles, the origin in the center of the full size, the front to −Y, and the real size in the hand give or take 0.05.

**Told apart by shape.** As a black outline, the four must differ from each other and from the eight finished ones: `strobe_canister`, `vapor_canister` and the six of request 021. `mute_felt` and `pulse_scanner` are both round, so look at those two together.

## undo_tape

- **What it is:** the cassette tape from Loop's belt
- **Size (studs):** 0.75 wide × 0.22 deep × 0.5 high, standing up
- **Shape:** a Gunmetal case with cut corners, a Cream label with a wide stripe in the Loop accent, and two large round holes with Ink inside and chunky teeth. A thicker edge at the bottom, as on a real cassette. Four screws are enough for the rest.
- **On the ground** the game lays it on its back, with the front up, 1.6 times as large: 1.2 × 0.8 studs and 0.35 high. Enemies have to find it there and shoot it within 8 seconds, so the outline and the two holes must be clear from 30 studs. The back stays flat, so it doesn't wobble.
- **In the hand:** the hand holds it at one short side or from below, so that both holes stay visible

## popup_folded

- **What it is:** a small folded sign from Banner's belt, ready to spring open
- **Size (studs):** 0.7 wide × 0.2 deep × 0.55 high
- **Shape:** at least three stiff panels folded onto each other, visible as layers from the side and from above. The front has a Graphite field, an edge in the Banner accent and the cross in a Cream square in the top corner. A short hinge or spring shows that it opens.
- **The cross sits in the same corner as on `popup_sign`,** seen from Banner

## mute_felt

- **What it is:** the round piece of felt from Banner's belt, with the line through it
- **Size (studs):** 0.75 wide × 0.16 deep × 0.75 high
- **Shape:** two thick layers of soft felt in the accent and its darker tone, with a rounded, slightly wavy edge and a few large Cream stitches along it. An Ink bar runs across it from corner to corner and **sticks out at both ends,** so the outline is not just a circle.
- **Must read as:** cloth, not metal

## incognito_small

- **What it is:** the dome in small, floating above her open right hand
- **Size (studs):** 0.62 × 0.62 × 0.4 high
- **Shape:** the design of `incognito_dome`, with fewer and larger panels, on a thin Gunmetal ring. One closed eye in Cream on the front, as on the sign on her back.
- **In the hand:** the game holds it above the open hand, as Haze's void wall. It uses `ABOVE_HAND` in `Code/Shared/Shared/Config/WeaponModels.luau`. Check whether that place fits, and suggest a better one if not. It may float, so the rule about air under the palm doesn't count here.

## The hands

As in request 021, with the right hand of Loop for `undo_tape` and of Banner for the other three. Give `RightHold`, `View` and, if needed, `Carry` for each.

# On the map

These are part of what hides players or sound, and players judge from them where that starts. So the sizes are exact, to 0.02 studs.

## popup_sign

- **What it is:** the sign that Banner puts up. It blocks sight for both teams for 18 seconds. Bullets and players go through. Whoever shoots its cross closes it.
- **Size (studs):** 14 wide × 0.3 deep × 12 high. 10 studs are above the floor and 2 below it.
- **Origin:** in the middle, at the height of the floor. So it goes from z = −2 to z = 10.
- **Meshes:** `popup_sign`, and `popup_sign_cross` for the cross alone, in the place where it belongs
- **Triangles:** at most 1,500 for both together
- **It fills the whole rectangle,** with straight edges, because all of it blocks sight. Relief of at most 0.05 goes inward. Only the cross sticks out, 0.1 on each side.
- **The cross:** a Cream square of 1.8 × 1.8 with a thick Ink cross in it, the middle at **x = −5.7, z = 8.7** in Blender. That is the top corner on the right of Banner, who stands on the +Y side. It is one object that shows on both sides. It must be the clearest thing on the sign from 80 studs, because people have to hit it.
- **The front and the back** look the same, mirrored, so that the cross stays in its place.
- **Design:** a hand-painted shop sign from Mexico City, without words. A Graphite field, a border of 0.4 in the accent, and one large, calm picture in Mustard in the middle, such as a sun with thick rays. Curls and thin Cream lines close to the border are welcome.
- **Calm where heads appear,** between 3 and 6 studs high: large surfaces, with only the picture and nothing smaller. Someone in front of it must stand out.
- **Below the floor** it is plain, in the same color and thickness.
- **Must not be mistaken for** Patch's Barrier, which stops bullets, or for a part of the map

## mute_field

One file with three small meshes, for the same code that places `coolant_field`: about 85 plates and 24 edge pieces for a circle with a radius of 12 studs, each laid on the ground below it.

| Mesh | What it is | Size (studs) | Triangles |
|---|---|---|---|
| `mute_field_plate_a` | A thick, soft six-sided piece of felt, with a rounded top edge and a few large stitches | 2.4 between two flat sides, 0.15 high | at most 80 |
| `mute_field_plate_b` | The same piece with other stitches, or a patch sewn on it | the same | at most 80 |
| `mute_field_edge` | A piece of the border: an arc of exactly 15 degrees, like a thick seam. 24 of them make a closed circle | inner radius 11.5, outer radius 12, 0.2 high | at most 100 |

- **Everything else as for `coolant_field`** in request 006: the origin in the center of each mesh's own bounding box, the directions, the straight ends of the edge, the flat bottom, and the two extra checks.
- **Colors:** unlike the ice, these come from the palette. The plates are Graphite, with stitches in a tone that is only a little different. The edge is in the accent with darker stitches. The game makes some plates a little lighter or darker itself.
- **Quiet and dark,** so that players, dropped weapons and the bomb stand out on it. Clearly different from the ice of Coolant, also in gray and seen from far away.

## incognito_dome

- **What it is:** a dome that nobody can look into or out of, for 15 seconds. Bullets and players go through.
- **Size:** the inside has a radius of 20 studs. Nothing lies closer than 20.0 to the middle, and nothing further than 20.6.
- **Origin:** the middle of the whole sphere, at the height of the floor
- **Height:** from 30 degrees below the floor (z = −10) up to the closed top. The part below is needed for lower floors, and is open at the bottom.
- **Meshes:** one, `incognito_dome`, with a real thickness, an outside and an inside
- **Triangles:** at most 4,000
- **Design:** large, flat panels like a tent or a folded umbrella, in Wine and its lighter tone, with a few narrow seams in the accent. **On the outside,** three closed eyes in Cream, at equal distances around it, at least 6 studs wide and between 9 and 15 studs high. **On the inside** plain and darker, without eyes: whoever is inside has to look at players.
- **Calm up to 8 studs high** on both sides: no accent, except the seams, and no small detail
- **The seams follow the same rule:** they never open, also not at a sharp angle
- **Must not look like** a building or a part of the map

# Checks

Besides the usual ones and those of requests 021 and 006:

1. **Looking through:** send lines through the sign and the dome from many points and angles, as for `barrier_wall`. None may pass, except below the dome.
2. **The outline** of the sign from the front is exactly the rectangle of 14 × 12.
3. **The place of the cross:** measure it in the exported file.
4. **The smallest and the largest distance** of the dome to its middle, measured on the surfaces and not only on the corners.

# Previews

- The usual sheets for each, with the outline view
- The four objects in the hand of their agent: in first person, and as another player sees them from 5 and 20 studs
- One sheet with all twelve objects for the hand at true size, in color and as black outlines
- `undo_tape` at 1.6 times its size on a Sand, a Cream and a terracotta floor, from 10 and 30 studs
- `popup_sign` from 10, 40 and 80 studs with the pixels of a 1080p screen, from both sides, once with a player with dark clothes in front of it, and once next to `barrier_wall`
- One assembled `mute_field` as in request 006, next to one of `coolant_field`, in color and in gray
- `incognito_dome` from outside at 40 and 100 studs with a player next to it, from inside at eye height with a player in front of its wall, and straight from above

# Delivery

`Blender/models/<name>/<name>.glb` for all seven, each with the preview sheets and `report.md`, in one delivery. If something here contradicts itself or doesn't work, ask before you build it.
