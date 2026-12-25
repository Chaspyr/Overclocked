"""The agents next to each other at true size, their outlines, and each of them holding the Vector.
Run it again after a change to an agent. It opens the exports, so build the agent first."""
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
from oc.group import lineup

AGENTS = ("surge", "haze")


def holding(agent, views, first_person=False):
    """The same hold points and pose for everyone, because all agents share one skeleton."""
    return dict(agent=agent, weapon="vector", palm=(0.705, -0.03, 2.165), left=(0, -0.82, 0.27),
                at=(-0.40, -0.60, 3.12), aim=(6, 0, 16), twist=-34, first_person=first_person,
                views=[(f"{agent.upper()} HOLDING THE VECTOR, {label}", view) for label, view in views])


FRONT, LEFT, RIGHT, BEHIND = ("front", (0.35, -1, 0.2)), ("from the left", (1, -0.35, 0.15)), ("from the right", (-1, -0.5, 0.2)), ("from behind", (-0.6, 1, 0.45))
lineup("Surge and Haze", AGENTS, holding=[
    holding("surge", [FRONT, LEFT, BEHIND]),
    holding("haze", [FRONT, LEFT, RIGHT, BEHIND], first_person=True)])
