
import json
import tempfile
import unittest
from pathlib import Path

from core.input_loader import InputLoader


class TestInputLoader(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_json_reference_string(self):
        path = self.folder / "input.json"
        path.write_text(
            json.dumps({"reference_string": [1, 2, 3]}),
            encoding="utf-8"
        )

        result = InputLoader.load_reference_string(path)

        self.assertEqual(result, [1, 2, 3])

    def test_load_csv_reference_string(self):
        path = self.folder / "input.csv"
        path.write_text(
            "page\n1\n2\n3\n",
            encoding="utf-8"
        )

        result = InputLoader.load_reference_string(path)

        self.assertEqual(result, [1, 2, 3])

    def test_csv_ignores_blank_lines(self):
        path = self.folder / "input.csv"
        path.write_text(
            "\npage\n1\n\n2\n3\n",
            encoding="utf-8"
        )

        result = InputLoader.load_reference_string(path)

        self.assertEqual(result, [1, 2, 3])

    def test_reject_negative_page(self):
        path = self.folder / "input.json"
        path.write_text(
            json.dumps({"reference_string": [1, -2, 3]}),
            encoding="utf-8"
        )

        with self.assertRaises(ValueError):
            InputLoader.load_reference_string(path)

    def test_missing_file(self):
        path = self.folder / "missing.json"

        with self.assertRaises(FileNotFoundError):
            InputLoader.load_reference_string(path)


if __name__ == "__main__":
    unittest.main()
