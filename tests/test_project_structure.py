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
            "scripts/download_data.py",
            "scripts/audit_dataset.py",
            "scripts/run_weka_experiments.sh",
            "scripts/summarize_weka_results.py",
            "experiments/weka/README.md",
            "experiments/weka/results.csv",
        ]:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())


if __name__ == "__main__":
    unittest.main()
