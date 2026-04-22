import json
from pathlib import Path


def save_report(report: dict, file_path: str):
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)