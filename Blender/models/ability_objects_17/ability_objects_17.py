"""All seventeen objects for the hand next to each other at true size, and their outlines. Run it again after a change to one of them.
It opens the exports, so build the object first. The first twelve are also in ability_objects_12, the overview of request 023."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.group import lineup

# The new ones stand next to the objects they could be mistaken for: the pot by the canisters, the speaker by the charge and the scanner, the roll by the felt and the spool.
OBJECTS = ("strobe_canister", "vapor_canister", "recovery_pot", "windup_key", "packet_loss_antenna", "firewall_roll", "jolt_charge", "playback_speaker", "pulse_scanner",
           "mute_felt", "tangle_roll", "tripwire_spool", "tin_mouse", "undo_tape", "barrier_panels", "popup_folded", "incognito_small")

lineup("All seventeen ability objects at true size", OBJECTS, gap=1.05, width=3600, height=440, columns=1, far=20, stand_up=True)
