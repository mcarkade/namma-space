"""Photos sorted into one folder per part of the walk: floor1/, stairs1-2/, floor2/, stairs2-1/, ...

Identical floors fold onto each other when every photo is matched with every other, so matching only
crosses floors through the stairs:
  * every photo with every other photo in its own folder;
  * a stairs folder stairsA-B: its first half (file order) with every photo of floorA, its second half
    with every photo of floorB;
  * stairs folders between the same two floors (stairs1-2 and stairs2-1): every photo with every photo;
  * nothing else. Floors never meet each other, and stairs between different floors never meet.
"""
import re
from collections import defaultdict
from itertools import combinations

FLOOR = re.compile(r"floor(\d+)$")
STAIRS = re.compile(r"stairs(\d+)-(\d+)$")


def parse(folder):
    """('floor', n), ('stairs', a, b), or raise for any other name."""
    if m := FLOOR.fullmatch(folder):
        return ("floor", int(m[1]))
    if m := STAIRS.fullmatch(folder):
        return ("stairs", int(m[1]), int(m[2]))
    raise SystemExit(f"Folder '{folder}' is not named floorN or stairsA-B (for example floor1, stairs1-2).")


def pairs(names, folder_of):
    """Image pairs to match. names in file order; folder_of maps a name to its folder, or None for a
    flat capture, which gives every pair."""
    if not any(folder_of.get(n) for n in names):
        return list(combinations(names, 2))
    by = defaultdict(list)
    for n in names:
        by[folder_of[n]].append(n)
    kind = {f: parse(f) for f in by}
    floors = {k[1]: f for f, k in kind.items() if k[0] == "floor"}
    out = set()
    for f, members in by.items():
        out.update(combinations(members, 2))
        k = kind[f]
        if k[0] != "stairs":
            continue
        half = (len(members) + 1) // 2
        for part, floor in ((members[:half], k[1]), (members[half:], k[2])):
            if floor in floors:
                out.update((a, b) for a in part for b in by[floors[floor]])
    stairs = [f for f, k in kind.items() if k[0] == "stairs"]
    for f, g in combinations(stairs, 2):
        if {kind[f][1], kind[f][2]} == {kind[g][1], kind[g][2]}:
            out.update((a, b) for a in by[f] for b in by[g])
    return sorted(tuple(sorted(p)) for p in out)
