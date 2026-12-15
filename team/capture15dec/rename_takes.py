"""Give the 15 Dec hostel takes one number each, in filming order, and drop the name typos.

    python rename_takes.py <folder with the takes>

Renames every file of a take together and updates the take name inside its _meta.json. Running it twice
does nothing more. Check SHA256SUMS before running: it lists the original names.
"""
import json
import sys
from pathlib import Path

RENAMES = {
    "R01_FF_Corridor_Forward": "R01_FF_Corridor",
    "R01_FF_Corridor_Backward": "R02_FF_CorridorReturn",
    "R04_SF_Corridor_Forware": "R04_SF_Corridor",
}

folder = Path(sys.argv[1])
for old, new in RENAMES.items():
    files = [p for p in folder.iterdir() if p.name == old + ".mp4" or p.name.startswith(old + "_")]
    for p in files:
        target = p.with_name(new + p.name[len(old):])
        if target.exists():
            sys.exit(f"{target.name} already exists; not overwriting it")
        p.rename(target)
        print(f"{p.name} -> {target.name}")
    meta = folder / f"{new}_meta.json"
    if meta.exists():
        data = json.loads(meta.read_text(encoding="utf-8"))
        if data.get("take") != new:
            data["take"] = new
            meta.write_text(json.dumps(data), encoding="utf-8")
print("Takes now:", ", ".join(sorted(p.stem for p in folder.glob("R*.mp4"))))
