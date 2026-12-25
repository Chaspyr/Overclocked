"""Shows Surge and Haze with the blue outline of a teammate in front of Mist walls, and measures how far that blue lies from the wall. Run ferry_area.py first."""
import math
import os
import runpy
import sys
from pathlib import Path
from types import SimpleNamespace

sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get("OC_TOOLS") or str(Path(__file__).resolve().parents[2] / "tools"))
import bpy  # noqa: E402
import numpy as np  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
from oc import render  # noqa: E402
from oc.area import MODELS, SKY, SUN, spot  # noqa: E402
from oc.group import _open  # noqa: E402

ALLY = (0x2F, 0x80, 0xFF)
WIDE = 2                        # pixels of the outline in a picture 620 high, about as wide as in the game
W, H = 1100, 620
CASES = (                       # label, eye, target, Surge, Haze, field of view
    ("South wall of the street to Nets, shade, 9 studs", (-46, 94), (-44, 103), (-45.6, 102.8), (-42.4, 102.8), 60),
    ("East end of the street to Laundry, shade, 13 studs", (54, 97), (67, 97), (66.8, 95.4), (66.8, 98.6), 50),
    ("East end of the street to Laundry, shade, 38 studs", (29, 97), (67, 97), (66.8, 95.4), (66.8, 98.6), 70),
    ("East end of the street to Laundry, shade, 96 studs", (-27.75, 111.25), (66.8, 96), (66.8, 94.5), (66.8, 97.5), 70),
    ("South wall of the street to Laundry, shade, 9 studs", (40, 94), (42, 103), (40.4, 102.8), (43.6, 102.8), 60),
    ("North wall of the street to Nets, sun, 9 studs", (-46, 102), (-44, 93), (-45.6, 93.2), (-42.4, 93.2), 60),
)


def lab(c):
    c = np.asarray(c, float) / 255
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    xyz = c @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / np.array([.9505, 1, 1.089])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def grow(mask, n):
    out = mask.copy()
    for dx in range(-n, n + 1):
        for dy in range(-n, n + 1):
            if dx * dx + dy * dy <= n * n + 1:
                out |= np.roll(mask, (dy, dx), (0, 1))
    return out


bpy.ops.wm.read_factory_settings(use_empty=True)
area = runpy.run_path(str(Path(__file__).resolve().parent / "ferry_area.py"))["AREA"]
area.load()
for o in area.old:
    bpy.data.objects.remove(o)
people = {n: _open(MODELS / n / f"{n}.glb") for n in ("surge", "haze")}
agents = [o for g in people.values() for o in g]
rests = {o: o.matrix_basis.copy() for o in agents}
world = [*area.new, *area.around]
studio = render.Studio(SimpleNamespace(kind="group", name="teammate"), [*world, *agents])
studio.floor.hide_render = True
studio.sun.rotation_euler = SUN.to_track_quat("Z", "Y").to_euler()
panels = []
for label, at, to, surge, haze, fov in CASES:
    eye = spot(at[0], 4.5, at[1])
    for who, (x, z) in (("surge", surge), ("haze", haze)):
        feet = spot(x, 0, z)
        for o in people[who]:
            o.matrix_basis = Matrix.Translation(feet) @ Matrix.Rotation(math.atan2(eye.x - feet.x, -(eye.y - feet.y)), 4, "Z") @ rests[o]
    cam = studio.cam
    cam.location, cam.rotation_euler = eye, (Vector(eye) - spot(to[0], 4.5, to[1])).to_track_quat("Z", "Y").to_euler()
    cam.data.type, cam.data.sensor_fit, cam.data.angle = "PERSP", "VERTICAL", math.radians(fov)
    picture = studio._render(W, H, SKY).copy()
    for o in agents:
        o.hide_render = True
    empty = studio._render(W, H, SKY)
    for o in agents:
        o.hide_render = False
    for o in world:
        o.hide_render = True
    shown = studio._render(W, H, (255, 0, 255))
    for o in world:
        o.hide_render = False
    body = np.abs(shown[..., :3].astype(int) - np.median(shown[:4, :, :3].reshape(-1, 3), 0)).sum(-1) > 24
    ring = grow(body, WIDE) & ~body
    wall = lab(np.median(empty[..., :3][ring], 0))
    far = np.linalg.norm(lab(empty[..., :3][ring]) - lab(ALLY), axis=-1)
    print(f"oc> {label}: wall L {wall[0]:.0f}, blue L {lab(ALLY)[0]:.0f}. The blue differs {np.median(far):.0f} from what is behind it, at least {np.percentile(far, 5):.0f} in 95%")
    picture[..., :3][ring] = ALLY
    panels.append((label.upper(), picture))
studio.clean()
path = Path(__file__).resolve().parent / "teammate.png"
render.save_sheet(path, "Teammates in front of Mist walls", panels, 2)
print("oc> LOOK AT", path)
