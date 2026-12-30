import json, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class Corruption(unittest.TestCase):
    def run_audit(self, mutate):
        tmp = Path(tempfile.mkdtemp())
        for n in ("manifest.jsonl", "pairs.jsonl"):
            shutil.copy(ROOT/"collateral"/n, tmp/n)
        rows = [json.loads(l) for l in (tmp/"manifest.jsonl").read_text().splitlines()]
        mutate(rows)
        (tmp/"manifest.jsonl").write_text("".join(json.dumps(r)+"\n" for r in rows))
        env = dict(os.environ, PYTHONPATH=str(ROOT/"src"), REST_COLLATERAL_OUT=str(tmp))
        return subprocess.run([sys.executable,"-m","rest_collateral.split_audit"],
                              env=env, capture_output=True, text=True)
    def test_clean_copy_passes(self):
        self.assertEqual(self.run_audit(lambda r: None).returncode, 0)
    def test_corrupt_ocr_fails(self):
        def m(rows):
            next(r for r in rows if r["consistency_label"]=="flip")["ocr_recall"] = 0.1
        self.assertNotEqual(self.run_audit(m).returncode, 0)
    def test_corrupt_split_role_fails(self):
        def m(rows): rows[0]["split_role"] = "heldout_eval"
        self.assertNotEqual(self.run_audit(m).returncode, 0)
    def test_duplicate_id_across_labels_fails(self):
        def m(rows):
            flip = next(r for r in rows if r["consistency_label"]=="flip")
            cons = next(r for r in rows if r["consistency_label"]=="consistent"
                        and r["model"]==flip["model"])
            cons["item_id"] = flip["item_id"]
        self.assertNotEqual(self.run_audit(m).returncode, 0)
if __name__ == "__main__": unittest.main()
