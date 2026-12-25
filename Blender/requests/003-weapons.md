# 003: Six base weapons

**Needed for:** the weapons that already work in the game but have no model yet. Players hold them in first person, see them in the hands of others, and find them on the ground.

**Approved:** the project owner asked for these six on 2026-12-24.

**The standard is the Vector** (`Blender/models/vector/`), which the owner called exactly right: a few large, clean shapes, dark, simple and quiet. Read the section "Weapons" in `Docs/art-direction.md` again. The seven must look like one family: the same bevels, the same kind of grip, trigger and screws, and the same amount of detail.

**Players tell them apart by outline.** All seven have the same colors, so shape does the work. Give each weapon one clear main shape that no other has.

**Also deliver,** in `Blender/models/weapons/`:

- One sheet with all seven weapons, the Vector included, at true size next to each other: from the side, angled, and as black outlines. Also show the outlines as they look from 30 and 60 studs.
- For each of the six, an agent holding it, made like the picture with the Vector. Use both agents at least once.
- For each of the six, a rough first-person view like the one with Haze. The guns and the knife are seen from behind and a little from the left.

## Rules for all six

- **Direction and origin:** the barrel or blade points to −Y. The origin is at the grip, where the palm holds it, exactly as on the Vector.
- **Grip:** as thick as the Vector's, so the hands of Surge and Haze close around it at their hold points.
- **Left hand:** the place where it holds a two-handed gun is at most 1.0 in front of the grip, as the arms don't reach further. It is about 0.25 wide and high, like the Vector's.
- **Colors:** Graphite, Ink, and Gunmetal with its lighter tone for metal. No new colors, so the palette stays as it is.
- **Sizes** are width × depth × height, including the magazine. They may differ by 10% if the shape gets better.
- **Triangles:** as few as the shapes need. The numbers below are the most. The Vector uses 1,772, so there is no minimum.
- **Separate parts:** the names below. Each has its origin at the point it moves from or turns around. A moving part leaves no hole in the body and shows no missing faces, both in place and moved.
- **Flat strip for a sight:** each gun except Longshot has a flat, empty strip on top, about 0.2 wide on the rifles and narrower on the pistols. Nothing on the weapon is higher. The game may show a holographic sight there later.
- **Write in every report,** in Blender coordinates from the grip:
  - the center of the muzzle opening
  - the center and size of the flat strip
  - where the left hand holds, and the size of the weapon there
  - for every moving part: the direction and distance, or the axis and angle, at which it is fully open or completely free
- **Must not have:** a front or rear sight (except the scope of Longshot), an accent color, light metal, glow, symbols, text, rows of small decoration, a face, or a real manufacturer's design or logo. None of them copies a weapon from another game.

## knife

- **Kind:** weapon, held in the right hand only
- **What it is:** a short, sturdy work tool rather than a dagger. A wide blade with a cut-off tip, a small guard and a thick handle.
- **Size (studs):** 0.2 × 1.35 × 0.35
- **Triangles:** at most 1,500
- **Colors:** Gunmetal blade with the lighter tone along the edge, Ink handle, Graphite guard
- **Separate parts:** only `knife_body`
- **Origin:** the middle of the handle. The blade points to −Y and the edge faces down.
- **Must have:** a blade that reads as wide and square at the end, also from 30 studs
- **Must not have:** teeth, hooks, blood or decoration

## bit

- **Kind:** weapon, seen in first person
- **What it is:** the free starting pistol. Small, square and honest, like a tool everyone gets on their first day.
- **Size (studs):** 0.25 × 0.95 × 0.7
- **Triangles:** at most 2,500
- **Separate parts:** `bit_body`, `bit_bolt` (the whole upper slide, moves straight back) and `bit_magazine` (slides down out of the grip, along the angle of the grip)
- **Left hand:** supports the right hand from the front and left of the grip. Leave room for it.
- **Must have:** the main shape of one small square block on a grip. The barrel stays visible inside when the slide is back.

## kernel

- **Kind:** weapon, seen in first person
- **What it is:** a heavy revolver that costs money and kills with one shot to the head. Slow, thick and serious.
- **Size (studs):** 0.42 × 1.4 × 0.8
- **Triangles:** at most 3,500
- **Separate parts:**
  - `kernel_body`
  - `kernel_cylinder`: the large, round cylinder with six chambers. It turns around its own axis, one sixth per shot, so all six positions look the same.
  - `kernel_crane`: the arm that carries the cylinder. It swings out to the weapon's left, around an axis along the barrel, and takes the cylinder with it.
  - `kernel_hammer`: turns back and falls when firing
- **Left hand:** supports the right hand, as with the Bit. During a reload it is beside the open cylinder on the left.
- **Must have:** a cylinder that is clearly wider than the rest and is the first thing you notice from the side and from behind. The chambers are visibly open when it is swung out.

## burst

- **Kind:** weapon, seen in first person
- **What it is:** a cheap, fast submachine gun for close range. Short, boxy and compact, with a magazine that looks too long for it.
- **Size (studs):** 0.36 × 1.9 × 1.05
- **Triangles:** at most 3,500
- **Separate parts:** `burst_body`, `burst_magazine` (slides straight down) and `burst_bolt` (slides straight back)
- **Left hand:** on a short, square front part, about 0.6 to 0.7 in front of the grip. The magazine is in front of the trigger and doesn't get in the way of that hand.
- **Must have:** the main shape of a short box with a long, straight magazine, a very short barrel, and a short stock. Clearly shorter than the rifles, also from 60 studs.

## cipher

- **Kind:** weapon, seen in first person
- **What it is:** the controllable rifle, as expensive as the Vector. Where the Vector is long, slim and precise, Cipher is calm, solid and heavier at the front.
- **Size (studs):** 0.42 × 2.8 × 0.95
- **Triangles:** at most 5,000
- **Separate parts:** `cipher_body`, `cipher_magazine` (curved) and `cipher_bolt` (slides straight back). If the curved magazine can't come out in a straight line, write the point it turns around and the angle.
- **Left hand:** on the thick front part, 0.8 to 1.0 in front of the grip
- **Must have:** a body that goes down in steps toward the front, a thick closed barrel cover that runs almost to the muzzle, and a clearly curved magazine. It must never be mistaken for the Vector from the side.

## longshot

- **Kind:** weapon, seen in first person
- **What it is:** the most expensive weapon, a sniper rifle that kills with one body shot. Very long, patient and heavy, with a large scope.
- **Size (studs):** 0.42 × 4.3 × 1.05, including the scope
- **Triangles:** at most 5,000
- **Separate parts:**
  - `longshot_body`, with the scope as a fixed part of it
  - `longshot_magazine`: small, for five shots, slides straight down
  - `longshot_bolt`: with a handle on the right. After every shot it first turns up and then slides back. Write both movements down.
- **Left hand:** on the front part, 0.9 to 1.0 in front of the grip, even though the weapon goes on much further
- **Must have:** a long, thick barrel, a large scope that shows clearly in the outline, and a sturdy stock. The scope has dark lenses at both ends: Ink with one lighter Gunmetal face as a reflection. The game shows its own picture when scoping, so nobody looks through the model.
- **Must not have:** a bipod, or a flat strip for a sight
