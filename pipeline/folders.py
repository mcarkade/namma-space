"""Photos sorted into one folder per part of the walk: floor1/, stairs1-2/, floor2/, stairs2-1/, ...

Identical floors fold onto each other when every photo is matched with every other, so matching only
crosses floors through the stairs. A stairs folder stairsA-B starts on floor A and ends on floor B, so
its first half (file order) belongs to floor A and its second half to floor B. The rule:
  * every photo with every other photo in a floor folder;
  * in a stairs folder, every pair within each half, and across the two halves only photos at most
    STAIR_WINDOW apart in the walk (around the half-landing). The two ends of one flight are on
    different floors and their landings look alike;
  * a stairs half with every photo of its own floor;
  * two stairs folders between the same floors: a half with the other folder's half on the same floor
    (the bottom of stairs1-2 with the bottom of stairs2-1, the tops together);
  * nothing else. Floors never meet each other, and stairs between different floors never meet.

On the first hostel capture, matching the two stair walks every photo with every photo tied the
floor 2 landing to the floor 1 landing (over 100 verified matches) and folded the building.
"""
import re
from collections import defaultdict
from itertools import combinations

FLOOR = re.compile(r"floor(\d+)$")
STAIRS = re.compile(r"stairs(\d+)-(\d+)$")
STAIR_WINDOW = 8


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
    halves = {}   # stairs folder -> {floor: photos of the half on that floor}
    for f, k in kind.items():
        if k[0] == "stairs":
            half = (len(by[f]) + 1) // 2
            halves[f] = {k[1]: by[f][:half], k[2]: by[f][half:]}
    out = set()
    for f, members in by.items():
        if kind[f][0] == "floor":
            out.update(combinations(members, 2))
            continue
        for part in halves[f].values():
            out.update(combinations(part, 2))
        out.update((a, b) for i, a in enumerate(members) for b in members[i + 1:i + 1 + STAIR_WINDOW])
        for floor, part in halves[f].items():
            if floor in floors:
                out.update((a, b) for a in part for b in by[floors[floor]])
    for f, g in combinations(halves, 2):
        if set(halves[f]) == set(halves[g]):
            for floor in halves[f]:
                out.update((a, b) for a in halves[f][floor] for b in halves[g][floor])
    return sorted(tuple(sorted(p)) for p in out)
