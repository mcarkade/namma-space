"""Check an offline New SAC copy. Only reads files. Requires Python 3.8+."""

import argparse
import csv
import hashlib
from pathlib import Path


def matches(path, row):
    if path.stat().st_size != int(row["bytes"]):
        return False
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for data in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            h.update(data)
    return h.hexdigest() == row["sha256"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Local copy on disk, not the phone")
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("Choose the local capture directory")
    with Path(__file__).with_name("phone.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 27 or len({r["sha256"] for r in rows}) != 27:
        parser.error("Expected 27 unique originals in phone.csv. Check the branch.")
    index = {}
    for path in args.folder.rglob("*"):
        if path.is_file():
            index.setdefault(path.name, []).append(path)
    passed = 0
    for row in rows:
        names = [Path(row[k]).name for k in ("source", "file")]
        paths = [p for name in names for p in index.get(name, [])]
        if not paths:
            print("MISSING", names[0])
            continue
        good = next((p for p in paths if matches(p, row)), None)
        if good:
            passed += 1
            print("OK", names[1][:3], good.relative_to(args.folder))
        else:
            print("RECOPY", names[0])
    print(f"{passed}/27 originals verified by size and SHA-256")
    return int(passed != 27)


if __name__ == "__main__":
    raise SystemExit(main())
