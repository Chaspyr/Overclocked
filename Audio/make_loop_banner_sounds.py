"""Calculates the sounds of the abilities of Loop and Banner and writes them as WAV files. No recordings are used.
The project owner chose Cassette, Air cannon, Workout tape, Folding screen, Piano and Bell jar in the trial
(trial_loop_banner.py) on 2026-12-26.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/make_loop_banner_sounds.py -- <picture folder>

Writes 13 files in Audio/sounds/ and Audio/sounds/listen_loop_banner.html. With a picture folder, it also draws the
sounds there (time from left to right, low tones at the bottom), for checking.
The same script always gives the same files. The files are as loud as they can be: the game sets the volume.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True
# Blender doesn't look for modules next to the script.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from make_ping_patch_sounds import PAGE, write_set  # noqa: E402
from synth import soften  # noqa: E402
from trial_loop_banner import incognito_c, kick_b, mute_b, popup_a, refresh_b, undo_a  # noqa: E402

def rounded(make, drive):
    """The same version with softer peaks at its start, or it would need more than full volume in the game."""
    first, *rest = make()
    return soften(first, drive), *rest


# Ability, agent, the chosen version, and its moments: name in the game, title, description, loudness in dB.
SOUNDS = [
    ("Undo", "Loop", undo_a, [
        ("Undo", "Put down", "The tape goes into its slot", -23),
        ("UndoReturn", "Jumps back", "Rewound at full speed. He lands after exactly 0.3 seconds", -17),
        ("UndoBroken", "Shot", "The tape runs out of its case", -19),
    ]),
    ("Kick", "Loop", kick_b, [
        ("Kick", "The blast", "One round, deep blow, and the wind that rushes away behind it", -15),
    ]),
    ("Refresh", "Loop", lambda: rounded(refresh_b, 1.6), [
        ("Refresh", "Starts", "A synthesizer that runs up to a chord", -16),
        ("RefreshHeal", "Gets health", "Three quick, rising notes after an elimination", -20),
        ("RefreshEnd", "Ends", "The same notes run down", -21),
    ]),
    ("Pop-up", "Banner", popup_a, [
        ("PopUp", "Springs open", "Wooden panels that clap open one by one", -17),
        ("PopUpClosed", "Closed", "They fall shut again", -17),
    ]),
    ("Mute", "Banner", mute_b, [
        ("Mute", "Goes quiet", "A chord that felt puts out after 0.3 seconds, when it starts to silence", -19),
        ("MuteEnd", "Comes back", "A pedal lets go, and the chord swells", -23),
    ]),
    ("Incognito", "Banner", lambda: rounded(incognito_c, 1.9), [
        ("Incognito", "Closes", "A huge glass that is put over everything", -16.5),
        ("IncognitoEnd", "Opens", "The glass is lifted", -18),
    ]),
]

if __name__ == "__main__":
    page = PAGE
    for old, new in (
        ("Ping and Patch", "Loop and Banner"),
        ("12 sounds", "13 sounds"),
        ("h2.Ping { color: #5FE3C0; }", "h2.Loop { color: #6FC3D1; }"),
        ("h2.Patch { color: #F08DB6; }", "h2.Banner { color: #CC70F2; }"),
    ):
        assert old in page, old
        page = page.replace(old, new)
    write_set(SOUNDS, page, "loop_banner")
