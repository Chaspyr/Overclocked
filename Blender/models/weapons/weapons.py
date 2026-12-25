"""All base weapons next to each other at true size, their outlines, and each of them in the hands of an agent.
Run it again after a change to a weapon. It opens the exports and reports, so build the weapon first."""
import os
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.group import arsenal

MODELS = Path(__file__).resolve().parents[1]
COLUMNS = [["longshot", "vector", "cipher"], ["burst", "kernel", "bit", "knife"]]
HELD = [("haze", "knife", "knife"), ("surge", "bit", "pistol"), ("haze", "kernel", "pistol"), ("surge", "burst", "rifle"),
        ("haze", "cipher", "rifle"), ("surge", "longshot", "rifle")]


def left_hand(name):
    """Where the left hand holds, from the report of the weapon. None for a weapon in one hand."""
    text = (MODELS / name / "report.md").read_text(encoding="utf-8")
    found = re.search(r"(?m)^\| Left hand[^|]*\| \(([^)]*)\)", text)
    return tuple(float(x) for x in found.group(1).split(",")) if found else None


arsenal("The seven base weapons", COLUMNS, [(agent, name, kind, left_hand(name)) for agent, name, kind in HELD])
