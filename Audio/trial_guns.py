"""The trial for footsteps and gunshots: three versions of four sounds. No recordings are used.
The project owner chose Running B, AK47 A, M4 C and Sniper A on 2026-12-24. make_gun_sounds.py uses those.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/trial_guns.py -- <picture folder>

Writes Audio/trial_guns/*.wav and Audio/trial_guns/listen.html. With a picture folder, it also draws the sounds there.
The same script always gives the same files.
"""

import base64
import html
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
# Blender doesn't look for modules next to the script.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from synth import *  # noqa: E402,F403

OUT = Path(__file__).resolve().parent / "trial_guns"

# From Weapons.luau and movement-and-gun-sounds.md.
AK47_RATE = 9.75
M4_RATE = 11
RIFLE_STEPS = 16 / 5.5
SNIPER_SHOT_TIME = 1 / 0.7


def even(x):
    """Equally strong whatever the filter took away, so the volumes in a mix can be compared."""
    return x / np.sqrt(np.mean(x**2))


def band(seconds, seed, pitch, half, q=0.7, attack=0.0005, kind="band"):
    """A burst of noise around, below or above one pitch."""
    return even(filtered(noise(seconds, seed), pitch, q, kind)) * decay(seconds, half, attack)


def push(seconds, seed, pitch, half, attack=0.001):
    """The pressure of a shot: low noise. A low tone would sound like a drum."""
    return band(seconds, seed, pitch, half, 0.8, attack, "low")


def thump(seconds, start, end, half, attack=0.002, drop=0.03):
    """A little bit of drum, for weight."""
    return tone(curve([(0, start), (drop, end), (seconds, end * 0.85)], seconds), (1, 0.35, 0.12)) * decay(seconds, half, attack)

def clack(size, seed, brightness=1.0):
    """Two pieces of metal that hit each other. A larger size sounds lower."""
    d = 0.09
    modes = [(1240, 1, 0.012), (2130, 0.9, 0.01), (3370, 0.7 * brightness, 0.008), (4890, 0.5 * brightness, 0.006), (6700, 0.3 * brightness, 0.004)]
    strengths = np.random.default_rng(seed).uniform(0.6, 1.2, len(modes))
    ringing = ring(d, [(f / size, v * s, h) for (f, v, h), s in zip(modes, strengths)])
    return ringing * 0.45 + band(d, seed, 2600 / size, 0.004, 0.6) * 1.6


# --- footsteps ----------------------------------------------------------------------------
# A step is a heel, then a sole that rolls off. Every step differs a little in timing, pitch and strength.

def step_a(seed):
    """Firm shoe on stone: a solid heel and a short scrape."""
    r = np.random.default_rng(seed)
    d, p = 0.24, r.uniform(0.92, 1.08)
    sole = r.uniform(0.045, 0.065)
    return mix(d,
        (thump(0.1, 210 * p, 120 * p, 0.012), 0.35, 0),
        (band(0.1, seed + 5, 330 * p, 0.012, 0.8), 0.7, 0),
        (band(0.08, seed + 1, 1150 * p, 0.007, 0.8), 0.8, 0),
        (band(0.05, seed + 2, 3600 * p, 0.003, 0.6), 0.5, 0),
        (band(0.12, seed + 3, 1900 * p, 0.014, 0.6, 0.006), 0.22 * r.uniform(0.7, 1.2), sole),
        (crackle(0.1, line([(0, 900), (0.1, 0)], 0.1), seed + 4, 4200), 0.12, sole),
    )


def step_b(seed):
    """Soft rubber sole: mostly a dull pat."""
    r = np.random.default_rng(seed)
    d, p = 0.24, r.uniform(0.92, 1.08)
    return filtered(mix(d,
        (thump(0.12, 160 * p, 95 * p, 0.016, 0.004), 0.45, 0),
        (band(0.12, seed + 1, 420 * p, 0.016, 0.6, 0.003), 1.0, 0),
        (band(0.14, seed + 2, 1500 * p, 0.02, 0.5, 0.01), 0.16 * r.uniform(0.7, 1.2), r.uniform(0.05, 0.07)),
    ), 1800)


def step_c(seed):
    """Work boot with gear: a hard heel, grit on the ground, and a faint rattle of what someone carries."""
    r = np.random.default_rng(seed)
    d, p = 0.26, r.uniform(0.92, 1.08)
    sole = r.uniform(0.05, 0.07)
    buckle = [(f * r.uniform(0.95, 1.05), v, h) for f, v, h in ((2900, 0.7, 0.012), (4300, 1, 0.01), (5900, 0.5, 0.008))]
    return mix(d,
        (thump(0.12, 185 * p, 100 * p, 0.015), 0.45, 0),
        (band(0.1, seed + 5, 260 * p, 0.016, 0.8), 0.8, 0),
        (band(0.08, seed + 1, 900 * p, 0.008, 0.8), 0.8, 0),
        (crackle(0.16, line([(0, 2600), (0.05, 1500), (0.16, 0)], 0.16), seed + 2, 3000, 1.0), 0.4, 0.004),
        (band(0.12, seed + 3, 2400 * p, 0.016, 0.6, 0.006), 0.2, sole),
        (ring(0.1, buckle), 0.05 * r.uniform(0.5, 1.3), sole + 0.03),
    )

def running(step):
    """Eight steps of someone who runs with a rifle. In the game, every step is a file of its own."""
    r = np.random.default_rng(7)
    layers = []
    for number in range(8):
        # Left and right are never exactly the same.
        volume = r.uniform(0.85, 1) * (1 if number % 2 else 0.93)
        layers.append((step(100 + 10 * (number % 6)), volume, 0.03 + number / RIFLE_STEPS + r.uniform(-0.008, 0.008)))
    return room(mix(8 / RIFLE_STEPS + 0.15, *layers), 0.05, 0.12)


# --- gunshots -------------------------------------------------------------------------------
# A shot is a crack, a body, a low push, the parts of the gun, and the echo of the street around it.

def echo(seconds, seed, start, end, half, attack=0.02):
    """What the buildings send back: darker the longer it lasts."""
    return even(filtered(noise(seconds, seed), curve([(0, start), (seconds, end)], seconds), 0.5)) * decay(seconds, half, attack)


def ak47_a(seed, d=0.7):
    """Dry and low, with a wooden knock."""
    wood = ring(0.12, [(410, 1, 0.016), (690, 0.8, 0.012), (1130, 0.5, 0.008)])
    return soften(mix(d,
        (band(0.05, seed, 1800, 0.004, 0.6, 0.0002, "high"), 0.9, 0),
        (band(0.2, seed + 1, 850, 0.022, 0.5), 1.0, 0),
        (push(0.3, seed + 5, 230, 0.035), 0.75, 0),
        (thump(0.2, 180, 75, 0.022, 0.001), 0.35, 0),
        (wood, 0.35, 0.004),
        (clack(1.25, seed + 2), 0.2, 0.034),
        (echo(d, seed + 3, 1900, 350, 0.07), 0.3, 0.01),
    ), 2.6)


def ak47_b(seed, d=0.7):
    """Sharp and bright: the crack leads and the metal rattles along."""
    return soften(mix(d,
        (band(0.06, seed, 2600, 0.006, 0.6, 0.0002, "high"), 1.1, 0),
        (band(0.2, seed + 1, 1600, 0.018, 0.5), 1.0, 0),
        (push(0.25, seed + 5, 300, 0.024), 0.55, 0),
        (clack(1.05, seed + 2, 1.3), 0.4, 0.03),
        (clack(1.35, seed + 4), 0.28, 0.058),
        (echo(d, seed + 3, 2800, 500, 0.055), 0.26, 0.008),
    ), 2.4)


def ak47_c(seed, d=0.8):
    """Rounder and heavier, with a drum-like punch. The most playful one."""
    return soften(mix(d,
        (band(0.05, seed, 1500, 0.004, 0.6, 0.0002, "high"), 0.6, 0),
        (band(0.2, seed + 1, 560, 0.028, 0.6), 1.1, 0),
        (push(0.3, seed + 5, 200, 0.04), 0.6, 0),
        (thump(0.3, 280, 85, 0.035, 0.001, 0.05), 0.75, 0),
        (clack(1.6, seed + 2, 0.6), 0.2, 0.036),
        (echo(d, seed + 3, 1200, 260, 0.085), 0.3, 0.012),
    ), 2.6)


def m4_a(seed, d=0.4):
    """A breath of air with a clear metal click after it."""
    return soften(mix(d,
        (band(0.2, seed, 1250, 0.022, 0.5, 0.002), 1.0, 0),
        (push(0.2, seed + 5, 260, 0.02, 0.002), 0.45, 0),
        (clack(0.95, seed + 1), 0.45, 0.026),
        (echo(d, seed + 2, 1800, 600, 0.04), 0.16, 0.005),
    ), 1.4)


def m4_b(seed, d=0.4):
    """Mostly the push: a dull thump, with little metal."""
    return soften(mix(d,
        (band(0.2, seed, 520, 0.024, 0.6, 0.002), 1.0, 0),
        (push(0.25, seed + 5, 200, 0.028, 0.002), 0.6, 0),
        (thump(0.15, 170, 90, 0.018, 0.002), 0.35, 0),
        (clack(1.3, seed + 1, 0.5), 0.16, 0.03),
        (echo(d, seed + 2, 900, 300, 0.045), 0.18, 0.005),
    ), 1.5)


def m4_c(seed, d=0.4):
    """A short, high spit, like a valve that opens and shuts."""
    valve = even(filtered(noise(0.2, seed), curve([(0, 5200), (0.05, 2600), (0.2, 1500)], 0.2), 1.1, "band")) * decay(0.2, 0.016, 0.001)
    return soften(mix(d,
        (valve, 1.0, 0),
        (push(0.15, seed + 5, 420, 0.014, 0.001), 0.5, 0),
        (clack(0.8, seed + 1, 1.2), 0.32, 0.022),
        (echo(d, seed + 2, 2400, 800, 0.03), 0.14, 0.004),
    ), 1.3)

def bolt(size, seed):
    """Up, back, forward and down, at the moments the hands do it in the game."""
    d = SNIPER_SHOT_TIME
    # WeaponMotion: the bolt moves from 20% to 92% of the time between two shots.
    at = lambda progress: d * (0.2 + 0.72 * progress)
    slide = lambda s, long: filtered(noise(long, s), curve([(0, 1500 / size), (long, 2900 / size)], long), 1.2, "band") * line([(0, 0), (long * 0.3, 1), (long * 0.9, 0.7), (long, 0)], long)
    return mix(d + 0.15,
        (clack(size * 0.9, seed), 0.6, at(0.25)),
        (slide(seed + 1, 0.12), 0.35, at(0.34)),
        (clack(size * 1.15, seed + 2), 0.9, at(0.47)),
        (slide(seed + 3, 0.12), 0.35, at(0.56)),
        (clack(size * 1.05, seed + 4), 1.0, at(0.69)),
        (clack(size * 0.85, seed + 5), 0.7, at(0.82)),
    )


def sniper(shot, size, seed):
    """The shot first. The bolt is far quieter, just as in the game."""
    length = max(len(shot) / SR, SNIPER_SHOT_TIME + 0.15)
    return mix(length, (shot / np.max(np.abs(shot)), 1, 0), (bolt(size, seed), 0.16, 0))


def sniper_a_shot():
    """Hard crack, then a long roll between the buildings."""
    d = 2.0
    return soften(mix(d,
        (band(0.08, 300, 1900, 0.007, 0.6, 0.0002, "high"), 1.1, 0),
        (band(0.3, 301, 700, 0.035, 0.5), 1.0, 0),
        (push(0.5, 305, 190, 0.06), 0.9, 0),
        (thump(0.3, 170, 60, 0.04, 0.001), 0.4, 0),
        (echo(d, 302, 2000, 220, 0.18), 0.4, 0.015),
        (echo(1.6, 303, 1300, 260, 0.15, 0.05), 0.3, 0.21),
        (echo(1.3, 304, 900, 220, 0.15, 0.08), 0.22, 0.43),
    ), 2.8)


def sniper_a():
    return sniper(sniper_a_shot(), 1.15, 310)


def sniper_b():
    """Whip crack: very sharp and thin, and over sooner."""
    d = 1.6
    whip = tone(curve([(0, 5200), (0.012, 1500), (0.06, 420), (0.2, 300)], 0.2), (1, 0.5, 0.3)) * decay(0.2, 0.012, 0.0003)
    shot = soften(mix(d,
        (band(0.09, 320, 2800, 0.009, 0.6, 0.0002, "high"), 1.2, 0),
        (whip, 0.7, 0),
        (band(0.25, 321, 1400, 0.024, 0.5), 1.0, 0),
        (push(0.3, 325, 260, 0.035), 0.55, 0),
        (echo(d, 322, 3000, 400, 0.11), 0.28, 0.01),
        # One clear slap from a wall across the street.
        (band(0.3, 323, 1500, 0.035, 0.6, 0.004), 0.3, 0.17),
    ), 2.4)
    return sniper(shot, 1.0, 330)


def sniper_c():
    """Cannon: a deep, round boom that presses more than it cracks."""
    d = 2.1
    shot = soften(mix(d,
        (band(0.07, 340, 1300, 0.006, 0.6, 0.0002, "high"), 0.8, 0),
        (band(0.35, 341, 420, 0.05, 0.6), 1.1, 0),
        (push(0.7, 345, 170, 0.09), 1.0, 0),
        (thump(0.4, 240, 62, 0.06, 0.001, 0.06), 0.6, 0),
        (echo(d, 342, 1100, 170, 0.22), 0.4, 0.02),
        (echo(1.5, 343, 650, 170, 0.18, 0.08), 0.28, 0.32),
    ), 2.8)
    return sniper(shot, 1.35, 350)

def shot_and_burst(shot, rate, seed, tail):
    """One shot, a pause, and a burst of six. Three versions take turns, just like in the game."""
    versions = [shot(seed + 20 * number) for number in range(3)]
    burst = 0.95
    layers = [(versions[0], 1, 0)]
    for number in range(6):
        layers.append((versions[number % 3], 1, burst + number / rate))
    x = mix(burst + 5 / rate + tail, *layers)
    return np.tanh(x / np.max(np.abs(versions[0])) * 1.1)


TRIAL = [
    ("steps", "Running", "Eight steps of someone who runs with a rifle over stone.", [
        (lambda: running(step_a), "Firm shoe: a solid heel and a short scrape"),
        (lambda: running(step_b), "Soft rubber sole: mostly a dull pat"),
        (lambda: running(step_c), "Work boot: a hard heel, grit, and a faint rattle of gear"),
    ]),
    ("ak47", "AK47", "One shot, then a burst of six at its real speed.", [
        (lambda: shot_and_burst(ak47_a, AK47_RATE, 200, 0.7), "Dry and low, with a wooden knock"),
        (lambda: shot_and_burst(ak47_b, AK47_RATE, 400, 0.7), "Sharp and bright, with rattling metal"),
        (lambda: shot_and_burst(ak47_c, AK47_RATE, 600, 0.8), "Round and heavy, like a drum. The most playful one"),
    ]),
    ("m4", "M4", "One shot, then a burst of six at its real speed. In the game, it is much quieter than the AK47.", [
        (lambda: shot_and_burst(m4_a, M4_RATE, 800, 0.4), "A breath of air with a clear metal click"),
        (lambda: shot_and_burst(m4_b, M4_RATE, 1000, 0.4), "A dull thump, with little metal"),
        (lambda: shot_and_burst(m4_c, M4_RATE, 1200, 0.4), "A short, high spit, like a valve"),
    ]),
    ("sniper", "Sniper", "One shot, then the bolt worked by hand.", [
        (sniper_a, "Hard crack that rolls on between the buildings"),
        (sniper_b, "Whip crack: sharp and thin, and over sooner"),
        (sniper_c, "Cannon: a deep, round boom"),
    ]),
]


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Overclocked: trial footsteps and guns</title>
<style>
body { font: 16px/1.5 system-ui, sans-serif; background: #262B40; color: #F5EDDC; max-width: 720px; margin: 0 auto; padding: 24px 16px 48px; }
h1 { font-size: 26px; margin: 0 0 8px; }
h2 { font-size: 20px; margin: 32px 0 0; }
p { margin: 4px 0 12px; color: #C3C9CF; }
.version { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 16px; padding: 10px 0; border-top: 1px solid #4A5068; }
.version div { flex: 1 1 260px; }
b { display: inline-block; width: 24px; color: #FFC21F; }
audio { flex: 1 1 280px; max-width: 340px; height: 40px; }
</style></head><body>
<h1>Trial: footsteps and guns</h1>
<p>Three versions of four sounds. Headphones work best. Start with the volume low, because gunshots are sudden. The versions of one sound are equally loud. How loud a footstep is next to a gun comes later.</p>
%s
</body></html>
"""


def main():
    pictures = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else None
    OUT.mkdir(parents=True, exist_ok=True)
    sections = []
    for key, title, about, versions in TRIAL:
        sounds = [finish(make()) for make, _ in versions]
        levels = [loudness(x) for x in sounds]
        sounds = [x * 10 ** ((min(levels) - level) / 20) for x, level in zip(sounds, levels)]
        rows = []
        for letter, x, (_, text) in zip("abc", sounds, versions):
            path = OUT / f"{key}_{letter}.wav"
            to_wav(path, x)
            spectrum = np.abs(np.fft.rfft(x)) ** 2
            f = np.fft.rfftfreq(len(x), 1 / SR)
            low = spectrum[f < 200].sum() / spectrum.sum()
            high = spectrum[f > 2000].sum() / spectrum.sum()
            start = np.argmax(np.abs(x) > 0.1 * np.max(np.abs(x))) / SR
            print(f"{path.name}: {len(x) / SR:.2f} s, peak {np.max(np.abs(x)):.2f}, loudness {loudness(x):.1f} dB, "
                  f"below 200 Hz {low:.0%}, above 2000 Hz {high:.0%}, starts at {start * 1000:.0f} ms")
            data = base64.b64encode(path.read_bytes()).decode()
            rows.append(f'<div class="version"><div><b>{letter.upper()}</b>{html.escape(text)}</div>'
                        f'<audio controls preload="auto" aria-label="{html.escape(title)} {letter.upper()}" src="data:audio/wav;base64,{data}"></audio></div>')
        sections.append(f"<h2>{html.escape(title)}</h2>\n<p>{html.escape(about)}</p>\n" + "\n".join(rows))
        if pictures:
            picture(pictures / f"{key}.png", sounds)
    (OUT / "listen.html").write_text(PAGE % "\n".join(sections), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
