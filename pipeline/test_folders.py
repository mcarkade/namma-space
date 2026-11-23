"""python pipeline/test_folders.py"""
from folders import pairs


def walk():
    folder_of = {}
    for folder, n in (("floor1", 6), ("stairs1-2", 4), ("floor2", 5), ("stairs2-1", 4)):
        for i in range(n):
            folder_of[f"{folder}_{i}"] = folder
    return sorted(folder_of), folder_of


def test_flat_folder_gives_all_pairs():
    names = [f"p_{i}" for i in range(7)]
    assert len(pairs(names, {})) == 7 * 6 // 2


def test_floors_only_meet_through_stairs():
    names, folder_of = walk()
    got = set(pairs(names, folder_of))
    f = {p: folder_of[p[0]] + "|" + folder_of[p[1]] for p in got}
    assert not any(v == "floor1|floor2" or v == "floor2|floor1" for v in f.values())
    # first half of stairs1-2 meets floor1 only, second half floor2 only
    for i in range(4):
        s = f"stairs1-2_{i}"
        with1 = any(tuple(sorted((s, "floor1_0"))) == p for p in got)
        with2 = any(tuple(sorted((s, "floor2_0"))) == p for p in got)
        assert (with1, with2) == ((True, False) if i < 2 else (False, True))
    # walked down: first half on floor2, second half on floor1
    assert tuple(sorted(("stairs2-1_0", "floor2_3"))) in got
    assert tuple(sorted(("stairs2-1_3", "floor1_3"))) in got
    assert tuple(sorted(("stairs2-1_0", "floor1_3"))) not in got
    # the two flights meet each other fully
    assert all(tuple(sorted((f"stairs1-2_{i}", f"stairs2-1_{j}"))) in got for i in range(4) for j in range(4))
    # within a folder: every pair
    assert sum(1 for p in got if folder_of[p[0]] == folder_of[p[1]] == "floor1") == 15


def test_stairs_between_other_floors_do_not_meet():
    folder_of = {"stairs1-2_0": "stairs1-2", "stairs2-3_0": "stairs2-3", "floor2_0": "floor2"}
    got = set(pairs(sorted(folder_of), folder_of))
    assert ("stairs1-2_0", "stairs2-3_0") not in got


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
