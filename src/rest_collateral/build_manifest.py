"""Build manifest, collateral, and control records from frozen inputs.

Deterministic: sorted keys, fixed input order, no timestamps.
Rebuild must be byte-identical; CI enforces this.
"""
import hashlib, json
from pathlib import Path
from .schema import FlipItemRow, CollateralRow, ControlRecord, to_dict, MODELS

ROOT = Path(__file__).resolve().parents[2]
IN, OUT = ROOT / "inputs", ROOT / "collateral"

FLIP_SOURCES = [
    ("rest_7b", "batch5_items_flip.jsonl", "ocr_7b.json"),
    ("rest_3b", "batch6_3b_items_flip.jsonl", "ocr_3b.json"),
    ("rest_7b", "batch5_items_consistent.jsonl", None),
    ("rest_3b", "batch6_3b_items_consistent.jsonl", None),
]
CAUSAL_SOURCES = [("rest_7b", "batch5_causal.json"), ("rest_3b", "batch6_3b_causal.json")]
CONTROL_SOURCES = [("rest_7b", "batch9_7b_tf_controls.json"),
                   ("rest_3b", "batch9_3b_tf_controls.json")]

def item_hash(row):
    canon = f"{row['id']}|{row['question']}|{row['gold']}"
    return hashlib.sha256(canon.encode()).hexdigest()

def flip_rows():
    rows = []
    for model, items_f, ocr_f in FLIP_SOURCES:
        ocr = ({str(i["id"]): i for i in json.loads((IN / ocr_f).read_text())["items"]} if ocr_f else {})
        for line in (IN / items_f).read_text().splitlines():
            r = json.loads(line)
            o = ocr.get(str(r["id"]), {})
            rows.append(FlipItemRow(
                item_id=str(r["id"]), item_hash=item_hash(r),
                source_benchmark="gsm_symbolic",
                consistency_label=r.get("group", "flip"),
                model=model, site=MODELS[model], split_role="post_hoc",
                gold=str(r["gold"]),
                text_pred=r.get("meta", {}).get("text_pred"),
                image_pred=r.get("meta", {}).get("image_pred"),
                ocr_recall=o.get("recall"), ocr_survived=o.get("survived"),
            ).validate())
    return rows

def collateral_rows():
    rows = []
    for model, f in CAUSAL_SOURCES:
        d = json.loads((IN / f).read_text())
        for condition, row in sorted(d["rows"].items()):
            for bench, v in sorted(row["per_benchmark"].items()):
                rows.append(CollateralRow(
                    model=model, site=MODELS[model], benchmark=bench,
                    condition=condition, n_items=d["n_items"],
                    image_acc=v["image_acc"], text_acc=v["text_acc"],
                    rer=v["rer"], ocr_status="not_measured",
                ).validate())
        rows.append(CollateralRow(
            model=model, site=MODELS[model], benchmark="soebench",
            condition="top5", n_items=0, image_acc=None, text_acc=None,
            rer=None, status="not_measured").validate())
    return rows

def control_records():
    recs = []
    for model, f in CONTROL_SOURCES:
        d = json.loads((IN / f).read_text())
        named = {"set_top": d["set_top"],
                 "set_matched_random": d["set_matched_random"],
                 **{k: v for k, v in d["controls"].items()}}
        for name, v in sorted(named.items()):
            sd = v["sufficiency_delta"]
            status = "invalid_inconclusive" if name == "set_matched_random" else "measured"
            note = ("matched features are magnitude outliers vs top features; "
                    "see matched_random_info" if status != "measured" else "")
            recs.append(ControlRecord(
                model=model, site=MODELS[model], control=name,
                features=v["features"], n_items=d["n_items"],
                mean_delta=sd["mean"], t_stat=sd["t"],
                status=status, note=note).validate())
    return recs

def write_jsonl(path, rows):
    path.parent.mkdir(exist_ok=True)
    text = "".join(json.dumps(to_dict(r), sort_keys=True) + "\n" for r in rows)
    path.write_text(text)
    return len(rows), hashlib.sha256(text.encode()).hexdigest()[:16]

def main():
    for name, rows in [("manifest.jsonl", flip_rows()),
                       ("collateral.jsonl", collateral_rows()),
                       ("controls.jsonl", control_records())]:
        n, h = write_jsonl(OUT / name, rows)
        print(f"{name}: {n} rows sha256[:16]={h}")

if __name__ == "__main__":
    main()
