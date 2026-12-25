"""Writes Blender/tools/palette.png from the color table in oc/palette.py."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from oc import palette

palette.write_palette()
print("Wrote", palette.FILE)
