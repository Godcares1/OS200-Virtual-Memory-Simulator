
"""
Project: Virtual Memory Management Simulator
Course: OS200 - Operating Systems

Shared CSV and JSON input loader.
"""

import csv
import json
from pathlib import Path


class InputLoader:

    @staticmethod
    def load_csv(file_path):
        path = Path(file_path)

        if not path.is_file():
            raise FileNotFoundError(f"Input file not found: {path}")

        with path.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(
                line for line in file if line.strip()
            )

            if not reader.fieldnames:
                raise ValueError("CSV file must contain a header.")

            rows = list(reader)

        if not rows:
            raise ValueError("CSV file contains no data.")

        return rows

    @staticmethod
    def load_json(file_path):
        path = Path(file_path)

        if not path.is_file():
            raise FileNotFoundError(f"Input file not found: {path}")

        with path.open("r", encoding="utf-8-sig") as file:
            data = json.load(file)

        if not isinstance(data, (dict, list)):
            raise ValueError("JSON input must contain an object or array.")

        return data

    @staticmethod
    def load_reference_string(file_path):
        path = Path(file_path)
        extension = path.suffix.lower()

        if extension == ".json":
            data = InputLoader.load_json(path)

            if isinstance(data, dict):
                data = data.get("reference_string")

        elif extension == ".csv":
            rows = InputLoader.load_csv(path)

            if "page" not in rows[0]:
                raise ValueError("CSV must contain a 'page' column.")

            data = [row["page"] for row in rows]

        else:
            raise ValueError("Only CSV and JSON files are supported.")

        if not isinstance(data, list) or not data:
            raise ValueError("Reference string must be a non-empty list.")

        try:
            pages = [int(page) for page in data]
        except (TypeError, ValueError):
            raise ValueError("Page references must be integers.")

        if any(page < 0 for page in pages):
            raise ValueError("Page references cannot be negative.")

        return pages
