"""The finished agents next to each other at true size, and their outlines.
Run it again after a change to an agent. It opens the exports, so build the agent first.
Each agent with a gun in both hands is on their own sheet `held`."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.group import lineup

# Haze stands between Loop and Banner on purpose: Loop may not be taken for her, and Banner has a purple too.
AGENTS = ("surge", "ping", "patch", "loop", "haze", "banner", "byte", "branch")

lineup(", ".join(a.capitalize() for a in AGENTS), AGENTS, width=max(900, 480 * len(AGENTS)), height=1000, columns=1 if len(AGENTS) > 6 else 2)
