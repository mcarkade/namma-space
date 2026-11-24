import json, sys, numpy as np
from collections import deque
d = sys.argv[1]; up = float(sys.argv[2]); down = float(sys.argv[3])
m = json.load(open(f"{d}/manifest.json")); n = m["nav"]
L, D, W = n["layers"], n["depth"], n["width"]
g = np.fromfile(f"{d}/nav.bin", "<i2").reshape(L, D, W).astype(np.float32) / 1000
g[g < -32] = np.nan
ox, oz = n["origin"]; c = n["cell"]
sx, sz = m["spawn"]["position"][0], m["spawn"]["position"][2]
c0, r0 = int((sx - ox) / c), int((sz - oz) / c)
start = [(l, r0, c0) for l in range(L) if not np.isnan(g[l, r0, c0])]
print("spawn cell heights", [round(float(g[l, r0, c0]), 3) for l, _, _ in start])
seen = np.zeros(g.shape, bool); q = deque()
for s in start[:1]:
    seen[s] = True; q.append(s)
while q:
    l, r, cc = q.popleft(); h = g[l, r, cc]
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
        rr, c2 = r + dr, cc + dc
        if not (0 <= rr < D and 0 <= c2 < W): continue
        for l2 in range(L):
            h2 = g[l2, rr, c2]
            if np.isnan(h2) or seen[l2, rr, c2]: continue
            if -down <= h2 - h <= up:
                seen[l2, rr, c2] = True; q.append((l2, rr, c2))
walk = ~np.isnan(g)
for name, y in [(f["name"], f["y"]) for f in m["floors"]]:
    near = walk & (np.abs(g - y) < 0.15)
    print(f"{name} y={y}: {near.sum()*c*c:.1f} m2 walkable, {(near & seen).sum()*c*c:.1f} m2 reachable from spawn")
print("max height reached", round(float(np.nanmax(np.where(seen, g, np.nan))), 3))
print("total walkable", round(walk.sum()*c*c,1), "reachable", round(seen.sum()*c*c,1))
