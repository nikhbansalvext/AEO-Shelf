import json
from pathlib import Path

CATALOG_DIR = Path("catalog")


def load_catalog(catalog_file: str):

    file_path = CATALOG_DIR / catalog_file

    if not file_path.exists():
        raise FileNotFoundError(
            f"No catalog found: {file_path}"
        )

    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)