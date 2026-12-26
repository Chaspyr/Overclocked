"""All twelve objects for the hand next to each other at true size, and their outlines. Run it again after a change to one of them.
It opens the exports, so build the object first. The first eight are also in ability_objects, the overview of request 021."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.group import lineup

# The two canisters, Ping's three, Patch's three, Loop's tape, and Banner's three. The two round ones stand side by side.
OBJECTS = ("strobe_canister", "vapor_canister", "jolt_charge", "tripwire_spool", "packet_loss_antenna", "firewall_roll",
           "pulse_scanner", "mute_felt", "barrier_panels", "popup_folded", "undo_tape", "incognito_small")

lineup("All twelve ability objects at true size", OBJECTS, gap=1.05, width=2600, height=440, columns=1, far=20, stand_up=True)
