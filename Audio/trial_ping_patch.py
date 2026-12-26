"""The trial for the abilities of Ping and Patch: three versions of six abilities. No recordings are used.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/trial_ping_patch.py -- <picture folder>

Writes Audio/trial_ping_patch/*.wav and Audio/trial_ping_patch/listen.html. With a picture folder, it also draws the
sounds there (time from left to right, low tones at the bottom), for checking.
The same script always gives the same files.

Ping sounds like signals and radio. Patch sounds like a workshop and a sewing box.
Each version plays every moment of its ability after each other. The names of the moments are those in SoundConfig.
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
from trial_match import HOLLOW, level, note  # noqa: E402

OUT = Path(__file__).resolve().parent / "trial_ping_patch"

# From AbilityConfig: how long a Barrier unfolds, and how long the wave of a Packet Loss travels.
UNFOLD = 1.0
WAVE = 3.0


def glide(points, seconds, harmonics=(1,)):
    return tone(curve(points, seconds), harmonics)


def flutter(seconds, speed, depth=0.8):
    """Goes up and down in volume. speed: times per second, a number or an array."""
    phase = 2 * np.pi * np.cumsum(np.broadcast_to(np.asarray(speed, float), int(seconds * SR))) / SR
    return 1 - depth * (0.5 + 0.5 * np.cos(phase))


def pluck(seconds, pitch, seed, damping=0.996, bend=0.0):
    """A plucked wire. bend: how much higher it starts, because it was pulled tight."""
    length = int(SR / pitch)
    start = filtered(np.random.default_rng(seed).uniform(-1, 1, length), 5000)
    out = start.tolist()
    for index in range(int(seconds * SR * (1 + abs(bend))) + 2):
        out.append(damping * 0.5 * (out[index] + out[index + 1]))
    out = np.array(out)
    if bend:
        t = clock(seconds)
        out = np.interp(np.cumsum(1 + bend * 0.5 ** (t / 0.05)), np.arange(len(out)), out)
    out = out[: int(seconds * SR)]
    return out / np.max(np.abs(out)) * np.minimum(clock(seconds) / 0.0005, 1)


def knock(size, seed):
    """A piece of wood that is hit."""
    d = 0.14
    r = np.random.default_rng(seed)
    modes = [(410, 1, 0.018), (690, 0.8, 0.014), (1130, 0.5, 0.009), (1720, 0.3, 0.006)]
    return ring(d, [(f / size, v * r.uniform(0.6, 1.2), h) for f, v, h in modes]) * 0.6 + band(d, seed, 1500 / size, 0.004, 0.6) * 0.5


def static(seconds, seed, pitches):
    """What a radio makes between two stations."""
    x = filtered(noise(seconds, seed), curve(pitches, seconds), 1.2, "band")
    return x * 2 + 0.5 * crackle(seconds, np.full(int(seconds * SR), 500.0), seed + 1, 3000)


# --- Pulse: it scans, a scanned enemy is told, and someone shoots it ------------------------------------------

def pulse_a():
    """Sonar: one round, clear tone that comes back from the walls."""
    def call(pitch, seconds, half):
        return note(pitch, seconds, half, (1, 0.25, 0.1), 0.003)
    # Lower than the ticks of a Strobe or a scanner that hits a wall.
    scan = mix(1.4, (call(830.6, 1.3, 0.14), 1, 0),
        (filtered(call(830.6, 0.9, 0.12), 1300), 0.45, 0.2), (filtered(call(830.6, 0.8, 0.1), 950), 0.25, 0.4))
    told = mix(0.85, (call(830.6, 0.3, 0.04), 0.8, 0), (call(830.6, 0.3, 0.04), 0.8, 0.12), (call(415.3, 0.6, 0.12), 1.2, 0.24))
    down = glide([(0, 830.6), (0.05, 740), (0.3, 160), (0.4, 150)], 0.4, (1, 0.5, 0.3)) * decay(0.4, 0.1, 0.002)
    broken = mix(0.6, (clack(1.1, 201, 1.3), 0.6, 0), (down, 1.0, 0.005), (crackle(0.4, line([(0, 1500), (0.3, 0), (0.4, 0)], 0.4), 202, 4200), 0.6, 0))
    return room(scan, 0.16, 0.3), room(told, 0.06, 0.15), broken


def pulse_b():
    """Radio: it searches between the stations and finds one, with three notes that rise like her three bars."""
    radio = lambda x: filtered(filtered(x, 3400), 420, 0.7, "high")
    bars = lambda pitches, gap: [(note(f, 0.35, 0.05, HOLLOW, 0.003), 0.7 + 0.15 * n, n * gap) for n, f in enumerate(pitches)]
    search = static(0.34, 210, [(0, 700), (0.16, 3200), (0.34, 1500)]) * line([(0, 0), (0.004, 1), (0.28, 0.7), (0.34, 0)], 0.34)
    whistle = glide([(0, 2700), (0.14, 700), (0.24, 1500), (0.34, 740)], 0.34) * line([(0, 0), (0.02, 0.5), (0.3, 0.5), (0.34, 0)], 0.34)
    scan = mix(1.1, (search, 0.6, 0), (whistle, 0.5, 0), *[(x, v, 0.32 + at) for x, v, at in bars((587.3, 740, 987.8), 0.085)])
    told = mix(0.75, (static(0.12, 212, [(0, 1500), (0.12, 2500)]) * line([(0, 1), (0.12, 0)], 0.12), 0.5, 0),
        *[(x, v, 0.05 + at) for x, v, at in bars((987.8, 740, 587.3), 0.075)])
    burst = static(0.4, 214, [(0, 3500), (0.4, 500)]) * line([(0, 1), (0.22, 0.8), (0.235, 0), (0.29, 0), (0.295, 0.5), (0.34, 0), (0.4, 0)], 0.4)
    fall = glide([(0, 1500), (0.22, 420), (0.4, 380)], 0.4, HOLLOW) * line([(0, 0), (0.004, 1), (0.22, 0.8), (0.235, 0), (0.29, 0), (0.295, 0.6), (0.36, 0), (0.4, 0)], 0.4)
    broken = mix(0.5, (clack(1.2, 216), 0.5, 0), (burst, 0.3, 0.005), (fall, 0.8, 0.005))
    return room(radio(scan), 0.08, 0.2), radio(told), broken


def pulse_c():
    """Scanner: it turns around with quick ticks, and its glass eye sweeps past."""
    ticks = [(clack(0.62 - 0.03 * n, 220 + n, 1.2), 0.45 + 0.05 * n, 0.032 * n) for n in range(9)]
    sweep = glide([(0, 600), (0.4, 3600), (0.7, 3600)], 0.7, (1, 0.3)) * line([(0, 0), (0.05, 0.4), (0.38, 1), (0.7, 0)], 0.7)
    glass = ring(0.8, [(2637, 1, 0.12), (3951, 0.6, 0.09), (6271, 0.3, 0.05)])
    scan = mix(1.2, *ticks, (sweep, 0.22, 0.03), (glass, 0.45, 0.4))
    # The shutter of a camera.
    told = mix(0.75, (clack(0.95, 230), 0.3, 0), (clack(1.2, 231), 0.35, 0.07), (note(1318.5, 0.3, 0.05, (1, 0.3)), 0.7, 0.07), (note(987.8, 0.5, 0.09, (1, 0.3)), 0.9, 0.19))
    r = np.random.default_rng(232)
    shards = [(ring(0.25, [(f, 1, 0.025), (f * 1.51, 0.5, 0.015)]), r.uniform(0.1, 0.35), at)
        for f, at in zip(r.uniform(2300, 6800, 14), np.sort(r.uniform(0, 0.28, 14)))]
    broken = mix(0.6, (clack(1.0, 233, 1.4), 1, 0), (band(0.15, 234, 4200, 0.02, 0.6), 0.5, 0), *shards)
    return room(scan, 0.1, 0.2), room(told, 0.05, 0.12), broken


# --- Jolt: it goes off, and everyone close to it shakes ------------------------------------------------------

def jolt_a():
    """Spring: a heavy thud, and a large spring that keeps wobbling."""
    d = 1.5
    spring = ring(d, [(98, 0.9, 0.26), (226, 1, 0.24), (415, 0.8, 0.2), (647, 0.6, 0.15), (916, 0.4, 0.1)], bend=0.4, bend_half=0.05, shake=0.12)
    return soften(mix(d,
        (thump(0.5, 150, 52, 0.09, 0.002), 1.1, 0),
        (band(0.1, 240, 1400, 0.01, 0.6), 0.6, 0),
        (spring * flutter(d, np.linspace(17, 8, int(d * SR)), 0.75), 0.55, 0.012),
    ), 1.6),


def jolt_b():
    """Phone: buzzes like a huge phone that dances over a table."""
    d = 1.5
    gate = line([(0, 0), (0.006, 1), (0.36, 1), (0.375, 0), (0.47, 0), (0.476, 0.9), (0.8, 0.8), (0.815, 0), (0.91, 0), (0.916, 0.6), (1.3, 0), (d, 0)], d)
    t = clock(d)
    motor_ = np.tanh(tone(np.full(len(t), 158.0), (1, 0.5, 0.7, 0.3, 0.45, 0.2, 0.3)) * 1.6)
    # The table answers with every turn of the motor.
    rattle = filtered(noise(d, 241), 1250, 0.9, "band") * np.maximum(np.sin(2 * np.pi * 79 * t), 0) ** 6
    return soften(mix(d,
        (thump(0.3, 170, 70, 0.05, 0.002), 1.1, 0),
        (clack(1.8, 242), 0.5, 0),
        (motor_ * gate, 0.42, 0.02),
        (rattle * gate, 2.6, 0.02),
    ), 1.5),


def jolt_c():
    """Quake: a low hit that shakes the ground, and everything loose rattles along."""
    d = 1.5
    layers = []
    for number in range(9):
        at = 0.125 * number + 0.004 * number * number
        fade = 0.86 ** number
        # The ground, and the pots and pans on the shelf.
        layers += [(thump(0.16, 155, 78, 0.03, 0.004), 1.1 * fade, at), (knock(2.2, 243 + number), 0.55 * fade, at + 0.004),
            (clack(1.5 + 0.25 * (number % 3), 253 + number, 0.6), 0.5 * fade, at + 0.045), (clack(1.2, 263 + number, 0.6), 0.25 * fade, at + 0.08)]
    return soften(mix(d, *layers), 1.5),


# --- Packet Loss: a wave that is loud, easy to follow, and as long as it travels --------------------------------

def gaps(seconds, seed, start, end):
    """Pieces that are missing, and more of them towards the end. start, end: the part that is missing, from 0 to 1."""
    r = np.random.default_rng(seed)
    out = np.ones(int(seconds * SR))
    at = 0.12
    while at < seconds:
        size = r.uniform(0.03, 0.075)
        if r.random() < start + (end - start) * at / seconds:
            out[int(at * SR) : int((at + size) * SR)] = 0.04
        at += size
    # Without this, every edge would click.
    soft = np.ones(int(0.003 * SR))
    return np.convolve(out, soft / len(soft), "same")


def wave_body(seconds, seed, volume=1.0):
    """The wave itself: low air that rolls on. All versions share it, so the direction can always be heard."""
    air_ = filtered(noise(seconds, seed), curve([(0, 1400), (0.3, 700), (seconds, 260)], seconds), 0.7)
    return air_ * line([(0, 0), (0.02, 1), (0.5, 0.8), (seconds - 0.4, 0.5), (seconds, 0)], seconds) * volume


def packet_loss_a():
    """Bad connection: a full chord that breaks up until nothing is left."""
    d = WAVE + 0.2
    chord_ = sum(tone(np.full(int(d * SR), f), (1, 0.7, 0.55, 0.4, 0.3, 0.2, 0.15)) for f in (220, 277.2, 329.6, 440)) / 4
    chord_ = filtered(chord_, curve([(0, 5000), (1, 3200), (d, 900)], d)) * line([(0, 0), (0.004, 1), (1.8, 0.8), (d - 0.2, 0.2), (d, 0)], d)
    # Now and then a piece is repeated, like a voice that hangs.
    piece = int(0.045 * SR)
    for at in (0.55, 1.2, 1.75, 2.2):
        first = int(at * SR)
        chord_[first : first + 4 * piece] = np.tile(chord_[first : first + piece] * np.hanning(piece) ** 0.25, 4)
    return room(soften(mix(d, (thump(0.4, 200, 60, 0.08), 0.8, 0), (chord_ * gaps(d, 250, 0.15, 0.75), 0.8, 0), (wave_body(d, 251), 1.3, 0)), 1.5), 0.05, 0.12),


def packet_loss_b():
    """Dial-up: two machines that warble at each other and drown in noise."""
    d = WAVE + 0.2
    r = np.random.default_rng(252)
    # Jumps between two tones, 28 times per second.
    jumps = np.repeat(r.integers(0, 2, int(d * 28) + 1), SR // 28 + 1)[: int(d * SR)]
    low = tone(np.where(jumps > 0, 1180.0, 860.0), (1, 0.2, 0.1))
    high = tone(np.where(jumps[::-1] > 0, 2050.0, 1640.0), (1, 0.2))
    talk = low * line([(0, 0), (0.004, 1), (1.4, 0.7), (2.4, 0), (d, 0)], d) + 0.6 * high * line([(0, 0), (0.45, 0), (0.46, 1), (1.6, 0.6), (2.5, 0), (d, 0)], d)
    hiss = filtered(noise(d, 253), curve([(0, 1800), (1.5, 2600), (d, 700)], d), 0.9, "band") * line([(0, 0), (0.9, 0.1), (1.7, 1), (2.6, 0.5), (d, 0)], d)
    return room(soften(mix(d, (thump(0.4, 200, 60, 0.08), 0.8, 0), (talk, 0.3, 0), (hiss, 1.0, 0), (wave_body(d, 254), 1.6, 0)), 1.4), 0.05, 0.12),


def packet_loss_c():
    """Pulse wave: heavy, even beats that roll away and get lower, like a generator that is overloaded."""
    d = WAVE + 0.2
    layers = [(wave_body(d, 255, 1.2), 1.3, 0)]
    for number in range(12):
        at = number * 0.25
        f = 330 * 0.9 ** number
        beat = glide([(0, f * 1.7), (0.05, f), (0.34, f * 0.8)], 0.34, (1, 0.7, 0.55, 0.4, 0.3, 0.2)) * decay(0.34, 0.07, 0.004)
        layers.append((filtered(beat, 3600 * 0.88 ** number + 300), 0.95 * 0.95 ** number, at))
    return room(soften(mix(d, (thump(0.5, 180, 50, 0.1), 0.9, 0), *layers), 1.8), 0.08, 0.18),


# --- Tripwire: placed, Patch's team hears that someone crosses it, and that enemy is told -----------------------

def tripwire_a():
    """String: wire that runs off the spool, is pulled tight and rings when someone touches it."""
    run = [(clack(0.7 + 0.02 * n, 260 + n, 0.6), 0.4, 0.045 * n + 0.002 * n * n) for n in range(7)]
    placed = mix(1.0, *run, (pluck(0.6, 392, 268, 0.993, -0.25), 0.7, 0.42))
    alarm = mix(1.1, (pluck(0.9, 784, 269, 0.997), 0.8, 0), (pluck(0.8, 1174.7, 270, 0.998), 0.9, 0.09), (pluck(0.8, 784, 271, 0.997), 0.6, 0.27), (pluck(0.8, 1174.7, 272, 0.998), 0.8, 0.36))
    # Without its bright start, which was like a shot.
    low = lambda pitch, seed: filtered(pluck(0.85, pitch, seed, 0.997, 0.3), 1300) * decay(0.85, 0.16, 0.006)
    told = mix(0.9, (low(146.8, 273), 1, 0), (low(220, 274), 0.8, 0.05), (low(146.8, 275), 0.7, 0.2))
    return room(placed, 0.05, 0.1), room(alarm, 0.1, 0.2), room(told, 0.05, 0.1)


def bell(pitch, seconds, half):
    return ring(seconds, [(pitch, 1, half), (pitch * 1.19, 0.5, half * 0.7), (pitch * 2.0, 0.6, half * 0.6), (pitch * 2.74, 0.4, half * 0.35), (pitch * 4.1, 0.2, half * 0.2)])


def tripwire_b():
    """Shop bell: the small bell above the door of his workshop."""
    zip_ = filtered(noise(0.35, 280), curve([(0, 1200), (0.35, 3800)], 0.35), 1.5, "band") * line([(0, 0), (0.05, 0.6), (0.3, 1), (0.35, 0)], 0.35) * flutter(0.35, 42, 0.8)
    placed = mix(0.9, (zip_, 1.6, 0), (clack(1.2, 281), 0.8, 0.36), (bell(1660, 0.45, 0.06), 0.18, 0.37))
    hits = [(0, 1), (0.085, 0.6), (0.19, 0.8), (0.29, 0.45), (0.42, 0.5), (0.56, 0.25)]
    alarm = mix(1.2, (clack(1.0, 282), 0.4, 0), *[(bell(1660 * (1 if n % 2 == 0 else 1.122), 0.6, 0.12), 0.5 * v, at) for n, (at, v) in enumerate(hits)])
    told = mix(0.9, (thump(0.25, 190, 75, 0.04), 1, 0), (clack(1.9, 283), 0.5, 0), *[(filtered(bell(830, 0.6, 0.1), 1500), 0.5 * v, at + 0.03) for at, v in hits[:4]])
    return placed, room(alarm, 0.1, 0.18), room(told, 0.06, 0.12)


def stitches(count, speed, seed, size=1.0, rise=0.0):
    """A sewing machine: the needle goes down and the wheel comes round."""
    d = count / speed + 0.15
    layers = []
    for n in range(count):
        s = size * (1 - rise * n / count)
        layers += [(thump(0.05, 240 / s, 150 / s, 0.008), 0.5, n / speed), (clack(1.1 * s, seed + n % 3, 0.7), 0.5, n / speed), (clack(0.8 * s, seed + 5, 0.5), 0.25, (n + 0.45) / speed)]
    return mix(d, *layers)


def tripwire_c():
    """Sewing machine: a row of fast stitches, and the thread is cut."""
    snip = mix(0.2, (clack(0.6, 290, 1.5), 0.6, 0), (clack(0.52, 291, 1.5), 0.8, 0.05))
    placed = mix(0.9, (stitches(8, 17, 292), 0.8, 0), (snip, 0.9, 0.55))
    alarm = mix(1.1, (stitches(9, 25, 300, 0.95, 0.45), 0.8, 0), (note(1396.9, 0.6, 0.09, (1, 0.4, 0.2)), 0.45, 0.37), (note(1864.7, 0.6, 0.09, (1, 0.4, 0.2)), 0.35, 0.37))
    rip = filtered(noise(0.35, 306), curve([(0, 900), (0.35, 3400)], 0.35), 0.9, "band") * flutter(0.35, np.linspace(45, 110, int(0.35 * SR)), 0.9) * line([(0, 0), (0.01, 0.8), (0.3, 1), (0.35, 0)], 0.35)
    told = mix(0.8, (thump(0.25, 180, 75, 0.04), 1, 0), (rip, 2.0, 0.02), (knock(1.5, 307), 0.5, 0.36))
    return placed, room(alarm, 0.08, 0.15), told


# --- Barrier: it unfolds in one second, and is shot down --------------------------------------------------------

def falling(seed, count, seconds, piece):
    """Pieces that land, fewer and quieter towards the end."""
    r = np.random.default_rng(seed)
    times = np.sort(seconds * r.random(count) ** 1.5)
    return [(piece(r.uniform(0.8, 1.3), seed + n), r.uniform(0.25, 0.6) * (1 - 0.7 * at / seconds), 0.05 + at) for n, at in enumerate(times)]


def barrier_a():
    """Steel panels: they fold out one by one and lock."""
    def panel(size, seed):
        return mix(0.35, (clack(size, seed), 0.8, 0), (ring(0.35, [(310 / size * 2, 0.8, 0.05), (505 / size * 2, 0.6, 0.04), (870 / size * 2, 0.4, 0.03)]), 0.4, 0), (thump(0.15, 230 / size * 1.6, 110 / size * 1.6, 0.025), 0.6, 0))
    # A short squeak of the hinge before every panel.
    hinge = lambda f: filtered(glide([(0, f), (0.12, f * 1.35)], 0.12, (1, 0.6, 0.5, 0.3)) * np.random.default_rng(310).uniform(0.4, 1, int(0.12 * SR)), 3000) * line([(0, 0), (0.05, 1), (0.12, 0)], 0.12)
    layers = []
    for n, at in enumerate((0.0, 0.32, 0.64)):
        layers += [(panel(1.7 + 0.15 * n, 311 + n), 0.75 + 0.08 * n, at), (hinge(640 + 70 * n), 0.12, at + 0.17)]
    up = mix(1.5, *layers, (panel(2.4, 315), 1.2, UNFOLD - 0.03), (clack(1.3, 316), 0.5, UNFOLD + 0.03))
    # Four steel panels that ring while they tumble over each other. A shot is one short crack, so this has several blows.
    steel = lambda size, seed: ring(0.7, [(f / size * np.random.default_rng(seed + k).uniform(0.95, 1.05), v, h) for k, (f, v, h) in enumerate(((330, 0.9, 0.13), (560, 1, 0.12), (905, 0.8, 0.1), (1390, 0.6, 0.07), (2150, 0.4, 0.04)))], shake=0.02)
    down = mix(1.5, *[(steel(s, 317 + 7 * n), v, at) for n, (s, v, at) in enumerate(((1.0, 0.8, 0), (1.25, 1, 0.11), (0.9, 0.7, 0.24), (1.4, 0.9, 0.4), (1.1, 0.4, 0.62)))],
        *[(panel(2.6, 345 + n), 0.5 * v, at) for n, (v, at) in enumerate(((0.8, 0), (1, 0.11), (0.7, 0.24), (0.9, 0.4)))], *falling(320, 9, 0.9, lambda s, seed: clack(1.8 * s, seed) * 0.7))
    return room(soften(up, 1.4), 0.08, 0.15), room(soften(down, 1.8), 0.1, 0.2)


def barrier_b():
    """Roller shutter: the shutter of a shop rattles and slams shut."""
    slats, at, number = [], 0.0, 0
    while at < UNFOLD - 0.08:
        slats.append((clack(1.35 + 0.15 * (number % 3), 330 + number % 5, 0.8), 0.35 + 0.35 * at, at))
        at += 0.052 - 0.016 * at
        number += 1
    roll = filtered(noise(UNFOLD, 336), curve([(0, 500), (UNFOLD, 950)], UNFOLD), 0.9, "band") * line([(0, 0), (0.08, 0.6), (0.9, 1), (UNFOLD, 0)], UNFOLD)
    slam = mix(0.6, (thump(0.4, 170, 62, 0.06), 1, 0), (clack(2.6, 337), 1, 0), (clack(1.9, 338), 0.5, 0.03), (ring(0.5, [(187, 0.8, 0.08), (331, 0.7, 0.07), (542, 0.5, 0.05)]), 0.5, 0))
    up = mix(1.6, *slats, (roll, 0.7, 0), (slam, 1.2, UNFOLD - 0.03))
    sheet = ring(1.0, [(236, 0.8, 0.15), (409, 1, 0.14), (671, 0.9, 0.12), (1003, 0.7, 0.09), (1530, 0.5, 0.06), (2310, 0.35, 0.04)], bend=0.25, shake=0.1)
    # It buckles like a sheet of tin, and the slats run off the roll.
    slide = [(clack(1.3 + 0.2 * (n % 3), 360 + n, 0.8), 0.5 * 0.94 ** n, 0.1 + 0.042 * n + 0.0012 * n * n) for n in range(16)]
    buckle = sheet * flutter(1.0, np.linspace(19, 7, SR), 0.6)
    down = mix(1.4, (clack(2.0, 339), 0.35, 0), (buckle, 0.9, 0), (buckle, 0.4, 0.17), *slide)
    return room(soften(up, 1.4), 0.08, 0.15), room(soften(down, 1.8), 0.1, 0.2)


def barrier_c():
    """Wooden jack: cranked up with a ratchet, faster and higher, until the latch falls."""
    layers, at, number = [], 0.0, 0
    while at < UNFOLD - 0.1:
        layers += [(knock(1.35 - 0.05 * number, 350 + number), 0.7, at), (clack(1.0, 351 + number % 3, 0.5), 0.2, at + 0.012)]
        at += 0.115 - 0.05 * at
        number += 1
    strain = filtered(glide([(0, 130), (UNFOLD, 262)], UNFOLD, (1, 0.7, 0.5, 0.4, 0.3)), 900) * line([(0, 0), (0.2, 0.3), (0.9, 1), (UNFOLD, 0)], UNFOLD)
    latch = mix(0.5, (knock(2.0, 370), 1.2, 0), (thump(0.3, 170, 72, 0.045), 0.9, 0), (clack(1.6, 371), 0.6, 0.02))
    up = mix(1.5, *layers, (strain, 0.12, 0), (latch, 1.2, UNFOLD - 0.03))
    split = crackle(0.25, line([(0, 5000), (0.1, 900), (0.25, 0)], 0.25), 372, 1600, 1.0)
    # The wood creaks and gives way, and planks fall on top of each other.
    creak = filtered(glide([(0, 95), (0.22, 190)], 0.22, (1, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3)), 1500) * line([(0, 0), (0.02, 0.6), (0.18, 1), (0.22, 0)], 0.22)
    planks = [(knock(s, 374 + n), v, at) for n, (s, v, at) in enumerate(((1.9, 1, 0.2), (1.3, 0.8, 0.27), (2.2, 1, 0.38), (1.5, 0.7, 0.47), (1.8, 0.8, 0.6), (1.2, 0.45, 0.71), (1.6, 0.45, 0.86), (1.4, 0.25, 0.99)))]
    down = mix(1.4, (creak, 0.35, 0), (split, 0.4, 0.12), *planks, (thump(0.2, 160, 80, 0.03), 0.5, 0.2), (thump(0.2, 150, 75, 0.03), 0.5, 0.38))
    return room(soften(up, 1.4), 0.07, 0.12), room(soften(down, 1.8), 0.1, 0.18)


# --- Firewall: the screen goes up, and disappears ----------------------------------------------------------------

def hum(seconds, pitch):
    """The screen is on: a warm, electric tone."""
    return filtered(tone(np.full(int(seconds * SR), float(pitch)), (0.8, 1, 0.6, 0.7, 0.4, 0.5, 0.3)), 1500) + 0.5 * filtered(tone(np.full(int(seconds * SR), pitch * 1.006), (0.8, 1, 0.6, 0.7)), 1500)


def firewall_a():
    """Cloth: a large sheet is thrown open, snaps tight and starts to hum."""
    def sheet(seconds, seed, start, end, speeds):
        x = filtered(noise(seconds, seed), curve([(0, start), (seconds, end)], seconds), 0.7, "band")
        return x * flutter(seconds, np.linspace(*speeds, int(seconds * SR)), 0.75)
    throw = sheet(0.45, 380, 380, 1500, (12, 34)) * line([(0, 0), (0.08, 0.7), (0.4, 1), (0.45, 0)], 0.45)
    snap = mix(0.3, (band(0.2, 381, 1700, 0.012, 0.5), 1, 0), (push(0.3, 382, 300, 0.03), 0.8, 0))
    up = mix(1.5, (throw, 2.6, 0), (snap, 1.0, 0.44), (hum(1.0, 146.8) * line([(0, 0), (0.12, 1), (0.6, 0.7), (1.0, 0)], 1.0), 0.28, 0.46))
    roll = sheet(0.6, 383, 1500, 420, (30, 14)) * line([(0, 0), (0.03, 1), (0.45, 0.5), (0.6, 0)], 0.6)
    down = mix(0.95, (roll, 2.4, 0), (push(0.2, 384, 350, 0.025), 0.8, 0.55), (knock(1.6, 385), 0.3, 0.55))
    return room(soften(up, 1.3), 0.08, 0.15), room(soften(down, 1.2), 0.08, 0.15)


def firewall_b():
    """Grid: the lines of the screen switch on one after the other."""
    def zap(f, seed):
        return mix(0.2, (glide([(0, f * 1.8), (0.02, f), (0.2, f)], 0.2, (1, 0.6, 0.5, 0.35, 0.25)) * decay(0.2, 0.03, 0.002), 0.7, 0), (crackle(0.06, line([(0, 3500), (0.06, 0)], 0.06), seed, 4000), 0.5, 0))
    steps = (146.8, 185, 220, 293.7, 370, 440, 587.3, 740)
    up = mix(1.6, *[(zap(f, 390 + n), 0.6 + 0.05 * n, 0.07 * n) for n, f in enumerate(steps)], (clack(1.7, 398), 0.6, 0),
        (sum(hum(1.0, f) for f in (146.8, 220, 293.7)) / 3 * line([(0, 0), (0.05, 1), (0.5, 0.6), (1.0, 0)], 1.0), 0.5, 0.56))
    down = mix(1.0, *[(zap(f, 400 + n), 0.8 - 0.07 * n, 0.06 * n) for n, f in enumerate(steps[::-1])], (clack(1.9, 409), 0.5, 0.45))
    return room(soften(up, 1.4), 0.08, 0.15), room(soften(down, 1.3), 0.08, 0.15)


def firewall_c():
    """Gas stove: three clicks of the lighter, and a wide flame catches."""
    def flame(seconds, seed):
        x = filtered(noise(seconds, seed), 620, 0.6) + 0.35 * filtered(noise(seconds, seed + 1), 1900, 0.8, "band")
        r = np.random.default_rng(seed + 2)
        points = np.arange(0, seconds + 0.06, 0.06)
        return x * np.interp(clock(seconds), points, r.uniform(0.6, 1, len(points)))
    lighter = [(clack(0.7, 410 + n, 1.4), 0.7, 0.085 * n) for n in range(3)]
    catch = glide([(0, 62), (0.12, 105), (0.5, 70)], 0.5, (1, 0.6, 0.3)) * line([(0, 0), (0.05, 1), (0.2, 0.5), (0.5, 0)], 0.5)
    up = mix(1.6, *lighter, (catch, 0.8, 0.26), (flame(1.3, 414) * line([(0, 0), (0.07, 1), (0.25, 0.55), (0.8, 0.4), (1.3, 0)], 1.3), 2.6, 0.26))
    out = flame(0.6, 418) * line([(0, 0), (0.03, 0.6), (0.2, 1), (0.27, 0.15), (0.6, 0)], 0.6)
    down = mix(0.8, (out, 2.2, 0), (glide([(0, 105), (0.25, 58)], 0.25, (1, 0.5)) * line([(0, 0), (0.1, 0.8), (0.25, 0)], 0.25), 0.6, 0.02), (clack(1.5, 421), 0.4, 0.3))
    return room(soften(up, 1.4), 0.1, 0.18), room(soften(down, 1.3), 0.08, 0.15)


# --- the page ------------------------------------------------------------------------------------------------------

# Per ability: file name, title, who, the moments as (id in SoundConfig, what you hear, start, loudness in dB), and versions.
SOUNDS = [
    ("pulse", "Pulse", "Ping", [
        ("Pulse", "the scanner scans", 0, -17), ("Scanned", "what a scanned enemy hears", 1.7, -21), ("PulseBroken", "someone shoots the scanner", 3.0, -19),
    ], [
        ("Sonar", "One round, clear tone that comes back from the walls", pulse_a),
        ("Radio", "It searches between the stations and finds one, with three rising notes", pulse_b),
        ("Scanner", "Quick ticks while it turns around, and a glassy sweep", pulse_c),
    ]),
    ("jolt", "Jolt", "Ping", [("Jolt", "it goes off, and shakes everyone for as long as it sounds", 0, -16)], [
        ("Spring", "A heavy thud, and a large spring that keeps wobbling", jolt_a),
        ("Phone", "Buzzes like a huge phone that dances over a table", jolt_b),
        ("Quake", "A low hit that shakes the ground, and everything loose rattles", jolt_c),
    ]),
    ("packet_loss", "Packet Loss", "Ping", [("PacketLoss", "the wave starts, and moves on for three seconds", 0, -15)], [
        ("Bad connection", "A full chord that breaks up until nothing is left", packet_loss_a),
        ("Dial-up", "Two old modems that warble at each other and drown in noise", packet_loss_b),
        ("Pulse wave", "Heavy beats that roll away and get lower", packet_loss_c),
    ]),
    ("tripwire", "Tripwire", "Patch", [
        ("Tripwire", "the wire is placed", 0, -23), ("TripwireAlarm", "Patch's team hears that someone crossed it", 1.4, -19), ("Tripped", "what that enemy hears", 3.0, -19),
    ], [
        ("String", "Wire runs off the spool, is pulled tight, and rings like a guitar", tripwire_a),
        ("Shop bell", "The small bell above the door of his workshop", tripwire_b),
        ("Sewing machine", "A row of fast stitches, a cut thread, and cloth that tears", tripwire_c),
    ]),
    ("barrier", "Barrier", "Patch", [("Barrier", "it unfolds in one second", 0, -17), ("BarrierBroken", "it is shot down", 2.2, -15)], [
        ("Steel panels", "Panels that fold out one by one and lock", barrier_a),
        ("Roller shutter", "The shutter of a shop rattles and slams shut", barrier_b),
        ("Wooden jack", "Cranked up with a ratchet, until the latch falls", barrier_c),
    ]),
    ("firewall", "Firewall", "Patch", [("Firewall", "the screen goes up", 0, -16), ("FirewallEnd", "it disappears", 2.3, -19)], [
        ("Cloth", "A large sheet is thrown open, snaps tight and starts to hum", firewall_a),
        ("Grid", "The lines of the screen switch on one after the other", firewall_b),
        ("Gas stove", "Three clicks of the lighter, and a wide flame catches", firewall_c),
    ]),
]

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Overclocked: trial sounds for Ping and Patch</title>
<style>
body { font: 16px/1.5 system-ui, sans-serif; background: #262B40; color: #F5EDDC; max-width: 720px; margin: 0 auto; padding: 24px 16px 48px; }
h1 { font-size: 26px; margin: 0 0 8px; }
h2 { font-size: 20px; margin: 32px 0 0; }
h2.Ping { color: #5FE3C0; }
h2.Patch { color: #F08DB6; }
p { margin: 4px 0 12px; color: #C3C9CF; }
.version { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 16px; padding: 10px 0; border-top: 1px solid #4A5068; }
.version div { flex: 1 1 260px; }
.version span { display: block; color: #C3C9CF; font-size: 14px; }
b { display: inline-block; width: 24px; color: #FFC21F; }
audio { flex: 1 1 280px; max-width: 340px; height: 40px; }
</style></head><body>
<h1>Trial: the abilities of Ping and Patch</h1>
<p>Six abilities in three versions. Every version plays all moments of the ability after each other. The versions of one ability are equally loud. Choose one letter for each ability. Headphones work best.</p>
%s
</body></html>
"""


def write_trial(out, sounds, page, prefix):
    """Makes every version, the page to listen to them, and the pictures. The names of the pictures start with prefix."""
    pictures = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else None
    out.mkdir(parents=True, exist_ok=True)
    sections = []
    for name, title, agent, moments, versions in sounds:
        made = []
        for label, _, make in versions:
            parts = make()
            assert len(parts) == len(moments), f"{name} {label}: {len(parts)} parts"
            parts = [level(finish(part), goal) for part, (_, _, _, goal) in zip(parts, moments)]
            for part, (moment, _, start, _), after in zip(parts, moments, [*moments[1:], None]):
                assert after is None or start + len(part) / SR < after[2], f"{name} {label}: {moment} runs into the next"
            end = max(start + len(part) / SR for part, (_, _, start, _) in zip(parts, moments))
            made.append((parts, mix(end + 0.1, *[(part, 1, start) for part, (_, _, start, _) in zip(parts, moments)])))
        # The parts are equally loud already. Turn all versions down together if one would clip.
        gain = min(1, 0.95 / max(np.max(np.abs(x)) for _, x in made))
        rows = []
        for letter, (parts, x), (label, description, _) in zip("abc", made, versions):
            path = out / f"{name}_{letter}.wav"
            to_wav(path, x * gain)
            for part, (moment, _, _, _) in zip(parts, moments):
                spectrum = np.abs(np.fft.rfft(part)) ** 2
                pitches = np.fft.rfftfreq(len(part), 1 / SR)
                share = lambda low, high: spectrum[(pitches >= low) & (pitches < high)].sum() / spectrum.sum()
                print(f"{path.name} {moment}: {len(part) / SR:.2f} s, loudness {loudness(part * gain):.1f} dB, peak {np.max(np.abs(part)) * gain:.2f}, "
                      f"volume it needs {10 ** ((loudness(part) - loudness(part / np.max(np.abs(part)) * 0.89)) / 20):.2f}, "
                      f"below 200 Hz {share(0, 200):.0%}, 200-2000 {share(200, 2000):.0%}, above {share(2000, SR):.0%}, last sample {abs(part[-1]):.4f}")
            data = base64.b64encode(path.read_bytes()).decode()
            rows.append(f'<div class="version"><div><b>{letter.upper()}</b>{html.escape(label)}<span>{html.escape(description)}</span></div>'
                        f'<audio controls preload="auto" aria-label="{html.escape(title)} {letter.upper()}" src="data:audio/wav;base64,{data}"></audio></div>')
        heard = ", then ".join(text for _, text, _, _ in moments)
        sections.append(f'<h2 class="{agent}">{html.escape(title)} ({agent})</h2>\n<p>You hear: {html.escape(heard)}.</p>\n' + "\n".join(rows))
        if pictures:
            pictures.mkdir(parents=True, exist_ok=True)
            picture(pictures / f"{prefix}_{name}.png", [x for _, x in made])
    (out / "listen.html").write_text(page % "\n".join(sections), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write_trial(OUT, SOUNDS, PAGE, "pp")
