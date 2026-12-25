"""Calculates three trial versions of the two orb sounds and writes them as WAV files. No recordings are used.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/trial_orbs.py -- <picture folder>

Writes Audio/trial_orbs/*.wav and Audio/trial_orbs/listen.html. With a picture folder, it also draws the sounds there
(time from left to right, low tones at the bottom), for checking.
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

OUT = Path(__file__).resolve().parent / "trial_orbs"
# As long as capturing an orb takes in the game.
CAPTURE = 3.0
# Slowly louder. It stops a moment before the tone that follows.
RISE = [(0, 0), (0.12, 0.35), (2.7, 1), (2.96, 1), (3.0, 0)]


def note(pitch, seconds, half, harmonics=(1, 0.45, 0.25, 0.12, 0.06)):
    return tone(np.full(int(seconds * SR), float(pitch)), harmonics) * decay(seconds, half, 0.004)


# --- A: a processor that speeds up ----------------------------------------------------

def capture_a():
    d = CAPTURE
    pitch = curve([(0, 110), (d, 330)], d)
    hum = filtered(tone(pitch, (1, 0.6, 0.45, 0.3, 0.25, 0.18, 0.12)), curve([(0, 500), (d, 2600)], d))
    # A soft flutter that gets faster, like a fan.
    speed = curve([(0, 7), (d, 26)], d)
    flutter = 0.75 + 0.25 * np.sin(2 * np.pi * np.cumsum(speed) / SR)
    whine = tone(pitch * 6, (1, 0.2)) * line([(0, 0), (1, 0.03), (d, 0.12)], d)
    return (hum * flutter + whine) * line(RISE, d)


def taken_a():
    d = 0.8
    return room(mix(d, (note(659.26, 0.4, 0.06), 0.7, 0), (note(1318.5, 0.7, 0.1), 0.9, 0.09)), 0.1, 0.2)


# --- B: a glass tone that swells ----------------------------------------------------

def capture_b():
    d = CAPTURE
    t = clock(d)
    # Three tones of one chord come in one after the other, each a little out of tune with itself.
    out = np.zeros(len(t))
    for pitch, start in ((329.63, 0), (493.88, 0.9), (659.26, 1.8)):
        swell = line([(0, 0), (start, 0), (start + 0.6, 1), (d, 1)] if start else [(0, 1), (d, 1)], d)
        pair = np.sin(2 * np.pi * pitch * t) + np.sin(2 * np.pi * pitch * 1.004 * t) + 0.25 * np.sin(2 * np.pi * pitch * 3 * t)
        out += pair * swell
    return out * line(RISE, d)


def taken_b():
    d = 1.1
    glass = lambda f: ring(1.0, [(f, 1, 0.16), (f * 2.76, 0.35, 0.06), (f * 5.4, 0.15, 0.025)])
    return room(mix(d, (glass(987.77), 0.6, 0), (glass(1318.5), 0.8, 0.07)), 0.14, 0.25)


# --- C: loading, tick by tick ----------------------------------------------------

def capture_c():
    d = CAPTURE
    # Soft ticks that follow each other faster and climb, above a low hum.
    layers = [(tone(np.full(int(d * SR), 110.0), (1, 0.7, 0.5, 0.3, 0.2)) * line([(0, 0), (0.1, 1), (2.96, 1), (d, 0)], d), 0.16, 0)]
    at = 0.0
    while at < d - 0.08:
        part = at / d
        layers.append((note(392 * 2 ** (part * 1.25), 0.12, 0.018, (1, 0.5, 0.35, 0.2)), 0.5 + 0.5 * part, at))
        at += 0.24 - 0.15 * part
    return mix(d, *layers)


def taken_c():
    d = 0.7
    blip = lambda f: note(f, 0.3, 0.035, (1, 0.5, 0.35, 0.2))
    return room(mix(d, (blip(932.33), 0.8, 0), (blip(1174.7), 0.8, 0.07), (note(1396.9, 0.5, 0.08, (1, 0.5, 0.35, 0.2)), 1, 0.14)), 0.08, 0.2)


VERSIONS = [
    ("Processor", "A low hum that speeds up like a fan, then two clear notes", capture_a, taken_a),
    ("Glass", "A soft chord that swells, then two glass tones", capture_b, taken_b),
    ("Loading", "Small ticks that climb and follow each other faster, then three quick notes", capture_c, taken_c),
]

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Overclocked: trial orb sounds</title>
<style>
body { font: 16px/1.5 system-ui, sans-serif; background: #262B40; color: #F5EDDC; max-width: 720px; margin: 0 auto; padding: 24px 16px 48px; }
h1 { font-size: 26px; margin: 0 0 8px; }
p { margin: 4px 0 12px; color: #C3C9CF; }
.version { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 16px; padding: 10px 0; border-top: 1px solid #4A5068; }
.version div { flex: 1 1 260px; }
.version span { display: block; color: #C3C9CF; font-size: 14px; }
b { display: inline-block; width: 24px; color: #78FFAA; }
audio { flex: 1 1 280px; max-width: 340px; height: 40px; }
</style></head><body>
<h1>Trial: capturing an orb</h1>
<p>Three versions, equally loud. Each one is what you hear while you hold E for 3 seconds, and then the sound of getting the point. Headphones work best.</p>
%s
</body></html>
"""


def main():
    pictures = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else None
    OUT.mkdir(parents=True, exist_ok=True)
    made = [(finish_capture(capture()), finish(taken())) for _, _, capture, taken in VERSIONS]
    # Every version as loud as the quietest one. The hum is softer than the tone at the end.
    hum = min(loudness(x) for x, _ in made)
    end = min(min(loudness(x) for _, x in made), hum + 5)
    rows = []
    for letter, (capture, taken), (title, text, _, _) in zip("abc", made, VERSIONS):
        capture = capture * 10 ** ((end - 5 - loudness(capture)) / 20)
        taken = taken * 10 ** ((end - loudness(taken)) / 20)
        both = np.concatenate([capture, taken])
        for name, x in (("capture", capture), ("taken", taken), ("both", both)):
            path = OUT / f"{name}_{letter}.wav"
            to_wav(path, x)
            spectrum = np.abs(np.fft.rfft(x)) ** 2
            low = spectrum[np.fft.rfftfreq(len(x), 1 / SR) < 200].sum() / spectrum.sum()
            print(f"{path.name}: {len(x) / SR:.2f} s, peak {np.max(np.abs(x)):.2f}, loudness {loudness(x):.1f} dB, below 200 Hz {low:.0%}")
        data = base64.b64encode((OUT / f"both_{letter}.wav").read_bytes()).decode()
        rows.append(f'<div class="version"><div><b>{letter.upper()}</b>{html.escape(title)}<span>{html.escape(text)}</span></div>'
                    f'<audio controls preload="auto" aria-label="{html.escape(title)}" src="data:audio/wav;base64,{data}"></audio></div>')
        made[ord(letter) - ord("a")] = both
    if pictures:
        picture(pictures / "orbs.png", made)
    (OUT / "listen.html").write_text(PAGE % "\n".join(rows), encoding="utf-8", newline="\n")


def finish_capture(x):
    """Like finish, but without the long fade: this sound must still rise at its end."""
    x = filtered(x - np.mean(x), 30, 0.7, "high")
    edge = int(0.02 * SR)
    x[-edge:] *= np.linspace(1, 0, edge)
    return x / np.max(np.abs(x)) * 0.89


if __name__ == "__main__":
    main()
