"""Calculates the sounds of the abilities of Ping and Patch and writes them as WAV files. No recordings are used.
The project owner chose Sonar, Phone, Pulse wave, Shop bell, Steel panels and Grid in the trial (trial_ping_patch.py)
on 2026-12-26.

Run with Blender's Python, which has numpy:
  blender --background --factory-startup --python-exit-code 1 --python Audio/make_ping_patch_sounds.py -- <picture folder>

Writes 12 files in Audio/sounds/ and Audio/sounds/listen_ping_patch.html. With a picture folder, it also draws the
sounds there (time from left to right, low tones at the bottom), for checking.
The same script always gives the same files. The files are as loud as they can be: the game sets the volume.
"""

import base64
import html
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
# Blender doesn't look for modules next to the script.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from make_match_sounds import file_name, wav_bytes  # noqa: E402
from synth import *  # noqa: E402,F403
from trial_ping_patch import barrier_a, firewall_b, jolt_b, packet_loss_c, pulse_a, tripwire_b  # noqa: E402

OUT = Path(__file__).resolve().parent / "sounds"

# Ability, agent, the chosen version, and its moments: name in the game, title, description, loudness in dB.
SOUNDS = [
    ("Pulse", "Ping", pulse_a, [
        ("Pulse", "Scans", "One round, clear tone that comes back from the walls", -17),
        ("Scanned", "You are scanned", "Only for the enemy who is found", -21),
        ("PulseBroken", "Shot", "Someone shoots the scanner", -19),
    ]),
    ("Jolt", "Ping", jolt_b, [
        ("Jolt", "Goes off", "Buzzes like a huge phone that dances over a table", -17.5),
    ]),
    ("Packet Loss", "Ping", packet_loss_c, [
        ("PacketLoss", "The wave", "Heavy beats that roll away and get lower, as long as the wave travels", -15),
    ]),
    ("Tripwire", "Patch", tripwire_b, [
        ("Tripwire", "Placed", "The wire is pulled tight", -23),
        ("TripwireAlarm", "Alarm", "Only for Patch's team, when an enemy crosses the wire", -19),
        ("Tripped", "You are caught", "Only for the enemy who crosses it", -19),
    ]),
    ("Barrier", "Patch", barrier_a, [
        ("Barrier", "Unfolds", "Steel panels that fold out one by one. The last one locks after 1 second", -17),
        ("BarrierBroken", "Shot down", "The panels tumble over each other", -15),
    ]),
    ("Firewall", "Patch", firewall_b, [
        ("Firewall", "Goes up", "The lines of the screen switch on one after the other", -16),
        ("FirewallEnd", "Disappears", "The lines switch off again", -19),
    ]),
]

PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Overclocked: sounds of Ping and Patch</title>
<style>
body { font: 16px/1.5 system-ui, sans-serif; background: #262B40; color: #F5EDDC; max-width: 760px; margin: 0 auto; padding: 24px 16px 48px; }
h1 { font-size: 26px; margin: 0 0 8px; }
h2 { font-size: 20px; margin: 32px 0 8px; }
h2.Ping { color: #5FE3C0; }
h2.Patch { color: #F08DB6; }
p { margin: 4px 0 12px; color: #C3C9CF; }
.sound { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 16px; padding: 10px 0; border-top: 1px solid #4A5068; }
.sound div { flex: 1 1 280px; }
.sound span { display: block; color: #C3C9CF; font-size: 14px; }
audio { flex: 1 1 280px; max-width: 340px; height: 40px; }
</style></head><body>
<h1>Sounds of Ping and Patch</h1>
<p>The full set of 12 sounds, in the versions chosen in the trial. Headphones work best. The differences in loudness are on purpose: this is how loud the sounds would be next to each other, heard from close by.</p>
%s
</body></html>
"""


def write_set(sounds, page, name_of_set, repeats=()):
    """Makes the files of a set, and its page to listen to them. repeats: the names of the sounds that go on without a
    seam. They are not faded out, and the page plays them three times."""
    pictures = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else None
    OUT.mkdir(parents=True, exist_ok=True)
    made = []
    for ability, agent, make, moments in sounds:
        parts = make()
        assert len(parts) == len(moments), f"{ability}: {len(parts)} parts"
        for part, (name, title, text, goal) in zip(parts, moments):
            x = part / np.max(np.abs(part)) * 0.89 if name in repeats else finish(part)
            to_wav(OUT / file_name(name), x)
            volume = 10 ** ((goal - loudness(x)) / 20)
            print(f"{name}: {file_name(name)}, {len(x) / SR:.2f} s, volume {volume:.2f}, peak {np.max(np.abs(x)) * volume:.2f}, last sample {abs(x[-1]):.4f}")
            if name in repeats:
                # The step from the end to the start must not be larger than the steps inside the sound.
                print(f"  repeats, seam {abs(x[0] - x[-1]) / np.max(np.abs(np.diff(x))):.2f} of the largest step")
            made.append((ability, agent, title, text, np.tile(x, 3) if name in repeats else x, volume))
    # Everything on the page is turned down together if one sound would clip.
    gain = min(1, 0.95 / max(np.max(np.abs(x)) * volume for *_, x, volume in made))
    print(f"The page plays everything at {gain:.2f}.")
    sections, last = [], None
    for ability, agent, title, text, x, volume in made:
        if ability != last:
            sections.append(f'<h2 class="{agent}">{html.escape(ability)} ({agent})</h2>')
            last = ability
        data = base64.b64encode(wav_bytes(x * volume * gain)).decode()
        sections.append(f'<div class="sound"><div>{html.escape(title)}<span>{html.escape(text)}</span></div>'
                        f'<audio controls preload="auto" aria-label="{html.escape(ability)}: {html.escape(title)}" src="data:audio/wav;base64,{data}"></audio></div>')
    (OUT / f"listen_{name_of_set}.html").write_text(page % "\n".join(sections), encoding="utf-8", newline="\n")
    if pictures:
        pictures.mkdir(parents=True, exist_ok=True)
        picture(pictures / f"{name_of_set}.png", [x for *_, x, _ in made], each=True)


if __name__ == "__main__":
    write_set(SOUNDS, PAGE, "ping_patch")
