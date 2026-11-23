import sys, numpy as np
segs = [("corridor A 1-24",1,24),("room TT 25-195",25,195),("stairs 196-240",196,240),("corridor B 241-280",241,280),
        ("room benches 281-450",281,450),("corridor B 451-535",451,535),("stairs 536-575",536,575),("corridor A 576-640",576,640)]
for f in sys.argv[1:]:
    d = np.load(f); c = d["centres"]; n = [int(s[2:7]) + 1 if False else 0 for s in d["names"][:1]]
    names = [str(s) for s in d["names"]]
    idx = {int(s.split("_")[1].split(".")[0]) + 1: i for i, s in enumerate(names)}
    print(f, "| axes: x z = ground, y = up (aligned)" )
    for lab, a, b in segs:
        ii = [idx[k] for k in range(a, b + 1) if k in idx]
        p = c[ii]
        print(f"  {lab:24s} n={len(ii):3d} height {p[:,1].mean():5.2f} (min {p[:,1].min():5.2f} max {p[:,1].max():5.2f})  x {p[:,0].mean():6.1f} z {p[:,2].mean():6.1f}  spread x {p[:,0].std():4.1f} z {p[:,2].std():4.1f}")
