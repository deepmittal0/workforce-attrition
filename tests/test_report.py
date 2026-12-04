"""Exercise the command-line report with isolated synthetic input."""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ReportRegression(unittest.TestCase):
    def test_edge_case(self):
        with tempfile.TemporaryDirectory() as work:
            project = Path(work)
            shutil.copytree(ROOT / "src", project / "src")
            data = project / "data"
            data.mkdir()
            (data / "employees.csv").write_text("department,attrition\n")
            subprocess.run([sys.executable, project / "src/analyze.py"], check=True)
            summary = json.loads((project / "reports/summary.json").read_text())
            self.assertEqual(summary["headcount"], 0)
            self.assertIsNone(summary["overall_attrition_rate_pct"])
