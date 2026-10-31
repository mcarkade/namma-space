"""How strongly each separate piece matched the main walk, read from COLMAP's match database.

    python pipeline/piece_links.py work/runs/<id>/sfm

This describes surviving verified matches, not all possible visual overlap. Pair
selection, matching failures and filtering can all hide a real join. Inspect the
boundary images before choosing explicit matching, another mapper or re-filming.
"""
import sqlite3
import sys
from collections import defaultdict
from pathlib import Path

from sfm import MIN_MATCHES, MIN_NEIGHBOUR_MATCHES, pieces

PAIR = 2147483647


def main():
    w = Path(sys.argv[1])
    db = sqlite3.connect((w / "database.db").resolve().as_uri() + "?mode=ro", uri=True)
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
    db.close()
    print(f"{len(found)} pieces; mapper minimum {MIN_NEIGHBOUR_MATCHES} matches for nearby same-clip frames; "
          f"distant pairs need {MIN_MATCHES}.")
    print("Counts describe surviving verified pairs only; missing pairs do not prove absent overlap.")
    for i, (_, names) in enumerate(found[1:], 2):
        mine = {k: v for k, v in links.items() if i in k}
        if not mine:
            print(f"Piece {i} ({len(names)} frames): no surviving verified pairs with any other piece. "
                  "Inspect boundary images and matching coverage before re-filming.")
            continue
        for (pa, pb), pairs in sorted(mine.items(), key=lambda kv: -max(kv[1])[0]):
            best = max(pairs)
            strong = sum(r >= MIN_MATCHES for r, _, _ in pairs)
            print(f"Piece {i} ({len(names)} frames) - piece {pb if pa == i else pa}: {len(pairs)} pairs, "
                  f"{strong} with {MIN_MATCHES}+ matches, best {best[0]} ({best[1]} / {best[2]})")


if __name__ == "__main__":
    main()
