import unittest
import copy
from decimal import Decimal
from concentration_audit import analyze

class TestAudit(unittest.TestCase):
    def analyze_values(self,*vals):
        return analyze({"holdings":[{"asset":str(i),"value":v} for i,v in enumerate(vals)]})
    def test_equal(self):
        a=self.analyze_values(25,25,25,25);self.assertEqual(a["asset_hhi_10000"],2500);self.assertEqual(a["effective_asset_count"],4)
    def test_single(self):self.assertEqual(self.analyze_values(100)["asset_hhi_fraction"],1)
    def test_unknown(self):
        a=analyze({"holdings":[{"asset":"A","value":60,"group":"tech"},{"asset":"B","value":40}]})
        self.assertEqual(a["unclassified_weight"],Decimal(".4"));self.assertIsNone(a["full_group_hhi_fraction"])
    def test_grouped(self):
        a=analyze({"holdings":[{"asset":"A","value":50,"group":"tech"},{"asset":"B","value":50,"group":"tech"}]})
        self.assertEqual(a["full_group_hhi_fraction"],1)
    def test_top(self):
        a=self.analyze_values(10,20,30,40);self.assertEqual(a["top_n_weight"],Decimal(".9"))
    def test_short(self):
        with self.assertRaises(ValueError):self.analyze_values(-1,10)
    def test_duplicate(self):
        with self.assertRaises(ValueError):analyze({"holdings":[{"asset":"A","value":1},{"asset":"A","value":2}]})

if __name__ == "__main__":
    unittest.main()
