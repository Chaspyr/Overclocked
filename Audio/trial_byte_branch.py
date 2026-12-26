"""The trial for the abilities of Byte and Branch: three versions of six abilities. No recordings are used.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/trial_byte_branch.py -- <picture folder>

Writes Audio/trial_byte_branch/*.wav and Audio/trial_byte_branch/listen.html. With a picture folder, it also draws the
sounds there (time from left to right, low tones at the bottom), for checking.
The same script always gives the same files.

Byte sounds like tin toys, clockwork and small speakers. Branch sounds like plants, clay, water and cable.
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
from trial_loop_banner import backwards, gust, tin  # noqa: E402
from trial_match import HOLLOW, note  # noqa: E402
from trial_ping_patch import PAGE, falling, flutter, glide, knock, pluck, static, write_trial  # noqa: E402

OUT = Path(__file__).resolve().parent / "trial_byte_branch"

# From AbilityConfig: how long after landing the fake sounds of a Playback start.
LAND_DELAY = 0.5
DRIVE = 1.6  # the part of a drive that the trial plays


def ramp(start, end, seconds):
    return np.linspace(start, end, int(seconds * SR))


# --- Mouse: it drives, it finds an enemy, and someone shoots it ------------------------------------------------
# The drive is a row of short, sharp ticks, or nobody can hear where it comes from.

def squeak(points, seconds, seed, harmonics=(1, 0.55, 0.3, 0.15)):
    """Tin or rubber that is rubbed: a high tone that shakes, with a rough edge."""
    pitch = curve(points, seconds)
    rough = 1 + 0.03 * filtered(noise(seconds, seed), 90) / 0.05
    edge = np.minimum(np.minimum(clock(seconds) / 0.006, (seconds - clock(seconds)) / 0.02), 1)
    return (tone(pitch * rough, harmonics) + 0.5 * filtered(noise(seconds, seed + 1), pitch * 2, 2, "band")) * edge


def boing(seconds, pitch, half, seed):
    """A small spring that jumps out."""
    r = np.random.default_rng(seed)
    return ring(seconds, [(pitch * n * r.uniform(0.97, 1.03), v, half * h) for n, v, h in ((1, 1, 1), (2.3, 0.8, 0.8), (4.1, 0.5, 0.5), (6.6, 0.3, 0.3))], bend=0.5, bend_half=0.04, shake=0.16)


def mouse_a():
    """Wind-up toy: fast clockwork, two tin squeaks, and a spring that jumps out."""
    ticks = []
    for n in range(int(DRIVE * 21)):
        ticks.append((clack(0.85 if n % 2 else 1.1, 800 + n % 6, 0.8), 0.65 if n % 2 else 0.85, n / 21))
    whirr = gust(DRIVE, 806, [(0, 900), (0.15, 1500), (DRIVE, 1400)], [(0, 0), (0.1, 1), (DRIVE - 0.1, 1), (DRIVE, 0)], 1.4) * flutter(DRIVE, 42, 0.8)
    drive = mix(DRIVE + 0.1, *ticks, (whirr, 0.5, 0))
    found = mix(0.55, (squeak([(0, 1250), (0.05, 2300), (0.13, 1700)], 0.13, 807), 0.8, 0), (squeak([(0, 1400), (0.05, 2650), (0.19, 1800)], 0.19, 809), 1, 0.17), (clack(0.8, 811), 0.3, 0))
    broken = mix(0.8, (tin(0.4, 812, 0.55), 0.7, 0), (clack(1.4, 813), 0.6, 0), (boing(0.75, 235, 0.13, 814), 0.6, 0.05),
        *falling(815, 7, 0.5, lambda s, seed: clack(0.8 * s, seed) * 0.8))
    return soften(drive, 2.2), room(found, 0.05, 0.1), room(soften(broken, 1.4), 0.06, 0.12)


def tine(pitch, seconds=0.45, half=0.09):
    """One tooth of a music box."""
    return ring(seconds, [(pitch, 1, half), (pitch * 2.0, 0.5, half * 0.7), (pitch * 3.01, 0.35, half * 0.4), (pitch * 5.4, 0.35, 0.02)]) + 0.12 * mix(seconds, (clack(0.6, int(pitch)), 1, 0))


def mouse_b():
    """Music box: a small tune while it drives, a quick jump upwards, and teeth that break off."""
    tune = (1046.5, 1318.5, 1568, 1174.7, 1046.5, 1318.5, 880, 1568, 1046.5, 1318.5, 1174.7, 1046.5, 880, 1174.7, 1046.5, 1318.5)
    steps = [(tine(f), 0.8 if n % 2 else 1, n * 0.1) for n, f in enumerate(tune)]
    # The drum with its pins turns below the tune.
    pins = [(clack(0.7, 820 + n % 5, 0.6), 0.22, n / 20) for n in range(int(DRIVE * 20))]
    drive = mix(DRIVE + 0.25, *steps, *pins)
    found = mix(0.7, *[(tine(f, 0.4, 0.06), v, at) for f, v, at in ((1046.5, 0.8, 0), (1568, 0.9, 0.06), (2093, 1, 0.12), (1568, 0.8, 0.23), (2093, 1, 0.29))])
    r = np.random.default_rng(826)
    teeth = [(tine(f, 0.4, 0.05), 0.9 - 0.06 * n, 0.045 * n + r.uniform(0, 0.02)) for n, f in enumerate((1568, 1244.5, 1108.7, 932.3, 740, 622.3, 466.2, 370))]
    broken = mix(0.9, (tin(0.35, 827, 0.6), 0.5, 0), (clack(1.5, 828), 0.7, 0), *teeth, (clack(1.1, 829), 0.35, 0.42))
    return drive, room(found, 0.06, 0.12), room(broken, 0.06, 0.12)


def mouse_c():
    """Friction motor: a toy car that is pulled back, a rubber squeak, and a flywheel that runs down."""
    speed = curve([(0, 150), (0.25, 330), (DRIVE, 310)], DRIVE)
    motor = filtered(tone(speed, (1, 0.8, 0.7, 0.55, 0.45, 0.35, 0.3, 0.2)), 3200) * flutter(DRIVE, 31, 0.55) * line([(0, 0), (0.05, 1), (DRIVE - 0.08, 1), (DRIVE, 0)], DRIVE)
    teeth = crackle(DRIVE, line([(0, 200), (0.2, 420), (DRIVE, 420)], DRIVE), 830, 3000, 1.0)
    wheels = [(clack(1.0 + 0.1 * (n % 3), 831 + n % 5, 0.6), 0.5, n / 15.5) for n in range(int(DRIVE * 15.5))]
    drive = mix(DRIVE + 0.1, (motor, 0.3, 0), (teeth, 0.45, 0), *wheels)
    rubber = lambda top, seconds, seed: squeak([(0, 620), (0.04, top), (seconds * 0.7, top * 0.92), (seconds, 640)], seconds, seed, (1, 0.8, 0.5, 0.35, 0.2))
    found = mix(0.6, (rubber(1180, 0.14, 836), 0.8, 0), (rubber(1320, 0.26, 838), 1, 0.19), (gust(0.12, 840, [(0, 1200), (0.12, 2400)], [(0, 0), (0.08, 1), (0.12, 0)]), 0.4, 0.46))
    down = filtered(tone(curve([(0, 330), (0.6, 62)], 0.6), (1, 0.8, 0.7, 0.55, 0.45, 0.35, 0.3)), 2600) * flutter(0.6, ramp(34, 9, 0.6), 0.75) * line([(0, 1), (0.45, 0.7), (0.6, 0)], 0.6)
    broken = mix(0.85, (tin(0.3, 841, 0.6), 0.6, 0), (clack(1.5, 842), 0.7, 0), (down, 0.45, 0.03), *falling(843, 6, 0.5, lambda s, seed: clack(1.1 * s, seed) * 0.6))
    return drive, room(found, 0.05, 0.1), room(soften(broken, 1.4), 0.06, 0.12)


# --- Playback: it switches on after landing, and someone shoots it -------------------------------------------------
# Only whoever is close hears that it switches on. It is over before the fake sounds start.

def playback_a():
    """Tin radio: a knob that clicks, and a short crackle. When shot, it searches for a station and dies."""
    warm = static(0.3, 850, [(0, 900), (0.3, 2400)]) * line([(0, 0), (0.02, 1), (0.16, 0.5), (0.3, 0)], 0.3)
    on = mix(LAND_DELAY - 0.02, (clack(1.2, 852), 0.9, 0), (clack(0.9, 853), 0.5, 0.05), (warm, 0.35, 0.07), (glide([(0, 420), (0.2, 640)], 0.2, HOLLOW) * line([(0, 0), (0.05, 1), (0.2, 0)], 0.2), 0.3, 0.09))
    dying = static(0.5, 854, [(0, 2600), (0.2, 900), (0.3, 1900), (0.5, 400)]) * line([(0, 0), (0.05, 0.5), (0.2, 0.8), (0.21, 0.05), (0.27, 0.05), (0.28, 0.7), (0.5, 0)], 0.5)
    whine = glide([(0, 1500), (0.2, 640), (0.28, 900), (0.5, 170)], 0.5, HOLLOW) * line([(0, 0.8), (0.2, 0.7), (0.21, 0), (0.27, 0), (0.28, 0.7), (0.5, 0)], 0.5)
    broken = mix(0.7, (tin(0.3, 856, 0.8), 0.5, 0), (clack(1.7, 857), 0.6, 0), (dying, 0.35, 0.01), (whine, 0.6, 0), (clack(1.2, 858), 0.3, 0.5))
    return on, room(broken, 0.05, 0.1)


def playback_b():
    """Amplifier: a plug goes in, with a soft pop and a hum. When shot, it squeals and pops."""
    hum = tone(np.full(int(0.34 * SR), 116.5), (0.4, 1, 0.5, 0.8, 0.4, 0.5, 0.3, 0.3)) * line([(0, 0), (0.03, 1), (0.2, 0.7), (0.34, 0)], 0.34)
    on = mix(LAND_DELAY - 0.02, (clack(1.5, 860), 0.6, 0), (thump(0.2, 230, 120, 0.03), 0.9, 0.08), (clack(1.0, 861, 0.5), 0.35, 0.08), (filtered(hum, 1400), 0.22, 0.1))
    squeal = glide([(0, 900), (0.1, 1480), (0.32, 1560), (0.42, 300)], 0.42, (1, 0.35, 0.3, 0.1)) * flutter(0.42, 23, 0.3) * line([(0, 0), (0.06, 0.5), (0.3, 1), (0.42, 0)], 0.42)
    broken = mix(0.75, (knock(1.6, 862), 0.7, 0), (clack(1.6, 863), 0.5, 0), (squeal, 0.45, 0.02), (thump(0.25, 260, 150, 0.03), 0.45, 0.42), (crackle(0.25, line([(0, 1400), (0.25, 0)], 0.25), 864, 2600), 0.5, 0.42))
    return on, room(soften(broken, 1.7), 0.06, 0.12)


def playback_c():
    """Toy robot: two small, happy blips. When shot, the blips tumble over each other."""
    # Lower than the bomb, and never two even ones.
    blip = lambda a, b, seconds: glide([(0, a), (seconds, b)], seconds, HOLLOW) * line([(0, 0), (0.004, 1), (seconds * 0.7, 0.8), (seconds, 0)], seconds)
    on = mix(LAND_DELAY - 0.02, (clack(1.1, 870), 0.6, 0), (blip(440, 520, 0.09), 0.5, 0.05), (blip(587, 880, 0.17), 0.6, 0.18))
    r = np.random.default_rng(871)
    tumble = [(blip(f * r.uniform(0.95, 1.05), f * r.uniform(0.6, 1.3), 0.055 + 0.008 * n), 0.65 - 0.04 * n, 0.03 + 0.062 * n) for n, f in enumerate((880, 660, 990, 587, 700, 440, 520, 294))]
    broken = mix(0.85, (tin(0.3, 872, 0.7), 0.5, 0), (clack(1.5, 873), 0.6, 0), *tumble, (blip(262, 92, 0.24), 0.7, 0.54))
    return on, room(broken, 0.05, 0.1)


# --- Multitask: five mice are let go, and one grabs an enemy -----------------------------------------------------

def zips(seed, starts, pitches):
    """Five mice that shoot away, one just after the other."""
    layers = []
    for n, (at, f) in enumerate(zip(starts, pitches)):
        whirr = filtered(tone(curve([(0, f), (0.12, f * 2.1), (0.55, f * 1.7)], 0.55), (1, 0.7, 0.6, 0.45, 0.35, 0.25)), 3000) * flutter(0.55, 29 + 2 * n, 0.6) * line([(0, 0), (0.04, 1), (0.55, 0)], 0.55)
        layers += [(whirr, 0.3, at), (clack(0.9 + 0.08 * n, seed + n), 0.6, at)]
    return layers


def multitask_a():
    """Large key: five quick turns of a ratchet, and all mice shoot away. An enemy hears tin teeth that snap shut."""
    turns = []
    for n in range(5):
        at = 0.1 * n
        turns += [(clack(1.9 - 0.12 * n, 880 + n), 0.8 + 0.06 * n, at), (clack(1.2, 885 + n, 0.6), 0.4, at + 0.045)]
    strain = filtered(glide([(0, 140), (0.5, 330)], 0.5, (1, 0.7, 0.5, 0.4, 0.3)), 1500) * line([(0, 0), (0.1, 0.3), (0.45, 1), (0.5, 0)], 0.5)
    start = mix(1.5, *turns, (strain, 0.25, 0), (thump(0.3, 190, 85, 0.05), 0.9, 0.52), (boing(0.7, 180, 0.12, 890), 0.35, 0.52), *zips(891, (0.53, 0.58, 0.63, 0.68, 0.73), (150, 165, 140, 175, 158)))
    snap = lambda s, seed: mix(0.2, (clack(s, seed), 1, 0), (tin(0.2, seed + 1, 0.6), 0.35, 0))
    ticks = [(clack(0.75 if n % 2 else 0.95, 900 + n % 4), 0.35 * (1 - n / 16), 0.24 + n / 21) for n in range(12)]
    held = mix(0.95, (thump(0.25, 180, 80, 0.04), 0.9, 0), (snap(1.5, 904), 0.8, 0), (snap(1.8, 906), 0.9, 0.09), (squeak([(0, 900), (0.05, 1500), (0.12, 1100)], 0.12, 908), 0.35, 0.12), *ticks)
    return room(soften(start, 1.5), 0.1, 0.18), room(held, 0.05, 0.1)


def drum(size, seed):
    """A toy drum of tin."""
    return mix(0.25, (thump(0.2, 480 / size, 300 / size, 0.026), 0.8, 0), (band(0.12, seed, 2100 / size, 0.014, 0.6, 0.002), 0.3, 0), (tin(0.2, seed + 1, 0.8 * size), 0.18, 0))


def multitask_b():
    """Tin drum: a toy drummer who counts in five mice. An enemy hears a short roll that stumbles."""
    rolls = [(drum(1.0, 910 + n % 4), 0.3 + 0.03 * n, 0.045 * n) for n in range(9)]
    beats = [(drum(s, 916 + n), v, 0.42 + 0.115 * n) for n, (s, v) in enumerate(((1.25, 0.8), (1.1, 0.8), (1.0, 0.85), (0.88, 0.9), (0.75, 1.1)))]
    start = mix(1.6, *rolls, *beats, *zips(922, (0.88, 0.92, 0.96, 1.0, 1.04), (150, 165, 140, 175, 158)))
    held = mix(0.9, (drum(1.7, 930), 1.2, 0), *[(drum(1.2 + 0.06 * n, 931 + n), 0.75 - 0.08 * n, at) for n, at in enumerate((0.13, 0.19, 0.26, 0.36, 0.49, 0.65))], (clack(1.7, 938), 0.4, 0))
    return room(soften(start, 1.5), 0.1, 0.18), room(soften(held, 1.8), 0.05, 0.1)


def multitask_c():
    """Clock shop: five clocks start one after the other, and all strike. An enemy hears a clock that runs wild."""
    strike = lambda f, seconds, half: ring(seconds, [(f, 1, half), (f * 2.0, 0.5, half * 0.7), (f * 2.76, 0.35, half * 0.45), (f * 5.4, 0.15, half * 0.2)])
    chimes = (523.3, 659.3, 784, 932.3, 1174.7)
    layers = []
    for n, f in enumerate(chimes):
        at = 0.085 * n
        layers += [(clack(1.6 - 0.18 * n, 940 + n), 0.7, at), (strike(f, 1.0, 0.13), 0.5, at)]
    layers += [(strike(f, 0.95, 0.16), 0.4, 0.5) for f in chimes]
    start = mix(1.6, *layers, (thump(0.35, 180, 82, 0.06), 0.9, 0.5), *[(x, v * 0.7, at) for x, v, at in zips(946, (0.52, 0.57, 0.62, 0.67, 0.72), (150, 165, 140, 175, 158))])
    wild, at = [], 0.0
    for n in range(11):
        wild.append((clack(1.5 if n % 2 else 1.2, 952 + n % 4), 0.55, at))
        at += 0.1 - 0.006 * n
    held = mix(0.95, (strike(311.1, 0.9, 0.12), 0.7, 0), (strike(329.6, 0.9, 0.12), 0.6, 0.03), (thump(0.25, 175, 80, 0.04), 0.8, 0), *wild)
    return room(soften(start, 1.5), 0.1, 0.18), room(held, 0.05, 0.1)


# --- Recovery: the plant grows, it heals, and someone shoots it ------------------------------------------------------

def drop(pitch, seconds=0.2, half=0.03):
    """A drop of water."""
    return glide([(0, pitch), (0.05, pitch * 1.9), (seconds, pitch * 2.2)], seconds, (1, 0.12)) * decay(seconds, half, 0.004)


def shard(size, seed):
    """A piece of a clay pot."""
    r = np.random.default_rng(seed)
    return ring(0.16, [(f / size * r.uniform(0.94, 1.06), v, h) for f, v, h in ((760, 1, 0.02), (1430, 0.8, 0.016), (2350, 0.5, 0.01), (3650, 0.3, 0.006))]) * 0.6 + band(0.16, seed, 1900 / size, 0.006, 0.6, 0.001) * 0.4


def shattered(seed):
    """A pot that falls apart. Several blows, because one short crack is like a shot."""
    return [(shard(1.9, seed), 0.8, 0), (shard(1.4, seed + 1), 0.8, 0.055), (shard(2.1, seed + 2), 0.9, 0.12), *[(x, v * 1.2, at + 0.1) for x, v, at in falling(seed + 3, 10, 0.55, lambda s, n: shard(s, n))]]


def leaves(seconds, seed, volumes, speed=24):
    return gust(seconds, seed, [(0, 2200), (seconds * 0.6, 3600), (seconds, 2600)], volumes, 0.6) * flutter(seconds, speed, 0.6)


def recovery_a():
    """Watering can: water runs into the pot, single drops while it heals, and the pot falls apart."""
    r = np.random.default_rng(960)
    pour = [(drop(f), v, at) for f, v, at in zip(r.uniform(330, 760, 26), r.uniform(0.25, 0.6, 26), np.sort(r.uniform(0.06, 0.75, 26)))]
    stream = gust(0.85, 961, [(0, 700), (0.85, 1500)], [(0, 0), (0.1, 1), (0.6, 0.8), (0.85, 0)], 0.9)
    up = sum(note(f, 0.7, 0.13, (1, 0.3, 0.12), 0.02) for f in (392, 587.3)) / 2
    start = mix(1.35, (shard(2.2, 962), 0.6, 0), (thump(0.2, 190, 110, 0.03), 0.5, 0), (stream, 0.55, 0.03), *pour, (up, 0.8, 0.62))
    heal = mix(2.0, *[(drop(f, 0.25, 0.04), v, at) for f, v, at in ((392, 1, 0), (523.3, 0.7, 0.31), (440, 0.9, 0.66), (587.3, 0.6, 0.94), (392, 1, 1.3), (659.3, 0.6, 1.58))])
    broken = mix(1.0, *shattered(963), (gust(0.5, 980, [(0, 900), (0.5, 400)], [(0, 0), (0.05, 1), (0.5, 0)], 0.8), 0.6, 0.03), *[(drop(f), 0.5, at) for f, at in ((520, 0.25), (410, 0.4), (330, 0.58))])
    return room(start, 0.08, 0.15), room(heal, 0.12, 0.25), room(soften(broken, 1.4), 0.07, 0.12)


def reed(pitch, seconds, half):
    """A small thumb piano of wood and metal."""
    return ring(seconds, [(pitch, 1, half), (pitch * 2.0, 0.2, half * 0.5), (pitch * 6.2, 0.12, 0.01)]) * np.minimum(clock(seconds) / 0.002, 1) + mix(seconds, (knock(1.2, int(pitch)), 0.18, 0))


def recovery_b():
    """Thumb piano: warm notes that climb up like a plant, two calm notes while it heals, and they fall with the pot."""
    climb = (261.6, 329.6, 392, 440, 523.3, 659.3)
    start = mix(1.35, (shard(2.2, 985), 0.4, 0), *[(reed(f, 0.8, 0.15), 0.6 + 0.07 * n, 0.03 + 0.085 * n) for n, f in enumerate(climb)], (reed(392, 0.8, 0.17), 0.5, 0.53))
    heal = mix(2.0, (reed(392, 0.9, 0.17), 1, 0), (reed(523.3, 0.9, 0.17), 0.8, 0.25), (reed(329.6, 0.9, 0.17), 0.9, 1.0), (reed(440, 0.75, 0.15), 0.8, 1.25))
    broken = mix(1.0, *shattered(986), *[(reed(f, 0.4, 0.06), 0.5, 0.08 + 0.09 * n) for n, f in enumerate((587.3, 466.2, 370, 277.2, 220))])
    return room(start, 0.1, 0.2), room(heal, 0.12, 0.25), room(soften(broken, 1.4), 0.07, 0.12)


def recovery_c():
    """Growing: a stem that stretches and leaves that unfold, a calm breath while it heals, and it is torn."""
    stretch = filtered(glide([(0, 130), (0.5, 390)], 0.5, (1, 0.8, 0.6, 0.5, 0.35, 0.25)), 1700) * flutter(0.5, ramp(24, 58, 0.5), 0.75) * line([(0, 0), (0.05, 0.6), (0.45, 1), (0.5, 0)], 0.5)
    pops = [(drop(300 + 70 * n, 0.12, 0.018), 0.55, 0.42 + 0.075 * n) for n in range(5)]
    start = mix(1.3, (shard(2.2, 1003), 0.5, 0), (stretch, 0.4, 0.03), (leaves(0.75, 1004, [(0, 0), (0.25, 0.4), (0.45, 1), (0.75, 0)]), 0.7, 0.2), *pops)
    warm = sum(tone(np.full(2 * SR, f), (1, 0.35, 0.15), 0.004, 5) for f in (329.6, 440, 659.3)) / 3
    heal = warm * (0.55 - 0.45 * np.cos(2 * np.pi * clock(2.0))) * 0.7 + 0.3 * leaves(2.0, 1005, [(0, 0.2), (0.5, 1), (1, 0.2), (1.5, 1), (2, 0.2)], 11)
    # One break after the other, until the stem gives way.
    rip = crackle(0.4, line([(0, 500), (0.25, 1700), (0.4, 0)], 0.4), 1006, 1700, 1.0)
    broken = mix(1.0, *shattered(1007), (rip, 0.6, 0.02), (leaves(0.6, 1024, [(0, 0.8), (0.15, 1), (0.6, 0)], 17), 0.7, 0.05))
    return room(start, 0.07, 0.12), room(heal, 0.1, 0.15), room(soften(broken, 1.4), 0.07, 0.12)


# --- Tangle: the cable is laid down, someone is caught, and someone shoots it ----------------------------------------

def flop(size, seed):
    """A loop of thick cable that falls on the ground."""
    return mix(0.2, (band(0.2, seed, 1300 / size, 0.014, 0.8, 0.004), 0.3, 0), (thump(0.12, 420 / size, 270 / size, 0.02, 0.003), 0.6, 0), (knock(1.1 * size, seed + 1), 0.35, 0))


def tangle_a():
    """Cable reel: loops that fall off the roll, a cable that pulls tight, and one that is cut."""
    loops = [(flop(1.0 + 0.12 * (n % 3), 1030 + 2 * n), 0.9 - 0.05 * n, 0.1 * n + 0.006 * n * n) for n in range(6)]
    slide = gust(0.7, 1044, [(0, 1300), (0.7, 800)], [(0, 0), (0.05, 0.7), (0.5, 0.8), (0.7, 0)], 0.9) * flutter(0.7, 10, 0.5)
    placed = mix(0.95, *[(x, v, at + 0.08) for x, v, at in loops], (slide, 0.7, 0), (clack(1.6, 1045), 0.4, 0.82))
    # Three loops close one after the other, each tighter.
    pulls = []
    for n, at in enumerate((0, 0.11, 0.21)):
        pulls += [(gust(0.16, 1046 + n, [(0, 700), (0.16, 2100 + 300 * n)], [(0, 0), (0.12, 1), (0.16, 0)]), 1.1, at), (pluck(0.5, 110 * 1.26 ** n, 1050 + n, 0.99, -0.3), 0.6, at + 0.12)]
    creak = filtered(glide([(0, 105), (0.45, 165)], 0.45, (1, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4)), 1500) * flutter(0.45, 27, 0.8) * line([(0, 0), (0.05, 1), (0.45, 0)], 0.45)
    caught = mix(1.0, (filtered(pluck(0.4, 92.5, 1049, 0.99, 0.4), 900) * np.minimum(clock(0.4) / 0.006, 1), 1.6, 0), *[(x, v * 0.75, at + 0.08) for x, v, at in pulls], (thump(0.25, 185, 95, 0.045), 0.8, 0.41), (creak, 0.4, 0.43))
    lash = gust(0.35, 1055, [(0, 2600), (0.35, 700)], [(0, 0), (0.03, 1), (0.35, 0)])
    broken = mix(0.8, (pluck(0.5, 155.6, 1056, 0.995, -0.5), 0.9, 0), (lash, 0.7, 0.04), *[(flop(1.1, 1057 + 2 * n), 0.7 - 0.12 * n, at) for n, at in enumerate((0.16, 0.27, 0.41))], (clack(1.5, 1064), 0.3, 0.3))
    return placed, room(soften(caught, 1.3), 0.06, 0.12), room(broken, 0.06, 0.12)


def tangle_b():
    """Vine: something that creeps over the ground, wraps around a leg, and is torn off."""
    creep = gust(0.85, 1070, [(0, 900), (0.4, 2100), (0.85, 1300)], [(0, 0), (0.1, 0.7), (0.6, 1), (0.85, 0)], 0.8) * flutter(0.85, ramp(9, 21, 0.85), 0.8)
    placed = mix(0.95, (creep, 1.0, 0), *[(drop(230 + 25 * n, 0.12, 0.015), 0.4, 0.12 + 0.15 * n) for n in range(5)])
    whip = lambda seed, top: gust(0.15, seed, [(0, 500), (0.11, top), (0.15, top * 0.6)], [(0, 0), (0.1, 1), (0.15, 0)])
    rubber = filtered(glide([(0, 150), (0.12, 370), (0.5, 300)], 0.5, (1, 0.8, 0.5, 0.45, 0.3, 0.2)), 1900) * flutter(0.5, ramp(48, 19, 0.5), 0.7) * line([(0, 0), (0.04, 1), (0.3, 0.6), (0.5, 0)], 0.5)
    caught = mix(1.0, (boing(0.35, 150, 0.06, 1071), 0.8, 0), (whip(1072, 2000), 0.9, 0.02), (whip(1073, 2500), 1.2, 0.1), (whip(1074, 3000), 1.3, 0.2), (rubber, 0.55, 0.28), (thump(0.25, 190, 88, 0.045), 1.1, 0.29), (leaves(0.5, 1075, [(0, 1), (0.5, 0)]), 0.4, 0.3))
    rip = crackle(0.5, line([(0, 900), (0.15, 2000), (0.5, 0)], 0.5), 1076, 1500, 1.0)
    broken = mix(0.8, (pluck(0.4, 185, 1079, 0.985, 0.5), 1.0, 0), (rip, 0.6, 0.05), (leaves(0.65, 1077, [(0, 0), (0.12, 1), (0.65, 0)], 15), 0.7, 0.02), (flop(1.3, 1078), 0.8, 0.12), (flop(1.1, 1080), 0.5, 0.3))
    return placed, room(soften(caught, 1.3), 0.06, 0.12), room(broken, 0.06, 0.12)


def mains(seconds, pitch):
    """Current that runs through a thick cable."""
    return filtered(tone(np.full(int(seconds * SR), float(pitch)), (0.6, 1, 0.5, 0.8, 0.4, 0.6, 0.3, 0.4, 0.2, 0.3)), 2200)


def tangle_c():
    """Power cable: a plug goes in and it hums, it buzzes around a leg, and ends with a short circuit."""
    placed = mix(0.95, (clack(1.3, 1093), 0.5, 0), (flop(1.2, 1090), 0.7, 0.05), (flop(1.0, 1092), 0.6, 0.16), (clack(1.9, 1094), 0.8, 0.3), (clack(1.4, 1095), 0.5, 0.34),
        (mains(0.55, 110) * line([(0, 0), (0.06, 1), (0.25, 0.6), (0.55, 0)], 0.55), 0.22, 0.36))
    gate = flutter(0.75, ramp(17, 11, 0.75), 0.9) * line([(0, 0), (0.01, 1), (0.5, 0.8), (0.75, 0)], 0.75)
    caught = mix(1.0, (thump(0.25, 230, 125, 0.035), 0.5, 0), (clack(1.8, 1096), 0.5, 0), (np.tanh(mains(0.75, 146.8) * 1.5) * gate, 0.6, 0.01), (crackle(0.75, np.full(int(0.75 * SR), 260.0), 1097, 3200) * gate, 0.5, 0.02), (flop(1.4, 1098), 0.7, 0.13))
    fizz = crackle(0.65, line([(0, 1500), (0.2, 700), (0.65, 0)], 0.65), 1100, 3600)
    dead = filtered(tone(curve([(0, 220), (0.45, 48)], 0.45), (0.6, 1, 0.5, 0.8, 0.4, 0.6)), 1800) * line([(0, 0.8), (0.3, 0.6), (0.45, 0)], 0.45) * flutter(0.45, ramp(30, 9, 0.45), 0.7)
    broken = mix(0.8, (fizz, 0.55, 0), (dead, 0.5, 0.02), (clack(1.6, 1101), 0.35, 0), (flop(1.2, 1102), 0.7, 0.2))
    return placed, room(soften(caught, 1.3), 0.06, 0.12), room(broken, 0.06, 0.12)


# --- Safe Mode: everyone close to her is protected, and it runs out ---------------------------------------------------

def pane(pitch, seconds, half):
    """A window of thick glass that rings softly."""
    return ring(seconds, [(pitch, 1, half), (pitch * 2.32, 0.4, half * 0.6), (pitch * 4.25, 0.2, half * 0.3)]) * np.minimum(clock(seconds) / 0.004, 1)


def safe_mode_a():
    """Greenhouse: windows that close one after the other and ring together. They open again when it ends."""
    windows = (293.7, 370, 440, 587.3, 740)
    start = mix(1.8, *[(x, v, at) for n, f in enumerate(windows) for x, v, at in ((pane(f, 1.2, 0.2), 0.55, 0.09 * n), (clack(2.0 - 0.15 * n, 1110 + n, 0.6), 0.35, 0.09 * n))],
        (thump(0.4, 175, 78, 0.06), 1.0, 0.45), *[(pane(f, 1.3, 0.24), 0.3, 0.45) for f in windows], (clack(2.4, 1116), 0.4, 0.45))
    end = mix(1.0, *[(x, v, at) for n, f in enumerate((587.3, 415.3, 293.7)) for x, v, at in ((pane(f, 0.7, 0.1), 0.7 - 0.08 * n, 0.12 * n), (clack(1.5 + 0.2 * n, 1118 + n, 0.6), 0.35, 0.12 * n))])
    return room(soften(start, 1.4), 0.14, 0.22), room(end, 0.1, 0.18)


def safe_mode_b():
    """Safe start: an old computer that starts again: a click, a fan, and a warm chord. It switches off when it ends."""
    warm = lambda f, seconds: filtered(tone(np.full(int(seconds * SR), float(f)), (1, 0.7, 0.5, 0.4, 0.25, 0.2), 0.003, 5), curve([(0, 500), (0.35, 2600), (seconds, 900)], seconds))
    swell = sum(warm(f, 1.45) for f in (146.8, 220, 293.7, 370, 493.9)) / 5 * line([(0, 0), (0.12, 0.6), (0.4, 1), (0.8, 0.8), (1.45, 0)], 1.45)
    fan = gust(1.2, 1130, [(0, 250), (0.6, 900), (1.2, 800)], [(0, 0), (0.4, 0.8), (1.2, 0)], 1.0)
    start = mix(1.75, (clack(2.2, 1131), 0.8, 0), (thump(0.25, 180, 88, 0.04), 0.8, 0), (fan, 0.5, 0.03), (swell, 1.6, 0.1), (note(740, 0.7, 0.13, (1, 0.35, 0.15), 0.006), 0.35, 0.36), (note(987.8, 0.9, 0.17, (1, 0.3, 0.1), 0.006), 0.35, 0.5))
    fall = filtered(tone(curve([(0, 293.7), (0.15, 280), (0.65, 73)], 0.65), (1, 0.7, 0.5, 0.4, 0.25)), 1800) * line([(0, 0), (0.02, 1), (0.4, 0.6), (0.65, 0)], 0.65)
    end = mix(0.95, (note(740, 0.4, 0.07, (1, 0.35, 0.15), 0.005), 0.5, 0), (fall, 0.55, 0.05), (clack(2.0, 1133), 0.5, 0.62))
    return room(soften(start, 1.3), 0.1, 0.18), room(end, 0.08, 0.12)


def safe_mode_c():
    """Singing bowl: one deep, calm stroke that surrounds everyone. A hand on the edge ends it."""
    def bowl(seconds, half):
        t = clock(seconds)
        # Two tones that are almost the same float against each other.
        pairs = ((220, 3.1, 0.8, 1), (601, 4.3, 0.9, 0.75), (1130, 5.1, 0.5, 0.5), (1776, 6.0, 0.25, 0.3))
        return sum(v * (np.sin(2 * np.pi * f * t) + 0.8 * np.sin(2 * np.pi * (f + d) * t)) / 1.8 * 0.5 ** (t / (half * h)) for f, d, v, h in pairs) * np.minimum(t / 0.006, 1)
    rising = backwards(bowl(0.35, 0.1)) * line([(0, 0), (0.3, 0.6), (0.35, 0)], 0.35)
    start = mix(2.0, (rising, 0.4, 0), (bowl(1.65, 0.42), 1.0, 0.3), (thump(0.4, 190, 110, 0.05, 0.005), 0.5, 0.3), (leaves(0.8, 1140, [(0, 0), (0.3, 1), (0.8, 0)], 13), 0.25, 0.1))
    touched = bowl(0.9, 0.35) * line([(0, 0.8), (0.3, 0.7), (0.42, 0.05), (0.9, 0)], 0.9)
    end = mix(0.95, (touched, 1.0, 0), (push(0.2, 1141, 500, 0.025, 0.01), 0.45, 0.34))
    return room(soften(start, 1.2), 0.14, 0.2), room(end, 0.08, 0.12)


# --- the page ------------------------------------------------------------------------------------------------------

# Like SOUNDS in trial_ping_patch.py.
SOUNDS = [
    ("mouse", "Mouse", "Byte", [
        ("MouseDrive", "it drives", 0, -21), ("MouseFound", "it finds an enemy", 2.1, -18), ("MouseBroken", "someone shoots it", 3.1, -19),
    ], [
        ("Wind-up toy", "Fast clockwork, two tin squeaks, and a spring that jumps out", mouse_a),
        ("Music box", "A small tune while it drives, a quick jump upwards, and teeth that break off", mouse_b),
        ("Friction motor", "A toy car that was pulled back, a rubber squeak, and a flywheel that runs down", mouse_c),
    ]),
    ("playback", "Playback", "Byte", [("Playback", "it lands and switches on, before the fake sounds start", 0, -23), ("PlaybackBroken", "someone shoots it", 0.9, -19)], [
        ("Tin radio", "A knob that clicks and a short crackle, and a radio that dies", playback_a),
        ("Amplifier", "A plug goes in with a soft pop and a hum, and it squeals when it breaks", playback_b),
        ("Toy robot", "Two small, happy blips that tumble over each other when it breaks", playback_c),
    ]),
    ("multitask", "Multitask", "Byte", [("Multitask", "five mice are let go", 0, -16), ("Grabbed", "what an enemy hears when a mouse holds on", 2.1, -19)], [
        ("Large key", "Five quick turns of a ratchet and all mice shoot away, and tin teeth that snap shut", multitask_a),
        ("Tin drum", "A toy drummer who counts in five mice, and a roll that stumbles", multitask_b),
        ("Clock shop", "Five clocks that start one after the other and strike, and a clock that runs wild", multitask_c),
    ]),
    ("recovery", "Recovery", "Branch", [
        ("Recovery", "the plant grows", 0, -18), ("RecoveryHeal", "it heals", 1.7, -25), ("RecoveryBroken", "someone shoots it", 4.0, -18),
    ], [
        ("Watering can", "Water that runs into the pot, single drops, and a pot that falls apart", recovery_a),
        ("Thumb piano", "Warm notes that climb up, two calm notes, and they fall with the pot", recovery_b),
        ("Growing", "A stem that stretches and leaves that unfold, a calm breath, and it is torn", recovery_c),
    ]),
    ("tangle", "Tangle", "Branch", [
        ("Tangle", "the cable is laid down", 0, -23), ("Tangled", "an enemy is caught", 1.3, -18), ("TangleBroken", "someone shoots it", 2.7, -20),
    ], [
        ("Cable reel", "Loops that fall off the roll, a cable that pulls tight, and one that is cut", tangle_a),
        ("Vine", "Something that creeps over the ground, wraps around a leg, and is torn off", tangle_b),
        ("Power cable", "A plug and a hum, a buzz around the leg, and a short circuit", tangle_c),
    ]),
    ("safe_mode", "Safe Mode", "Branch", [("SafeMode", "everyone close to her is protected", 0, -16), ("SafeModeEnd", "it runs out", 2.4, -21)], [
        ("Greenhouse", "Glass windows that close one after the other and ring together, and open again", safe_mode_a),
        ("Safe start", "An old computer that starts again with a warm chord, and switches off", safe_mode_b),
        ("Singing bowl", "One deep, calm stroke that surrounds everyone, and a hand that ends it", safe_mode_c),
    ]),
]


if __name__ == "__main__":
    page = PAGE.replace("Ping and Patch", "Byte and Branch").replace("h2.Ping { color: #5FE3C0; }", "h2.Byte { color: #FDCBF8; }").replace("h2.Patch { color: #F08DB6; }", "h2.Branch { color: #7CCB34; }")
    write_trial(OUT, SOUNDS, page, "bb")
