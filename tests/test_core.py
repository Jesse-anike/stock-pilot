import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import plan
class StockPilotTests(unittest.TestCase):
 def test_reorder_suggestion(self):
  rows=[{"sku":"A","quantity_sold":"5","current_stock":"10","lead_time_days":"4","target_cover_days":"14"}]
  r=plan(rows)[0]; self.assertGreater(r["recommended_reorder_quantity"],0)
 def test_sufficient_stock(self):
  r=plan([{"sku":"A","quantity_sold":"1","current_stock":"100","lead_time_days":"2","target_cover_days":"7"}])[0]; self.assertEqual(r["recommended_reorder_quantity"],0)
 def test_multiple_skus(self): self.assertEqual(len(plan([{"sku":"A","quantity_sold":"1","current_stock":"0","lead_time_days":"1","target_cover_days":"2"},{"sku":"B","quantity_sold":"1","current_stock":"0","lead_time_days":"1","target_cover_days":"2"}])),2)
