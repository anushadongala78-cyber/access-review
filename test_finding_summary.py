import unittest
import json
from pathlib import Path
import subprocess
import sys


class ChangeTests(unittest.TestCase):
    def test_summary_counts_match_findings(self):
        result = subprocess.run([sys.executable, 'review.py', 'examples/roles.json', 'examples/accounts.csv', '--summary'],
                                cwd=Path(__file__).parent, text=True, capture_output=True)
        self.assertEqual(result.returncode, 1)
        report = json.loads(result.stdout)
        self.assertEqual(report['counts'], {'extra': 1, 'missing': 1, 'unknown_role': 1})
        self.assertEqual(len(report['findings']), 3)
