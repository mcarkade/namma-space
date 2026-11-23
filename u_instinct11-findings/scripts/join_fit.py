"""Fit the transform that puts floor B's frame into floor A's, from photos present in both models."""
import json, sys
from pathlib import Path
import numpy as np, pycolmap
R = Path.home() / "namma/work/runs"

def load(f):
    num = {x["name"]: int(x["source"][:3]) for x in json.load(open(R / f"home_floor{f}/frames.json"))["frames"]}
    rec = pycolmap.Reconstruction(R / f"home_floor{f}/sfm/scene/sparse")
    return {num[im.name]: im for im in rec.images.values()}, rec

A, recA = load("A"); B, recB = load("B")
common = sorted(set(A) & set(B))
ca = np.array([A[n].projection_center() for n in common]); cb = np.array([B[n].projection_center() for n in common])
print(len(common), "common photos", common[0], common[-1])

def fit4(src, dst):
    """yaw about +Y, uniform scale, translation, minimising squared error."""
    sx, dx = src[:, [0, 2]], dst[:, [0, 2]]
    mu_s, mu_d = sx.mean(0), dx.mean(0)
    a, b = sx - mu_s, dx - mu_d
    zs, zd = a[:, 0] + 1j * a[:, 1], b[:, 0] + 1j * b[:, 1]
    w = (np.conj(zs) * zd).sum() / (np.abs(zs) ** 2).sum()      # complex = s * exp(i*theta)
    s, th = abs(w), np.angle(w)
    c, si = np.cos(th), np.sin(th)
    # xz rotation: [x', z'] = [[c, -si], [si, c]] [x, z]
    Rm = np.array([[c, 0, -si], [0, 1, 0], [si, 0, c]])
    t = np.zeros(3)
    t[[0, 2]] = mu_d - s * (Rm[[0, 2]][:, [0, 2]] @ mu_s)
    t[1] = (dst[:, 1] - s * src[:, 1]).mean()
    return s, Rm, t

s, Rm, t = fit4(cb, ca)
pred = (s * (Rm @ cb.T)).T + t
res = np.linalg.norm(pred - ca, axis=1)
print(f"4-DOF fit: scale {s:.3f}, yaw {np.degrees(np.arctan2(Rm[2,0], Rm[0,0])):.1f} deg, t {np.round(t,2)}")
print(f"residual median {np.median(res):.2f} m, mean {res.mean():.2f}, max {res.max():.2f}  (path length of overlap {np.linalg.norm(np.diff(ca,axis=0),axis=1).sum():.1f} m)")
for lo, hi in ((206, 226), (540, 560)):
    m = [i for i, n in enumerate(common) if lo <= n <= hi]
    print(f"  photos {lo}-{hi}: residual median {np.median(res[m]):.2f} m, max {res[m].max():.2f}; height diff (A - B after fit) {np.mean(ca[m,1]-pred[m,1]):+.2f}")
np.savez("join_fit.npz", s=s, R=Rm, t=t, common=common)
