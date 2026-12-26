"""The trial for the abilities of Loop and Banner: three versions of six abilities. No recordings are used.
The project owner chose Cassette, Air cannon, Workout tape, Folding screen, Piano and Bell jar on 2026-12-26.
make_loop_banner_sounds.py uses those.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/trial_loop_banner.py -- <picture folder>

Writes Audio/trial_loop_banner/*.wav and Audio/trial_loop_banner/listen.html. With a picture folder, it also draws the
sounds there (time from left to right, low tones at the bottom), for checking.
The same script always gives the same files.

Loop sounds like tapes, air and stunts. Banner sounds like wood, cloth and theater.
Each version plays every moment of its ability after each other. The names of the moments are for SoundConfig.
"""

import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
# Blender doesn't look for modules next to the script.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from synth import *  # noqa: E402,F403
from trial_guns import band, clack, push, thump  # noqa: E402
from trial_match import HOLLOW, note  # noqa: E402
from trial_ping_patch import PAGE, flutter, glide, knock, pluck, write_trial  # noqa: E402

OUT = Path(__file__).resolve().parent / "trial_loop_banner"

# From AbilityConfig: how long Loop waits before he is back at his tape, and how long the felt takes to spread out.
RETURN = 0.3
SPREAD = 0.3


def gust(seconds, seed, pitches, volumes, q=0.7, kind="band"):
    """Air or cloth that moves: noise that follows a pitch and a volume, both as (time, value) points."""
    return filtered(noise(seconds, seed), curve(pitches, seconds), q, kind) * line(volumes, seconds)


def backwards(x):
    return x[::-1].copy()


# --- Undo: the tape is put down, Loop jumps back to it, and an enemy shoots it ---------------------------------

def garble(seconds, seed, start, end, speed=34):
    """Tape that runs past the head much too fast, so voices turn into chirps."""
    r = np.random.default_rng(seed)
    count = int(seconds * SR)
    steps = np.repeat(r.uniform(0.7, 1.5, int(seconds * speed) + 2), SR // speed + 1)[:count]
    soft = np.ones(int(0.005 * SR))
    steps = np.convolve(np.pad(steps, len(soft), "edge"), soft / len(soft), "same")[len(soft) : len(soft) + count]
    pitch = curve([(0, start), (seconds, end)], seconds) * steps
    return (tone(pitch, (1, 0.5, 0.25)) * 0.6 + filtered(noise(seconds, seed + 1), pitch * 1.6, 1.2, "band") * 1.2) * flutter(seconds, speed, 0.7)


def undo_a():
    """Cassette: into the slot, rewound at full speed, and tape that runs out of its case."""
    placed = mix(0.55, (clack(1.7, 500), 0.8, 0), (thump(0.12, 210, 115, 0.02), 0.6, 0), (clack(1.1, 501), 0.5, 0.08), (clack(2.1, 502), 0.7, 0.24))
    rewind = garble(RETURN, 503, 750, 3000) * line([(0, 0), (0.02, 0.8), (RETURN - 0.02, 1), (RETURN, 0)], RETURN)
    back = mix(0.8, (clack(1.6, 505), 0.5, 0), (rewind, 0.7, 0.01), (clack(2.3, 506), 1.1, RETURN), (thump(0.3, 190, 82, 0.05), 1.1, RETURN))
    slows = tone(curve([(0, 620), (0.15, 520), (0.55, 70)], 0.55), (1, 0.6, 0.4, 0.3), 0.05, 13) * line([(0, 0), (0.01, 1), (0.4, 0.7), (0.55, 0)], 0.55)
    broken = mix(0.7, (clack(1.5, 507, 1.2), 0.7, 0), (slows, 0.5, 0.01), (garble(0.35, 508, 2400, 500) * line([(0, 1), (0.35, 0)], 0.35), 0.4, 0.02), (clack(1.9, 510), 0.3, 0.42))
    return placed, room(soften(back, 1.6), 0.08, 0.15), broken


def scratch(seconds, seed, pitches, volumes):
    """A record that is moved by hand below its needle."""
    pitch = curve(pitches, seconds)
    voice = tone(pitch, (1, 0.8, 0.6, 0.5, 0.35, 0.25)) * 0.4
    return (filtered(voice, 3200) + filtered(noise(seconds, seed), pitch * 3.2, 1.3, "band") * 1.6) * line(volumes, seconds)


def undo_b():
    """Record: the needle drops, the record is pulled back by hand, and the needle skids off."""
    dust = lambda seconds, seed: crackle(seconds, np.full(int(seconds * SR), 60.0), seed, 2800, 1.0)
    placed = mix(0.7, (thump(0.12, 170, 95, 0.02), 0.9, 0), (clack(1.4, 520, 0.6), 0.25, 0), (dust(0.65, 521) * line([(0, 0), (0.05, 1), (0.45, 1), (0.65, 0)], 0.65), 1.2, 0.04))
    pull = scratch(RETURN, 522, [(0, 260), (0.07, 900), (0.13, 240), (0.2, 1300), (RETURN, 330)], [(0, 0), (0.02, 1), (0.12, 0.7), (0.14, 0.7), (0.2, 1), (RETURN, 0.2)])
    back = mix(0.8, (pull, 1.0, 0), (thump(0.3, 200, 80, 0.055), 1.2, RETURN), (clack(1.9, 523, 0.7), 0.4, RETURN))
    skid = scratch(0.45, 524, [(0, 1500), (0.1, 900), (0.45, 170)], [(0, 0), (0.008, 1), (0.25, 0.7), (0.45, 0)])
    broken = mix(0.65, (skid, 1.0, 0), (thump(0.12, 180, 100, 0.02), 0.6, 0.43), (dust(0.2, 525), 0.8, 0.42))
    return placed, room(back, 0.08, 0.15), broken


def undo_c():
    """Bungee: a stunt rope is clipped on, pulls tight and shoots him back, or snaps."""
    placed = mix(0.6, (clack(0.95, 530), 0.6, 0), (clack(0.75, 531), 0.7, 0.07), (pluck(0.45, 130.8, 532, 0.985, 0.2), 0.6, 0.12))
    strain = tone(curve([(0, 110), (0.24, 330), (RETURN, 420)], RETURN), (1, 0.8, 0.6, 0.5, 0.3)) * flutter(RETURN, np.linspace(26, 70, int(RETURN * SR)), 0.6)
    strain = filtered(strain, 1800) * line([(0, 0), (0.03, 0.5), (0.27, 1), (RETURN, 0)], RETURN)
    whip = gust(0.25, 533, [(0, 700), (0.12, 2600), (0.25, 900)], [(0, 0), (0.06, 1), (0.25, 0)])
    back = mix(0.95, (strain, 0.5, 0), (whip, 1.6, RETURN - 0.1), (pluck(0.6, 98, 534, 0.994, 0.7), 1.2, RETURN), (thump(0.3, 190, 85, 0.05), 0.9, RETURN))
    lash = gust(0.3, 535, [(0, 3000), (0.3, 600)], [(0, 0), (0.02, 1), (0.3, 0)])
    # Two twangs and a rope that whips back. One single blow was like a shot.
    broken = mix(0.8, (pluck(0.6, 174.6, 536, 0.997, -0.5), 0.9, 0), (pluck(0.5, 233.1, 539, 0.997, -0.4), 0.8, 0.13), (lash, 0.45, 0.1), (clack(1.2, 537), 0.35, 0.36), (clack(1.0, 538), 0.3, 0.47))
    return placed, room(back, 0.08, 0.15), broken


# --- Kick: a blast of air that pushes everyone away. It must not sound like a gun ------------------------------

def kick_a():
    """Piston: it shoots out with a hiss, and slides back in."""
    # Air that keeps coming for as long as it pushes. A blow that fades at once was like a shotgun.
    jet = gust(0.5, 542, [(0, 1500), (0.1, 3400), (0.35, 2900), (0.5, 1300)], [(0, 0), (0.05, 0.8), (0.3, 1), (0.36, 0.25), (0.5, 0)], 0.9)
    rod = glide([(0, 95), (0.12, 240), (0.3, 250), (0.45, 120)], 0.45, (1, 0.6, 0.4, 0.3)) * line([(0, 0), (0.03, 1), (0.3, 0.7), (0.45, 0)], 0.45)
    return room(soften(mix(0.95,
        (clack(2.4, 541, 0.6), 0.6, 0),
        (rod, 0.55, 0),
        (push(0.45, 540, 420, 0.12, 0.035), 0.6, 0),
        (jet, 1.5, 0),
        (clack(2.1, 543, 0.7), 0.7, 0.46),
        (band(0.25, 544, 2600, 0.035, 0.6, 0.01), 0.15, 0.5),
    ), 1.4), 0.07, 0.12),


def kick_b():
    """Air cannon: one round, deep blow, and the wind that rushes away behind it."""
    d = 1.0
    # It blows into the tube, so its tone goes up and swells before it is out.
    tube = glide([(0, 85), (0.14, 215), (0.3, 175), (0.7, 120)], 0.7, (1, 0.55, 0.35, 0.15)) * line([(0, 0), (0.09, 1), (0.2, 0.8), (0.7, 0)], 0.7)
    wind = gust(d, 545, [(0, 350), (0.16, 1500), (d, 300)], [(0, 0), (0.12, 1), (0.35, 0.7), (d, 0)])
    return room(soften(mix(d, (tube, 0.8, 0), (push(0.5, 546, 330, 0.09, 0.05), 0.6, 0), (wind, 2.8, 0)), 1.4), 0.1, 0.18),


def kick_c():
    """Stage door: kicked open with a boot, and the draught that comes with it."""
    wind = gust(0.7, 547, [(0, 500), (0.15, 1300), (0.7, 380)], [(0, 0), (0.1, 1), (0.7, 0)])
    return room(soften(mix(0.95,
        (knock(2.9, 548), 1.3, 0), (knock(1.6, 549), 1.0, 0.012), (thump(0.3, 150, 66, 0.05), 0.55, 0),
        (wind, 1.7, 0.03),
        # The door hits the wall and shakes.
        (knock(2.3, 550), 0.75, 0.2), (clack(1.8, 551, 0.6), 0.35, 0.2), (clack(1.6, 552, 0.6), 0.2, 0.29), (knock(2.1, 553), 0.3, 0.33),
    ), 2.0), 0.08, 0.15),


# --- Refresh: it starts, an elimination gives back health, and it ends ------------------------------------------

def spun(pitches, seconds, speeds, harmonics=(1, 0.5, 0.35, 0.2, 0.1)):
    """A chord on a tape whose speed changes. speeds: (time, 1 = normal) points."""
    speed = curve(speeds, seconds)
    return sum(tone(f * speed, harmonics, 0.006, 5) for f in pitches) / len(pitches)


def refresh_a():
    """Tape player: a key goes down, the reels get up to speed, and a warm chord comes with them."""
    chord_ = (293.7, 370, 440, 587.3)
    reels = glide([(0, 45), (0.6, 165), (1.4, 165)], 1.4, (1, 0.6, 0.5, 0.3)) * line([(0, 0), (0.1, 0.8), (0.7, 0.6), (1.4, 0)], 1.4)
    warm = spun(chord_, 1.4, [(0, 0.25), (0.55, 1), (1.4, 1)]) * line([(0, 0), (0.1, 0.5), (0.55, 1), (0.9, 0.8), (1.4, 0)], 1.4)
    # The reels tick faster and faster, and the tape is worn, so the chord shakes a little.
    ticks = [(clack(1.0, 564 + n % 3, 0.6), 0.2, 0.06 + 0.6 * (n / 9) ** 0.6) for n in range(9)]
    start = mix(1.6, (clack(2.2, 560), 0.9, 0), (thump(0.15, 190, 100, 0.025), 0.6, 0), (reels, 0.15, 0.05), (warm * flutter(1.4, 9, 0.3), 1.0, 0.05), *ticks)
    heal = mix(0.6, (clack(1.5, 561), 0.5, 0), (garble(0.14, 562, 900, 2400) * line([(0, 0), (0.02, 1), (0.14, 0)], 0.14), 0.35, 0.01), (spun((293.7, 440, 587.3), 0.45, [(0, 0.8), (0.06, 1), (0.45, 1)]) * decay(0.45, 0.11, 0.01), 1.2, 0.12))
    end = mix(0.75, (clack(2.0, 563), 0.7, 0), (thump(0.12, 180, 95, 0.02), 0.4, 0), (spun(chord_, 0.45, [(0, 1), (0.1, 0.95), (0.45, 0.3)]) * line([(0, 0), (0.02, 0.9), (0.25, 0.7), (0.45, 0)], 0.45), 1.0, 0.03), (clack(1.4, 567, 0.7), 0.4, 0.5))
    return room(soften(start, 1.4), 0.1, 0.18), heal, room(end, 0.08, 0.12)


def synth_note(pitch, seconds, half):
    """Two bright tones that are slightly out of tune, with a filter that closes."""
    count = np.full(int(seconds * SR), float(pitch))
    saw = [1 / n for n in range(1, 9)]
    both = tone(count, saw) + tone(count * 1.008, saw)
    return filtered(both * 0.5, curve([(0, min(pitch * 9, 6000)), (seconds, pitch * 1.5)], seconds), 1.1) * decay(seconds, half, 0.004)


def refresh_b():
    """Workout tape: a synthesizer from the eighties that runs up."""
    beat = 0.095
    steps = (110, 164.8, 220, 164.8, 220, 277.2, 329.6, 440)
    drum = lambda: thump(0.2, 150, 58, 0.04)
    start = mix(1.7, *[(synth_note(f, 0.4, 0.07), 0.5 + 0.05 * n, n * beat) for n, f in enumerate(steps)], *[(drum(), 0.9, n * beat) for n in (0, 4)],
        *[(synth_note(f, 0.9, 0.2), 0.45, 8 * beat) for f in (220, 277.2, 329.6, 440)], (drum(), 1.1, 8 * beat))
    heal = mix(0.6, *[(synth_note(f, 0.3, 0.06), 0.6 + 0.15 * n, 0.06 * n) for n, f in enumerate((329.6, 440, 554.4))], (drum(), 0.7, 0))
    end = mix(0.9, *[(synth_note(f, 0.5, 0.09), 0.8 - 0.1 * n, 0.1 * n) for n, f in enumerate((329.6, 277.2, 220, 110))])
    return room(soften(start, 1.4), 0.1, 0.2), room(heal, 0.05, 0.12), room(end, 0.1, 0.18)


def snare(seed, size=1.0):
    return band(0.16, seed, 1500 / size, 0.02, 0.5, 0.002) * 0.5 + thump(0.16, 260 / size, 185 / size, 0.02, 0.002)


def cymbal(seconds, seed, half):
    r = np.random.default_rng(seed)
    metal = ring(seconds, [(f, r.uniform(0.3, 1), half * r.uniform(0.5, 1)) for f in r.uniform(2100, 7800, 14)]) / 4
    return (metal + filtered(noise(seconds, seed + 1), 4200, 0.6, "high") * 0.5 ** (clock(seconds) / (half * 0.7))) * np.minimum(clock(seconds) / 0.004, 1)


def refresh_c():
    """Drum roll: what a stunt show plays before the jump, and the crash after it."""
    layers, at, number = [], 0.0, 0
    while at < 0.68:
        layers.append((snare(570 + number % 6), 0.22 + 0.75 * at, at))
        at += 0.052
        number += 1
    crash = lambda seed, half: mix(0.9, (cymbal(0.9, seed, half), 0.5, 0), (thump(0.4, 140, 58, 0.07), 1.2, 0), (snare(seed + 2, 1.2), 0.6, 0))
    start = mix(1.6, *layers, (crash(580, 0.17), 1.0, 0.72))
    heal = mix(0.55, (snare(583, 0.9), 0.4, 0), (snare(584, 0.9), 0.7, 0.045), (cymbal(0.45, 585, 0.06), 0.35, 0.11), (thump(0.25, 170, 80, 0.04), 1.0, 0.11))
    tom = lambda pitch: thump(0.35, pitch * 1.5, pitch, 0.06, 0.003, 0.04)
    end = mix(0.95, (tom(196), 0.8, 0), (tom(147), 0.9, 0.13), (tom(98), 1.1, 0.29), *[(snare(586 + n, 1.6), 0.35, at) for n, at in enumerate((0, 0.13, 0.29))])
    return room(soften(start, 1.4), 0.1, 0.18), heal, room(soften(end, 2.2), 0.08, 0.12)


# --- Pop-up: the sign springs open, and someone shoots its cross ------------------------------------------------

def popup_a():
    """Folding screen: wooden panels clap open one by one, and fall shut again."""
    creak = filtered(glide([(0, 210), (0.2, 330)], 0.2, (1, 0.8, 0.7, 0.5, 0.4)), 1700) * flutter(0.2, 60, 0.6) * line([(0, 0), (0.05, 1), (0.2, 0)], 0.2)
    up = mix(0.95, (creak, 0.12, 0), *[(knock(s, 600 + n), v, at) for n, (s, v, at) in enumerate(((0.8, 0.6, 0.02), (0.95, 0.75, 0.12), (1.15, 0.9, 0.21), (1.5, 1.3, 0.33)))],
        (thump(0.3, 170, 85, 0.04), 0.45, 0.33), (clack(2.2, 604, 0.6), 0.35, 0.33), (knock(1.3, 605), 0.35, 0.42))
    down = mix(0.8, (clack(1.3, 606, 0.8), 0.45, 0), *[(knock(s, 607 + n), v, at) for n, (s, v, at) in enumerate(((1.5, 1, 0.05), (1.2, 0.9, 0.12), (1.0, 0.8, 0.18), (0.8, 0.7, 0.23)))],
        (gust(0.25, 612, [(0, 900), (0.25, 350)], [(0, 0), (0.05, 1), (0.25, 0)]), 0.7, 0.05), (knock(1.7, 613), 0.4, 0.4))
    return room(soften(up, 1.9), 0.08, 0.15), room(soften(down, 1.6), 0.08, 0.15)


def pop(start, end, half=0.03):
    """A cork, or a cheek that pops."""
    return glide([(0, start), (0.05, end), (0.18, end)], 0.18, (1, 0.25, 0.1)) * decay(0.18, half, 0.002)


def popup_b():
    """Pop-up book: a page swings up with a pop, and is crumpled."""
    page = gust(0.35, 620, [(0, 500), (0.24, 2300), (0.35, 1200)], [(0, 0), (0.2, 1), (0.25, 0.5), (0.35, 0)])
    # A stiff sheet that shivers after it stands.
    shiver = gust(0.4, 621, [(0, 1300), (0.4, 700)], [(0, 0.8), (0.4, 0)], 1.2) * flutter(0.4, np.linspace(38, 18, int(0.4 * SR)), 0.85)
    up = mix(0.85, (page, 1.5, 0), (pop(260, 760), 1.3, 0.24), (thump(0.2, 200, 95, 0.03), 0.8, 0.24), (shiver, 1.0, 0.27))
    folds = crackle(0.5, line([(0, 1400), (0.2, 900), (0.5, 0)], 0.5), 622, 1900, 0.9)
    down = mix(0.8, (pop(900, 230, 0.05), 1.2, 0), (folds, 0.9, 0.06), (gust(0.45, 623, [(0, 1700), (0.45, 600)], [(0, 0), (0.06, 1), (0.2, 0.5), (0.28, 0.9), (0.45, 0)]), 0.8, 0.05))
    return room(up, 0.06, 0.12), room(down, 0.06, 0.12)


def tin(seconds, seed, size=1.0):
    r = np.random.default_rng(seed)
    return ring(seconds, [(f / size * r.uniform(0.96, 1.04), v, h) for f, v, h in ((174, 0.8, 0.16), (301, 1, 0.15), (487, 0.8, 0.12), (742, 0.6, 0.09), (1130, 0.4, 0.06))], bend=0.2, bend_half=0.05, shake=0.08)


def popup_c():
    """Shop sign: a large sheet of tin that swings up, wobbles and rattles down again."""
    wobble = lambda seconds, seed, fast, slow, size: tin(seconds, seed, size) * flutter(seconds, np.linspace(fast, slow, int(seconds * SR)), 0.7)
    up = mix(1.1, (gust(0.25, 630, [(0, 400), (0.25, 1300)], [(0, 0), (0.2, 1), (0.25, 0)]), 0.9, 0), (clack(2.6, 631, 0.6), 0.7, 0.2), (thump(0.3, 165, 75, 0.045), 0.9, 0.2), (wobble(0.9, 632, 15, 8, 1.0), 0.7, 0.2))
    down = mix(1.0, (clack(1.1, 633), 0.4, 0), (wobble(0.8, 634, 12, 24, 0.75), 0.7, 0.01), (clack(2.4, 635, 0.6), 0.5, 0.32), (clack(2.0, 636, 0.6), 0.35, 0.42), (clack(1.7, 637, 0.6), 0.2, 0.5))
    return room(soften(up, 1.3), 0.08, 0.15), room(soften(down, 1.3), 0.08, 0.15)


# --- Mute: the felt spreads out and everything goes quiet, and the sound comes back ------------------------------

def mute_a():
    """Felt: a heavy cloth flops down, and all sound sinks into it."""
    flop = gust(0.35, 640, [(0, 300), (SPREAD, 900), (0.35, 400)], [(0, 0), (0.2, 0.8), (SPREAD, 1), (0.35, 0)]) * flutter(0.35, 17, 0.5)
    sink = gust(1.0, 641, [(0, 3500), (0.7, 160), (1.0, 120)], [(0, 0), (0.03, 0.8), (0.4, 0.9), (1.0, 0)], 0.8, "low")
    start = mix(1.1, (flop, 1.6, 0), (push(0.35, 642, 420, 0.05, 0.012), 1.0, SPREAD - 0.02), (sink, 0.5, 0))
    rise = gust(0.6, 643, [(0, 160), (0.5, 2600), (0.6, 3000)], [(0, 0), (0.4, 1), (0.6, 0)], 0.8, "low")
    end = mix(0.75, (rise, 0.9, 0), (gust(0.25, 644, [(0, 700), (0.25, 1400)], [(0, 0), (0.1, 1), (0.25, 0)]), 0.7, 0.35))
    return start, end


def piano(pitch, seconds, half):
    """A hammer on a string."""
    parts = [(pitch * n * (1 + 0.0004 * n * n), 0.75 ** (n - 1), half / n**0.6) for n in range(1, 9)]
    return ring(seconds, parts) * np.minimum(clock(seconds) / 0.002, 1) / 2


def mute_b():
    """Piano: a chord that the felt dampers put out at once, and a pedal that lifts them."""
    chord_ = sum(piano(f, 0.9, 0.5) for f in (130.8, 196, 261.6, 311.1)) / 2
    closed = filtered(chord_, curve([(0, 4000), (SPREAD - 0.06, 3000), (SPREAD + 0.05, 260), (0.9, 180)], 0.9)) * line([(0, 1), (SPREAD - 0.03, 1), (SPREAD + 0.05, 0.3), (0.9, 0)], 0.9)
    start = mix(1.0, (closed, 1.0, 0), (push(0.25, 650, 260, 0.03, 0.006), 0.9, SPREAD - 0.02), (knock(2.6, 651), 0.2, SPREAD - 0.02))
    swell = backwards(sum(piano(f, 0.6, 0.18) for f in (130.8, 196, 261.6, 329.6)) / 2) * line([(0, 0), (0.5, 1), (0.6, 0)], 0.6)
    end = mix(0.8, (push(0.2, 652, 300, 0.025, 0.006), 0.7, 0), (swell, 1.0, 0.02))
    return start, room(end, 0.1, 0.15)


def mute_c():
    """Television: a switch, and the picture and its sound fall away to a dot."""
    click = lambda seed: clack(1.8, seed, 0.6)
    fall = glide([(0, 1900), (SPREAD, 140), (0.6, 62)], 0.6, (1, 0.5, 0.35, 0.2)) * line([(0, 0), (0.005, 0.8), (SPREAD, 1), (0.6, 0)], 0.6)
    snow = gust(SPREAD, 660, [(0, 4500), (SPREAD, 500)], [(0, 1), (SPREAD, 0)])
    start = mix(0.8, (click(661), 0.8, 0), (fall, 0.55, 0.01), (snow, 0.7, 0.01))
    rise = glide([(0, 90), (0.3, 1300), (0.4, 1300)], 0.4, (1, 0.5, 0.3)) * line([(0, 0), (0.25, 0.9), (0.4, 0)], 0.4)
    end = mix(0.6, (click(662), 0.7, 0), (rise, 0.5, 0.02), (gust(0.35, 663, [(0, 500), (0.35, 3500)], [(0, 0), (0.25, 1), (0.35, 0)]), 0.5, 0.02))
    return start, end


# --- Incognito: the dome closes over everyone, and opens -----------------------------------------------------------

def cloth(seconds, seed, pitches, volumes, speed):
    return gust(seconds, seed, pitches, volumes) * flutter(seconds, np.linspace(*speed, int(seconds * SR)), 0.6)


def incognito_a():
    """Theater curtain: the rings run along the rail, and a heavy curtain falls to the floor."""
    def rings(count, seconds, seed, volume):
        times = seconds * (np.arange(count) / count) ** 0.8
        return [(clack(0.7 + 0.04 * (n % 4), seed + n, 0.7), volume * (0.6 + 0.4 * n / count), at) for n, at in enumerate(times)]
    close = mix(1.7, *rings(15, 0.75, 670, 0.28), (cloth(0.95, 690, [(0, 400), (0.7, 1100), (0.95, 380)], [(0, 0), (0.15, 0.6), (0.7, 1), (0.95, 0)], (9, 19)), 1.9, 0),
        (push(0.7, 691, 420, 0.09, 0.02), 1.3, 0.8), (thump(0.5, 140, 75, 0.07, 0.01), 0.4, 0.8))
    lift = mix(1.1, *rings(10, 0.5, 692, 0.25), (cloth(0.9, 705, [(0, 350), (0.45, 1200), (0.9, 500)], [(0, 0), (0.2, 1), (0.5, 0.7), (0.9, 0)], (20, 9)), 1.8, 0))
    return room(soften(close, 1.3), 0.14, 0.25), room(lift, 0.12, 0.2)


def incognito_b():
    """Umbrella: a giant one that runs up its stick, and opens with one deep blow."""
    ticks = [(clack(1.5 - 0.06 * n, 710 + n, 0.8), 0.3 + 0.05 * n, 0.36 * (n / 7) ** 0.75) for n in range(7)]
    rush = gust(0.3, 718, [(0, 350), (0.25, 1500), (0.3, 900)], [(0, 0), (0.22, 1), (0.3, 0)])
    skin = ring(0.9, [(86, 1, 0.13), (137, 0.7, 0.1), (201, 0.5, 0.07), (283, 0.3, 0.05)], bend=0.35, bend_half=0.04)
    close = mix(1.4, *ticks, (rush, 1.6, 0.14), (skin, 0.9, 0.4), (push(0.5, 719, 420, 0.06, 0.012), 1.3, 0.4), (clack(2.4, 720, 0.6), 0.5, 0.42),
        (cloth(0.5, 721, [(0, 800), (0.5, 350)], [(0, 1), (0.5, 0)], (26, 12)), 0.7, 0.45))
    lift = mix(1.0, (clack(2.0, 722, 0.7), 0.6, 0), (cloth(0.6, 723, [(0, 1300), (0.6, 320)], [(0, 0), (0.08, 1), (0.6, 0)], (14, 26)), 1.7, 0.03), (push(0.25, 724, 300, 0.035, 0.01), 0.8, 0.5), (clack(1.6, 725, 0.7), 0.4, 0.62))
    return room(soften(close, 1.4), 0.12, 0.2), room(lift, 0.1, 0.18)


def incognito_c():
    """Bell jar: a huge glass that is put over everything, and lifted again."""
    glass = lambda seconds, half: ring(seconds, [(174.6, 0.9, half), (263, 0.7, half * 0.9), (437, 0.8, half * 0.7), (701, 0.5, half * 0.5), (1093, 0.35, half * 0.35), (1720, 0.2, half * 0.2)]) * (1 - 0.35 * (0.5 - 0.5 * np.cos(2 * np.pi * 5.5 * clock(seconds))))
    lower = glide([(0, 520), (0.42, 180)], 0.42, (1, 0.4, 0.2)) * line([(0, 0), (0.3, 0.7), (0.42, 0)], 0.42)
    # Everything outside gets dull as it closes.
    outside = gust(0.6, 730, [(0, 2600), (0.45, 350), (0.6, 220)], [(0, 0), (0.1, 0.8), (0.4, 1), (0.6, 0)], 0.8, "low")
    close = mix(1.9, (lower, 0.4, 0), (outside, 0.5, 0), (glass(1.45, 0.3), 0.55, 0.42), (thump(0.5, 130, 58, 0.08, 0.006), 1.1, 0.42))
    lift = mix(1.2, (backwards(glass(0.75, 0.2)), 0.7, 0), (glide([(0, 180), (0.7, 560)], 0.7, (1, 0.4, 0.2)) * line([(0, 0), (0.5, 0.6), (0.7, 0)], 0.7), 0.35, 0.1), (glass(0.4, 0.05), 0.3, 0.75))
    return room(soften(close, 1.3), 0.14, 0.25), room(lift, 0.14, 0.22)


# --- the page ------------------------------------------------------------------------------------------------------

# Like SOUNDS in trial_ping_patch.py.
SOUNDS = [
    ("undo", "Undo", "Loop", [
        ("Undo", "he puts the tape down", 0, -23), ("UndoReturn", "he jumps back to it", 1.2, -17), ("UndoBroken", "someone shoots the tape", 2.6, -19),
    ], [
        ("Cassette", "Into the slot, rewound at full speed, and tape that runs out of its case", undo_a),
        ("Record", "The needle drops, the record is pulled back by hand, and the needle skids off", undo_b),
        ("Bungee", "A stunt rope is clipped on, pulls tight and shoots him back, or snaps", undo_c),
    ]),
    ("kick", "Kick", "Loop", [("Kick", "the blast of air", 0, -15)], [
        ("Piston", "Shoots out with a hiss, and slides back in", kick_a),
        ("Air cannon", "One round, deep blow, and the wind that rushes away behind it", kick_b),
        ("Stage door", "Kicked open with a boot, and the draught that comes with it", kick_c),
    ]),
    ("refresh", "Refresh", "Loop", [
        ("Refresh", "it starts", 0, -16), ("RefreshHeal", "an elimination gives him health", 2.1, -20), ("RefreshEnd", "it ends", 3.2, -21),
    ], [
        ("Tape player", "A key goes down, the reels get up to speed, and a warm chord comes with them", refresh_a),
        ("Workout tape", "A synthesizer from the eighties that runs up", refresh_b),
        ("Drum roll", "What a stunt show plays before the jump, and the crash after it", refresh_c),
    ]),
    ("popup", "Pop-up", "Banner", [("PopUp", "the sign springs open", 0, -17), ("PopUpClosed", "someone shoots its cross, and it closes", 1.6, -17)], [
        ("Folding screen", "Wooden panels that clap open one by one, and fall shut", popup_a),
        ("Pop-up book", "A page that swings up with a pop, and is crumpled", popup_b),
        ("Shop sign", "A large sheet of tin that swings up, wobbles, and rattles down", popup_c),
    ]),
    ("mute", "Mute", "Banner", [("Mute", "the felt spreads out, and everything goes quiet", 0, -19), ("MuteEnd", "the sound comes back", 1.7, -23)], [
        ("Felt", "A heavy cloth flops down, and all sound sinks into it", mute_a),
        ("Piano", "A chord that is put out at once, and a pedal that lets go", mute_b),
        ("Television", "A switch, and the sound falls away to a dot", mute_c),
    ]),
    ("incognito", "Incognito", "Banner", [("Incognito", "the dome closes over everyone", 0, -15), ("IncognitoEnd", "it opens", 2.4, -18)], [
        ("Theater curtain", "Rings that run along the rail, and a heavy curtain that falls", incognito_a),
        ("Umbrella", "A giant one that runs up its stick, and opens with one deep blow", incognito_b),
        ("Bell jar", "A huge glass that is put over everything, and lifted", incognito_c),
    ]),
]


if __name__ == "__main__":
    page = PAGE.replace("Ping and Patch", "Loop and Banner").replace("h2.Ping { color: #5FE3C0; }", "h2.Loop { color: #6FC3D1; }").replace("h2.Patch { color: #F08DB6; }", "h2.Banner { color: #CC70F2; }")
    write_trial(OUT, SOUNDS, page, "lb")
