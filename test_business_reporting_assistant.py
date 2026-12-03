import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import business_reporting_assistant as m
class ReportTests(unittest.TestCase):
    def test_verified_figures_are_listed(self):
        result = m.report([{"name": "Bookings", "value": 12, "unit": "orders", "verified": True}])
        self.assertEqual(result["lines"], ["Bookings: 12 orders"])
        self.assertIn("verified", result["note"])

    def test_an_unverified_figure_rejects_the_report(self):
        with self.assertRaises(ValueError):
            m.report([{"name": "Bookings", "value": 12, "unit": "orders", "verified": False}])
