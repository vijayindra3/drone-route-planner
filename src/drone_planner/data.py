"""Read the sample data in the project's data/ folder."""

import json
from pathlib import Path

DATA_FOLDER = Path(__file__).resolve().parents[2] / "data"


def load(name):
    with open(DATA_FOLDER / f"{name}.json", encoding="utf-8") as file:
        return json.load(file)
