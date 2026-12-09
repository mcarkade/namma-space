"""Take names the pipeline can place, and stairs takes that go one way only.  python pipeline/test_takecheck.py"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from takecheck import name_problem, stairs_problems

ramp = lambda a, b, n=200: np.linspace(a, b, n)

assert name_problem("R01_FF_Corridor") is None
assert name_problem("R03_Stairs_FF-SF") is None
assert name_problem("R04_Stairs_SF-FF_2") is None
assert name_problem("corridor_take2") and name_problem("R03_Stairs_FF")

assert stairs_problems("R03_Stairs_FF-SF", ramp(0, 3.0)) == []
assert stairs_problems("R04_Stairs_SF-FF", ramp(0, -3.0)) == []
assert stairs_problems("R01_FF_Corridor", np.r_[ramp(0, 3), ramp(3, 0)]) == []  # floors are not stairs takes

up_and_back = stairs_problems("R03_Stairs_FF-SF", np.r_[ramp(0, 3), ramp(3, 0)])
assert up_and_back and "own take" in up_and_back[0], up_and_back
wrong_way = stairs_problems("R03_Stairs_FF-SF", ramp(0, -3.0))
assert wrong_way and "swap" in wrong_way[0], wrong_way
overshoot = stairs_problems("R03_Stairs_FF-SF", np.r_[ramp(0, 4.5), ramp(4.5, 3.0)])
assert overshoot and "turns back" in overshoot[0], overshoot
assert stairs_problems("R03_Stairs_FF-SF", np.r_[ramp(0, 3.2), ramp(3.2, 3.0)]) == []  # a small dip at the top is fine

print("takecheck: names and stairs direction OK")
