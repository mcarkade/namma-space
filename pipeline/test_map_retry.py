"""map_until_clean: a map the guards reject is matched and mapped afresh, and nothing else is retried. Stages are faked, so this needs no COLMAP.  python pipeline/test_map_retry.py"""
import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run as R


def trial(codes, tries=3, anyway=False):
    """codes: the guard's exit code on each attempt (0 = clean). Returns (result or exit code, calls, w)."""
    w = Path(tempfile.mkdtemp())
    (w / "sfm").mkdir()
    (w / "sfm" / "sfm_report.json").write_text("{}")
    (w / "path_check.json").write_text("{}")
    (w / "stair_check.json").write_text("{}")
    calls, codes = [], list(codes)

    def stage(name, args, done, cmd):
        calls.append((name, "--reuse-matches" in cmd) if "--keep-anyway" not in cmd else ("scale anyway", False))

    def check(*_):
        code = codes.pop(0) if codes else 0
        if code:
            raise SystemExit(code)

    R.stage, R.check_paths = stage, check
    args = SimpleNamespace(map_tries=tries, ran=False, publish_anyway=anyway)
    try:
        return R.map_until_clean(args, w, ["sfm", "--reuse-matches"], ["align"], ["scale"], w / "frames.json"), calls, w
    except SystemExit as e:
        return e.code, calls, w


def main():
    tries, calls, w = trial([0])
    assert tries == [{"attempt": 1, "how": "first mapping", "rejected": None}] and calls == [("scale", False)], (tries, calls)

    tries, calls, w = trial([4, 0])
    assert [t["rejected"] for t in tries] == [R.MAP_REJECTED[4], None], tries
    assert calls == [("scale", False), ("sfm", False), ("align", False), ("scale", False)], calls
    assert (w / "map_attempts" / "1" / "path_check.json").exists()

    code, calls, w = trial([4, 3, 4])
    assert code == 4, code
    assert [c for c in calls if c[0] == "sfm"] == [("sfm", False), ("sfm", False)], calls
    assert [t["exit"] for t in json.loads((w / "map_attempts.json").read_text())] == [4, 3, 4]

    # A staircase built twice (staircheck.py) is mapped again like a jump, and its report is kept.
    tries, calls, w = trial([8, 0])
    assert [t["exit"] for t in tries if t["rejected"]] == [8] and tries[-1]["rejected"] is None, tries
    assert calls == [("scale", False), ("sfm", False), ("align", False), ("scale", False)], calls
    assert (w / "map_attempts" / "1" / "stair_check.json").exists()
    code, _, _ = trial([8, 4, 8])
    assert code == 8, code

    code, calls, _ = trial([1])   # any other failure is not a mapping problem: no retry
    assert code == 1 and calls == [("scale", False)], (code, calls)

    code, calls, _ = trial([4], tries=1)
    assert code == 4 and len(calls) == 1

    # --publish-anyway (the final build) always goes on with the last map. One whose floors disagree is
    # scaled again with --keep-anyway.
    tries, calls, _ = trial([4, 4, 4], anyway=True)
    assert [t["exit"] for t in tries] == [4, 4, 4], tries
    tries, calls, _ = trial([4, 4, 3], anyway=True)
    assert [t["exit"] for t in tries] == [4, 4, 3], tries
    assert calls[-1] == ("scale anyway", False), calls
    tries, _, _ = trial([4, 8, 8], anyway=True)
    assert [t["exit"] for t in tries] == [4, 8, 8], tries
    tries, _, _ = trial([4, 8, 3, 8], anyway=True)   # floors disagree, and once scaled the stairs are doubled too
    assert tries[-1]["exit"] == 3 and tries[-1]["path_problem"] == R.MAP_REJECTED[8], tries
    code, _, _ = trial([4, 4, 3])   # without it (NAMMA_STRICT=1) the build stops
    assert code == 3, code
    print("map retry: all checks passed")


if __name__ == "__main__":
    main()
