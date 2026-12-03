from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ProjectStructureTests(unittest.TestCase):
    def test_required_project_files_exist(self):
        required = [
            "README.md", "report.md", "requirements.txt", "CITATION.cff",
            "data/raw/student-mat.csv", "data/processed/student-mat.arff",
            "experiments/weka/results_all_seeds.csv",
            "experiments/weka/results_aggregated.csv",
            "experiments/weka/results/tables/weka_prediction_diagnostics.md",
            "experiments/weka/results/tables/weka_prediction_metric_crosscheck.csv",
            "figures/weka_mae.png", "figures/weka_rmse.png",
            "figures/student_cohort_profile.png", "figures/categorical_cohort_profile.png",
            "figures/g3_distribution.png", "figures/numeric_correlation_matrix.png",
        ]
        required.extend(f"presentation/{name}" for name in [
            "1-problem.md", "2-data.md", "3-data-preparation.md",
            "4-methods-and-parameters.md", "5-evaluation-protocol.md",
            "6-results-and-comparison.md", "7-critical-analysis.md",
            "8-conclusion-and-demo.md",
        ])
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())

    def test_eight_markdown_briefings_only(self):
        notes = sorted(p.name for p in (ROOT / "presentation").glob("*.md"))
        self.assertEqual(len(notes), 8)
        self.assertFalse(any((ROOT / "presentation").glob("*.pptx")))

    def test_no_generated_slide_deck_or_legacy_docs_tree(self):
        self.assertFalse((ROOT / "presentation/EduTrace_8_Slide_Presentation.pptx").exists())
        self.assertFalse((ROOT / "docs").exists())
        self.assertFalse((ROOT / "notebooks").exists())
        self.assertFalse((ROOT / "src").exists())
        self.assertFalse((ROOT / "reports").exists())


if __name__ == "__main__":
    unittest.main()
