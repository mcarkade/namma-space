import numpy as np
exec(open("join_fit.py").read().split("s, Rm, t = fit4")[0])
f = np.load("join_fit.npz"); s, Rm, t = float(f["s"]), f["R"], f["t"]
def pos(n):
    if n in A and (n <= 226 or n >= 540): return A[n].projection_center(), "A"
    return s * Rm @ B[n].projection_center() + t, "B"
for lo, hi in ((196, 242), (530, 580)):
    print("photos", lo, "-", hi)
    print("  ", " ".join(f"{n}:{pos(n)[0][1]:.1f}{pos(n)[1]}" for n in range(lo, hi + 1, 2) if n in A or n in B))
# B-only floor level: median y of B-frame cameras for the floor B corridor/room (photos 250-520) in A frame
yb = [pos(n)[0][1] for n in range(250, 520) if n in B]
ya = [A[n].projection_center()[1] for n in list(range(30, 190))+list(range(580, 640)) if n in A]
print(f"median camera y: floor A {np.median(ya):.2f}, floor B (A frame) {np.median(yb):.2f}, difference {np.median(yb)-np.median(ya):.2f} m")
