import csv, json, tempfile, unittest
from pathlib import Path
from forge import generate

class ForgeTests(unittest.TestCase):
    def test_seed_and_provenance(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            self.assertEqual(generate(a, 7, 8).read_bytes(), generate(b, 7, 8).read_bytes())
            self.assertEqual(json.loads((Path(a) / "manifest.json").read_text())["origin"], "synthetic")

    def test_sample_ids_are_stable_across_counts_and_distinct_by_seed(self):
        def read_samples(directory, seed, count):
            with generate(directory, seed, count).open(encoding="utf-8", newline="") as handle:
                return list(csv.DictReader(handle))

        with tempfile.TemporaryDirectory() as directory:
            small = read_samples(directory, 7, 4)
            large = read_samples(directory, 7, 8)
            other = read_samples(directory, 8, 8)
            self.assertEqual(small, large[:4])
            ids = {row["sample_id"] for row in large}
            self.assertEqual(len(ids), 8)
            self.assertTrue(ids.isdisjoint(row["sample_id"] for row in other))
            manifest = json.loads((Path(directory) / "manifest.json").read_text())
            self.assertEqual(manifest["sample_id_column"], "sample_id")
            self.assertEqual(manifest["schema_version"], "1.1")
