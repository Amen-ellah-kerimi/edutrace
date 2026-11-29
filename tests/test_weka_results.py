import csv
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class WekaResultTests(unittest.TestCase):
    def test_all_stage_model_combinations_are_present(self):
        results = ROOT / "experiments" / "weka" / "results.csv"
        with results.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))

        self.assertEqual(len(rows), 9)
        self.assertEqual(
            {(row["stage"], row["classifier"]) for row in rows},
            {
                (stage, model)
                for stage in ("early", "intermediate", "late")
                for model in ("LinearRegression", "REPTree", "RandomForest")
            },
        )

    def test_metrics_are_finite_and_nonnegative(self):
        results = ROOT / "experiments" / "weka" / "results.csv"
        with results.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                with self.subTest(stage=row["stage"], model=row["classifier"]):
                    self.assertGreaterEqual(float(row["mae"]), 0)
                    self.assertGreaterEqual(float(row["rmse"]), 0)
                    self.assertGreaterEqual(float(row["correlation_coefficient"]), -1)
                    self.assertLessEqual(float(row["correlation_coefficient"]), 1)


if __name__ == "__main__":
    unittest.main()
