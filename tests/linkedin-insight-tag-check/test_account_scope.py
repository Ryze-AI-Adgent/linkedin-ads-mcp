"""Verify the account scope of the offline Insight Tag check."""

import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "skills/linkedin-insight-tag-check/scripts/main_conversion_check.py"
INPUT = REPO / "examples/data/insight-tag"


class AccountScopeTest(unittest.TestCase):
    def run_report(self, account_ids=None, change_name=False):
        with (INPUT / "conversions-by-ad-set.csv").open(newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            fields = reader.fieldnames
            rows = list(reader)
        if account_ids is not None:
            fields.append("Account ID")
            for row, account_id in zip(rows, account_ids):
                row["Account ID"] = account_id
        if change_name:
            rows[-1]["Account Name"] = "Renamed account"
        with tempfile.TemporaryDirectory() as workdir:
            report = Path(workdir) / "report.csv"
            with report.open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)
            return subprocess.run(
                [sys.executable, "-B", str(SCRIPT), str(report),
                 str(INPUT / "targets-and-site-counts.csv"), str(INPUT / "conversion-rules.csv")],
                cwd=REPO, capture_output=True, text=True,
            )

    def test_conflicting_account_ids_with_same_name(self):
        result = self.run_report(["654"] * 3 + ["765"] * 4)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("one non-empty Account ID", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_same_id_with_name_change(self):
        old = self.run_report()
        self.assertEqual(old.returncode, 0, old.stderr)
        result = self.run_report(["654"] * 7, change_name=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, old.stdout)

    def test_no_id_falls_back_to_account_name(self):
        result = self.run_report(change_name=True)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("one non-empty Account Name", result.stderr)

    def test_account_id_column_with_blank_value(self):
        result = self.run_report(["654"] * 6 + [""])
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("one non-empty Account ID", result.stderr)


if __name__ == "__main__":
    unittest.main()
