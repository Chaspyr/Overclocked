"""Measures a map layout: walking times, sight lines and widths. Rules are in Docs/map-design.md.

Run it with the Python inside Blender, which has numpy:
  & "C:\\Program Files\\Blender Foundation\\Blender 5.3\\blender.exe" --background --factory-startup \
    --python-exit-code 1 --python Docs\\maps\\check_layout.py -- Docs\\maps\\boardwalk.json

Add one or more parts to run only those: times, lines, draw, or site:A. The parts don't depend on each other, so
they can run at the same time. Without a part, everything runs. `draw` writes <layout>.svg next to the layout.
One grid cell is one stud.
Limits: characters are 2 studs wide, low cover is always walked around, and buildings are taller than any view.
"""
import heapq
import json
import math
import os
import sys

import numpy as np

SPEED = 16.0  # running with a rifle
EYE, HEAD_TOP = 4.5, 5.15
JUMP, JUMP_SECONDS = 4.5, 0.3  # climbing a ledge costs some time
WALL = 60.0
MARGIN = 10

path, *parts = sys.argv[sys.argv.index("--") + 1:]
with open(path, encoding="utf-8") as f:
    L = json.load(f)
parts = parts or ["times", "lines", "draw"] + ["site:" + k for k in L["sites"]]

xs = [v for a in L["areas"] for v in (a["rect"][0], a["rect"][2])]
zs = [v for a in L["areas"] for v in (a["rect"][1], a["rect"][3])]
X0, Z0, X1, Z1 = min(xs) - MARGIN, min(zs) - MARGIN, max(xs) + MARGIN, max(zs) + MARGIN
W, H = X1 - X0, Z1 - Z0

floor = np.full((W, H), np.nan)
owner = np.full((W, H), -1)
for i, a in enumerate(L["areas"]):
    x0, z0, x1, z1 = a["rect"]
    s = np.s_[x0 - X0:x1 - X0, z0 - Z0:z1 - Z0]
    if "ramp" in a:
        r = a["ramp"]
        n = (x1 - x0) if r["axis"] == "x" else (z1 - z0)
        t = r["from"] + (np.arange(n) + 0.5) / n * (r["to"] - r["from"])
        floor[s] = t[:, None] if r["axis"] == "x" else t[None, :]
    else:
        floor[s] = a["height"]
    owner[s] = i
top = np.where(np.isnan(floor), WALL, floor)  # what blocks a view
solid = np.isnan(floor)
for c in L["cover"]:
    x0, z0, x1, z1 = c["rect"]
    s = np.s_[x0 - X0:x1 - X0, z0 - Z0:z1 - Z0]
    if np.isnan(floor[s]).any():
        sys.exit("cover outside the map: " + c["what"])
    top[s] = floor[s] + c["height"]
    solid[s] = True
near = solid.copy()  # cells where the middle of a character can't be
near[1:] |= solid[:-1]; near[:-1] |= solid[1:]
near[:, 1:] |= solid[:, :-1]; near[:, :-1] |= solid[:, 1:]
walk = ~near
zone = lambda i, j: L["areas"][owner[i, j]]["zone"]

MOVES = [(dx, dz, math.hypot(dx, dz)) for dx in range(-2, 3) for dz in range(-2, 3)
         if (dx or dz) and math.gcd(dx, dz) == 1]


def cell(p):
    i, j = int(math.floor(p[0])) - X0, int(math.floor(p[1])) - Z0
    if walk[i, j]:
        return i, j
    c = np.argwhere(walk)
    k = np.argmin(((c - (i, j)) ** 2).sum(1))
    return tuple(c[k])


def times(sources):
    """Seconds from the closest source to every cell."""
    d = np.full((W, H), np.inf)
    q = []
    for s in sources:
        d[s] = 0
        q.append((0.0, s))
    heapq.heapify(q)
    while q:
        t, (i, j) = heapq.heappop(q)
        if t > d[i, j]:
            continue
        for dx, dz, n in MOVES:
            a, b = i + dx, j + dz
            if not (0 <= a < W and 0 <= b < H) or not walk[a, b]:
                continue
            if n > 2 and not (walk[i + int(dx / 2), j + int(dz / 2)] and walk[a - int(dx / 2), b - int(dz / 2)]):
                continue
            up = floor[a, b] - floor[i, j]
            if up > JUMP:
                continue
            e = t + n / SPEED + (JUMP_SECONDS if up > 1.5 else 0)
            if e < d[a, b]:
                d[a, b] = e
                heapq.heappush(q, (e, (a, b)))
    return d


def mid(line):
    return ((line[0] + line[2]) / 2, (line[1] + line[3]) / 2)


def views(points, directions=360):
    """Marches from every point in every direction. Yields, per direction, for each step which points see a standing
    head there. Points whose view has reached a building are dropped."""
    pts = np.array(points)
    eyes = floor[pts[:, 0], pts[:, 1]] + EYE
    for k in range(directions):
        a = 2 * math.pi * k / directions
        dx, dz = math.cos(a), math.sin(a)
        n = np.arange(len(pts))
        x, z, eye = pts[:, 0] + 0.5, pts[:, 1] + 0.5, eyes
        block = np.full(len(pts), -np.inf)
        seen = []
        for step in range(1, 320):
            # The map has a solid border, so a view always ends before it leaves the grid.
            i, j = (x + dx * step).astype(int), (z + dz * step).astype(int)
            go = top[i, j] < WALL
            if not go.all():
                n, x, z, eye, block, i, j = n[go], x[go], z[go], eye[go], block[go], i[go], j[go]
                if not len(n):
                    break
            vis = ~solid[i, j] & ((floor[i, j] + HEAD_TOP - eye) / step > block)
            seen.append((step, n[vis], i[vis], j[vis]))
            block = np.maximum(block, (top[i, j] - eye) / step)
        yield seen


center = {k: ((s["rect"][0] + s["rect"][2]) / 2, (s["rect"][1] + s["rect"][3]) / 2) for k, s in L["sites"].items()}
ids = [a["id"] for a in L["areas"]]
START = ("ferry", "nets_road", "nets_road_n", "laundry_road", "laundry_road_n")
of = lambda *names: np.isin(owner, [ids.index(n) for n in names])
site_mask = {k: of(s["area"]) for k, s in L["sites"].items()}


def without(names, a, b):
    """Shortest time from a to b when some areas are closed."""
    global walk
    keep = walk
    walk = walk & ~of(*names)
    r = times([cell(a)])[cell(b)]
    walk = keep
    return r


def outside(o, sources):
    """Shortest time to an entrance without crossing its own site, or the other entrances would be the way in."""
    global walk
    x0, z0, x1, z1 = o["line"]
    keep = walk
    i, j = np.meshgrid(np.arange(W) + X0 + 0.5, np.arange(H) + Z0 + 0.5, indexing="ij")
    at_line = (i > x0 - 2) & (i < x1 + 2) & (j > z0 - 2) & (j < z1 + 2)
    walk = walk & (~site_mask[o["site"]] | at_line)
    r = times(sources)[cell(mid(o["line"]))]
    walk = keep
    return r


def part_times():
    fields = [times([cell(L["spawns"]["attack"])]), times([cell(mid(b["line"])) for b in L["barriers"]["attack"]]),
              times([cell(L["spawns"]["defense"])]), times([cell(mid(b["line"])) for b in L["barriers"]["defense"]])]
    print("== TIMES (s, running %g studs/s)" % SPEED)
    print("%-30s %9s %9s %9s %9s" % ("place", "att.start", "att.barr", "def.start", "def.barr"))
    places = [(o["id"] + " " + o["name"], mid(o["line"])) for o in L["openings"]]
    places += [("site " + k, c) for k, c in center.items()] + [("orb " + o["name"], o["at"]) for o in L["orbs"]]
    places += [("basin, south of the windmill", (0, 6))]
    for name, p in places:
        print("%-30s %9.1f %9.1f %9.1f %9.1f" % (name, *[f[cell(p)] for f in fields]))
    print("-- attackers from their barrier to an entrance, without crossing the site")
    for o in L["openings"]:
        if o.get("site"):
            print("%-30s %9.1f" % (o["id"] + " " + o["name"], outside(o, [cell(mid(b["line"])) for b in L["barriers"]["attack"]])))
    print("defenders A to B through the post office: %.1f" % without(["basin"], center["A"], center["B"]))
    print("A to B through the basin:                 %.1f" % without(["post"], center["A"], center["B"]))
    print("attackers Nets to Laundry:                %.1f" % times([cell((-80, 50))])[cell((74, 50))])
    m = times([cell((0, 6))])
    print("from the basin to %s" % ", ".join("%s %.1f" % (o["id"], m[cell(mid(o["line"]))]) for o in L["openings"] if o.get("site")))
    a, b = [cell(mid(o["line"])) for o in L["openings"] if o["id"] in ("A1", "B1")]
    print("attackers from A1 back around to B1:      %.1f" % times([a])[b])
    print("== WIDTHS")
    for o in L["openings"]:
        x0, z0, x1, z1 = o["line"]
        print("%-30s %g" % (o["id"] + " " + o["name"], math.hypot(x1 - x0, z1 - z0)))
    print("floor area %d studs2, map %d x %d" % ((~np.isnan(floor)).sum(), W - 2 * MARGIN, H - 2 * MARGIN))
    print("cells nobody can reach (must be 0):", int((walk & ~np.isfinite(fields[0])).sum()))


def part_lines():
    P = np.argwhere(walk)
    P = P[(P[:, 0] % 3 == 0) & (P[:, 1] % 3 == 0)]
    zones = np.array([zone(*p) for p in P])
    far, end = np.zeros(len(P)), np.zeros((len(P), 2), int)
    rows = []
    masks = {"A": site_mask["A"], "B": site_mask["B"], "post": of("post"), "start": of(*START)}
    sx, sz = cell(L["spawns"]["defense"])
    masks["spawn"] = np.zeros((W, H), bool)
    masks["spawn"][sx - 12:sx + 13, sz - 3:sz + 4] = True
    sees = {n: np.zeros(len(P), bool) for n in masks}
    for seen in views(P):
        best = np.zeros(len(P))
        for step, n, i, j in seen:
            best[n] = step
            up = step > far[n]
            far[n[up]] = step
            end[n[up]] = np.stack([i[up], j[up]], 1)
            for k, m in masks.items():
                sees[k][n[m[i, j]]] = True
        rows.append(best)
    typical = np.percentile(np.array(rows), 90, axis=0)
    on = lambda m: m[P[:, 0], P[:, 1]]
    print("== SIGHT LINES (studs). Typical: 9 of 10 directions are shorter")
    for z in ("attack", "a", "mid", "b", "defense"):
        m = zones == z
        print("%-9s longest %4.0f  typical %4.0f" % (z, far[m].max(), np.median(typical[m])))
    print("-- longest lines, one per pair of areas")
    shown = set()
    for n in np.argsort(-far):
        a, b = ids[owner[tuple(P[n])]], ids[owner[tuple(end[n])]]
        if (a, b) in shown or (b, a) in shown:
            continue
        shown.add((a, b))
        print("%4d  %s (%d, %d) -> %s (%d, %d)" % (far[n], a, P[n][0] + X0, P[n][1] + Z0, b, end[n][0] + X0, end[n][1] + Z0))
        if len(shown) == 9:
            break
    s = on(of(*START))
    print("must be 0: attack start sees A %d, B %d, post office %d; site A sees site B %d" % (
        (s & sees["A"]).sum(), (s & sees["B"]).sum(), (s & sees["post"]).sum(), (on(site_mask["A"]) & sees["B"]).sum()))
    print("must be 0: square and basin see where defenders start %d" % (on(of("square", "basin")) & sees["spawn"]).sum())


def visible_from(points):
    m = np.zeros((W, H), bool)
    for seen in views(points, 720):
        for _, _, i, j in seen:
            m[i, j] = True
    return m


def part_site(k):
    whole = site_mask[k] & walk
    x0, z0, x1, z1 = L["sites"][k]["rect"]
    plant = np.zeros((W, H), bool)
    plant[x0 - X0:x1 - X0, z0 - Z0:z1 - Z0] = True
    plant &= walk
    share = lambda m, of_what: 100 * (m & of_what).sum() / of_what.sum()
    masks = []
    print("== SITE " + k)
    for o in L["openings"]:
        if o.get("site") == k:
            l = o["line"]
            v = visible_from([cell((l[0] + (l[2] - l[0]) * t, l[1] + (l[3] - l[1]) * t)) for t in (0.2, 0.5, 0.8)])
            masks.append(v)
            print("from %s you see %d%% of the site and %d%% of the plant area" % (o["id"], share(v, whole), share(v, plant)))
    both, some = np.logical_and.reduce(masks), np.logical_or.reduce(masks)
    print("spots that watch every attacker entrance: %d%% of the site" % share(both, whole))
    print("plant spots hidden from every entrance: %d%%" % share(~some, plant))
    c = cell(center[k])
    away = np.hypot(*np.meshgrid(np.arange(W) - c[0], np.arange(H) - c[1], indexing="ij")) > 40
    print("from the bomb to outside its blast: %.1f s" % times([c])[away & walk].min())

def part_draw():
    S = 5
    COLORS = {"attack": "#DBC4B4", "a": "#EADBBE", "mid": "#F5EDDC", "b": "#BCD1CE", "defense": "#C8D1BC"}
    INK, WALLC = "#262B40", "#8E9197"
    px = lambda x: (x - X0) * S
    pz = lambda z: (z - Z0) * S + 90
    o = []
    WW, HH = W * S, H * S + 90 + 120
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WW} {HH}" width="{WW}" height="{HH}" font-family="Montserrat, Segoe UI, Arial, sans-serif">')
    o.append(f'<rect width="{WW}" height="{HH}" fill="#DADFE3"/>')
    o.append(f'<text x="30" y="58" font-size="40" font-weight="800" fill="{INK}">{L["name"]}</text>')
    o.append(f'<text x="{WW-30}" y="56" font-size="20" text-anchor="end" fill="{INK}">North is up. One square is 20 studs, or 1.25 seconds of running.</text>')
    o.append(f'<rect x="0" y="90" width="{WW}" height="{H*S}" fill="{WALLC}"/>')
    for x0, z0, x1, z1 in L.get("water", []):
        x0, z0, x1, z1 = max(x0, X0), max(z0, Z0), min(x1, X1), min(z1, Z1)
        o.append(f'<rect x="{px(x0)}" y="{pz(z0)}" width="{(x1-x0)*S}" height="{(z1-z0)*S}" fill="#86A19E"/>')
    for a in L["areas"]:
        x0, z0, x1, z1 = a["rect"]
        fill = COLORS[a["zone"]]
        if a.get("height", 0) < 0:
            fill = "#CFC0A3"
        if "ramp" in a:
            fill = "#E3D7BE"
        o.append(f'<rect x="{px(x0)}" y="{pz(z0)}" width="{(x1-x0)*S}" height="{(z1-z0)*S}" fill="{fill}"/>')
    for i in range(W):  # ledges
        for j in range(H):
            for di, dj in ((1, 0), (0, 1)):
                a, b = i + di, j + dj
                if a < W and b < H and not np.isnan(floor[i, j]) and not np.isnan(floor[a, b]) and abs(floor[i, j] - floor[a, b]) > 1.5:
                    x, z = px(X0 + a), pz(Z0 + b)
                    o.append(f'<path d="M{x} {z} {"v" if di else "h"}{S}" stroke="{INK}" stroke-width="3"/>')
    for a in L["areas"]:
        if "ramp" in a:
            x0, z0, x1, z1 = a["rect"]
            for t in range(1, 8):
                x = px(x0 + (x1 - x0) * t / 8)
                o.append(f'<path d="M{x} {pz(z0)}V{pz(z1)}" stroke="{INK}" stroke-width="1" opacity=".5"/>')
    g = [f"M{px(x)} 90V{90+H*S}" for x in range(-120, X1, 20) if x > X0] + [f"M0 {pz(z)}H{WW}" for z in range(-120, Z1, 20) if z > Z0]
    o.append(f'<path d="{"".join(g)}" stroke="{INK}" stroke-width="1" opacity=".13" fill="none"/>')
    for k, s in L["sites"].items():
        x0, z0, x1, z1 = s["rect"]
        o.append(f'<rect x="{px(x0)}" y="{pz(z0)}" width="{(x1-x0)*S}" height="{(z1-z0)*S}" fill="#FF7A1A" fill-opacity=".16" stroke="#C4560A" stroke-width="3" stroke-dasharray="10 6"/>')
        o.append(f'<text x="{px(x1)-8}" y="{pz(z0)+38}" font-size="38" font-weight="800" text-anchor="end" fill="#A34706">{k}</text>')
    for c in L["cover"]:
        x0, z0, x1, z1 = c["rect"]
        low = c["height"] <= 4
        o.append(f'<rect x="{px(x0)}" y="{pz(z0)}" width="{(x1-x0)*S}" height="{(z1-z0)*S}" fill="{"#A3A6AB" if low else "#3B4152"}" stroke="{INK}" stroke-width="2"/>')
    for team, col in (("attack", "#8A2F12"), ("defense", "#1D4F47")):
        for b in L["barriers"][team]:
            x0, z0, x1, z1 = b["line"]
            o.append(f'<path d="M{px(x0)} {pz(z0)}L{px(x1)} {pz(z1)}" stroke="{col}" stroke-width="7" stroke-dasharray="9 5"/>')
        x, z = L["spawns"][team]
        o.append(f'<circle cx="{px(x)}" cy="{pz(z)}" r="11" fill="{col}"/>')
    for q in L["orbs"]:
        x, z = px(q["at"][0]), pz(q["at"][1])
        o.append(f'<path d="M{x} {z-13}l13 13l-13 13l-13 -13z" fill="#fff" stroke="{INK}" stroke-width="3"/>')
    for a in L["areas"]:
        if a["name"]:
            x0, z0, x1, z1 = a["rect"]
            lx, lz = a.get("label", [(x0 + x1) / 2, (z0 + z1) / 2])
            turn = f' transform="rotate(-90 {px(lx)} {pz(lz)})"' if a.get("vertical") else ""
            o.append(f'<text x="{px(lx)}" y="{pz(lz)+7}" font-size="{a.get("size", 22)}" font-weight="700" text-anchor="middle" fill="{INK}" stroke="#fff" stroke-width="5" stroke-opacity=".75" paint-order="stroke"{turn}>{a["name"]}</text>')
    y = HH - 78
    items = [("#3B4152", "Full cover"), ("#A3A6AB", "Low cover, 4 studs"), ("#CFC0A3", "4 studs lower"), ("#FFD2B0", "Bomb can be planted")]
    x = 30
    for col, text in items:
        o.append(f'<rect x="{x}" y="{y-16}" width="24" height="20" fill="{col}" stroke="{INK}" stroke-width="2"/><text x="{x+34}" y="{y+1}" font-size="19" fill="{INK}">{text}</text>')
        x += 60 + len(text) * 10.5
    o.append(f'<path d="M{x+10} {y-19}l13 13l-13 13l-13 -13z" fill="#fff" stroke="{INK}" stroke-width="3"/><text x="{x+32}" y="{y+1}" font-size="19" fill="{INK}">Orb</text>')
    x = 30
    y += 42
    for col, text in (("#8A2F12", "Attackers start here, held by barriers while buying"), ("#1D4F47", "Defenders start here, held by barriers while buying")):
        o.append(f'<circle cx="{x+12}" cy="{y-6}" r="11" fill="{col}"/><path d="M{x+30} {y-6}h34" stroke="{col}" stroke-width="7" stroke-dasharray="9 5"/><text x="{x+74}" y="{y+1}" font-size="19" fill="{INK}">{text}</text>')
        x += 100 + len(text) * 9.6
    o.append("</svg>")
    svg = os.path.splitext(path)[0] + ".svg"
    with open(svg, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(o))
    print("drew", svg)

for part in parts:
    if part.startswith("site:"):
        part_site(part[5:])
    else:
        {"times": part_times, "lines": part_lines, "draw": part_draw}[part]()
