import csv
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ExportWorksheetTests(unittest.TestCase):
    def test_filled_example_matches_reusable_blank(self):
        with (ROOT / "templates/export-market-comparison.csv").open(newline="", encoding="utf-8") as blank:
            headers, *blank_rows = list(csv.reader(blank))
        self.assertTrue(blank_rows)
        for row in blank_rows:
            self.assertEqual(row, [""] * len(headers))
        with (ROOT / "examples/export-market-comparison-fictional.csv").open(newline="", encoding="utf-8") as source:
            reader = csv.DictReader(source)
            self.assertEqual(reader.fieldnames, headers)
            rows = list(reader)
        self.assertEqual(len(rows), 2)
        for row in rows:
            self.assertNotIn(None, row)
            self.assertIn("fictional", row["market"])
            self.assertEqual(row["trade_source"], "")
            self.assertTrue(row["open_question"] and row["next_decision"])


if __name__ == "__main__":
    unittest.main()
