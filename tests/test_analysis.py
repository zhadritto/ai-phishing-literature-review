import shutil
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.load_data import ROOT, load
from src.metrics import analyze, signal_detection


class AnalysisTests(unittest.TestCase):
    def setUp(self):
        self.cells, self.people = load()
        self.results = analyze(self.cells)

    def test_integrity(self):
        with TemporaryDirectory() as d:
            folder = Path(d) / "data"
            shutil.copytree(ROOT / "data", folder)
            next((folder / "raw").glob("*.csv")).write_bytes(b"invalid")
            with self.assertRaises(ValueError):
                load(folder)

    def test_totals(self):
        self.assertEqual(self.people, 683)
        self.assertEqual(sum(n for n, _ in self.cells.values()), 7973)
        self.assertEqual(sum(k for _, k in self.cells.values()), 6403)

    def test_confusion(self):
        self.assertEqual(self.results["confusion"], [
            dict(actual="phishing", phishing=4320, legitimate=1228),
            dict(actual="legitimate", phishing=342, legitimate=2083)])

    def test_errors(self):
        groups = self.results["confidence"]
        self.assertEqual([r["errors"] for r in groups], [201, 480, 889])
        self.assertAlmostEqual(sum(r["error_share"] for r in groups), 100)
        self.assertAlmostEqual(groups[-1]["error_share"], 88900/1570)

    def test_rates(self):
        rates = {r["metric"]: round(r["percent"], 2) for r in self.results["metrics"]}
        self.assertEqual(rates, dict(accuracy=80.31, recall=77.87, specificity=85.90,
                                    false_positive_rate=14.10, false_negative_rate=22.13,
                                    balanced_accuracy=81.88))

    def test_class_weights(self):
        self.assertEqual([round(r["balanced_accuracy"], 2)
                          for r in self.results["confidence"]], [63.70, 74.95, 85.64])
        self.assertAlmostEqual(self.results["baselines"][1]["accuracy"], 554800/7973)

    def test_other_counts(self):
        toy = {k: (10, 8 if k[0] == "phishing" else 6) for k in self.cells}
        self.assertAlmostEqual(analyze(toy)["baselines"][-1]["balanced_accuracy"], 70)

    def test_pooled_detection(self):
        values = self.results["signal_detection"][0]
        self.assertAlmostEqual(values["d_prime"], 1.84337113)
        self.assertAlmostEqual(values["criterion"], 0.15401352)

    def test_detection_symmetry_and_boundary(self):
        self.assertAlmostEqual(signal_detection(8, 10, 2, 10)["criterion"], 0)
        self.assertIsNone(signal_detection(10, 10, 2, 10)["d_prime"])
