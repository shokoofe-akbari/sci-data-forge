import json, tempfile, unittest
from pathlib import Path
from forge import generate

class ForgeTests(unittest.TestCase):
    def test_seed_and_provenance(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            self.assertEqual(generate(a, 7, 8).read_bytes(), generate(b, 7, 8).read_bytes())
            self.assertEqual(json.loads((Path(a) / "manifest.json").read_text())["origin"], "synthetic")
