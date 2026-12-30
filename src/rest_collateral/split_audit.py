import json, os
from collections import Counter
from pathlib import Path
OUT = Path(os.environ.get("REST_COLLATERAL_OUT",
    Path(__file__).resolve().parents[2] / "collateral"))
rows = [json.loads(l) for l in (OUT/"manifest.jsonl").read_text().splitlines() if l.strip()]
pairs = [json.loads(l) for l in (OUT/"pairs.jsonl").read_text().splitlines() if l.strip()]
problems = []
roles = Counter(r.get("split_role") for r in rows)
if set(roles) != {"post_hoc"}:
    problems.append(f"split roles not uniformly post_hoc: {dict(roles)}")
hash_key = next((k for k in rows[0] if "hash" in k), None)
id_key = "item_id" if "item_id" in rows[0] else "id"
for model in ("rest_7b", "rest_3b"):
    flip = {str(r[id_key]) for r in rows if r["model"]==model and r["consistency_label"]=="flip"}
    cons = {str(r[id_key]) for r in rows if r["model"]==model and r["consistency_label"]=="consistent"}
    if flip & cons: problems.append(f"{model} id overlap flip/consistent: {sorted(flip&cons)[:5]}")
    if hash_key:
        fh = {r[hash_key] for r in rows if r["model"]==model and r["consistency_label"]=="flip"}
        ch = {r[hash_key] for r in rows if r["model"]==model and r["consistency_label"]=="consistent"}
        if fh & ch: problems.append(f"{model} hash overlap flip/consistent")
    print(model, "flip", len(flip), "consistent", len(cons), "overlap", len(flip&cons))
print("split roles:", dict(roles), "hash field:", hash_key)
flips = [r for r in rows if r["consistency_label"]=="flip"]
bad_ocr = [r for r in flips if not (r.get("ocr_recall") is not None and r["ocr_recall"] >= 0.9)]
if bad_ocr: problems.append(f"flip OCR below gate or missing: {len(bad_ocr)}")
print("flip OCR >=0.9:", len(flips)-len(bad_ocr), "/", len(flips),
      "CER recorded:", sum(r.get("ocr_cer") is not None for r in flips))
if len(pairs) != len(flips): problems.append("pairs rows != flip rows")
tok = Counter(p.get("token_counts_status") for p in pairs)
print("pairs:", len(pairs), "token_counts_status:", dict(tok))
if set(tok) != {"not_measured"}: problems.append("token counts status not uniformly not_measured")
print("SPLIT/OCR AUDIT", "FAIL: " + "; ".join(problems) if problems else "PASS")
raise SystemExit(1 if problems else 0)
