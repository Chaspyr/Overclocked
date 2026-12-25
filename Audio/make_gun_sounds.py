"""Calculates the sounds of moving, the guns, the knife and hits, and writes them as WAV files. No recordings are used.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/make_gun_sounds.py -- <picture folder>

Writes 50 files to Audio/sounds, next to those of make_sounds.py, and the page Audio/sounds/listen_guns.html.
With a picture folder, it also draws the sounds there. The same script always gives the same files.
The files are as loud as they can be: the game sets the volume, which this script prints.
"""

import base64
import html
import io
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
# Blender doesn't look for modules next to the script.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from synth import *  # noqa: E402,F403
from trial import air  # noqa: E402
from trial_guns import AK47_RATE, M4_RATE, RIFLE_STEPS, SNIPER_SHOT_TIME, ak47_a, band, bolt, clack, echo, m4_c, push, sniper_a_shot, step_b, thump  # noqa: E402

OUT = Path(__file__).resolve().parent / "sounds"

SHOTGUN_SHOT_TIME = 1 / 1.1


def versions(make, seeds):
    return [lambda seed=seed: make(seed) for seed in seeds]


def longer(x, seconds):
    return np.concatenate([x, np.zeros(int(seconds * SR))])


# --- moving ---------------------------------------------------------------------------------

def step(seed):
    return room(longer(step_b(seed), 0.1), 0.05, 0.12)


def landing(seed):
    """Both feet, just not at the same moment, and the knees that catch it."""
    d = 0.42
    return room(mix(d,
        (step_b(seed), 1.0, 0),
        (step_b(seed + 10), 0.85, 0.022),
        (push(0.3, seed + 20, 210, 0.035, 0.003), 0.55, 0),
        (band(0.2, seed + 21, 900, 0.03, 0.5, 0.02), 0.12, 0.05),
    ), 0.05, 0.12)


# --- shots ----------------------------------------------------------------------------------

def as_in_trial(shot):
    """The trial rounded off its shots a little when it put them in a row."""
    return np.tanh(shot / np.max(np.abs(shot)) * 1.1)


def pistol(seed, d=0.5):
    """A short, bright pop."""
    return as_in_trial(soften(mix(d,
        (band(0.05, seed, 2200, 0.004, 0.6, 0.0002, "high"), 0.9, 0),
        (band(0.2, seed + 1, 1250, 0.015, 0.6), 1.0, 0),
        (push(0.2, seed + 5, 320, 0.018), 0.55, 0),
        (clack(0.85, seed + 2), 0.25, 0.03),
        (echo(d, seed + 3, 2200, 500, 0.05), 0.2, 0.008),
    ), 2.2))


def mp5(seed, d=0.42):
    """Light and quick, with more clicking than booming."""
    return as_in_trial(soften(mix(d,
        (band(0.04, seed, 2400, 0.003, 0.6, 0.0002, "high"), 0.4, 0),
        (band(0.15, seed + 1, 720, 0.014, 1.8), 1.0, 0),
        (push(0.15, seed + 5, 340, 0.013), 0.5, 0),
        (clack(0.95, seed + 2, 1.2), 0.55, 0.018),
        (clack(1.15, seed + 4), 0.35, 0.041),
        (echo(d, seed + 3, 1800, 500, 0.035), 0.15, 0.006),
    ), 1.9))


def lmg(seed, d=0.75):
    """Low and full of metal: a heavy bolt, and a belt that rattles along."""
    belt = [(clack(size, seed + 30 + number, 1.0), 0.42, 0.028 + 0.016 * number) for number, size in enumerate((0.8, 0.66, 0.74, 0.6))]
    bark = soften(mix(d,
        (band(0.05, seed, 1300, 0.005, 0.6, 0.0002, "high"), 0.5, 0),
        (band(0.2, seed + 1, 400, 0.026, 0.7), 1.0, 0),
        (push(0.3, seed + 5, 180, 0.045), 0.9, 0),
        (echo(d, seed + 3, 900, 220, 0.08), 0.28, 0.012),
    ), 2.2)
    return as_in_trial(soften(mix(d, (bark, 1.0, 0), (clack(1.7, seed + 2, 0.8), 0.7, 0.02), *belt), 1.4))


def desert_eagle():
    """A heavy bang with a barrel that rings after it, like a hammer on an anvil."""
    d = 0.95
    barrel = ring(0.5, [(930, 1, 0.05), (1490, 0.9, 0.042), (2380, 0.6, 0.03), (3270, 0.35, 0.02)])
    bang = soften(mix(d,
        (band(0.06, 2100, 1800, 0.006, 0.6, 0.0002, "high"), 1.0, 0),
        (band(0.3, 2101, 980, 0.024, 0.8), 1.1, 0),
        (push(0.4, 2105, 240, 0.035), 0.7, 0),
        (echo(d, 2103, 1900, 500, 0.1), 0.24, 0.012),
    ), 2.4)
    return as_in_trial(soften(mix(d, (bang, 1.0, 0), (barrel, 0.36, 0.003), (clack(1.2, 2102), 0.25, 0.045)), 1.3))


def shotgun():
    """A wide, dark blast that presses more than it cracks."""
    d = 1.15
    return as_in_trial(soften(mix(d,
        (band(0.1, 2200, 900, 0.008, 0.5, 0.0004, "high"), 0.3, 0),
        (band(0.35, 2201, 270, 0.05, 0.6), 1.2, 0),
        (band(0.3, 2202, 700, 0.03, 0.5, 0.002), 0.5, 0.004),
        (push(0.5, 2205, 150, 0.075), 1.1, 0),
        (echo(d, 2203, 700, 140, 0.14), 0.42, 0.02),
    ), 2.2))

# --- hands on the gun. Every click is its own file, so the game can follow the hands ------------

def slide(seconds, seed, start, end):
    """Metal that slides along metal."""
    x = filtered(noise(seconds, seed), curve([(0, start), (seconds, end)], seconds), 1.2, "band")
    return x / np.sqrt(np.mean(x**2)) * line([(0, 0), (seconds * 0.3, 1), (seconds * 0.85, 0.7), (seconds, 0)], seconds)


def magazine_out(size, seed):
    return mix(0.24,
        (clack(size * 0.7, seed), 0.7, 0),
        (slide(0.13, seed + 1, 2600 / size, 1500 / size), 0.2, 0.03),
        (band(0.1, seed + 2, 600 / size, 0.012, 0.7, 0.002), 0.35, 0.03),
    )


def magazine_in(size, seed):
    return mix(0.26,
        (slide(0.07, seed, 1500 / size, 2600 / size), 0.2, 0),
        (clack(size * 1.15, seed + 1), 1.0, 0.065),
        (band(0.12, seed + 2, 480 / size, 0.014, 0.7), 0.6, 0.065),
        (clack(size * 0.75, seed + 3), 0.35, 0.095),
    )


def pull_bolt(size, gap, seed):
    return mix(gap + 0.17,
        (slide(gap * 0.6, seed, 1700 / size, 2800 / size), 0.22, 0),
        (clack(size, seed + 1), 0.7, gap * 0.5),
        (clack(size * 1.15, seed + 2), 1.0, 0.03 + gap),
        (band(0.1, seed + 3, 600 / size, 0.01, 0.7), 0.45, 0.03 + gap),
    )


def shell():
    """One shell pushed into the tube, with the click of the catch behind it."""
    return mix(0.26,
        (slide(0.09, 2300, 1100, 2000), 0.22, 0),
        (band(0.12, 2301, 520, 0.012, 0.7), 0.7, 0.08),
        (clack(0.9, 2302, 0.7), 0.55, 0.085),
    )


def pump():
    """Back and forward, at the moments the hand does it in the game. Starts when the pump starts to move."""
    # WeaponMotion: back from 25% to 45% of the time between two shots, forward from 55% to 78%.
    at = lambda progress: (progress - 0.25) * SHOTGUN_SHOT_TIME
    return mix(at(0.78) + 0.17,
        (slide(at(0.45), 2310, 1000, 1900), 0.24, 0),
        (clack(1.35, 2311), 0.9, at(0.45) - 0.02),
        (band(0.12, 2312, 420, 0.014, 0.7), 0.5, at(0.45) - 0.02),
        (slide(at(0.78) - at(0.55), 2313, 1200, 2200), 0.24, at(0.55)),
        (clack(1.2, 2314), 1.0, at(0.78) - 0.02),
        (band(0.12, 2315, 480, 0.014, 0.7), 0.6, at(0.78) - 0.02),
    )


def sniper_bolt():
    """The bolt of the trial. Starts when the hand lets go of the grip, at 20% of the time between two shots."""
    return bolt(1.15, 310)[int(SNIPER_SHOT_TIME * 0.2 * SR) :]


def draw(size, seed):
    """Cloth, and a click when the hands close around the gun."""
    d = 0.26 + 0.08 * size
    return mix(d,
        (air(d, [(0, 900), (d * 0.5, 2200), (d, 1100)], [(0, 0), (d * 0.35, 1), (d * 0.7, 0.25), (d, 0)], seed), 1.3, 0),
        (clack(size * 0.9, seed + 1, 0.8), 0.3, d * 0.45),
        (band(0.1, seed + 2, 420 / size, 0.012, 0.7, 0.002), 0.2, d * 0.45),
    )


def draw_knife():
    """A thin blade that leaves its sheath."""
    d = 0.34
    blade = [(3150, 0.8, 0.05), (4720, 1, 0.045), (6630, 0.5, 0.03)]
    return mix(d,
        (slide(0.13, 2330, 2400, 5200), 0.3, 0),
        (ring(0.22, blade), 0.1, 0.11),
    )


def empty_click():
    return mix(0.14, (clack(0.8, 2340, 0.7), 0.7, 0), (clack(1.3, 2341, 0.4), 0.4, 0.028))


# --- knife ------------------------------------------------------------------------------------

def knife_cut(seed, pitch):
    # WeaponMotion: the cut takes 0.09 seconds, and the way back is slower and silent.
    d = 0.26
    return air(d, [(0, 700 * pitch), (0.08, 2900 * pitch), (d, 800 * pitch)], [(0, 0), (0.05, 0.5), (0.085, 1), (0.15, 0.2), (d, 0)], seed)


def knife_hit():
    return mix(0.24,
        (band(0.2, 2360, 330, 0.02, 0.7, 0.001), 1.0, 0),
        (band(0.08, 2361, 1500, 0.005, 0.7), 0.5, 0),
        (thump(0.15, 150, 85, 0.02), 0.4, 0),
    )


# --- hitting and being hit -----------------------------------------------------------------------

def tick(d=0.14):
    return mix(d,
        (band(0.08, 2400, 1000, 0.006, 0.9), 0.6, 0),
        (tone(curve([(0, 620), (0.03, 430), (0.14, 400)], 0.14), (1, 0.4)) * decay(0.14, 0.014, 0.001), 0.6, 0),
    )


def hit_head():
    d = 0.24
    return mix(d,
        (tick(), 0.5, 0),
        (ring(d, [(1760, 1, 0.03), (2637, 0.6, 0.024), (3960, 0.25, 0.014)]), 0.5, 0.004),
    )


def eliminated():
    d = 0.5
    note = tone(np.full(int(0.44 * SR), 196.0), (1, 0.6, 0.45, 0.25, 0.15)) * decay(0.44, 0.075, 0.005)
    return mix(d, (tick(), 0.9, 0), (note, 0.55, 0.045))


def being_hit():
    return mix(0.3,
        (band(0.25, 2410, 280, 0.028, 0.7, 0.001), 1.0, 0),
        (band(0.1, 2411, 950, 0.008, 0.7), 0.45, 0),
        (thump(0.2, 140, 80, 0.03), 0.5, 0),
    )


def near_miss(seed, pitch):
    """A bullet passes faster than sound: a snap first, then the air behind it."""
    d = 0.24
    return soften(mix(d,
        (band(0.05, seed, 2600 * pitch, 0.004, 0.7, 0.0002, "high"), 0.7, 0),
        (filtered(noise(d, seed + 1), curve([(0, 3600 * pitch), (0.1, 1400 * pitch), (d, 900 * pitch)], d), 1.0, "band") * decay(d, 0.035, 0.003), 2.2, 0.004),
    ), 2.5)


def wall_hit(seed, pitch):
    """A small, dry tap with a little grit that falls."""
    return mix(0.24,
        (band(0.08, seed, 1700 * pitch, 0.005, 0.7), 0.9, 0),
        (band(0.12, seed + 1, 520 * pitch, 0.011, 0.7), 0.7, 0),
        (crackle(0.18, line([(0, 1100), (0.18, 0)], 0.18), seed + 2, 3600), 0.18, 0.025),
    )


# --- the set ---------------------------------------------------------------------------------------

# file name: how to make each version, and how loud it is in the game from close by (dB, first guess)
SOUNDS = {
    "step": (versions(step, range(100, 160, 10)), -22),
    "landing": (versions(landing, (170, 190)), -19),

    "shot_sniper": ([lambda: as_in_trial(sniper_a_shot())], -12.5),
    "shot_shotgun": ([shotgun], -13),
    "shot_desert_eagle": ([desert_eagle], -13.5),
    "shot_lmg": (versions(lmg, (1900, 1920, 1940)), -14.8),
    "shot_ak47": (versions(lambda seed: as_in_trial(ak47_a(seed)), (200, 220, 240)), -15),
    "shot_pistol": (versions(pistol, (1500, 1520, 1540)), -16.5),
    "shot_mp5": (versions(mp5, (1700, 1720, 1740)), -17.5),
    "shot_m4": (versions(lambda seed: as_in_trial(m4_c(seed)), (1200, 1220, 1240)), -24),

    "pistol_magazine_out": ([lambda: magazine_out(0.8, 2000)], -27),
    "pistol_magazine_in": ([lambda: magazine_in(0.8, 2010)], -25),
    "pistol_slide": ([lambda: pull_bolt(0.85, 0.11, 2020)], -24),
    "rifle_magazine_out": ([lambda: magazine_out(1.2, 2030)], -26),
    "rifle_magazine_in": ([lambda: magazine_in(1.2, 2040)], -24),
    "rifle_bolt": ([lambda: pull_bolt(1.2, 0.16, 2050)], -23),
    "shotgun_shell": ([shell], -25),
    "shotgun_pump": ([pump], -22),
    "sniper_bolt": ([sniper_bolt], -23),
    "draw_pistol": ([lambda: draw(0.9, 2070)], -28),
    "draw_rifle": ([lambda: draw(1.4, 2080)], -27),
    "draw_knife": ([draw_knife], -28),
    "empty_click": ([empty_click], -26),

    "knife_cut": ([lambda: knife_cut(2350, 1.0), lambda: knife_cut(2351, 1.12)], -25),
    "knife_hit": ([knife_hit], -21.5),

    "hit": ([tick], -24),
    "hit_head": ([hit_head], -22),
    "eliminated": ([eliminated], -21),
    "being_hit": ([being_hit], -18),
    "near_miss": ([lambda: near_miss(2420, 1.0), lambda: near_miss(2430, 0.85)], -21),
    "wall_hit": ([lambda: wall_hit(2440, 1.0), lambda: wall_hit(2450, 0.85)], -24),
}


# --- the page: every sound as it is used in the game, with the timing of the game ------------------------

def in_a_row(name, rate, count, start=0.0):
    """The versions of one sound take turns."""
    return [(f"{name}", number, start + number / rate) for number in range(count)]


def shot_then_burst(name, rate, count=6):
    return [(name, 0, 0)] + in_a_row(name, rate, count, 0.95)


def reload(kind, last, seconds):
    # WeaponMotion: the magazine leaves from 15%, is back at 68%, and the bolt moves from 82% of the reload.
    return [(f"{kind}_magazine_out", 0, 0.16 * seconds), (f"{kind}_magazine_in", 0, 0.68 * seconds - 0.065), (last, 0, 0.82 * seconds)]


ALL_GUNS = ("sniper", "shotgun", "desert_eagle", "lmg", "ak47", "pistol", "mp5", "m4")

# group, then: title, what it is, and what plays when (name, version, seconds)
PAGE_ROWS = [
    ("Moving", [
        ("Running", "Chosen in the trial. Eight steps with a rifle", in_a_row("step", RIFLE_STEPS, 8)),
        ("Landing", "Both feet at once. Two versions", in_a_row("landing", 1.2, 2)),
    ]),
    ("Shots", [
        ("All eight guns", "One shot each, from loud to quiet: Sniper, Shotgun, Desert Eagle, LMG, AK47, Pistol, MP5, M4", [(f"shot_{gun}", 0, 1.3 * number) for number, gun in enumerate(ALL_GUNS)]),
        ("Sniper", "Chosen in the trial. One shot, then the bolt", [("shot_sniper", 0, 0), ("sniper_bolt", 0, 0.2 * SNIPER_SHOT_TIME)]),
        ("Shotgun", "Two shots, with the pump after each", [("shot_shotgun", 0, 0), ("shotgun_pump", 0, 0.25 * SHOTGUN_SHOT_TIME), ("shot_shotgun", 0, SHOTGUN_SHOT_TIME), ("shotgun_pump", 0, 1.25 * SHOTGUN_SHOT_TIME)]),
        ("Desert Eagle", "One shot, then three as fast as it goes", shot_then_burst("shot_desert_eagle", 4, 3)),
        ("LMG", "One shot, then a burst of ten", shot_then_burst("shot_lmg", 10.5, 10)),
        ("AK47", "Chosen in the trial. One shot, then a burst of six", shot_then_burst("shot_ak47", AK47_RATE)),
        ("Pistol", "One shot, then four as fast as it goes", shot_then_burst("shot_pistol", 6.5, 4)),
        ("MP5", "One shot, then a burst of eight", shot_then_burst("shot_mp5", 13, 8)),
        ("M4", "Chosen in the trial. One shot, then a burst of six. Quiet on purpose", shot_then_burst("shot_m4", M4_RATE)),
    ]),
    ("Hands on the gun", [
        ("Reloading a pistol", "Magazine out, magazine in, slide", reload("pistol", "pistol_slide", 1.6)),
        ("Reloading a rifle", "The same for the MP5, AK47, M4 and LMG", reload("rifle", "rifle_bolt", 2.5)),
        ("Loading the Shotgun", "Three shells, one at a time", in_a_row("shotgun_shell", 1 / 0.55, 3)),
        ("Drawing a pistol", "Cloth and a click", [("draw_pistol", 0, 0)]),
        ("Drawing a larger gun", "The same, but heavier", [("draw_rifle", 0, 0)]),
        ("Drawing the knife", "A thin blade that leaves its sheath", [("draw_knife", 0, 0)]),
        ("Empty magazine", "Only you hear it", [("empty_click", 0, 0)]),
    ]),
    ("Knife", [
        ("Cutting through the air", "Two versions", in_a_row("knife_cut", 2, 2)),
        ("Hitting someone", "The cut, then a dull thud", [("knife_cut", 0, 0), ("knife_hit", 0, 0.08)]),
    ]),
    ("Hitting and being hit", [
        ("You hit someone", "Only you hear it", [("hit", 0, 0)]),
        ("You hit a head", "Higher and clearer. Only you hear it", [("hit_head", 0, 0)]),
        ("You eliminate someone", "The tick with a low note. Only you hear it", [("eliminated", 0, 0)]),
        ("You are hit", "Only you hear it", [("being_hit", 0, 0)]),
        ("A bullet just misses you", "Two versions. Only you hear it", in_a_row("near_miss", 1.6, 2)),
        ("A bullet hits a wall", "Two versions", in_a_row("wall_hit", 1.6, 2)),
    ]),
]

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Overclocked: footsteps and guns</title>
<style>
body { font: 16px/1.5 system-ui, sans-serif; background: #262B40; color: #F5EDDC; max-width: 760px; margin: 0 auto; padding: 24px 16px 48px; }
h1 { font-size: 26px; margin: 0 0 8px; }
h2 { font-size: 20px; margin: 32px 0 8px; color: #FFC21F; }
p { margin: 4px 0 12px; color: #C3C9CF; }
.sound { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 16px; padding: 10px 0; border-top: 1px solid #4A5068; }
.sound div { flex: 1 1 280px; }
.sound span { display: block; color: #C3C9CF; font-size: 14px; }
audio { flex: 1 1 280px; max-width: 340px; height: 40px; }
</style></head><body>
<h1>Footsteps and guns</h1>
<p>The full set, with the timing of the game. Headphones work best. Start with the volume low, because gunshots are sudden. The differences in loudness are on purpose: this is how loud the sounds would be next to each other, heard from close by.</p>
%s
</body></html>
"""


def wav_bytes(x):
    file = io.BytesIO()
    to_wav(file, x)
    return file.getvalue()


def main():
    pictures = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else None
    OUT.mkdir(parents=True, exist_ok=True)

    made, count = {}, 0
    for name, (makers, level) in SOUNDS.items():
        made[name] = []
        for number, make in enumerate(makers, 1):
            x = finish(make())
            file_name = f"{name}_{number}" if len(makers) > 1 else name
            to_wav(OUT / f"{file_name}.wav", x)
            count += 1
            volume = 10 ** ((level - loudness(longer(x, 0.1))) / 20)
            made[name].append((x, volume))
            spectrum = np.abs(np.fft.rfft(x)) ** 2
            f = np.fft.rfftfreq(len(x), 1 / SR)
            low, high = spectrum[f < 200].sum() / spectrum.sum(), spectrum[f > 2000].sum() / spectrum.sum()
            start = np.argmax(np.abs(x) > 0.1 * np.max(np.abs(x))) / SR
            print(f"{file_name}.wav: {len(x) / SR:.2f} s, volume in the game {volume:.2f}, below 200 Hz {low:.0%}, "
                  f"above 2000 Hz {high:.0%}, starts at {start * 1000:.0f} ms")
            if volume > 1.12:
                print(f"  WARNING: {file_name} would clip at that volume")
        if pictures and name.startswith("shot"):
            picture(pictures / f"{name}.png", [x for x, _ in made[name]])
    print(f"{count} files")

    sections, used = [], set()
    for group, entries in PAGE_ROWS:
        rows = []
        for title, text, events in entries:
            layers = []
            for name, number, start in events:
                version = number % len(made[name])
                used.add((name, version))
                x, volume = made[name][version]
                layers.append((x, volume, start + 0.02))
            # `mix` cuts what doesn't fit, so make room for the longest one.
            heard = mix(max(start + len(x) / SR for x, _, start in layers) + 0.05, *layers)
            peak = np.max(np.abs(heard))
            if peak > 1:
                print(f"  {title}: peak {peak:.2f} on the page, rounded off")
                heard = np.tanh(heard)
            data = base64.b64encode(wav_bytes(heard)).decode()
            rows.append(f'<div class="sound"><div>{html.escape(title)}<span>{html.escape(text)}</span></div>'
                        f'<audio controls preload="auto" aria-label="{html.escape(title)}" src="data:audio/wav;base64,{data}"></audio></div>')
        sections.append(f"<h2>{html.escape(group)}</h2>\n" + "\n".join(rows))
    missing = [(name, number + 1) for name in made for number in range(len(made[name])) if (name, number) not in used]
    if missing:
        raise SystemExit(f"Not on the page: {missing}")
    (OUT / "listen_guns.html").write_text(PAGE % "\n".join(sections), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
