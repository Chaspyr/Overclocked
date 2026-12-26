"""Shared tools of the Blender session. A model script starts with: from oc import *"""
try:
    import bpy  # noqa: F401
except ImportError:
    pass  # only the palette works outside Blender
else:
    from .agent import Limit
    from .barrier import Barrier
    from .body import cap, coil, loft, place, sec, slab, strap, surface
    from .cloud import Ball, Cloud, Puff, Slab, puffs, spread
    from .game import Field, Thrown
    from .ground import LaidCable, Standing
    from .inhand import InHand
    from .kit import Item, Kit, Show
    from .model import Closeup, Model, Move, Part
    from .rig import Rig
    from .plan import Eye, Map, pbox, plate, spot
    from .run import run
    from .screens import Dome, Sign
    from .weapon import Weapon
    from .shapes import (Group, Shell, blob, bolt, box, cable, cylinder, lathe, louvers, pipe, prism, raw, tube)

    __all__ = ["Barrier", "Dome", "Sign", "Closeup", "Ball", "Cloud", "Puff", "Slab", "puffs", "spread", "Eye", "Field", "InHand", "Item", "Kit", "LaidCable", "Limit", "Map", "Model", "Move", "Part", "Rig", "Show", "Standing", "Thrown", "Weapon", "run", "Group", "Shell", "blob", "bolt", "box", "cable",
               "cylinder", "lathe", "louvers", "pbox", "pipe", "plate", "prism", "raw", "spot", "tube",
               "cap", "coil", "loft", "place", "sec", "slab", "strap", "surface"]
