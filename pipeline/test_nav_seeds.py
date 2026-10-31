"""Floor height under each photo, on a synthetic two-storey scene.

Run: python -m unittest pipeline.test_nav_seeds -v
"""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import nav  # noqa: E402

CELL = 0.05
ORIGIN = np.array([-1.0, -1.0])
RISE, TREAD = 0.175, 0.25


def patch(x0, x1, z0, z1, y, alpha):
    xs, zs = np.meshgrid(np.arange(x0, x1, CELL) + CELL / 2, np.arange(z0, z1, CELL) + CELL / 2)
    xyz = np.stack([xs.ravel(), np.full(xs.size, y), zs.ravel()], 1)
    return xyz, np.full(xs.size, alpha)


def scene():
    parts = [
        patch(0, 4, 0, 4, 0.0, 0.5),     # ground floor
        patch(0, 4, 0, 4, -0.7, 0.8),    # its reflection, denser than the floor itself
        patch(4, 8, 4, 6, 16 * RISE, 0.5),  # upper floor
    ]
    parts += [patch(4, 5, i * TREAD, (i + 1) * TREAD, (i + 1) * RISE, 0.5) for i in range(16)]  # stairs along +z
    xyz = np.concatenate([p[0] for p in parts]).astype(np.float32)
    alpha = np.concatenate([p[1] for p in parts])
    return nav.CellIndex(xyz, alpha, ORIGIN, CELL, 220, 220)


class SeedHeightTest(unittest.TestCase):
    def test_storeys_stairs_and_low_photos(self):
        rng = np.random.default_rng(0)
        ground = [(2.0, 0.0, 0.5 + 0.25 * i) for i in range(12)]
        low = [(1.0, -0.7, 0.5 + 0.25 * i) for i in range(8)]          # phone held 0.7 m lower
        stairs = [(4.5, (i + 1) * RISE, (i + 0.5) * TREAD) for i in range(16)]
        upper = [(6.0, 16 * RISE, 4.5 + 0.25 * i) for i in range(6)]
        walk = ground + low + stairs + upper
        feet = np.array([[x, y + rng.normal(0, 0.08), z] for x, y, z in walk])
        h = nav.seed_heights(scene(), feet, np.array([0.0, 16 * RISE]), ORIGIN, CELL)

        n0, n1, n2 = len(ground), len(ground) + len(low), len(ground) + len(low) + len(stairs)
        np.testing.assert_allclose(h[:n1], 0.0, atol=0.02)                  # floor, not the reflection
        np.testing.assert_allclose(h[n2:], 16 * RISE, atol=0.02)
        treads = np.array([y for _, y, _ in stairs])
        self.assertLess(np.abs(h[n1 + 2:n2 - 2] - treads[2:-2]).max(), RISE + 0.01)  # within one step
        self.assertTrue(np.all(np.diff(h[n1:n2]) >= -0.01))                  # never steps down going up


if __name__ == "__main__":
    unittest.main()
