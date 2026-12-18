import json, os, re, sys, unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from traffic_fine.core import analyze, chart_svg, demo_data
from traffic_fine.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class TestAgent(unittest.TestCase):
    def test_demo_shape(self):
        s=analyze(demo_data()); self.assertGreater(s["count"],0); self.assertEqual(len(s["metrics"]),3); self.assertTrue(0<=s["score"]<=100)

    def test_points_total_discount(self):
        s=analyze(demo_data()); self.assertEqual(s["metrics"][0]["value"],15); self.assertEqual(s["metrics"][1]["value"],"553.79")
        self.assertEqual(s["metrics"][2]["value"],"501.73")
    def test_validation_and_overdue(self):
        with self.assertRaises(ValueError): analyze({"fines":[]})
        s=analyze({"referenceDate":"2026-12-18","fines":[{"code":"1","points":3,"amount":100,"dueDate":"2026-12-01","status":"open"}]})
        self.assertTrue(any("Overdue" in w for w in s["warnings"]))
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(),chart_svg()); self.assertIn("<svg",chart_svg())
    def test_i18n_keys_equal(self):
        m=re.search(r"const I18N=(\{.*?\});\nlet lang",PAGE,re.S); d=json.loads(m.group(1))
        self.assertEqual(set(d),{"en","pt","es"})
        self.assertEqual(set(d["en"]),set(d["pt"])); self.assertEqual(set(d["en"]),set(d["es"]))
        self.assertIn("localStorage",PAGE); self.assertIn('data-lang="pt"',PAGE)
    def test_readmes_link_each_other(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            txt=open(os.path.join(ROOT,f),encoding="utf-8").read()
            for other in ("README.md","README.pt-BR.md","README.es.md"): self.assertIn(other,txt)
            self.assertIn("demo.gif",txt)
if __name__=="__main__": unittest.main()
