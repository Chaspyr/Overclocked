# 008: Bayonet

**Needed for:** the knife that every player always carries. They hold it in first person and see it in the hands of others. It replaces the model of request 003 completely.

**Approved:** the project owner asked for this on 2026-12-24, in these words: "remake the knife completely and make it as detailed as the guns, the knife will be a bayonet".

**The standard is the eight baseline guns,** no longer the Vector. Next to them the current knife looks unfinished: it has 516 triangles and flat, empty sides, while the guns have 2,304 to 7,540. The bayonet must look as if it came out of the same box as those guns.

**Look at these first:**

- `Blender/models/baseline_guns/lineup_right.png`, and the sheets of `ak47`, `desert_eagle` and `pistol` in their folders
- `Blender/models/baseline_guns/shapes.py`, lines 14 to 75: the colors, and how edges catch light. The folder is not yours to change, but you may read it and use the same methods.
- `Blender/models/knife/preview_5_held.png`: how the current knife is held
- `Docs/art-direction.md`, the section "Weapons"

## bayonet

- **Folder:** `Blender/models/bayonet/`. Start from nothing and reuse nothing of the old shape. Leave `Blender/models/knife/` as it is, because the game still uses it.
- **Kind:** weapon, seen in first person, held in the right hand only
- **What it is:** a military bayonet that could be fixed to the barrel of a rifle, but is held as a knife. In the game it is never attached to a gun.
- **Size (studs):** about 0.32 × 1.75 × 0.5, width × depth × height with the ring included. It may differ by 10% if the shape gets better.
- **Triangles:** 2,500 to 4,500. They go into real shapes, not into extra smooth curves.
- **Separate parts:** none, only `bayonet_body`
- **Origin:** the middle of the handle, where the palm holds it, exactly as on the old knife. The blade points to −Y, the edge faces down and the ring is on top.

### Shape, from front to back

1. **Blade:** long and pointed, about 1.1 studs from guard to tip. The back runs straight and then drops in a clipped curve to the point. A ground edge along the bottom and along the clipped part, each with its own faces. A long groove sunk into both sides. A short, thick part without an edge just before the guard.
2. **Guard:** a solid crosspiece, with a **round, open ring on top** where the muzzle of a rifle would go through. You can really see through it. This ring is what makes it a bayonet instead of a knife, so it must be clear in the outline.
3. **Handle:** thick, with ribs or grooves that go around it like on the grips of the guns, a slight swelling in the middle, and a metal collar at both ends.
4. **End:** a metal block with the slot that slides onto a rifle, and a small push button or latch on the side that locks it. Two or three screws or pins, as on the guns.

### Detail

- Three sizes, as on the guns: the big shape first, then ring, collars and block, then grooves, screws and the latch.
- Every detail explains how it works. The sides of the blade stay calm apart from the groove.
- **It must hold up close by.** In first person the handle, guard and lower half of the blade fill a large part of the picture, from behind and a little from the left.
- **Slightly chunky,** with the same bevels as the guns. The point is thick enough to stay visible from 30 studs.

### Colors

- Use the tones of the baseline guns, **not** the blue-gray Graphite, Ink and Gunmetal of the old knife. That is why the old one stands out next to them:

| Part | Tone in `shapes.py` |
|---|---|
| Blade, ring, collars and end block | `STEEL` `#282a2e` |
| Ground edge of the blade | `BOLT` `#565b63`, the lightest tone. Only there and on the button |
| Guard | `METAL` `#1c1d20` |
| Handle | `POLY` `#151618` |
| Inside the slot and deep grooves | `HOLE` `#060607` |

- Bevels are lighter, most of all those facing up, as the function `tone` does. The edges then show the shape in the dark.
- Give it its own small color picture like the guns have, instead of the shared palette. This is an exception for this model only. If your checks stop on colors outside the palette, allow exactly these tones and their bevel tones for this model.

### Grip

- The hands of Surge and Haze must close around the handle. The old handle was 0.17 wide with 0.355 of free length, and the grip was loose. Make it thick enough that the fingers touch it on all sides, and give it at least 0.4 of free length.
- The ring, guard and end block don't cut into the hand, the thumb or the wrist.

### Must not have

- Teeth on the back, a wire cutter, hooks, blood, wear, text, symbols, a logo, an accent color, bright metal or glow
- A copy of one real bayonet or of a knife from another game. The parts are what every bayonet has, but the design is ours.

## Also deliver

- The usual sheets, and the same held views as for the old knife, with **both** Surge and Haze.
- One sheet with the bayonet next to the AK47, the Desert Eagle and the Pistol from `baseline_guns`, at the same scale and in the same light: from the side, angled, and as black outlines. Bring these guns to the size they have in the game: length 3.28 for the AK47's body, 1.26 for the Desert Eagle's and 0.86 for the Pistol's. Judge there whether the detail and the tones really match.
- A close-up of guard and ring, of the end block, and of the first-person view.
- In the report, in Blender coordinates from the grip: the tip of the blade, the center and size of the ring, and the thickness and free length of the handle.
