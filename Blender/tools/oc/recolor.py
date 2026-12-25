"""The pieces of a finished kit in other colors, made from its own script, so the shapes stay the same."""
from pathlib import Path
from types import SimpleNamespace

from .model import Model

MODELS = Path(__file__).resolve().parents[2] / "models"


class _Only:
    """Stands in for the model: the pieces you don't need are built, but don't end up in it."""

    def __init__(self, model, keep):
        self.model, self.keep = model, keep
        self.other = Model(name="unused", kind="building piece", size=None, max_triangles=0, colors=[])

    def part(self, name="", **more):
        return (self.model if name in self.keep else self.other).part(name, **more)


def recolored(name, **settings):
    """Everything in the script of a kit, with other values for names at its top level, such as WALL="Cream". The script itself is not
    changed and does not run. Extra: item(name) gives the box of a piece, build(m, keep) makes only the pieces in keep."""
    path = MODELS / name / f"{name}.py"
    out, left = [], dict(settings)
    for line in path.read_text(encoding="utf-8").split("\n"):
        start = line.split("=")[0].strip() if line[:1].isalpha() and "=" in line else ""
        names = [n.strip() for n in start.split(",")]
        out.append(line)
        found = [n for n in names if n in left]
        out += [f"{n} = {left.pop(n)!r}" for n in found]
    if left:
        raise ValueError(f"{path.name} has no setting called {sorted(left)}")
    if out[-2:] != ["run(MODEL, build)", ""]:
        raise ValueError(f"{path.name} doesn't end with run(MODEL, build)")
    space = {"__file__": str(path), "__name__": f"recolored_{name}"}
    exec(compile("\n".join(out[:-2]), str(path), "exec"), space)
    kit, build = space["MODEL"].kit, space["build"]
    return SimpleNamespace(**{k: v for k, v in space.items() if not k.startswith("__") and k != "build"},
                           item=kit and kit.item, build=lambda m, keep: build(_Only(m, keep)))
