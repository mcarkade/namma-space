"""Take names the pipeline can place, and stairs takes that go one way only.  python pipeline/test_takecheck.py"""
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import frames
from ingest import room_and_floor
from takecheck import duplicate_stairs, name_problem, stairs_problems

ramp = lambda a, b, n=200: np.linspace(a, b, n)

assert name_problem("R01_FF_Corridor") is None
assert name_problem("R03_Stairs_FF-SF") is None
assert name_problem("R04_Stairs_SF-FF_2") is None
assert name_problem("R05_StairsA_FF-SF") is None
assert name_problem("R06_Stairsb_SF-FF_2") is None
assert name_problem("R07_StairsC_B2-B1") is None
assert name_problem("corridor_take2") and name_problem("R03_Stairs_FF")
assert name_problem("R06_StairsBC_FF-SF")
assert name_problem("R08_Stairs_GF-SF") and name_problem("R09_StairsB_FF-1F")  # skips a floor; same floor twice
assert duplicate_stairs(["R05_StairsB_FF-SF", "R06_Stairsb_1F-SF_retake", "R07_StairsB_SF-FF"]) == {
    "R06_Stairsb_1F-SF_retake": "same staircase and direction as R05_StairsB_FF-SF: keep one of the two takes"}

assert stairs_problems("R03_Stairs_FF-SF", ramp(0, 3.0)) == []
assert stairs_problems("R04_Stairs_SF-FF", ramp(0, -3.0)) == []
assert stairs_problems("R06_StairsB_SF-FF", ramp(0, -3.0)) == []
assert "swap" in stairs_problems("R05_StairsB_FF-SF", ramp(0, -3.0))[0]
assert stairs_problems("R01_FF_Corridor", np.r_[ramp(0, 3), ramp(3, 0)]) == []  # floors are not stairs takes

up_and_back = stairs_problems("R03_Stairs_FF-SF", np.r_[ramp(0, 3), ramp(3, 0)])
assert up_and_back and "own take" in up_and_back[0], up_and_back
wrong_way = stairs_problems("R03_Stairs_FF-SF", ramp(0, -3.0))
assert wrong_way and "swap" in wrong_way[0], wrong_way
overshoot = stairs_problems("R03_Stairs_FF-SF", np.r_[ramp(0, 4.5), ramp(4.5, 3.0)])
assert overshoot and "turns back" in overshoot[0], overshoot
assert stairs_problems("R03_Stairs_FF-SF", np.r_[ramp(0, 3.2), ramp(3.2, 3.0)]) == []  # a small dip at the top is fine

assert room_and_floor("R03_Stairs_FF-SF") == room_and_floor("R03_StairsA_FF-SF") == ("Staircase", "First to Second")
assert room_and_floor("R06_Stairsb_SF-FF_2") == ("Staircase B", "Second to First")

with TemporaryDirectory() as tmp:
    root = Path(tmp)
    plain, a, b, b_reverse, b_retake = [
        root / f"{stem}.mp4" for stem in (
            "R03_Stairs_FF-SF", "R04_StairsA_FF-SF", "R05_StairsB_FF-SF",
            "R06_StairsB_SF-FF", "R07_Stairsb_FF-SF_retake",
        )
    ]
    for path in (plain, a, b, b_reverse, b_retake):
        path.touch()

    def extract(*files):
        with patch.object(sys, "argv", ["frames.py", *map(str, files), "--out", str(root / "frames")]):
            frames.main()

    with patch.object(frames, "extract_clip", side_effect=lambda video, clip, *args: [{"clip": clip, "blur": 0}]):
        extract(plain, b, b_reverse)
    kept = json.loads((root / "frames.json").read_text(encoding="utf-8"))["frames"]
    assert [f["folder"] for f in kept] == ["stairs2-3", "stairsB2-3", "stairsB3-2"]

    with patch.object(frames, "extract_clip") as decode:
        for first, second in ((plain, a), (b, b_retake), (b, b)):
            try:
                extract(first, second)
            except SystemExit as exc:
                assert "same direction" in str(exc), exc
            else:
                raise AssertionError(f"duplicate stairs takes accepted: {first.name}, {second.name}")
        decode.assert_not_called()

print("takecheck: names, stairs direction, ingest labels and duplicate takes OK")
