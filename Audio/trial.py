"""The trial of 2026-12-24: three versions of four sounds. The project owner chose Dash A, Strobe C, Vapor A and Blackout A.

Those four are also in make_sounds.py, which makes the sounds for the game. This file only keeps the trial.
Run it like make_sounds.py. Writes Audio/trial/*.wav and Audio/trial/listen.html.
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

OUT = Path(__file__).resolve().parent / "trial"

# --- Surge: Dash, 0.22 seconds of movement ------------------------------------------

SPRING = [(215, 0.8, 0.07), (499, 0.9, 0.06), (914, 0.7, 0.045), (1425, 0.5, 0.03), (2017, 0.35, 0.02)]
LATCH = [(1850, 1.0, 0.007), (2960, 0.8, 0.006), (4410, 0.5, 0.004)]


def air(seconds, pitches, volumes, seed, q=0.8):
    return filtered(noise(seconds, seed), curve(pitches, seconds), q, "band") * line(volumes, seconds)


def dash_a():
    d = 0.55
    return soften(mix(d,
        (ring(0.05, LATCH), 0.35, 0),
        (ring(0.45, SPRING, bend=0.35, shake=0.06), 0.8, 0.006),
        (air(d, [(0, 500), (0.1, 2400), (0.28, 900), (d, 400)], [(0, 0), (0.03, 0.2), (0.12, 1), (0.2, 0.6), (0.45, 0.05), (d, 0)], 1), 1.3, 0.02),
    ), 1.4)


def dash_b():
    d = 0.55
    return soften(mix(d,
        (ring(0.05, LATCH), 0.18, 0),
        (ring(0.3, SPRING, bend=0.5, shake=0.03), 0.1, 0.004),
        (air(d, [(0, 700), (0.08, 3400), (0.3, 1100), (d, 500)], [(0, 0), (0.035, 1), (0.14, 0.75), (0.42, 0.08), (d, 0)], 2), 2.6, 0.005),
        (filtered(noise(d, 3), 260) * decay(d, 0.07, 0.02), 2.2, 0),
    ), 1.4)


def dash_c():
    d = 0.5
    zap = tone(curve([(0, 170), (0.07, 820), (0.2, 560), (d, 300)], d), (1, 0.6, 0.45, 0.3, 0.25, 0.2, 0.15)) * decay(d, 0.06, 0.004)
    return soften(mix(d,
        (ring(0.05, LATCH), 0.2, 0),
        (zap, 0.6, 0),
        (crackle(d, line([(0, 1400), (0.18, 300), (0.3, 0), (d, 0)], d), 4), 0.9, 0),
        (air(d, [(0, 600), (0.09, 2900), (0.28, 1000), (d, 500)], [(0, 0), (0.05, 1), (0.15, 0.6), (0.42, 0.05), (d, 0)], 5), 1.0, 0.01),
    ), 1.4)


# --- Surge: Strobe goes off. No deep boom, so it never sounds like the bomb ------------

def crack(seed, half=0.009):
    """The sharp start that all versions share."""
    return filtered(noise(0.12, seed) * decay(0.12, half, 0.0002), 1100, 0.7, "high")


def strobe_a():
    d = 0.6
    return filtered(soften(mix(d,
        (crack(10), 2.2, 0),
        (filtered(noise(d, 11), curve([(0, 3800), (0.15, 1800), (d, 1200)], d), 0.7, "band") * decay(d, 0.035, 0.001), 1.5, 0),
        (crackle(d, line([(0, 2200), (0.12, 700), (0.4, 60), (0.5, 0), (d, 0)], d), 12, 4200), 0.6, 0.01),
    ), 2.2), 260, 0.7, "high")


def strobe_b():
    d = 0.6
    t = clock(d)
    # Jumps on and off like a welding arc.
    arc = filtered(noise(d, 13), 2700, 0.6, "band") * np.abs(np.sin(2 * np.pi * 55 * t)) ** 5
    zap = tone(curve([(0, 2600), (0.08, 700), (d, 320)], d), (1, 0.7, 0.5, 0.35, 0.25)) * decay(d, 0.03, 0.001)
    return filtered(soften(mix(d,
        (crack(14), 2.0, 0),
        (zap, 0.4, 0),
        (arc * decay(d, 0.09, 0.004), 2.6, 0.012),
    ), 2.0), 260, 0.7, "high")


def strobe_c():
    d = 0.7
    glass = ring(d, [(2830, 0.7, 0.07), (4120, 0.8, 0.06), (5480, 0.5, 0.05), (7010, 0.35, 0.04)])
    whine = tone(curve([(0, 6200), (0.5, 3000), (d, 2700)], d)) * decay(d, 0.09, 0.02)
    return filtered(soften(mix(d,
        (crack(15, 0.007), 2.4, 0),
        (filtered(noise(d, 16), 2200, 0.7, "band") * decay(d, 0.025, 0.001), 1.6, 0),
        (glass, 0.22, 0.003),
        (whine, 0.07, 0.02),
    ), 2.0), 260, 0.7, "high")


# --- Haze: Vapor appears ----------------------------------------------------------------

def puff(seconds, seed, start=350, open_=1600, volume_half=0.2, attack=0.035):
    """A cloud pushed out in one go: a dull push and soft air."""
    push = tone(curve([(0, 100), (0.15, 55), (seconds, 45)], seconds)) * decay(seconds, 0.09, 0.012)
    cloud = filtered(noise(seconds, seed), curve([(0, start), (0.07, open_), (0.4, open_ * 0.5), (seconds, 230)], seconds), 0.6)
    return push * 0.3 + cloud * decay(seconds, volume_half, attack) * 2.4


def vapor_a():
    d = 1.5
    breath = filtered(noise(d, 21), 3000, 0.6, "band") * decay(d, 0.16, 0.05)
    return room(soften(mix(d, (puff(d, 20), 1, 0), (breath, 0.35, 0)), 1.3), 0.12, 0.25)


def vapor_b():
    d = 1.6
    valve = filtered(noise(d, 23), curve([(0, 6500), (0.13, 4200), (d, 2500)], d), 0.8, "band") * line([(0, 0), (0.01, 1), (0.11, 0.8), (0.2, 0.25), (0.9, 0.02), (d, 0)], d)
    return room(soften(mix(d, (valve, 0.8, 0), (puff(1.48, 22, 300, 1500, 0.24), 1, 0.11)), 1.3), 0.12, 0.25)


def vapor_c():
    d = 1.5
    return room(soften(mix(d,
        (puff(0.7, 24, 400, 2200, 0.09, 0.02), 0.65, 0),
        (puff(1.3, 25, 300, 1400, 0.22, 0.04), 1, 0.17),
    ), 1.3), 0.12, 0.25)


# --- Haze: Blackout rises ----------------------------------------------------------------

def whistle(pitch, seed):
    """A kettle: a nearly pure tone in a breath of steam at the same pitch."""
    steam = filtered(noise(len(pitch) / SR, seed), pitch, 12, "band")
    return tone(pitch, (1, 0.22, 0.06), 0.006, 7) * 0.5 + steam * 1.6


def deep(pitch):
    """The low tone. Overtones keep it audible on small speakers."""
    return np.tanh(tone(pitch, (1, 0.55, 0.35, 0.2, 0.12)) * 1.3)


def blackout_a():
    d = 4.0
    pitch = curve([(0, 820), (0.4, 1240), (0.95, 1300), (1.75, 260), (2.2, 72), (d, 50)], d)
    return room(soften(mix(d,
        (whistle(pitch, 30) * line([(0, 0), (0.25, 0.7), (0.95, 1), (1.6, 0.6), (2.0, 0), (d, 0)], d), 0.55, 0),
        (deep(pitch) * line([(0, 0), (1.1, 0), (1.9, 0.8), (2.3, 1), (3.0, 0.45), (3.5, 0), (d, 0)], d), 0.6, 0),
        (filtered(noise(d, 31), 180) * line([(0, 0), (1.3, 0), (2.2, 1), (3.4, 0), (d, 0)], d), 1.6, 0),
    ), 1.5), 0.25, 0.3)


def blackout_b():
    d = 3.6
    pitch = curve([(0, 1050), (0.25, 1350), (0.55, 1380), (0.8, 900), (d, 500)], d)
    machine_pitch = curve([(0, 330), (0.5, 330), (1.55, 38), (d, 38)], d)
    machine = filtered(tone(machine_pitch, [1 / n for n in range(1, 16)]), curve([(0, 2600), (0.5, 2600), (1.55, 160), (d, 160)], d))
    # A moment of nothing, then one low hit: the power is out.
    hit = np.tanh(tone(curve([(0, 85), (0.12, 56), (1.5, 48)], 1.5), (1, 0.5, 0.35, 0.2)) * 1.5) * decay(1.5, 0.3, 0.004)
    before = mix(d,
        (whistle(pitch, 32) * line([(0, 0), (0.12, 0.8), (0.55, 1), (0.85, 0), (d, 0)], d), 0.45, 0),
        (machine * line([(0, 0), (0.3, 0.7), (1.45, 1), (1.52, 0), (d, 0)], d), 0.4, 0),
    )
    # No room around the first part, because its echo would fill the silence.
    return soften(before + room(mix(d, (hit, 0.8, 1.75)), 0.2, 0.22), 1.5)


def blackout_c():
    d = 4.2
    first = curve([(0, 900), (0.5, 1180), (1.1, 1210), (2.1, 150), (2.6, 55), (d, 49)], d)
    second = curve([(0, 960), (0.5, 1270), (1.1, 1290), (1.9, 230), (2.6, 82), (d, 73.5)], d)
    fade = line([(0, 0), (0.4, 0.7), (1.1, 1), (1.9, 0.5), (2.3, 0), (d, 0)], d)
    low = line([(0, 0), (1.3, 0), (2.2, 0.8), (2.7, 1), (3.2, 0.45), (3.7, 0), (d, 0)], d)
    # Air that gets louder and stops, as if the wall breathes in.
    pull = filtered(noise(d, 35), curve([(0, 300), (2.1, 1500), (2.2, 300), (d, 200)], d), 0.7, "band") * line([(0, 0), (0.8, 0.05), (2.1, 1), (2.2, 0), (d, 0)], d)
    return room(soften(mix(d,
        (whistle(first, 33) * fade, 0.35, 0),
        (whistle(second, 34) * fade, 0.35, 0),
        (deep(first) * low, 0.45, 0),
        (deep(second) * low, 0.25, 0),
        (pull, 0.8, 0),
    ), 1.5), 0.3, 0.35)


TRIAL = [
    ("dash", "Dash", "Surge bursts forward for a fifth of a second.", [
        (dash_a, "Clear spring, then a rush of air"),
        (dash_b, "Mostly air, with a little spring"),
        (dash_c, "Electric: a zap with sparks and air"),
    ]),
    ("strobe", "Strobe goes off", "The flash that blinds whoever looks at it. No deep boom, so nobody mistakes it for the bomb.", [
        (strobe_a, "Dry crack with loose sparks"),
        (strobe_b, "Crack with a buzzing arc, like welding"),
        (strobe_c, "Pop with a glassy ring, like an old camera flash"),
    ]),
    ("vapor", "Vapor appears", "Haze's smoke cloud appears where they aimed.", [
        (vapor_a, "One deep, soft puff"),
        (vapor_b, "A valve hisses first, then the puff"),
        (vapor_c, "Two round puffs, small and large"),
    ]),
    ("blackout", "Blackout rises", "The long void wall appears. Everyone on the map hears this one.", [
        (blackout_a, "Kettle whistle that sinks into a low tone"),
        (blackout_b, "Short whistle, a machine running down, silence, then one low hit"),
        (blackout_c, "Two whistles that rub against each other and sink. The most ominous"),
    ]),
]


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Overclocked: trial sounds</title>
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
<h1>Trial sounds</h1>
<p>Three versions of four sounds. Headphones work best, because small speakers can't play the low tones of Vapor and Blackout well. The versions of one sound are equally loud. How loud each one is in the game comes later.</p>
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
            start = np.argmax(np.abs(x) > 0.1 * np.max(np.abs(x))) / SR
            over = np.nonzero(np.abs(x) > 0.03 * np.max(np.abs(x)))[0][-1] / SR
            print(f"{path.name}: {len(x) / SR:.2f} s, peak {np.max(np.abs(x)):.2f}, loudness {loudness(x):.1f} dB, "
                  f"below 200 Hz {low:.0%}, starts at {start * 1000:.0f} ms, over after {over:.2f} s")
            data = base64.b64encode(path.read_bytes()).decode()
            rows.append(f'<div class="version"><div><b>{letter.upper()}</b>{html.escape(text)}</div>'
                        f'<audio controls preload="auto" aria-label="{html.escape(title)} {letter.upper()}" src="data:audio/wav;base64,{data}"></audio></div>')
        sections.append(f"<h2>{html.escape(title)}</h2>\n<p>{html.escape(about)}</p>\n" + "\n".join(rows))
        if pictures:
            picture(pictures / f"{key}.png", sounds)
    (OUT / "listen.html").write_text(PAGE % "\n".join(sections), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
