import json, sys, unittest
from datetime import date
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT/"pipeline"))
from build import build
RAW = json.loads((ROOT/"data/raw/filings.json").read_text())
T = date(2026, 12, 24)
def acc(fy, r=1, p=1, **k): return dict(id=fy, form="Accounts", filed="2020-10-01", financial_year=fy, unit="lakhs", revenue=r, profit=p, **k)

class Real(unittest.TestCase):
    o = build(RAW, T)
    def test_records(self):
        self.assertEqual({f["id"] for f in self.o["filings"]}, {f["id"] for f in RAW["filings"]})
        self.assertEqual(len(self.o["filings"]), 18)
    def test_amounts_match_raw(self):
        mul = {"rupees": 1e-5, "lakhs": 1, "crores": 100}
        for y in self.o["years"]:
            if not y["source"]: continue
            r = [f for f in RAW["filings"] if f["id"] == y["source"]][0]
            for k in ("revenue", "profit"): self.assertAlmostEqual(y[k], r[k]*mul[r["unit"]], 4)
            self.assertAlmostEqual(y["margin"], r["profit"]/r["revenue"]*100, delta=.051)
    def test_flags(self):
        y = {y["fy"]: y for y in self.o["years"]}
        self.assertTrue(y["2023-24"]["suspect"]); self.assertIsNone(y["2024-25"]["revenueGrowth"])
        self.assertIsNone(y["2020-21"]["revenue"]); self.assertEqual(y["2021-22"]["revenue"], 412.9)
        titles = {f["title"] for f in self.o["findings"]}
        for t in ("Loan dates conflict", "Filing recorded twice", "Accounts were revised", "Annual returns not found"): self.assertIn(t, titles)
    def test_order_and_directors(self):
        d = [e["date"] for t in self.o["timeline"] for e in t["events"]]
        self.assertEqual(d, sorted(d))
        self.assertEqual({p["name"] for p in self.o["directors"] if not p["left"]}, {"Meera Joshi", "Farah Khan"})

class Edge(unittest.TestCase):
    def test_no_crash(self):
        cases = [None, [], {}, "x", {"filings": None}, {"filings": [1, None, {}]}, {"company": "A"*500, "filings": []},
          {"filings": [dict(form="Director joined"), acc("bad"), acc("2019-20", "9", None), {**acc("2018-19"), "unit": "x"}]},
          {"filings": [acc("2018-19", 0, 0)]}, {"filings": [acc("2017-18"), acc("2020-21")]}]
        for c in cases:
            with self.subTest(c=str(c)[:60]): json.dumps(build(c, T), allow_nan=False)
    def test_gap_and_single_year(self):
        o = build({"filings": [acc("2017-18"), acc("2019-20")]}, T)
        self.assertIsNone(o["years"][1]["revenue"]); self.assertIsNone(o["years"][2]["revenueGrowth"])
        self.assertIn("no trend", build({"filings": [acc("2019-20")]}, T)["summary"][-1]["a"])
    def test_input_unchanged(self):
        before = json.dumps(RAW); build(RAW, T); self.assertEqual(before, json.dumps(RAW))

if __name__ == "__main__": unittest.main()
