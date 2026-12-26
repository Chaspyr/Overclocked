"""The trial for the bomb, the menus and the end of a round: three versions of four sounds. No recordings are used.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/trial_match.py -- <picture folder>

Writes Audio/trial_match/*.wav and Audio/trial_match/listen.html. With a picture folder, it also draws the sounds there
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
from trial_guns import band, clack, echo, push, thump  # noqa: E402

OUT = Path(__file__).resolve().parent / "trial_match"

# As in BombView: one blink per second, and two in the last ten seconds.
SLOW, FAST = 1.0, 0.5
SOFT = (1, 0.45, 0.25, 0.12, 0.06)
HOLLOW = (1, 0, 0.4, 0, 0.18, 0, 0.08)


def note(pitch, seconds, half, harmonics=SOFT, attack=0.004):
    return tone(np.full(int(seconds * SR), float(pitch)), harmonics) * decay(seconds, half, attack)


def level(x, goal=-20.0):
    """As loud to the ear as `goal`, so the parts of a mix can be compared."""
    return x * 10 ** ((goal - loudness(x)) / 20)


# --- the bomb: planted, and the beep ---------------------------------------------------------
# A beep has a sharp start, or nobody can hear where it comes from.

def beep_a():
    """An alarm clock: two quick, clear beeps."""
    blip = tone(np.full(int(0.05 * SR), 1975.5), HOLLOW) * line([(0, 0), (0.002, 1), (0.042, 1), (0.05, 0)], 0.05)
    return room(mix(0.3, (blip, 1, 0), (blip, 0.8, 0.085)), 0.04, 0.12)


def planted_a():
    d = 0.7
    keys = [(note(f, 0.12, 0.025, HOLLOW, 0.002), 0.8, at) for f, at in ((987.8, 0), (1318.5, 0.09), (1975.5, 0.18))]
    return room(mix(d, (clack(1.4, 60), 0.6, 0), *keys, (note(1975.5, 0.4, 0.07, HOLLOW, 0.002), 0.9, 0.27)), 0.06, 0.15)


def beep_b():
    """A processor: a round, low pulse with a small tick on top."""
    d = 0.4
    body = tone(curve([(0, 620), (0.03, 440), (d, 430)], d), (1, 0.6, 0.4, 0.25, 0.15, 0.1)) * decay(d, 0.05, 0.002)
    return room(mix(d, (body, 0.8, 0), (ring(0.05, [(2640, 1, 0.006), (4100, 0.6, 0.004)]), 0.5, 0)), 0.07, 0.15)


def planted_b():
    d = 1.0
    rise = tone(curve([(0, 110), (0.55, 440), (d, 440)], d), (1, 0.7, 0.5, 0.35, 0.25, 0.15))
    rise = filtered(rise, curve([(0, 500), (0.55, 3200), (d, 1200)], d)) * line([(0, 0), (0.05, 0.5), (0.5, 1), (0.6, 0.7), (d, 0)], d)
    return room(mix(d, (clack(1.6, 61), 0.8, 0), (rise, 0.6, 0.02), (clack(1.1, 62), 0.7, 0.55)), 0.08, 0.15)


def beep_c():
    """A kitchen timer: a dry tick and a small bell."""
    d = 0.5
    bell = ring(d, [(2489, 1, 0.07), (2489 * 2.76, 0.4, 0.03), (2489 * 5.4, 0.12, 0.012)])
    return room(mix(d, (clack(0.8, 63), 0.9, 0), (bell, 0.8, 0.004)), 0.05, 0.12)


def planted_c():
    d = 1.0
    # Wound up, click by click.
    layers = [(clack(1.0 - 0.04 * number, 64 + number), 0.4 + 0.08 * number, number * 0.055) for number in range(7)]
    bell = ring(0.6, [(1865, 1, 0.1), (1865 * 2.76, 0.4, 0.04), (1865 * 5.4, 0.15, 0.015)])
    return room(mix(d, *layers, (bell, 0.7, 0.4)), 0.06, 0.15)


def bomb(planted, beep):
    """Planting is done, four beeps of the first 35 seconds, and six of the last ten."""
    layers = [(level(planted, -18), 1, 0)]
    at = 1.3
    one = level(beep, -20)
    for number in range(10):
        layers.append((one, 1, at))
        at += SLOW if number < 4 else FAST
    return mix(at + 0.2, *layers)


# --- the bomb goes off -------------------------------------------------------------------------
# The ring on the screen reaches the edge of the blast after 0.4 seconds, so most of it happens before that.

def boom(seconds, seed, half, brightness):
    """A hard start, a deep push and the fire after it."""
    fire = filtered(noise(seconds, seed), curve([(0, brightness), (0.35, 900), (seconds, 180)], seconds), 0.6)
    return mix(seconds,
        (band(0.2, seed + 1, 1800, 0.012, 0.5), 0.6, 0),
        (thump(0.9, 130, 42, 0.17, 0.002, 0.08), 1.1, 0),
        (push(0.9, seed + 2, 220, 0.12), 0.7, 0),
        (fire * decay(seconds, half, 0.004), 3.2, 0),
    )


def rubble(seconds, seed):
    """Small pieces that come down after it."""
    density = line([(0, 0), (0.35, 0), (0.6, 70), (1.4, 30), (seconds, 0)], seconds)
    return crackle(seconds, density, seed, 1500, 2.0) + 0.6 * crackle(seconds, density * 0.6, seed + 1, 3200, 2.0)


def blast_a():
    """A real explosion: one heavy bang that rolls through the streets, and pieces coming down."""
    d = 3.2
    return soften(mix(d,
        (boom(2.4, 70, 0.2, 5000), 1, 0),
        (echo(3.0, 73, 1400, 200, 0.45), 0.45, 0.09),
        (rubble(d, 74), 2.2, 0),
    ), 2.2)


def blast_b():
    """An overload: the power is sucked in first, then a short, tight bang with a falling tone."""
    d = 3.0
    pull = tone(curve([(0, 140), (0.22, 1300), (0.25, 1300)], 0.25), (1, 0.5, 0.3, 0.2)) * line([(0, 0), (0.2, 1), (0.25, 0)], 0.25)
    breath = filtered(noise(0.25, 75), curve([(0, 600), (0.25, 5000)], 0.25), 0.8, "band") * line([(0, 0), (0.22, 1), (0.25, 0)], 0.25)
    down = np.tanh(tone(curve([(0, 420), (0.5, 90), (1.8, 38), (2.6, 34)], 2.6), (1, 0.6, 0.4, 0.3, 0.2)) * 1.2)
    return soften(mix(d,
        (pull, 0.25, 0),
        (breath, 0.9, 0),
        (boom(1.8, 76, 0.13, 4200), 1, 0.25),
        (down * line([(0, 0), (0.02, 1), (0.8, 0.6), (2.2, 0), (2.6, 0)], 2.6), 0.4, 0.27),
    ), 2.0)


def blast_c():
    """A short circuit: a crack, a deep thud, and sparks that keep jumping."""
    d = 3.0
    sparks = crackle(d, line([(0, 4000), (0.15, 1200), (0.3, 300), (0.45, 1800), (0.6, 250), (0.95, 900), (1.1, 120), (2.2, 0), (d, 0)], d), 79, 3600)
    t = clock(1.6)
    arc = filtered(noise(1.6, 80), 1500, 0.7, "band") * np.abs(np.sin(2 * np.pi * 50 * t)) ** 4 * decay(1.6, 0.22, 0.004)
    return soften(mix(d,
        (band(0.2, 81, 2600, 0.01, 0.5), 1.3, 0),
        (boom(1.8, 82, 0.11, 3000), 0.85, 0.01),
        (arc, 2.4, 0.02),
        (sparks, 0.7, 0.03),
    ), 2.0)


# --- menus ---------------------------------------------------------------------------------------
# Heard very often, so short and soft. In order: open, choose, buy, refund, close.

def key(size, seed):
    """A key of a keyboard: it lands, and comes back up."""
    return mix(0.16, (clack(size, seed, 0.6), 0.6, 0), (thump(0.05, 260 / size, 180 / size, 0.008), 0.3, 0), (clack(size * 0.8, seed + 1, 0.5), 0.25, 0.055))


def menu_a():
    """A good keyboard."""
    return [
        mix(0.25, (key(1.5, 90), 1, 0)),
        mix(0.2, (key(1.0, 92), 0.7, 0)),
        mix(0.45, (key(1.2, 94), 0.8, 0), (note(1046.5, 0.3, 0.05), 0.16, 0.07)),
        mix(0.45, (key(1.2, 96), 0.8, 0), (note(698.5, 0.3, 0.05), 0.16, 0.07)),
        mix(0.25, (key(1.8, 98), 0.8, 0)),
    ]


def menu_b():
    """Soft, short tones."""
    def soft(*notes):
        return room(mix(0.45, *[(note(f, 0.3, 0.035, (1, 0.25, 0.08), 0.005), 1, at) for f, at in notes]), 0.05, 0.12)
    return [
        soft((523.3, 0), (784, 0.05)),
        soft((659.3, 0)),
        soft((784, 0), (1046.5, 0.07)),
        soft((784, 0), (587.3, 0.07)),
        soft((784, 0), (523.3, 0.05)),
    ]


def menu_c():
    """Switches and relays of a large machine."""
    relay = lambda size, seed: mix(0.2, (clack(size, seed), 0.7, 0), (clack(size * 1.3, seed + 1), 0.8, 0.022), (thump(0.08, 190 / size, 110 / size, 0.014), 0.5, 0.022))
    # The hum of the power that comes on.
    hum = lambda start, end: tone(curve([(0, start), (0.12, end), (0.3, end)], 0.3), (1, 0.6, 0.4, 0.2)) * decay(0.3, 0.05, 0.02)
    return [
        mix(0.4, (relay(1.3, 100), 0.9, 0), (hum(110, 220), 0.18, 0.02)),
        mix(0.2, (relay(0.8, 102), 0.6, 0)),
        mix(0.4, (relay(1.0, 104), 0.9, 0), (relay(0.8, 106), 0.7, 0.09)),
        mix(0.4, (relay(0.8, 108), 0.7, 0), (relay(1.1, 110), 0.8, 0.09)),
        mix(0.4, (relay(1.5, 112), 0.9, 0), (hum(220, 90), 0.18, 0.02)),
    ]


def menu(parts):
    """Open, choose three times, buy, refund, close, with the pauses of someone in a hurry."""
    opened, choose, buy, refund, closed = parts
    gain = level(buy, -22) @ buy / (buy @ buy)
    layers, at = [], 0.05
    for part, wait in ((opened, 0.7), (choose, 0.3), (choose, 0.3), (choose, 0.55), (buy, 0.9), (refund, 0.9), (closed, 0.5)):
        layers.append((part, gain, at))
        at += wait
    return mix(at, *layers)


# --- the end of a round ----------------------------------------------------------------------------
# Won goes up and stays open, lost goes down and closes. Both teams hear the end at the same moment.

def chord(pitches, seconds, half, harmonics=SOFT, attack=0.006):
    return sum(note(f, seconds, half, harmonics, attack) for f in pitches) / len(pitches)


def round_a():
    """The two notes of the orb, made into a small melody."""
    won = mix(1.9, *[(note(f, 1.2, half), v, at) for f, half, v, at in
        ((659.3, 0.08, 0.7, 0), (987.8, 0.08, 0.8, 0.13), (1318.5, 0.22, 1, 0.26), (1661.2, 0.22, 0.5, 0.26))],
        (note(329.6, 1.2, 0.2), 0.6, 0.26))
    lost = mix(1.9, *[(note(f, 1.2, half), v, at) for f, half, v, at in
        ((659.3, 0.1, 0.8, 0), (523.3, 0.1, 0.8, 0.18), (440, 0.26, 1, 0.36))],
        (note(220, 1.3, 0.24), 0.7, 0.36))
    return room(won, 0.16, 0.3), room(lost, 0.16, 0.3)


def round_b():
    """The power goes on, or off."""
    d = 1.9
    motor = (1, 0.8, 0.9, 0.55, 0.65, 0.4, 0.42, 0.28, 0.24, 0.18)
    up = tone(curve([(0, 82.4), (0.6, 329.6), (d, 329.6)], d), motor)
    up = filtered(up, curve([(0, 300), (0.6, 4200), (d, 900)], d)) * line([(0, 0), (0.05, 0.4), (0.6, 1), (1.0, 0.45), (d, 0)], d)
    down = tone(curve([(0, 246.9), (0.25, 233), (1.4, 48), (d, 41)], d), motor)
    down = filtered(down, curve([(0, 3200), (1.3, 260), (d, 150)], d)) * line([(0, 0), (0.03, 1), (0.8, 0.8), (1.6, 0.1), (d, 0)], d)
    won = mix(d, (up, 0.35, 0), (chord((659.3, 830.6, 987.8), 1.2, 0.2), 0.9, 0.58), (clack(1.2, 120), 0.4, 0.56))
    lost = mix(d, (clack(1.8, 122), 0.8, 0), (down, 0.45, 0.01))
    return room(won, 0.14, 0.25), room(lost, 0.14, 0.25)


def round_c():
    """A short fanfare with a drum, like the end of an arcade game."""
    brass = (1, 0.8, 0.65, 0.45, 0.32, 0.2, 0.12)

    def stab(pitches, half):
        # Brass opens up a moment after it starts.
        x = chord(pitches, 1.3, half, brass, 0.02)
        return filtered(x, curve([(0, 900), (0.07, 3600), (1.3, 700)], 1.3))
    drum = thump(0.3, 170, 70, 0.05)
    won = mix(1.9, (stab((392, 493.9, 587.3), 0.07), 0.8, 0), (stab((392, 493.9, 587.3), 0.07), 0.8, 0.17), (stab((523.3, 659.3, 784), 0.24), 1.1, 0.34),
        (drum, 0.6, 0), (drum, 0.6, 0.17), (drum, 0.9, 0.34))
    lost = mix(1.9, (stab((392, 466.2, 587.3), 0.1), 0.9, 0), (stab((311.1, 392, 466.2), 0.26), 1, 0.3),
        (drum, 0.6, 0), (drum, 0.9, 0.3))
    return room(won, 0.16, 0.25), room(lost, 0.16, 0.25)


def ending(pair):
    won, lost = pair
    return np.concatenate([level(finish(won)), np.zeros(int(0.6 * SR)), level(finish(lost))])


SOUNDS = [
    ("beep", "The bomb is planted and beeps", "The end of planting, four slow beeps, and six fast ones as in the last ten seconds", [
        ("Alarm clock", "Two quick, clear beeps", lambda: bomb(planted_a(), beep_a())),
        ("Processor", "A round, low pulse with a small tick", lambda: bomb(planted_b(), beep_b())),
        ("Kitchen timer", "Wound up with clicks, then a dry tick and a small bell", lambda: bomb(planted_c(), beep_c())),
    ]),
    ("blast", "The bomb goes off", "What everyone on the map hears", [
        ("Explosion", "One heavy bang that rolls through the streets, with pieces coming down", blast_a),
        ("Overload", "The power is sucked in first, then a tight bang and a falling tone", blast_b),
        ("Short circuit", "A crack and a deep thud, with sparks that keep jumping", blast_c),
    ]),
    ("menu", "Menus", "Open, choose three times, buy, refund, close", [
        ("Keyboard", "Keys of a good keyboard, with a soft note when you buy", lambda: menu(menu_a())),
        ("Soft tones", "Short, round notes that go up or down", lambda: menu(menu_b())),
        ("Switches", "Switches and relays of a large machine", lambda: menu(menu_c())),
    ]),
    ("round", "The end of a round", "First won, then lost", [
        ("Melody", "The clear notes of the orb: three that go up, or three that go down", lambda: ending(round_a())),
        ("Power", "The power comes on with a chord, or it goes out", lambda: ending(round_b())),
        ("Arcade", "A short fanfare with a drum", lambda: ending(round_c())),
    ]),
]

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Overclocked: trial sounds for the bomb, menus and rounds</title>
<style>
body { font: 16px/1.5 system-ui, sans-serif; background: #262B40; color: #F5EDDC; max-width: 720px; margin: 0 auto; padding: 24px 16px 48px; }
h1 { font-size: 26px; margin: 0 0 8px; }
h2 { font-size: 20px; margin: 32px 0 0; color: #FFC21F; }
p { margin: 4px 0 12px; color: #C3C9CF; }
.version { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 16px; padding: 10px 0; border-top: 1px solid #4A5068; }
.version div { flex: 1 1 260px; }
.version span { display: block; color: #C3C9CF; font-size: 14px; }
b { display: inline-block; width: 24px; color: #78FFAA; }
audio { flex: 1 1 280px; max-width: 340px; height: 40px; }
</style></head><body>
<h1>Trial: the bomb, menus and rounds</h1>
<p>Four sounds in three versions. The versions of one sound are equally loud. Choose one letter for each sound. Headphones work best.</p>
%s
</body></html>
"""


def main():
    pictures = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else None
    OUT.mkdir(parents=True, exist_ok=True)
    sections = []
    for name, title, text, versions in SOUNDS:
        made = [finish(make(), 1 / 8 if name == "blast" else 1 / 60) for _, _, make in versions]
        # Every version as loud as the quietest one.
        goal = min(loudness(x) for x in made)
        rows = []
        for letter, x, (label, description, _) in zip("abc", made, versions):
            x = level(x, goal)
            path = OUT / f"{name}_{letter}.wav"
            to_wav(path, x)
            spectrum = np.abs(np.fft.rfft(x)) ** 2
            pitches = np.fft.rfftfreq(len(x), 1 / SR)
            share = lambda low, high: spectrum[(pitches >= low) & (pitches < high)].sum() / spectrum.sum()
            print(f"{path.name}: {len(x) / SR:.2f} s, peak {np.max(np.abs(x)):.2f}, loudness {loudness(x):.1f} dB, "
                  f"below 200 Hz {share(0, 200):.0%}, 200-2000 {share(200, 2000):.0%}, above {share(2000, SR):.0%}, "
                  f"last sample {abs(x[-1]):.4f}")
            data = base64.b64encode(path.read_bytes()).decode()
            rows.append(f'<div class="version"><div><b>{letter.upper()}</b>{html.escape(label)}<span>{html.escape(description)}</span></div>'
                        f'<audio controls preload="auto" aria-label="{html.escape(title)} {letter.upper()}" src="data:audio/wav;base64,{data}"></audio></div>')
        sections.append(f"<h2>{html.escape(title)}</h2>\n<p>{html.escape(text)}.</p>\n" + "\n".join(rows))
        if pictures:
            picture(pictures / f"match_{name}.png", made)
    (OUT / "listen.html").write_text(PAGE % "\n".join(sections), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
