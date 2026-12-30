import json
from pathlib import Path
OUT = Path(__file__).resolve().parents[2] / "collateral"
def load(n):
    return [json.loads(l) for l in (OUT / n).read_text().splitlines()]
def main():
    col, con = load("collateral.jsonl"), load("controls.jsonl")
    idx = {(r["model"], r["benchmark"], r["condition"]): r for r in col}
    L = ["# Collateral table", "",
         "Generated. Do not edit by hand. Smoke-level at n=32 per benchmark.",
         "Image-accuracy delta only; text accuracy and RER not interpretable.", "",
         "| Model | Benchmark | Baseline | Top5 | Delta | n | Status |",
         "|---|---|---|---|---|---|---|"]
    for m in ("rest_7b", "rest_3b"):
        for b in ("arc", "gsm_symbolic", "mmlu", "soebench"):
            t = idx.get((m, b, "top5"))
            if t is None or t["status"] == "not_measured":
                L.append(f"| {m} | {b} | NOT MEASURED | NOT MEASURED | NOT MEASURED | 0 | not_measured |")
            else:
                base = idx[(m, b, "baseline")]
                L.append(f"| {m} | {b} | {base['image_acc']:.4f} | {t['image_acc']:.4f} | {t['image_acc']-base['image_acc']:+.4f} | {t['n_items']} | measured |")
    L += ["", "## Controls", "", "| Model | Control | Mean delta | t | n | Status |",
          "|---|---|---|---|---|---|"]
    for r in con:
        L.append(f"| {r['model']} | {r['control']} | {r['mean_delta']:+.4f} | {r['t_stat']:+.2f} | {r['n_items']} | {r['status']} |")
    stats = json.loads((OUT / "stats.json").read_text())
    L += ["", "## Collateral Wilson 95% intervals (n=32, wide by construction)", "",
          "| Model/benchmark/condition | k/n | p | CI95 |", "|---|---|---|---|"]
    for key in sorted(stats["collateral_wilson"]):
        w = stats["collateral_wilson"][key]
        L.append(f"| {key} | {w['k']}/{w['n']} | {w['p']:.4f} | "
                 f"[{w['ci95_low']:.4f}, {w['ci95_high']:.4f}] |")
    L += ["", "SoEBENCH and consistent-item collateral: NOT MEASURED, no interval."]
    L += ["", "Claim: causal but not item-specific on 7B, null on 3B,",
          "necessity null both. Matched-random invalid, not null.", ""]
    text = "\n".join(L)
    (OUT / "collateral_table.md").write_text(text)
    print(text)
if __name__ == "__main__":
    main()
