"""Calculates the sounds of the abilities and orbs and writes them as WAV files. No recordings are used.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/make_sounds.py -- <picture folder>

Writes Audio/sounds/*.wav and Audio/sounds/listen.html. With a picture folder, it also draws the sounds there
(time from left to right, low tones at the bottom), for checking.
The same script always gives the same files. The files are as loud as they can be: the game sets the volume.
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
from trial import air, blackout_a, crack, dash_a, deep, puff, strobe_c, vapor_a  # noqa: E402
from trial_orbs import capture_a, taken_a  # noqa: E402

OUT = Path(__file__).resolve().parent / "sounds"


def looped(seconds, seed, shape, overlap=0.5):
    """Noise that repeats without a seam: its end flows into its start. shape: filters the noise."""
    x = shape(noise(seconds + overlap * 2, seed))[int(overlap * SR) :]
    size, part = int(seconds * SR), int(overlap * SR)
    fade = np.linspace(0, np.pi / 2, part)
    out = x[:size].copy()
    out[:part] = x[:part] * np.sin(fade) + x[size : size + part] * np.cos(fade)
    return out


# --- Surge ----------------------------------------------------------------------------

def strobe_throw():
    d = 0.3
    ring_out = [(3150, 1, 0.012), (4870, 0.8, 0.01), (6900, 0.5, 0.007)]
    return mix(d,
        (ring(0.1, ring_out), 0.5, 0),
        (ring(0.12, [(f * 0.86, v, h * 1.6) for f, v, h in ring_out]), 0.9, 0.045),
        (air(0.24, [(0, 900), (0.08, 2200), (0.24, 800)], [(0, 0), (0.07, 1), (0.24, 0)], 40), 0.5, 0.05),
    )


def strobe_bounce(size, seed):
    d = 0.4
    can = [(1310, 1, 0.035), (2270, 0.8, 0.03), (3540, 0.6, 0.022), (5160, 0.4, 0.015), (6830, 0.25, 0.01)]
    strengths = np.random.default_rng(seed).uniform(0.5, 1.2, len(can))
    modes = [(f * size, v * s, h) for (f, v, h), s in zip(can, strengths)]
    return mix(d,
        (filtered(noise(0.1, seed), 900) * decay(0.1, 0.008, 0.0005), 2.2, 0),
        (ring(d, modes, bend=0.02), 0.5, 0),
        # The lever rattles after the hit.
        (ring(0.1, [(4300 * size, 1, 0.008), (6100 * size, 0.7, 0.006)]), 0.16, 0.055),
    )


def blinded():
    d = 2.2
    # Two tones so close together that they slowly beat. It fades in the same 0.8 seconds as the white screen.
    t = clock(d)
    return (np.sin(2 * np.pi * 3960 * t) + 0.8 * np.sin(2 * np.pi * 3963.1 * t)) * line([(0, 0), (0.04, 1), (1.4, 0.8), (d, 0)], d)


MOTOR = (1, 0.8, 0.9, 0.55, 0.65, 0.4, 0.42, 0.28, 0.24, 0.18, 0.15, 0.12)


def motor(pitch, brightness):
    """An electric motor: a rough low tone, and a whine nine times as high."""
    body = filtered(tone(pitch, MOTOR), brightness)
    return np.tanh(body * 0.6) + 0.12 * tone(pitch * 9, (1, 0.3))


def redline_start():
    d = 1.5
    sparks = crackle(0.4, line([(0, 3000), (0.05, 900), (0.13, 200), (0.14, 3500), (0.2, 900), (0.33, 0), (0.4, 0)], 0.4), 41, 3800)
    pitch = curve([(0, 38), (0.25, 60), (0.75, 165), (0.95, 175), (1.25, 110), (d, 110)], d)
    rev = motor(pitch, curve([(0, 500), (0.75, 4200), (1.0, 3500), (d, 900)], d))
    return soften(mix(d,
        (crack(42, 0.006), 0.9, 0),
        (crack(43, 0.006), 1.1, 0.14),
        (sparks, 1.1, 0),
        (rev * line([(0, 0), (0.16, 0), (0.35, 0.5), (0.8, 1), (1.1, 0.7), (d, 0)], d), 0.75, 0),
    ), 1.4)


def redline_loop():
    d = 2.0
    # Whole numbers of waves in two seconds, so the end fits the start.
    t = clock(d)
    # The filter needs a moment to settle, so take the second round.
    twice = filtered(np.tile(tone(np.full(len(t), 110.0), MOTOR), 2), 1100)[len(t) :]
    hum = (np.tanh(twice * 0.6) + 0.12 * np.sin(2 * np.pi * 990 * t)) * (0.8 + 0.2 * np.sin(2 * np.pi * 14 * t))
    fizz = looped(d, 44, lambda x: filtered(x, 5200, 1.2, "band"))
    return hum * 0.7 + fizz * 0.3


def redline_longer():
    d = 0.7
    pitch = curve([(0, 115), (0.2, 205), (0.3, 210), (0.6, 110), (d, 110)], d)
    rev = motor(pitch, curve([(0, 1200), (0.22, 4800), (d, 1000)], d)) * line([(0, 0), (0.05, 0.6), (0.24, 1), (0.6, 0.1), (d, 0)], d)
    return soften(mix(d, (crackle(0.12, line([(0, 2500), (0.1, 0), (0.12, 0)], 0.12), 45, 4200), 0.7, 0), (rev, 0.7, 0)), 1.3)


def redline_end():
    d = 1.3
    pitch = curve([(0, 112), (0.15, 105), (1.0, 32), (d, 28)], d)
    down = motor(pitch, curve([(0, 1500), (1.0, 220), (d, 150)], d)) * line([(0, 0), (0.03, 0.9), (0.6, 0.7), (1.05, 0), (d, 0)], d)
    return soften(mix(d, (down, 0.8, 0), (ring(0.1, [(1850, 1, 0.008), (2960, 0.6, 0.006)]), 0.22, 1.0)), 1.3)


# --- Haze ------------------------------------------------------------------------------

def vapor_inside():
    d = 4.0
    t = clock(d)
    soft = looped(d, 50, lambda x: filtered(filtered(x, 1500), 260, 0.7, "high"), 0.8)
    thin = looped(d, 51, lambda x: filtered(x, 3600, 0.8, "band"), 0.8)
    return soft * (1 + 0.25 * np.sin(2 * np.pi * t / d)) + thin * 0.3 * (1 + 0.5 * np.sin(4 * np.pi * t / d + 1))


def vapor_end():
    d = 1.1
    sigh = filtered(noise(d, 52), curve([(0, 700), (0.2, 1500), (d, 380)], d), 0.8, "band")
    return sigh * line([(0, 0), (0.18, 1), (0.4, 0.6), (0.85, 0.08), (d, 0)], d)


def ice_crack(seed, pitch=1.0):
    """One crack in ice: a click that chirps downwards, as thin ice does."""
    d = 0.16
    chirp = tone(curve([(0, 5200 * pitch), (0.012, 2300 * pitch), (0.05, 1100 * pitch), (d, 800 * pitch)], d), (1, 0.4)) * decay(d, 0.014, 0.0003)
    return chirp * 0.7 + filtered(noise(d, seed) * decay(d, 0.004, 0.0002), 1800, 0.7, "high") * 1.4


def coolant_start():
    d = 1.1
    rng = np.random.default_rng(53)
    spray = filtered(noise(d, 54), curve([(0, 5200), (0.45, 3000), (d, 2200)], d), 0.7, "band") * line([(0, 0), (0.03, 1), (0.25, 0.7), (0.5, 0.12), (0.7, 0), (d, 0)], d)
    # More and more cracks while the ice spreads. The last and largest is the moment the slowing starts.
    layers = [(spray, 1.1, 0)]
    for start in np.sort(0.5 * rng.random(26) ** 0.6):
        layers.append((ice_crack(int(rng.integers(1 << 30)), rng.uniform(0.8, 1.7)), rng.uniform(0.12, 0.4), start))
    layers.append((ice_crack(55, 0.62), 1.1, 0.5))
    layers.append((crackle(0.5, line([(0, 500), (0.35, 0), (0.5, 0)], 0.5), 56, 5200, 3), 0.5, 0.5))
    return soften(mix(d, *layers), 1.3)


def creak(seconds, slow, fast, seed):
    """Ice under tension: it sticks and slips, faster and faster."""
    rng = np.random.default_rng(seed)
    pulses = np.zeros(int(seconds * SR))
    at = 0.0
    while at < seconds:
        pulses[int(at * SR)] = rng.uniform(0.5, 1) * 20
        at += rng.uniform(0.8, 1.2) / (slow + (fast - slow) * at / seconds)
    body = filtered(pulses, 760, 6, "band") + 0.7 * filtered(pulses, 1480, 7, "band") + 0.4 * filtered(pulses, 2650, 6, "band")
    return body * line([(0, 0.2), (seconds * 0.6, 1), (seconds, 0)], seconds)


def coolant_lies():
    # As long as the field itself, so it plays once.
    d = 8.0
    return mix(d,
        (creak(0.32, 34, 85, 60), 1.0, 0.9),
        (ice_crack(61, 1.4), 0.25, 1.24),
        (creak(0.22, 55, 120, 62), 0.7, 2.9),
        (creak(0.42, 28, 70, 63), 1.0, 4.4),
        (ice_crack(64, 1.2), 0.3, 4.83),
        (creak(0.26, 45, 100, 65), 0.8, 6.3),
    )


def coolant_end():
    d = 0.8
    rng = np.random.default_rng(66)
    layers = [(ice_crack(67, 0.7), 0.9, 0), (ice_crack(68, 0.9), 0.7, 0.035), (ice_crack(69, 0.55), 1.0, 0.075)]
    for start in np.sort(rng.uniform(0.08, 0.42, 11)):
        f = rng.uniform(2600, 6800)
        layers.append((ring(0.25, [(f, 1, 0.018), (f * 1.52, 0.4, 0.012)]), rng.uniform(0.06, 0.2), start))
    return soften(mix(d, *layers), 1.3)


def blackout_hum():
    d = 4.0
    t = clock(d)
    # The low tone in which the wall rose, a little out of tune with itself.
    low = np.tanh(tone(np.full(len(t), 50.0), (0.7, 0.55, 0.5, 0.4, 0.35, 0.25, 0.2)) * 1.1 + 0.5 * tone(np.full(len(t), 75.25), (0.7, 0.5, 0.4, 0.3)))
    # Wind through an empty pipe. It is also what small speakers can play.
    empty = looped(d, 70, lambda x: filtered(x, 430, 2.5, "band"), 0.8)
    return low * 0.4 * (1 + 0.2 * np.sin(2 * np.pi * t / d)) + empty * 1.5 * (1 + 0.3 * np.sin(2 * np.pi * t / d + 2))


def blackout_end():
    d = 2.0
    pitch = curve([(0, 50), (0.3, 55), (1.2, 620), (1.3, 700), (d, 700)], d)
    volume = line([(0, 0), (0.15, 0.7), (0.7, 1), (1.22, 0.8), (1.3, 0), (d, 0)], d)
    steam = filtered(noise(d, 71), curve([(0, 300), (1.2, 2600), (d, 700)], d), 0.7, "band") * line([(0, 0), (0.8, 0.1), (1.25, 1), (1.5, 0.3), (1.8, 0), (d, 0)], d)
    return room(soften(mix(d,
        (deep(pitch) * volume * np.interp(pitch, [100, 600], [1, 0.45]), 0.7, 0),
        (steam, 0.45, 0),
    ), 1.4), 0.12, 0.25)


# --- the player themselves ----------------------------------------------------------------

def overclock_ready():
    d = 0.65
    note = lambda f, seconds: tone(np.full(int(seconds * SR), float(f)), (1, 0.45, 0.25, 0.12, 0.06)) * decay(seconds, 0.07, 0.004)
    return mix(d, (note(659.26, 0.3), 0.7, 0), (note(987.77, 0.5), 1, 0.12))


def cant_use():
    d = 0.16
    return mix(d,
        (tone(curve([(0, 210), (0.05, 130), (d, 110)], d)) * decay(d, 0.022, 0.002), 1, 0),
        (filtered(noise(d, 72), 1300) * decay(d, 0.007, 0.0005), 0.9, 0),
    )


# These still rise at their end, so only the last bit dies away.
RISING = {"orb_capture"}


# --- the set -------------------------------------------------------------------------------

# file name, title, what it is, how to make it, loudness in the game (dB, first guess), repeats
SOUNDS = [
    ("Surge", [
        ("dash", "Dash", "Chosen in the trial", dash_a, -17, False),
        ("strobe_throw", "Strobe is thrown", "The click of the pull ring", strobe_throw, -25, False),
        ("strobe_bounce_1", "Strobe bounces, 1 of 3", "A light metal tick", lambda: strobe_bounce(1.0, 46), -21, False),
        ("strobe_bounce_2", "Strobe bounces, 2 of 3", "The same, a little higher", lambda: strobe_bounce(1.09, 47), -21, False),
        ("strobe_bounce_3", "Strobe bounces, 3 of 3", "The same, a little lower", lambda: strobe_bounce(0.92, 48), -21, False),
        ("strobe", "Strobe goes off", "Chosen in the trial", strobe_c, -14, False),
        ("blinded", "Blinded", "A thin ringing that fades with the white screen. Only the blinded player hears it", blinded, -27, False),
        ("redline_start", "Redline starts", "Sparking cables, then a motor revving up", redline_start, -15, False),
        ("redline_loop", "Redline runs", "A quiet, fast hum around Surge", redline_loop, -28, True),
        ("redline_longer", "Redline gets longer", "The motor revs up once more", redline_longer, -21, False),
        ("redline_end", "Redline ends", "The motor winds down", redline_end, -21, False),
    ]),
    ("Haze", [
        ("vapor", "Vapor appears", "Chosen in the trial", vapor_a, -17, False),
        ("vapor_inside", "Inside Vapor", "A soft hiss", vapor_inside, -30, True),
        ("vapor_end", "Vapor disappears", "A short sigh of air", vapor_end, -24, False),
        ("coolant_start", "Coolant spreads", "A spray and crackling ice. The large crack is the moment the slowing starts", coolant_start, -17, False),
        ("coolant_lies", "Coolant lies there", "Now and then a soft creak, for the 8 seconds of the field", coolant_lies, -27, False),
        ("coolant_end", "Coolant ends", "The ice breaks", coolant_end, -22, False),
        ("blackout", "Blackout rises", "Chosen in the trial", blackout_a, -14, False),
        ("blackout_hum", "Blackout stands", "A low, empty hum along the wall", blackout_hum, -28, True),
        ("blackout_end", "Blackout ends", "The low tone rises back and stops", blackout_end, -18, False),
    ]),
    ("Orbs", [
        ("orb_capture", "Orb is captured", "Chosen in the trial. As long as holding E", capture_a, -23, False),
        ("orb_taken", "Orb gives its point", "Chosen in the trial", taken_a, -19, False),
    ]),
    ("You", [
        ("overclock_ready", "Overclock is ready", "Two short, rising notes", overclock_ready, -22, False),
        ("cant_use", "Ability can't be used", "A dull, soft tick", cant_use, -27, False),
    ]),
]

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Overclocked: ability sounds</title>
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
<h1>Ability sounds</h1>
<p>The full set for Surge, Haze and the orbs. Headphones work best. The differences in loudness are on purpose: this is how loud the sounds would be next to each other, heard from close by. Sounds that keep going are repeated a few times here.</p>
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
    sections = []
    for group, entries in SOUNDS:
        rows, made = [], []
        for name, title, text, make, level, repeats in entries:
            x = make()
            x = x / np.max(np.abs(x)) * 0.89 if repeats else finish(x, 1 / 150 if name in RISING else 1 / 8)
            to_wav(OUT / f"{name}.wav", x)
            volume = 10 ** ((level - loudness(x)) / 20)
            spectrum = np.abs(np.fft.rfft(x)) ** 2
            low = spectrum[np.fft.rfftfreq(len(x), 1 / SR) < 200].sum() / spectrum.sum()
            over = np.nonzero(np.abs(x) > 0.03 * np.max(np.abs(x)))[0][-1] / SR
            seam = ""
            if repeats:
                # The step from the end to the start must not be larger than the steps inside the sound.
                seam = f", seam {abs(x[0] - x[-1]) / np.max(np.abs(np.diff(x))):.2f} of the largest step"
            print(f"{name}.wav: {len(x) / SR:.2f} s, loudness {loudness(x):.1f} dB, volume in the game {volume:.2f}, "
                  f"below 200 Hz {low:.0%}, over after {over:.2f} s{seam}")
            if volume > 1.12:
                print(f"  WARNING: {name} would clip at that volume")
            heard = np.tile(x, 3) if repeats else x
            data = base64.b64encode(wav_bytes(heard * volume)).decode()
            rows.append(f'<div class="sound"><div>{html.escape(title)}<span>{html.escape(text)}</span></div>'
                        f'<audio controls preload="auto" aria-label="{html.escape(title)}" src="data:audio/wav;base64,{data}"></audio></div>')
            made.append(x)
        sections.append(f"<h2>{html.escape(group)}</h2>\n" + "\n".join(rows))
        if pictures:
            for number in range(0, len(made), 6):
                picture(pictures / f"set_{group}_{number // 6 + 1}.png", made[number : number + 6], each=True)
    (OUT / "listen.html").write_text(PAGE % "\n".join(sections), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
