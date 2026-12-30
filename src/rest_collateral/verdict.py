import json, sys
from pathlib import Path
OUT = Path(__file__).resolve().parents[2] / "collateral"
def load(n):
    return [json.loads(l) for l in (OUT/n).read_text().splitlines() if l.strip()]
def main():
    controls, collateral = load("controls.jsonl"), load("collateral.jsonl")
    stats = json.loads((OUT/"stats.json").read_text())
    reasons = []
    if any(c["status"]=="invalid_inconclusive" for c in controls):
        reasons.append("matched-random control invalid on magnitude grounds")
    nm = sorted({c["benchmark"] for c in collateral if c["status"]=="not_measured"})
    if nm: reasons.append("collateral NOT MEASURED: " + ", ".join(nm))
    reasons.append("consistent-item ablation collateral NOT MEASURED")
    ci = stats["paired"]["rest_7b"]["set_top_minus_wrong_item"]
    if ci["ci95_low"] < 0 < ci["ci95_high"]:
        reasons.append("7B item-specific component bounded near zero: "
            f"{ci['mean_diff']:+.4f} CI95 [{ci['ci95_low']:+.4f}, {ci['ci95_high']:+.4f}]")
    v = {"verdict":"INCONCLUSIVE","minimality":"unmeasured",
         "specificity":"failed on 7B wrong-item control",
         "claim":"causal but not item-specific on 7B, null on 3B, necessity null both",
         "reasons":reasons,"exit_code":2}
    (OUT/"verdict.json").write_text(json.dumps(v,indent=2,sort_keys=True)+"\n")
    print(v["verdict"],"exit",v["exit_code"])
    [print("-",r) for r in reasons]
    return 2
if __name__=="__main__": sys.exit(main())
