#!/usr/bin/env python3
"""Download and extract the official UCI Student Performance archive."""
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile
from io import BytesIO

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
URL = "https://archive.ics.uci.edu/static/public/320/student+performance.zip"

def extract_archive(payload: bytes) -> list[str]:
    """Handle both a direct data ZIP and UCI's ZIP-containing-ZIP response."""
    extracted = []
    with ZipFile(BytesIO(payload)) as outer:
        for name in outer.namelist():
            if name.lower().endswith(".zip"):
                nested_payload = outer.read(name)
                with ZipFile(BytesIO(nested_payload)) as inner:
                    inner.extractall(RAW)
                    extracted.extend(inner.namelist())
            else:
                outer.extract(name, RAW)
                extracted.append(name)
    return extracted

def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    if (RAW / "student-mat.csv").exists():
        print("student-mat.csv already exists; leaving raw data unchanged.")
        return
    print(f"Downloading official UCI archive: {URL}")
    with urlopen(URL, timeout=30) as response:
        payload = response.read()
    names = extract_archive(payload)
    print(f"Extracted {len(names)} files into {RAW}")
    for name in names:
        print(f" - {name}")
    if not (RAW / "student-mat.csv").exists():
        raise SystemExit("Expected student-mat.csv was not found after extraction.")

if __name__ == "__main__":
    main()
