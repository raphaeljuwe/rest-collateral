import hashlib, json, unittest
from pathlib import Path
from rest_collateral.schema import CollateralRow
from rest_collateral import build_manifest

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "collateral"

def load(n):
    return [json.loads(l) for l in (OUT / n).read_text().splitlines()]

class TestCollateral(unittest.TestCase):
    def test_flip_counts(self):
        m = load("manifest.jsonl")
        self.assertEqual(sum(r["model"] == "rest_7b" for r in m), 341)
        self.assertEqual(sum(r["model"] == "rest_3b" for r in m), 264)

    def test_ocr_all_survived(self):
        m = load("manifest.jsonl")
        flips = [r for r in m if r["consistency_label"] == "flip"]
        self.assertTrue(all(r["ocr_survived"] and r["ocr_recall"] >= 0.9 for r in flips))

    def test_no_duplicate_hash_within_model(self):
        m = load("manifest.jsonl")
        keys = [(r["model"], r["item_hash"]) for r in m]
        self.assertEqual(len(keys), len(set(keys)))

    def test_collateral_denominators(self):
        for r in load("collateral.jsonl"):
            if r["status"] == "measured":
                self.assertEqual(r["n_items"], 32)
            else:
                self.assertIsNone(r["image_acc"])

    def test_zero_filled_not_measured_rejected(self):
        row = CollateralRow(model="rest_7b", site="mlp_out18", benchmark="soebench",
                            condition="top5", n_items=0, image_acc=0.0,
                            text_acc=None, rer=None, status="not_measured")
        with self.assertRaises(AssertionError):
            row.validate()

    def test_matched_random_invalid(self):
        for r in load("controls.jsonl"):
            if r["control"] == "set_matched_random":
                self.assertEqual(r["status"], "invalid_inconclusive")

    def test_deterministic_rebuild(self):
        before = {n: hashlib.sha256((OUT / n).read_bytes()).hexdigest()
                  for n in ("manifest.jsonl", "collateral.jsonl", "controls.jsonl")}
        build_manifest.main()
        after = {n: hashlib.sha256((OUT / n).read_bytes()).hexdigest()
                 for n in before}
        self.assertEqual(before, after)

if __name__ == "__main__":
    unittest.main()
