"""Measure plan destinations against the hand tags in the read-only hostel scene."""
import argparse
from copy import deepcopy
from pathlib import Path
import time

import numpy as np

from common import read_json
from places import fit_plan, read_scene


REPO = Path(__file__).resolve().parent.parent
ANCHORS = {"FF": ("vk165", "vk178"), "SF": ("vk265", "vk278")}


def marker_pairs(plan, truth, ids, entrances=False):
    positions = {}
    for floor in plan["floors"]:
        floor["markers"] = []
        by_id = {p["id"]: p for p in floor["places"]}
        door_ids = {key for key in by_id if key.startswith("washroom-")} if entrances else set()
        for key in sorted(set(ids.get(floor["floor"], ())) | door_ids):
            place, tag = by_id[key], truth[key]
            marker = {"id": key, "at": place["door"]}
            if key in door_ids:
                marker["role"] = "door"
                place["door_marker"] = key
                by_id[key.replace("washroom-", "water-cooler-")]["door_marker"] = key
            floor["markers"].append(marker)
            positions[key] = {"floor": tag["floor"], "position": tag["position"]}
    return positions


def measure(pois, truth, excluded=()):
    distances = []
    correct = 0
    for poi in pois:
        if poi["id"] in excluded:
            continue
        target = truth[poi["id"]]
        position = np.array(poi["position"])
        nearest = min(truth.values(), key=lambda p: np.linalg.norm(position - p["position"]))
        correct += nearest["id"] == target["id"]
        distances.append(np.linalg.norm(position - target["position"]))
    median, p90 = np.percentile(distances, [50, 90]) if distances else (float("nan"),) * 2
    return correct, len(distances), median, p90


def compare_read_places(plan, model, truth, image_dir, output):
    from plan_read import rapid_ocr, read_plan, write_draft

    traced = deepcopy(plan)
    markers = marker_pairs(traced, truth, ANCHORS)
    read = deepcopy(traced)
    recognize = rapid_ocr()
    for floor in read["floors"]:
        by_name = {p["name"]: p["id"] for p in floor["places"]}
        draft, = read_plan(image_dir / floor["image"], floor["floor"], by_name, recognize=recognize)["floors"]
        floor["places"] = [{**p, "id": by_name[p["name"]]} for p in draft["places"]]
        print(f"{floor['image']}: missing {', '.join(draft['missing_names']) or 'none'}")
    if output:
        write_draft(output, read)
    print("\n| Two end markers per floor | Right door / fitted | Right door / all | Median error, m | P90 error, m |")
    print("|---|---:|---:|---:|---:|")
    for label, variant in [("Hand-clicked doors", traced), ("OCR label centres", read)]:
        pois, report = fit_plan(variant, model, markers)
        for suffix, exclude in [("", ()), (" (anchors excluded)", markers)]:
            correct, count, median, p90 = measure(pois, truth, exclude)
            total = len(truth.keys() - set(exclude))
            print(f"| {label}{suffix} | {correct}/{count} | {correct}/{total} | {median:.3f} | {p90:.3f} |")
        if report["problems"]:
            print("\n" + "\n".join(report["problems"]))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--scene", type=Path, default=REPO / "viewer/public/scenes/hostel29-diag")
    ap.add_argument("--plan", type=Path, default=REPO / "test/plan/hostel_plan.json")
    ap.add_argument("--read-places", action="store_true", help="compare OCR label centres with hand-clicked doors")
    ap.add_argument("--images", type=Path, default=REPO / "team", help="directory of plan images for --read-places")
    ap.add_argument("--read-plan-output", type=Path, help="save the OCR variant for inspection")
    args = ap.parse_args()
    plan, model = read_json(args.plan), read_scene(args.scene)
    truth = {p["id"]: p for p in read_json(args.scene / "pois.json")}
    # Score by name: a plan from the editor has names only; label its places with the hand-tag ids.
    by_name = {(p["floor"], p["name"].casefold()): p["id"] for p in truth.values()}
    for i, floor in enumerate(plan["floors"]):
        for place in floor["places"]:
            place.setdefault("id", by_name[(i, place["name"].casefold())])
    if args.read_places:
        compare_read_places(plan, model, truth, args.images, args.read_plan_output)
        return
    print("| Prior / fit | Right door | Median error, m | P90 error, m |", flush=True)
    print("|---|---:|---:|---:|", flush=True)
    cases = [("Area alone", 1, {}, False), ("Two end markers per floor", 1, ANCHORS, False),
             ("Area, scale +20%", 1.2, {}, False), ("Area, scale -20%", 0.8, {}, False),
             ("Area + shared-entrance markers", 1, {}, True),
             ("Two end markers + shared-entrance markers", 1, ANCHORS, True)]
    details = []
    for name, factor, anchors, entrances in cases:
        working = deepcopy(plan)
        for floor in working["floors"]:
            floor["metres_per_unit"] *= factor
        markers = marker_pairs(working, truth, anchors, entrances)
        start = time.perf_counter()
        pois, report = fit_plan(working, model, markers)
        if {p["id"] for p in pois} != truth.keys():
            raise SystemExit(f"{name}: fitted {len(pois)} of {len(truth)} places. {report['problems']}")
        rows = [(name, measure(pois, truth))]
        if markers:
            rows.append((name + " (anchors excluded)", measure(pois, truth, markers)))
        for label, (correct, count, median, p90) in rows:
            print(f"| {label} | {correct}/{count} ({correct / count:.1%}) | {median:.3f} | {p90:.3f} |", flush=True)
        floors = ", ".join(f"{f['floor']} IoU {f['iou']:.3f}" for f in report["floors"])
        details.append(f"{name}: {floors}, {time.perf_counter() - start:.1f} s. " + "; ".join(report["problems"]))
    print("\n" + "\n".join(details))


if __name__ == "__main__":
    main()
