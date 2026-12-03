from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ProjectStructureTests(unittest.TestCase):
    def test_required_project_files_exist(self):
        for relative in [
            "README.md",
            "requirements.txt",
            "docs/dataset.md",
            "docs/experimental_protocol.md",
            "docs/README.md",
            "docs/PRESENTATION_BRIEF.md",
            "docs/STEP_BY_STEP_METHOD.md",
            "docs/PRESENTER_NOTES.md",
            "docs/WEKA_PREDICTION_DIAGNOSTICS.md",
            "docs/presentation_handoff.md",
            "docs/architecture.md",
            "docs/dataset_card.md",
            "docs/evaluation.md",
            "docs/reproducibility.md",
            "docs/responsible_use.md",
            "docs/experiments/README.md",
            "docs/model_cards/README.md",
            "MODEL_CARD.md",
            "DATASET_CARD.md",
            "CITATION.cff",
            "scripts/download_data.py",
            "scripts/audit_dataset.py",
            "scripts/run_weka_experiments.sh",
            "scripts/run_weka_repeated_cv.sh",
            "scripts/run_weka_prediction_diagnostics.sh",
            "scripts/analyze_weka_predictions.py",
            "scripts/build_presentation.py",
            "scripts/aggregate_weka_repeats.py",
            "scripts/summarize_weka_results.py",
            "experiments/weka/README.md",
            "experiments/weka/results.csv",
            "experiments/weka/results_aggregated.csv",
            "reports/tables/weka_results_summary.md",
            "reports/tables/weka_prediction_diagnostics.md",
            "reports/tables/weka_prediction_metric_crosscheck.csv",
            "presentation/EduTrace_8_Slide_Presentation.pptx",
        ]:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())


if __name__ == "__main__":
    unittest.main()
