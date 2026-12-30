import re, sys
from pathlib import Path
paper = Path(__file__).resolve().parents[3] / "rest-mechinterp" / "research_paper"
forbidden = [r"item-specific features drive", r"exact features (drive|driving)",
             r"held-out (accuracy|generalization|result)", r"new benchmark",
             r"RQ8 (shows|demonstrates|confirms)"]
hits = []
for f in sorted(paper.rglob("*.tex")):
    for i, line in enumerate(f.read_text().splitlines(), 1):
        for pat in forbidden:
            if re.search(pat, line, re.I) and "no " not in line.lower() \
               and "not " not in line.lower():
                hits.append(f"{f.name}:{i}: {line.strip()}")
print("CLAIM AUDIT", "FAIL" if hits else "PASS")
[print("-", h) for h in hits]
sys.exit(1 if hits else 0)
