import json
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "collateral"

def load(name):
    return [json.loads(l) for l in (OUT / name).read_text().splitlines()]

def audit():
    manifest = load("manifest.jsonl")
    collateral = load("collateral.jsonl")
    controls = load("controls.jsonl")
    problems = []
    counts = Counter((r["model"], r["consistency_label"]) for r in manifest)
    if counts[("rest_7b", "flip")] != 46:
        problems.append("7b flip count wrong")
    if counts[("rest_3b", "flip")] != 112:
        problems.append("3b flip count wrong")
    within = Counter((r["model"], r["item_hash"]) for r in manifest)
    if any(c > 1 for c in within.values()):
        problems.append("duplicate item hash within a model")
    flips = [r for r in manifest if r["consistency_label"] == "flip"]
    if any(r["ocr_recall"] is None for r in flips):
        problems.append("OCR missing for some flip items")
    if any(not r["ocr_survived"] for r in flips):
        problems.append("OCR below 0.9 recall for some flip items")
    if counts[("rest_7b", "consistent")] != 295:
        problems.append("7b consistent count wrong")
    if counts[("rest_3b", "consistent")] != 152:
        problems.append("3b consistent count wrong")
    for r in collateral:
        if r["status"] == "measured" and r["n_items"] != 32:
            problems.append(f"bad denominator {r['model']} {r['benchmark']}")
        if r["status"] == "not_measured" and r["image_acc"] is not None:
            problems.append(f"zero-filled not_measured {r['model']} {r['benchmark']}")
    for r in controls:
        if r["control"] == "set_matched_random" and r["status"] != "invalid_inconclusive":
            problems.append("matched_random must be invalid_inconclusive")
    print(f"manifest {len(manifest)} collateral {len(collateral)} controls {len(controls)}")
    print("flip counts:", dict(counts))
    print("controls:", sorted((r["model"], r["control"], r["status"]) for r in controls))
    if problems:
        print("AUDIT FAIL")
        for p in problems:
            print(" -", p)
        raise SystemExit(1)
    print("AUDIT PASS")

if __name__ == "__main__":
    audit()
