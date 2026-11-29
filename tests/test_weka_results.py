import csv
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
WEKA = ROOT / "experiments" / "weka"


class WekaResultTests(unittest.TestCase):
    def test_all_stage_model_combinations_are_present(self):
        with (WEKA / "results.csv").open(newline="", encoding="utf-8") as handle:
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

    def test_three_seed_repeats_are_present(self):
        with (WEKA / "results_all_seeds.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))

        self.assertEqual(len(rows), 27)
        self.assertEqual({row["seed"] for row in rows}, {"1", "7", "42"})

    def test_aggregated_metrics_are_finite_and_nonnegative(self):
        with (WEKA / "results_aggregated.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))

        self.assertEqual(len(rows), 9)
        for row in rows:
            with self.subTest(stage=row["stage"], model=row["classifier"]):
                for metric in ("mae_mean", "rmse_mean", "mae_std", "rmse_std"):
                    self.assertGreaterEqual(float(row[metric]), 0)
                correlation = float(row["correlation_coefficient_mean"])
                self.assertGreaterEqual(correlation, -1)
                self.assertLessEqual(correlation, 1)


if __name__ == "__main__":
    unittest.main()
