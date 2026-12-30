import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
IN, OUT = ROOT / "inputs", ROOT / "collateral"
SOURCES = [("rest_7b", "batch9_7b_tf_controls.json"),
           ("rest_3b", "batch9_3b_tf_controls.json")]

def main():
    rows = []
    for model, f in SOURCES:
        d = json.loads((IN / f).read_text())
        for it in d["items"]:
            rows.append({
                "model": model,
                "site": d["site"],
                "item_id": str(it["id"]),
                "gold": str(it["gold"]),
                "clean_condition": "text",
                "corrupted_condition": "image",
                "lp_text": it.get("lp_text"),
                "lp_vision": it.get("lp_vision"),
                "lp_gap_text_minus_vision": (
                    it["lp_text"] - it["lp_vision"]
                    if it.get("lp_text") is not None and it.get("lp_vision") is not None
                    else None),
                "n_gold_tokens": it.get("n_gold_tokens"),
                "metric": d["metric"],
                "patch_scope": d["patch_scope"],
                "patched_position": "prompt positions, pooled",
                "n_text_prompt_tokens": None,
                "n_vision_tokens": None,
                "token_counts_status": "not_measured",
            })
    rows.sort(key=lambda r: (r["model"], r["item_id"]))
    text = "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows)
    (OUT / "pairs.jsonl").write_text(text)
    print(f"pairs.jsonl: {len(rows)} rows")
    for m in ("rest_7b", "rest_3b"):
        sub = [r for r in rows if r["model"] == m]
        gaps = [r["lp_gap_text_minus_vision"] for r in sub]
        print(m, len(sub), "mean gap", round(sum(gaps) / len(gaps), 4),
              "frac text>vision", round(sum(g > 0 for g in gaps) / len(gaps), 4))

if __name__ == "__main__":
    main()
