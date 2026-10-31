"""How strongly each separate piece matched the main walk, read from COLMAP's match database.

    python pipeline/piece_links.py work/runs/<id>/sfm

No matching pairs means the footage has no view in common with the main walk, so the
join has to be filmed. Pairs with many matches mean the views overlap but the mapper
did not use them, which is a setting, not a capture, problem.
"""
import sqlite3
import sys
from collections import defaultdict
from pathlib import Path

from sfm import MIN_MATCHES, pieces

PAIR = 2147483647


def main():
    w = Path(sys.argv[1])
    db = sqlite3.connect(w / "database.db")
    name = dict(db.execute("SELECT image_id, name FROM images"))
    found = pieces(w / "sparse")
    piece_of = {n: i for i, (_, names) in enumerate(found, 1) for n in names}
    links = defaultdict(list)   # (piece a, piece b) -> [(inliers, name a, name b)]
    for pair_id, rows in db.execute("SELECT pair_id, rows FROM two_view_geometries WHERE rows > 0"):
        a, b = name[pair_id // PAIR], name[pair_id % PAIR]
        pa, pb = piece_of.get(a), piece_of.get(b)
        if pa and pb and pa != pb:
            key = (pa, pb) if pa < pb else (pb, pa)
            links[key].append((rows, a, b) if pa < pb else (rows, b, a))
    print(f"{len(found)} pieces; the mapper ignores pairs with fewer than {MIN_MATCHES} matches.")
    for i, (_, names) in enumerate(found[1:], 2):
        mine = {k: v for k, v in links.items() if i in k}
        if not mine:
            print(f"Piece {i} ({len(names)} frames): no matching pairs with any other piece. Film a join.")
            continue
        for (pa, pb), pairs in sorted(mine.items(), key=lambda kv: -max(kv[1])[0]):
            best = max(pairs)
            strong = sum(r >= MIN_MATCHES for r, _, _ in pairs)
            print(f"Piece {i} ({len(names)} frames) - piece {pb if pa == i else pa}: {len(pairs)} pairs, "
                  f"{strong} with {MIN_MATCHES}+ matches, best {best[0]} ({best[1]} / {best[2]})")


if __name__ == "__main__":
    main()
