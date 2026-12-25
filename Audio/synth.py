"""Building blocks for the game's own sounds: tones, noise, filters, measuring and writing files."""

import math
import struct
import wave
import zlib
from pathlib import Path

import numpy as np

SR = 48000


# --- building blocks -------------------------------------------------------------

def clock(seconds):
    return np.arange(int(seconds * SR)) / SR


def line(points, seconds):
    """Straight lines between (time, value) points."""
    times, values = zip(*points)
    return np.interp(clock(seconds), times, values)


def curve(points, seconds):
    """Like line, but even to the ear, for pitches. Values must be above zero."""
    times, values = zip(*points)
    return np.exp(np.interp(clock(seconds), times, np.log(values)))


def decay(seconds, half, attack=0.001):
    """Quick start, then halves every `half` seconds."""
    t = clock(seconds)
    return np.minimum(t / attack, 1) * 0.5 ** (t / half)


def noise(seconds, seed):
    return np.random.default_rng(seed).normal(0, 0.35, int(seconds * SR))


def tone(pitch, harmonics=(1,), wobble=0.0, wobble_speed=6.0):
    """A tone that follows `pitch` (an array). harmonics: the strength of 1x, 2x, 3x... the pitch."""
    t = np.arange(len(pitch)) / SR
    phase = 2 * np.pi * np.cumsum(pitch * (1 + wobble * np.sin(2 * np.pi * wobble_speed * t))) / SR
    out = np.zeros(len(pitch))
    for number, strength in enumerate(harmonics, 1):
        # Nothing above what a file can hold, or it comes back as a wrong tone.
        out += strength * np.sin(number * phase) * (pitch * number < SR * 0.45)
    return out


def ring(seconds, modes, bend=0.0, bend_half=0.03, shake=0.0):
    """Struck metal: (pitch, strength, half time) for every way it rings."""
    t = clock(seconds)
    pitch = 1 + bend * 0.5 ** (t / bend_half) + shake * 0.5 ** (t / 0.08) * np.sin(2 * np.pi * 27 * t)
    out = np.zeros(len(t))
    for f, strength, half in modes:
        out += strength * np.sin(2 * np.pi * np.cumsum(f * pitch) / SR) * 0.5 ** (t / half)
    return out * np.minimum(t / 0.0005, 1)


def filtered(x, cutoff, q=0.7, kind="low"):
    """Keeps what is below, around or above `cutoff` (a number or an array)."""
    f = np.minimum(np.broadcast_to(np.asarray(cutoff, float), x.shape), SR * 0.45)
    g = np.tan(np.pi * f / SR).tolist()
    k = 1 / q
    s1 = s2 = 0.0
    low, band = [], []
    for v, gi in zip(x.tolist(), g):
        a = 1 / (1 + gi * (gi + k))
        v3 = v - s2
        v1 = a * s1 + gi * a * v3
        v2 = s2 + gi * v1
        s1 = 2 * v1 - s1
        s2 = 2 * v2 - s2
        low.append(v2)
        band.append(v1 * k)
    low, band = np.array(low), np.array(band)
    return {"low": low, "band": band, "high": x - band - low}[kind]


def crackle(seconds, density, seed, pitch=3500, q=1.5):
    """Separate small sparks. density: sparks per second, as an array."""
    rng = np.random.default_rng(seed)
    hits = rng.random(len(density)) < density / SR
    return filtered(hits * rng.uniform(0.3, 1, len(density)) * rng.choice([-1, 1], len(density)) * 6, pitch, q, "band")


def mix(seconds, *layers):
    """layers: (sound, volume, start time)"""
    out = np.zeros(int(seconds * SR))
    for sound, volume, start in layers:
        first = int(start * SR)
        part = sound[: len(out) - first]
        out[first : first + len(part)] += part * volume
    return out


def room(x, half, wet, seed=99):
    """A little space around it. The game adds the echo of the map itself."""
    tail = filtered(noise(half * 7, seed) * decay(half * 7, half, 0.01), 2500)
    tail /= np.sqrt(np.sum(tail**2))
    size = len(x) + len(tail)
    echo = np.fft.irfft(np.fft.rfft(x, size) * np.fft.rfft(tail, size), size)[: len(x)]
    return x + wet * echo


def soften(x, drive):
    """Rounds off the peaks. Low tones get overtones, so small speakers can play them too."""
    x = x / np.max(np.abs(x))
    return np.tanh(x * drive) / math.tanh(drive)


# --- finishing, measuring and writing ----------------------------------------------------

def loudness(x):
    """How loud the loudest tenth of a second is to the ear (A-weighting), in dB."""
    f = np.fft.rfftfreq(len(x), 1 / SR)
    f2 = f**2
    weight = 1.2589 * 12194**2 * f2**2 / ((f2 + 20.6**2) * np.sqrt((f2 + 107.7**2) * (f2 + 737.9**2)) * (f2 + 12194**2))
    power = np.cumsum(np.fft.irfft(np.fft.rfft(x) * weight, len(x)) ** 2)
    window = SR // 10
    return 10 * math.log10(np.max(power[window:] - power[:-window]) / window + 1e-12)


def finish(x, fade=1 / 8):
    """fade: the part at the end that dies away, so nothing stops abruptly."""
    x = filtered(x - np.mean(x), 30, 0.7, "high")
    size = int(len(x) * fade)
    x[-size:] *= np.cos(np.linspace(0, np.pi / 2, size)) ** 2
    return x / np.max(np.abs(x)) * 0.89


def to_wav(target, x):
    """target: a path, or an open file."""
    with wave.open(str(target) if isinstance(target, Path) else target, "wb") as file:
        file.setnchannels(1)
        file.setsampwidth(2)
        file.setframerate(SR)
        file.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def picture(path, sounds, each=False):
    """Every sound below the other: time to the right, pitch upwards from 40 to 16,000 Hz.
    each: every sound fills the whole width, whatever its length."""
    rows = []
    bands = np.geomspace(40, 16000, 110)
    size, step = 4096, max(len(x) for x in sounds) // 740 + 1
    for x in sounds:
        if each:
            step = len(x) // 740 + 1
        padded = np.concatenate([np.zeros(size // 2), x, np.zeros(size)])
        image = np.zeros((110, 740))
        for column in range(min(740, len(x) // step)):
            part = np.abs(np.fft.rfft(padded[column * step : column * step + size] * np.hanning(size)))
            image[:, column] = np.interp(bands, np.fft.rfftfreq(size, 1 / SR), part)
        level = 20 * np.log10(image / image.max() + 1e-6)
        rows += [np.clip((level + 50) / 50, 0, 1)[::-1], np.full((4, 740), 0.4)]
    pixels = (np.vstack(rows) * 255).astype(np.uint8)
    raw = b"".join(b"\0" + row.tobytes() for row in pixels)
    chunk = lambda kind, data: struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    header = struct.pack(">IIBBBBB", pixels.shape[1], pixels.shape[0], 8, 0, 0, 0, 0)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))

