from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_required_project_files_exist():
    for relative in [
        "README.md",
        "requirements.txt",
        "docs/dataset.md",
        "docs/experimental_protocol.md",
        "scripts/download_data.py",
        "scripts/audit_dataset.py",
    ]:
        assert (ROOT / relative).is_file()
