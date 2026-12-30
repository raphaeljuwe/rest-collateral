import json, math, random
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
IN, OUT = ROOT / "inputs", ROOT / "collateral"
SOURCES = [("rest_7b", "batch9_7b_tf_controls.json"),
           ("rest_3b", "batch9_3b_tf_controls.json")]
SEED, B = 42, 10000

def paired_bootstrap(a, b):
    diffs = [x - y for x, y in zip(a, b)]
    n = len(diffs)
    rng = random.Random(SEED)
    means = sorted(sum(diffs[rng.randrange(n)] for _ in range(n)) / n
                   for _ in range(B))
    return {"mean_diff": sum(diffs) / n, "n": n,
            "ci95_low": means[int(0.025 * B)], "ci95_high": means[int(0.975 * B)],
            "frac_boot_positive": sum(m > 0 for m in means) / B}

def wilson(k, n, z=1.96):
    if n == 0:
        return None
    p = k / n
    den = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return {"k": k, "n": n, "p": p, "ci95_low": centre - half, "ci95_high": centre + half}

def main():
    out = {"seed": SEED, "bootstrap_resamples": B, "paired": {}, "collateral_wilson": {}}
    for model, f in SOURCES:
        d = json.loads((IN / f).read_text())
        top = d["set_top"]["sufficiency_delta"]["per_item"]
        out["paired"][model] = {}
        for name, v in sorted(d["controls"].items()):
            out["paired"][model][f"set_top_minus_{name}"] = paired_bootstrap(
                top, v["sufficiency_delta"]["per_item"])
    col = [json.loads(l) for l in (OUT / "collateral.jsonl").read_text().splitlines()]
    for r in col:
        if r["condition"] in ("baseline", "top5") and r["status"] == "measured":
            k = round(r["image_acc"] * r["n_items"])
            key = f"{r['model']}/{r['benchmark']}/{r['condition']}"
            out["collateral_wilson"][key] = wilson(k, r["n_items"])
    (OUT / "stats.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    for model, comps in out["paired"].items():
        for name, s in comps.items():
            print(f"{model} {name}: diff {s['mean_diff']:+.4f} "
                  f"CI95 [{s['ci95_low']:+.4f}, {s['ci95_high']:+.4f}] "
                  f"P(boot>0) {s['frac_boot_positive']:.3f} n={s['n']}")
    print("wilson entries:", len(out["collateral_wilson"]))

if __name__ == "__main__":
    main()
