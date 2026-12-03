import csv
from pathlib import Path
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "reports" / "tables"
FIGURES = ROOT / "reports" / "figures"


class PredictionDiagnosticTests(unittest.TestCase):
    def test_all_27_weka_prediction_runs_are_exported(self):
        with (TABLES / "weka_prediction_diagnostic_metrics.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 27)
        self.assertEqual(sum(int(row["n_instances"]) for row in rows), 10665)

    def test_reptree_missing_prediction_rows_are_explicit(self):
        with (TABLES / "weka_missing_prediction_summary.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        missing = {(row["stage"], row["model"]): int(row["missing_predictions"]) for row in rows}
        self.assertEqual(sum(missing.values()), 54)
        self.assertEqual(missing[("early", "REPTree")], 1)
        self.assertEqual(missing[("intermediate", "REPTree")], 8)
        self.assertEqual(missing[("late", "REPTree")], 45)
        self.assertTrue(all(count == 0 for (stage, model), count in missing.items() if model != "REPTree"))

    def test_exported_prediction_metrics_match_weka_logs(self):
        with (TABLES / "weka_prediction_metric_crosscheck.csv").open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 27)
        differences = [
            abs(float(row[column]))
            for row in rows
            for column in ("mae_difference_vs_weka", "rmse_difference_vs_weka")
        ]
        self.assertLess(max(differences), 0.001)

    def test_diagnostic_figures_and_eight_slide_deck_exist(self):
        figures = [
            "weka_predictions_early.png", "weka_predictions_intermediate.png",
            "weka_predictions_late.png", "weka_residuals_early.png",
            "weka_residuals_intermediate.png", "weka_residuals_late.png",
            "weka_mae_by_grade_band.png",
        ]
        for name in figures:
            with self.subTest(figure=name):
                self.assertTrue((FIGURES / name).is_file())
        deck = ROOT / "presentation" / "EduTrace_8_Slide_Presentation.pptx"
        self.assertTrue(deck.is_file())
        with ZipFile(deck) as archive:
            slides = [name for name in archive.namelist()
                      if name.startswith("ppt/slides/slide") and name.endswith(".xml")]
        self.assertEqual(len(slides), 8)


if __name__ == "__main__":
    unittest.main()
