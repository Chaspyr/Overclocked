"""Calculates the sounds of the abilities of Byte and Branch and writes them as WAV files. No recordings are used.
The project owner chose Wind-up toy, Toy robot, Clock shop, Growing, Vine and Singing bowl in the trial
(trial_byte_branch.py) on 2026-12-26.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/make_byte_branch_sounds.py -- <picture folder>

Writes 15 files in Audio/sounds/ and Audio/sounds/listen_byte_branch.html. With a picture folder, it also draws the
sounds there (time from left to right, low tones at the bottom), for checking.
The same script always gives the same files. The files are as loud as they can be: the game sets the volume.
"""

import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
# Blender doesn't look for modules next to the script.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from make_ping_patch_sounds import PAGE, write_set  # noqa: E402
from make_sounds import looped  # noqa: E402
from synth import SR, clock, filtered, room, soften, tone  # noqa: E402
from trial_byte_branch import mouse_a, multitask_c, playback_c, recovery_c, safe_mode_c, tangle_b  # noqa: E402
from trial_guns import clack  # noqa: E402
from trial_ping_patch import flutter  # noqa: E402


def around(seconds, *layers):
    """Like mix, but what goes on after the end comes back at the start."""
    out = np.zeros(int(seconds * SR))
    for sound, volume, start in layers:
        np.add.at(out, (int(start * SR) + np.arange(len(sound))) % len(out), sound * volume)
    return out


def second_round(x, change):
    """Changes a repeating sound with something that needs a moment to settle, such as an echo."""
    return change(np.tile(x, 2))[len(x) :]


def mouse_drive():
    """The clockwork of the trial, for as long as a mouse drives."""
    d = 2.0
    # Six different ticks, seven times.
    ticks = [(clack(0.85 if n % 2 else 1.1, 800 + n % 6, 0.8), 0.65 if n % 2 else 0.85, n / 21) for n in range(int(d * 21))]
    whirr = looped(d, 806, lambda x: filtered(x, 1450, 1.4, "band")) * flutter(d, 42, 0.8)
    return soften(around(d, *ticks, (whirr, 0.5, 0)), 2.2)


def recovery_heal():
    """The calm breath of the trial, once per second."""
    d = 4.0
    t = clock(d)
    breath = lambda t: 0.5 - 0.5 * np.cos(2 * np.pi * t)
    # Whole numbers of waves in four seconds, so the end fits the start.
    warm = sum(tone(np.full(len(t), f), (1, 0.35, 0.15), 0.004, 5) for f in (329.5, 440, 659.25)) / 3
    leaves = looped(d, 1005, lambda x: filtered(x, 2300 * 1.5 ** breath(np.arange(len(x)) / SR + 0.5), 0.6, "band"))
    leaves = leaves * (0.2 + 0.8 * breath(t)) * flutter(d, 11, 0.6)
    return second_round(warm * (0.1 + 0.9 * breath(t)) * 0.7 + 0.3 * leaves, lambda x: room(x, 0.1, 0.15))


# Ability, agent, the chosen version, and its moments: name in the game, title, description, loudness in dB.
SOUNDS = [
    ("Mouse", "Byte", lambda: (mouse_drive(), *mouse_a()[1:]), [
        ("MouseDrive", "Drives", "Fast clockwork. It repeats until the mouse stops, and the five mice of Multitask use it too", -21),
        ("Found", "You are found", "Two tin squeaks, only for the enemy who is found", -18),
        ("MouseBroken", "Shot", "A spring jumps out", -19),
    ]),
    ("Playback", "Byte", playback_c, [
        ("Playback", "Switches on", "Two happy blips, over before the fake sounds start", -23),
        ("PlaybackBroken", "Shot", "The blips tumble over each other", -19),
    ]),
    ("Multitask", "Byte", multitask_c, [
        ("Multitask", "Lets the mice go", "Five clocks start one after the other, and all strike", -16),
        ("Grabbed", "A mouse holds on to you", "A clock that runs wild, only for the enemy who is caught", -19),
    ]),
    ("Recovery", "Branch", lambda: (lambda start, _, broken: (start, recovery_heal(), broken))(*recovery_c()), [
        ("Recovery", "Grows", "A stem that stretches and leaves that unfold", -18),
        ("RecoveryHeal", "Heals", "A calm breath, once per second. It repeats as long as the plant heals", -25),
        ("RecoveryBroken", "Shot", "The pot breaks and the stem is torn", -18),
    ]),
    ("Tangle", "Branch", tangle_b, [
        ("Tangle", "Placed", "Something creeps over the ground", -23),
        ("Tangled", "You are caught", "It wraps around a leg, only for the enemy who is caught", -18),
        ("TangleBroken", "Shot", "It is torn off", -20),
    ]),
    ("Safe Mode", "Branch", safe_mode_c, [
        ("SafeMode", "Starts", "One deep, calm stroke of a singing bowl", -16),
        ("SafeModeEnd", "Ends", "A hand on the edge of the bowl", -21),
    ]),
]

if __name__ == "__main__":
    page = PAGE
    for old, new in (
        ("Ping and Patch", "Byte and Branch"),
        ("12 sounds", "15 sounds"),
        ("heard from close by.", "heard from close by. The two repeating sounds play three times in a row here."),
        ("h2.Ping { color: #5FE3C0; }", "h2.Byte { color: #FDCBF8; }"),
        ("h2.Patch { color: #F08DB6; }", "h2.Branch { color: #7CCB34; }"),
    ):
        assert old in page, old
        page = page.replace(old, new)
    write_set(SOUNDS, page, "byte_branch", ("MouseDrive", "RecoveryHeal"))
