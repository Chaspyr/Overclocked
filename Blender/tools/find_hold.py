"""Looks for natural holds of a model with game=InHand(...), and prints the best ones. It writes nothing.

    blender --background --factory-startup --python-exit-code 1 --python Blender/tools/find_hold.py -- <script of the model> [near] [tries=40] [seed=1]

near: only improve the hold that is in the script. The view and carry of the script count too, because the arm has to reach there.
The script may have the functions prefer(at, palm, thumb) and look(front, top), see search() in oc/inhand.py."""
import importlib.util
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
from oc import inhand
from oc.model import make_object
from oc.run import _built

args = sys.argv[sys.argv.index("--") + 1:]
options = dict(a.split("=") for a in args[1:] if "=" in a)
path = Path(args[0]).resolve()
spec = importlib.util.spec_from_file_location(path.stem, path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)             # its run() stands under: if __name__ == "__main__"
bpy.ops.wm.read_factory_settings(use_empty=True)
model = _built(module.MODEL, module.build)
objects = [make_object(model, p) for p in model.parts]
group = inhand.shells(*inhand.flat(objects))
found = inhand.search(module.MODEL.game, group, int(options.get("tries", 40)), int(options.get("seed", 1)), "near" in args, getattr(module, "prefer", None), getattr(module, "look", None))
for cost, at, turn, view, notes in found[:int(options.get("show", 6))]:
    print(f"oc> HOLD cost {cost:.2f}: at={at}, turn={turn}" + (f", view={view}" if hasattr(module, "look") else ""))
    print("oc>      " + ", ".join(f"{k} {v if isinstance(v, str) else format(v, '.0%' if k.startswith('flat') else '.3f')}" for k, v in notes.items()))
sys.stdout.flush()
