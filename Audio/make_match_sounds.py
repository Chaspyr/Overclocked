"""Calculates the sounds of the bomb, the rounds and the menus and writes them as WAV files. No recordings are used.
The project owner chose Alarm clock, Explosion, Soft tones and Arcade in the trial (trial_match.py) on 2026-12-25.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/make_match_sounds.py -- <picture folder>

Writes 18 files in Audio/sounds/ and Audio/sounds/listen_match.html. With a picture folder, it also draws the sounds
there (time from left to right, low tones at the bottom), for checking.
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
from trial_guns import band, clack, thump  # noqa: E402
from trial_match import FAST, HOLLOW, SLOW, beep_a, blast_a, chord, menu_b, note, planted_a, round_c  # noqa: E402

OUT = Path(__file__).resolve().parent / "sounds"

# As long as in MatchConfig, because whoever hears it halfway should hear how far it is.
PLANT, DEFUSE = 4.0, 7.0
# Defusing is saved here, and continues here after a break.
SAVED = DEFUSE / 2


# --- the bomb ------------------------------------------------------------------------------------

def press(pitch, seed):
    """A key of the bomb: a small click and a short beep."""
    return mix(0.16, (clack(0.9, seed, 0.6), 0.45, 0), (note(pitch, 0.14, 0.022, HOLLOW, 0.002), 0.5, 0.012))


def bomb_planting():
    """Someone types a code: slowly at first, then faster and higher."""
    layers = [(clack(1.7, 200), 0.8, 0.02), (thump(0.1, 160, 90, 0.015), 0.5, 0.02)]
    at, number = 0.35, 0
    while at < PLANT - 0.2:
        part = at / PLANT
        # Three notes that climb during the four seconds.
        pitch = (784, 987.8, 880)[number % 3] * 2 ** (part * 0.7)
        layers.append((press(pitch, 201 + number), 0.7 + 0.3 * part, at))
        at += 0.42 - 0.24 * part
        number += 1
    return mix(PLANT, *layers)


def snip(seed):
    """A wire is cut."""
    return mix(0.2, (clack(0.7, seed, 1.2), 1, 0), (band(0.05, seed + 1, 5200, 0.006), 0.7, 0.004), (clack(1.1, seed + 2, 0.7), 0.6, 0.05))


def bomb_defusing():
    """Screws are turned with small ratchet clicks, and a wire is cut at the saved half and at the end."""
    rng = np.random.default_rng(230)
    layers = [(clack(1.5, 231), 0.8, 0.02)]
    for start, end in ((0.35, SAVED - 0.35), (SAVED + 0.35, DEFUSE - 0.35)):
        at, number = start, 0
        while at < end:
            # Six quick clicks per turn of the hand, then a short pause.
            layers.append((clack(0.62 + 0.03 * (number % 6), 232 + number), 0.34 * rng.uniform(0.8, 1.1), at))
            number += 1
            at += 0.06 if number % 6 else 0.3 - 0.12 * at / DEFUSE
    layers += [(snip(290), 1, SAVED - 0.02), (note(880, 0.3, 0.05, HOLLOW, 0.002), 0.35, SAVED + 0.03), (snip(295), 1, DEFUSE - 0.2)]
    # The electronics of the bomb hum softly, and lower after the first wire.
    t = clock(DEFUSE)
    pitch = np.where(t < SAVED, 220.0, 165.0)
    hum = tone(pitch, (1, 0.5, 0.3, 0.2)) * line([(0, 0), (0.2, 1), (DEFUSE - 0.25, 1), (DEFUSE - 0.1, 0), (DEFUSE, 0)], DEFUSE)
    return mix(DEFUSE, *layers, (hum, 0.05, 0))


def bomb_defused():
    """The notes of planting, but downwards, and the power goes out."""
    d = 1.1
    keys = [(note(f, 0.16, 0.035, HOLLOW, 0.002), 0.8, at) for f, at in ((1975.5, 0), (1318.5, 0.1), (987.8, 0.2))]
    down = tone(curve([(0, 494), (0.6, 62), (0.8, 55)], 0.8), (1, 0.6, 0.4, 0.25)) * line([(0, 0), (0.02, 1), (0.6, 0.3), (0.8, 0)], 0.8)
    return room(mix(d, *keys, (down, 0.45, 0.28), (clack(1.5, 300), 0.6, 0.28)), 0.07, 0.15)


def bomb_pickup():
    d = 0.4
    return room(mix(d, (clack(1.3, 305), 0.8, 0), (clack(1.0, 306), 0.5, 0.07), (note(1318.5, 0.2, 0.03, HOLLOW, 0.002), 0.5, 0.09)), 0.05, 0.12)


# --- rounds ------------------------------------------------------------------------------------------

BRASS = (1, 0.8, 0.65, 0.45, 0.32, 0.2, 0.12)


def stab(pitches, half, seconds=1.3):
    """The brass of the trial. It opens up a moment after it starts."""
    return filtered(chord(pitches, seconds, half, BRASS, 0.02), curve([(0, 900), (0.07, 3600), (seconds, 700)], seconds))


def drum(size=1.0):
    return thump(0.3, 170 / size, 70 / size, 0.05 * size)


def countdown():
    """One tick for each of the last three seconds."""
    return room(mix(0.35, (stab((392,), 0.03, 0.3), 0.7, 0), (drum(0.8), 0.6, 0)), 0.05, 0.12)


def round_start():
    """The same note, an octave higher and longer, so it answers the three ticks."""
    return room(mix(1.1, (stab((392, 587.3, 784), 0.13, 1.0), 1, 0), (drum(), 0.9, 0)), 0.12, 0.22)


G, C, D, E_FLAT = (392, 493.9, 587.3), (523.3, 659.3, 784), (587.3, 740, 880), (311.1, 392, 466.2)
G_HIGH, G_MINOR, C_MINOR = (784, 987.8, 1174.7), (392, 466.2, 587.3), (261.6, 311.1, 392)


def match_won():
    """The fanfare of a round, and then it climbs on to a long last chord."""
    steps = [(G, 0.07, 0, 0.8), (G, 0.07, 0.17, 0.8), (C, 0.14, 0.34, 1), (C, 0.07, 0.78, 0.8), (D, 0.07, 0.95, 0.9), (G_HIGH, 0.5, 1.12, 1.1)]
    layers = [(stab(pitches, half, 2.4), volume, at) for pitches, half, at, volume in steps]
    layers += [(drum(1.0 if at < 1 else 1.3), 0.7, at) for _, _, at, _ in steps]
    layers.append((note(196, 2.2, 0.5, BRASS, 0.02), 0.35, 1.12))
    return room(mix(3.6, *layers), 0.2, 0.28)


def match_lost():
    """The two chords of a lost round, and a lower one that dies away."""
    steps = [(G_MINOR, 0.12, 0, 0.9), (E_FLAT, 0.2, 0.32, 0.95), (C_MINOR, 0.55, 0.95, 1.1)]
    layers = [(stab(pitches, half, 2.4), volume, at) for pitches, half, at, volume in steps]
    layers += [(drum(1.0 + at * 0.4), 0.7, at) for _, _, at, _ in steps]
    layers.append((note(130.8, 2.2, 0.5, BRASS, 0.02), 0.4, 0.95))
    return room(mix(3.4, *layers), 0.2, 0.28)


# --- what is made, and how loud ---------------------------------------------------------------------------

def beeps(x):
    """As in the game: four slow ones, and six of the last ten seconds."""
    layers, at = [], 0.0
    for number in range(10):
        layers.append((x, 1, at))
        at += SLOW if number < 4 else FAST
    return mix(at, *layers)


def three(x):
    return mix(3.0, *[(x, 1, second) for second in range(3)])


MENU = menu_b()
# Name in the game, title, description, function, loudness in dB, and how the page plays it.
SOUNDS = [
    ("The bomb", [
        ("BombPlanting", "Planting", "Someone types a code, faster and higher. As long as planting: 4 seconds", bomb_planting, -25, None),
        ("BombPlanted", "Planted", "Chosen in the trial", planted_a, -18, None),
        ("BombBeep", "Beep", "Chosen in the trial. Here four slow ones and six fast ones, as in the game", beep_a, -20, beeps),
        ("BombDefusing", "Defusing", "Screws and wires. The first wire is the saved half. As long as defusing: 7 seconds", bomb_defusing, -25, None),
        ("BombDefused", "Defused", "The notes of planting, but downwards, and the power goes out", bomb_defused, -18, None),
        ("BombBlast", "Goes off", "Chosen in the trial", blast_a, -13, None),
        ("BombPickup", "Picked up", "Only for the player who gets it", bomb_pickup, -25, None),
    ]),
    ("Rounds", [
        ("Countdown", "Countdown", "Each of the last three seconds before the barriers open", countdown, -25, three),
        ("RoundStart", "Round starts", "The answer to the three ticks", round_start, -21, None),
        ("RoundWon", "Round won", "Chosen in the trial", lambda: round_c()[0], -20, None),
        ("RoundLost", "Round lost", "Chosen in the trial", lambda: round_c()[1], -20, None),
        ("MatchWon", "Match won", "The fanfare of a round that climbs on", match_won, -19, None),
        ("MatchLost", "Match lost", "The chords of a lost round, and a lower one", match_lost, -19, None),
    ]),
    ("Menus", [
        ("MenuOpen", "Open", "Chosen in the trial", lambda: MENU[0], -27, None),
        ("MenuChoose", "Choose", "Chosen in the trial", lambda: MENU[1], -29, None),
        ("MenuBuy", "Buy", "Chosen in the trial", lambda: MENU[2], -26, None),
        ("MenuRefund", "Refund", "Chosen in the trial", lambda: MENU[3], -26, None),
        ("MenuClose", "Close", "Chosen in the trial", lambda: MENU[4], -27, None),
    ]),
]
# These must last until the end of holding the key.
HOLDS = ("BombPlanting", "BombDefusing")

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Overclocked: sounds of the bomb, rounds and menus</title>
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
<h1>Sounds of the bomb, rounds and menus</h1>
<p>The full set of 18 sounds. Headphones work best. The differences in loudness are on purpose: this is how loud the sounds would be next to each other, heard from close by.</p>
%s
</body></html>
"""


def file_name(name):
    return "".join("_" + c.lower() if c.isupper() else c for c in name)[1:] + ".wav"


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
        for name, title, text, make, goal, play in entries:
            x = finish(make(), 1 / 150 if name in HOLDS else 1 / 8)
            to_wav(OUT / file_name(name), x)
            volume = 10 ** ((goal - loudness(x)) / 20)
            spectrum = np.abs(np.fft.rfft(x)) ** 2
            low = spectrum[np.fft.rfftfreq(len(x), 1 / SR) < 200].sum() / spectrum.sum()
            over = np.nonzero(np.abs(x) > 0.03 * np.max(np.abs(x)))[0][-1] / SR
            print(f"{name}: {file_name(name)}, {len(x) / SR:.2f} s, volume {volume:.2f}, below 200 Hz {low:.0%}, "
                  f"over after {over:.2f} s, last sample {abs(x[-1]):.4f}")
            heard = play(x) if play else x
            peak = np.max(np.abs(heard)) * volume
            if peak > 1:
                print(f"  WARNING: {name} would clip, peak {peak:.2f}")
            data = base64.b64encode(wav_bytes(heard * volume)).decode()
            rows.append(f'<div class="sound"><div>{html.escape(title)}<span>{html.escape(text)}</span></div>'
                        f'<audio controls preload="auto" aria-label="{html.escape(title)}" src="data:audio/wav;base64,{data}"></audio></div>')
            made.append(x)
        sections.append(f"<h2>{html.escape(group)}</h2>\n" + "\n".join(rows))
        if pictures:
            picture(pictures / f"full_{group.split()[-1]}.png", made, each=True)
    (OUT / "listen_match.html").write_text(PAGE % "\n".join(sections), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
