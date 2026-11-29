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

Videos take their folder from the file name used in the submission (R<nn>_<floor>_<Room>.mp4):
R01_GF_Corridor.mp4 is floor1, R05_Stairs_GF-FF.mp4 is stairs1-2. Floor codes: GF, FF, SF, TF are floors
1 to 4; <n>F is floor n + 1 (4F is floor 5, so 1F is FF); B<n> is a basement, floor 1 - n (B1 is floor0,
B2 is floor-1). Stairs are the only link between floors: a lift ride has no view that ties two floors.
Video frames are too many to match every pair on a floor, so they are matched along the walk and by
image retrieval as before, and `keeper` then drops the pairs this rule does not allow.
"""
import re
from collections import defaultdict
from itertools import combinations

FLOOR = re.compile(r"floor(-?\d+)$")
STAIRS = re.compile(r"stairs(-?\d+)-(-?\d+)$")
STAIR_WINDOW = 8
NAMED_FLOORS = {"GF": 1, "FF": 2, "SF": 3, "TF": 4}
FLOOR_CODES = r"(GF|FF|SF|TF|\d+F|B\d+)"
FLOOR_CODE = re.compile(FLOOR_CODES, re.I)
VIDEO_FLOOR = re.compile(rf"R\d+_{FLOOR_CODES}_.+", re.I)
VIDEO_STAIRS = re.compile(rf"R\d+_Stairs_{FLOOR_CODES}-{FLOOR_CODES}(_.*)?", re.I)


def floor_number(code):
    """Floor number of a floor code: GF 1, FF 2, SF 3, TF 4, <n>F n + 1, B<n> 1 - n."""
    c = code.strip().upper()
    if not FLOOR_CODE.fullmatch(c):
        raise SystemExit(f"'{code}' is not a floor code (GF, FF, SF, TF, <n>F such as 4F, or B<n> such as B1).")
    if c in NAMED_FLOORS:
        return NAMED_FLOORS[c]
    if c.startswith("B"):
        if int(c[1:]) < 1:
            raise SystemExit(f"'{code}': basements are numbered from B1.")
        return 1 - int(c[1:])
    if int(c[:-1]) < 1:
        raise SystemExit(f"'{code}': use GF for the ground floor.")
    return int(c[:-1]) + 1


def floor_pair(between):
    """(a, b) floor numbers of a stairs entry's 'between', such as 'FF-SF' or 'B1-GF'."""
    codes = between.split("-")
    if len(codes) != 2:
        raise SystemExit(f"stairs between '{between}': give two floor codes, such as GF-FF.")
    return floor_number(codes[0]), floor_number(codes[1])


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


def video_folder(stem):
    """Folder for a video named like the submission's files, or None: R01_GF_Corridor -> floor1,
    R05_Stairs_GF-FF -> stairs1-2."""
    if m := VIDEO_STAIRS.fullmatch(stem):
        return f"stairs{floor_number(m[1])}-{floor_number(m[2])}"
    if m := VIDEO_FLOOR.fullmatch(stem):
        return f"floor{floor_number(m[1])}"
    return None


def keeper(names, folder_of, window=STAIR_WINDOW):
    """keep(a, b): whether the rule above lets frames a and b be matched. Each frame belongs to one
    floor (a stairs half to the floor it is on); frames meet if they are on the same floor, or within
    `window` frames of each other in one stairs folder (for video, about STAIR_WINDOW steps of frames).
    Unlike `pairs`, stairs halves of different stairs folders on the same floor may meet; both already
    meet that floor."""
    by = defaultdict(list)
    for n in names:
        by[folder_of[n]].append(n)
    floor_of, pos = {}, {}
    for f, members in by.items():
        k = parse(f)
        for i, n in enumerate(members):
            pos[n] = i
            floor_of[n] = k[1] if k[0] == "floor" or i < (len(members) + 1) // 2 else k[2]

    def keep(a, b):
        if folder_of[a] == folder_of[b] and folder_of[a].startswith("stairs") and abs(pos[a] - pos[b]) <= window:
            return True
        return floor_of[a] == floor_of[b]
    return keep
