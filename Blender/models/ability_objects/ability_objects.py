"""The objects of the abilities next to each other at true size, and their outlines. Run it again after a change to one of them.
It opens the exports, so build the object first."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.group import lineup

# The three of Ping, the three of Patch, and the two canisters of Surge and Haze that they may not be taken for
OBJECTS = ("pulse_scanner", "jolt_charge", "packet_loss_antenna", "tripwire_spool", "barrier_panels", "firewall_roll", "strobe_canister", "vapor_canister")

lineup("Ability objects at true size", OBJECTS, gap=1.05, width=1900, height=460, columns=2, far=20, stand_up=True)
