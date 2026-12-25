"""Raw filings -> web/public/story.json. Money is in lakh rupees."""
import json, math, re, sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UNIT = {"rupees": 1e-5, "lakhs": 1, "crores": 100}

def iso(s):
    for f in ("%Y-%m-%d", "%d/%m/%Y"):
        try: return datetime.strptime(s, f).date().isoformat()
        except (ValueError, TypeError): pass
def fy_of(d):
    y = int(d[:4]) - (int(d[5:7]) < 4)
    return f"{y}-{(y+1)%100:02d}"
def fys(a, b): return [f"{y}-{(y+1)%100:02d}" for y in range(int(a[:4]), int(b[:4])+1)]
def money(v):
    if v is None: return "not available"
    return ("-" if v < 0 else "") + (f"₹{abs(v)/100:,.2f} crore" if abs(v) >= 100 else f"₹{abs(v):,.2f} lakh")
def rupees(v): return money(None if v is None else v/1e5)
def pct(a, b): return round((a-b)/b*100, 1) if a is not None and b and b > 0 else None


def clean(raw):
    """Return (safe records, problems) without changing the input."""
    if not isinstance(raw, dict): raw = {}
    rows = raw.get("filings") if isinstance(raw.get("filings"), list) else []
    out, bad = [], []
    for i, r in enumerate(rows, 1):
        if not isinstance(r, dict): bad.append(f"Record {i} is not an object and was skipped."); continue
        x = dict(r); x["id"] = str(x.get("id") or f"record {i}"); x["form"] = str(x.get("form") or "Unknown")
        fy = x.get("financial_year")
        if fy is not None and not (isinstance(fy, str) and re.fullmatch(r"\d{4}-\d{2}", fy)): bad.append(f"{x['id']}: invalid financial year."); x["financial_year"] = None
        for k in ("revenue", "profit", "capital_inr", "raised_inr", "amount_inr"):
            v = x.get(k)
            if v is not None and (isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v)): bad.append(f"{x['id']}: {k} is not a number."); x[k] = None
        if x["form"] == "Accounts":
            if not x.get("financial_year"): bad.append(f"{x['id']}: accounts have no usable year.")
            if x.get("unit") not in ("rupees", "lakhs", "crores"): bad.append(f"{x['id']}: unknown unit, so amounts are not used.")
            if x.get("revenue") is None or x.get("profit") is None: bad.append(f"{x['id']}: revenue or profit is missing.")
        d = x.get("directors"); x["directors"] = [n for n in d if isinstance(n, str) and n] if isinstance(d, list) else []
        if x.get("name") is not None and not isinstance(x["name"], str): x["name"] = None
        if not iso(x.get("filed")): bad.append(f"{x['id']}: filing date is missing or unreadable.")
        out.append(x)
    return out, bad

def build(raw, today=None):
    findings = []
    def add(title, severity, kind, fy, what, why, handled, sources=()):
        findings.append(dict(title=title, severity=severity, kind=kind, fy=fy, what=what, why=why, handled=handled, sources=list(sources)))

    seen, filings = set(), []
    records, problems = clean(raw)
    raw = raw if isinstance(raw, dict) else {}
    for p in problems:
        add("Record could not be fully read", "Medium", "Data issue", None, p, "Some information may be missing from this story.", "Unreadable values are treated as unavailable.")
    for r in records:
        x = {**r, "filed": iso(r.get("filed"))}
        if r.get("filed") != x["filed"]:
            add("Unusual date format", "Low", "Data issue", x.get("financial_year"), f"A date was written as {r.get('filed')}.", "Mixed formats can break sorting.", "Converted to a standard date where readable.", [x["id"]])
        key = json.dumps(x, sort_keys=True)
        if key in seen:
            add("Filing recorded twice", "Low", "Data issue", x.get("financial_year"), f"Filing {x['id']} appears more than once.", "It could be double counted.", "Counted once.", [x["id"]])
            continue
        seen.add(key); filings.append(x)
    filings.sort(key=lambda x: x["filed"] or "")

    by_year = {}
    for x in filings:
        if x["form"] == "Accounts" and x.get("financial_year"): by_year.setdefault(x["financial_year"], []).append(x)
    def val(x, k):
        v, u = x.get(k), UNIT.get(x.get("unit"))
        return None if v is None or u is None else round(v*u, 4)
    years = []
    for fy in (fys(min(by_year), max(by_year)) if by_year else []):
        v = by_year.get(fy, [])
        r, p = (val(v[-1], "revenue"), val(v[-1], "profit")) if v else (None, None)
        years.append(dict(fy=fy, revenue=r, profit=p, margin=round(p/r*100, 1) if r and p is not None else None, source=v[-1]["id"] if v else None, suspect=False, revised=len(v) > 1))
        if len(v) > 1:
            add("Accounts were revised", "Medium", "Data issue", fy, f"Revenue went from {money(val(v[0],'revenue'))} to {money(r)}; profit from {money(val(v[0],'profit'))} to {money(p)}.", "Two versions of the same year exist.", "The latest version is used.", [a["id"] for a in v])

    # Far below both neighbours, and x100 fits between them: possible unit error
    for a, b, c in zip(years, years[1:], years[2:]):
        lo, m, hi = a["revenue"], b["revenue"], c["revenue"]
        if lo and m and hi and m < .1*min(lo, hi) and min(lo, hi) <= m*100 <= max(lo, hi):
            b["suspect"] = True
            add("Figures may use the wrong unit", "High", "Data issue", b["fy"], f"Reported revenue is {money(m)}, between {money(lo)} and {money(hi)} in nearby years. A unit 100 times larger would fit.", "It shows a collapse that may not have happened. This is an inference.", "Kept as reported with a warning; left out of charts and growth figures.", [b["source"]])

    prev = None
    for y in years:
        ok = prev and not y["suspect"] and not prev["suspect"]
        y["revenueGrowth"] = pct(y["revenue"], prev["revenue"]) if ok else None
        y["profitChange"] = round(y["profit"]-prev["profit"], 2) if ok and None not in (y["profit"], prev["profit"]) else None
        prev = y
        if not y["source"]:
            add("No accounts for this year", "High", "Missing record", y["fy"], "The data has no accounts for this year.", "The performance trend has a break.", "Shown as a gap, never as zero.")
        elif y["profit"] is not None and y["profit"] < 0:
            add("The company made a loss", "Medium", "Business signal", y["fy"], f"Loss of {money(-y['profit'])} on revenue of {money(y['revenue'])}.", "Losses reduce the money available to run the business.", "Reported figure used.", [y["source"]])
        g = y["revenueGrowth"]
        if g is not None and abs(g) >= 100:
            add("Sharp change in revenue", "Low", "Business signal", y["fy"], f"Revenue changed by {g:+.1f}% in one year.", "Worth understanding the cause; not by itself a problem.", "Calculated from consecutive years.", [y["source"]])

    returns = {x.get("financial_year") for x in filings if x["form"] == "Annual return"}
    missing = [y["fy"] for y in years if y["fy"] not in returns]
    if missing:
        add("Annual returns not found", "High", "Missing record", ", ".join(missing), f"No annual return for {len(missing)} of {len(years)} financial years.", "Possible compliance gap, or incomplete data. Check the MCA record.", "Marked as not in this data, not as unfiled.")
    if years:
        today = today or date.today(); end = today.year - (today.month < 11)
        last = int(years[-1]["fy"][:4])
        newer = [f"{y}-{(y+1)%100:02d}" for y in range(last+1, end)]
        if newer: add("Latest year not covered", "Medium", "Missing record", ", ".join(newer), f"The latest accounts here are for {years[-1]['fy']}.", "The current position may differ.", "No estimate is made.")

    for a in filings:
        for b in filings:
            if a["form"] == "Loan repaid" and b["form"] == "Loan registered" and (a.get("lender"), a.get("amount_inr")) == (b.get("lender"), b.get("amount_inr")) and a["filed"] and b["filed"] and a["filed"] < b["filed"]:
                add("Loan dates conflict", "High", "Data issue", fy_of(a["filed"]), f"Repayment filed {a['filed']}, before the loan was registered on {b['filed']}.", "The loan's status cannot be confirmed.", "Both records shown unchanged.", [a["id"], b["id"]])

    people = {}
    for x in filings:
        for n in x.get("directors", []): people[n] = dict(name=n, joined=x["filed"], left=None, basis="Named at incorporation")
        if x["form"] == "Director joined" and x.get("name"): people[x["name"]] = dict(name=x["name"], joined=x["filed"], left=None, basis="Joining filing")
        if x["form"] == "Director left" and x.get("name"):
            people.setdefault(x["name"], dict(name=x["name"], joined=None, left=None, basis="Exit filing"))["left"] = x["filed"]

    def describe(x):
        f = x["form"]
        if f == "Incorporation": return f"Company set up with capital of {rupees(x.get('capital_inr'))}."
        if f == "Accounts": return f"Yearly accounts for {x.get('financial_year')} filed" + (" (revised)." if x.get("note") == "Revised" else ".")
        if f == "Annual return": return f"Annual return filed; shareholders: {x.get('shareholders','not stated')}."
        if f == "Share allotment": return f"New shares issued ({x.get('shares','number not stated')}), raising {rupees(x.get('raised_inr'))}."
        if f.startswith("Loan"): return f"{f}: {rupees(x.get('amount_inr'))}, {x.get('lender','lender not named')}."
        if f.startswith("Director"): return f"{x.get('name') or 'A director'} {'joined' if 'joined' in f else 'left'} the board."
        return f
    for x in filings: x["text"] = describe(x)

    inc = next((x for x in filings if x["form"] == "Incorporation"), None)
    dated = [x for x in filings if x["filed"]]
    timeline = [dict(fy=fy, events=[dict(date=x["filed"], text=x["text"]) for x in dated if fy_of(x["filed"]) == fy]) for fy in (fys(fy_of(dated[0]["filed"]), fy_of(dated[-1]["filed"])) if dated else [])]

    rank = {"High": 0, "Medium": 1, "Low": 2}
    findings.sort(key=lambda f: rank[f["severity"]])
    good = [y for y in years if y["revenue"] is not None and y["profit"] is not None and not y["suspect"]]
    summary = []
    if good:
        a, b = good[0], good[-1]
        losses = [y["fy"] for y in good if y["profit"] < 0]
        best = max(good, key=lambda y: y["profit"])
        high = [f["title"] for f in findings if f["severity"] == "High"]
        way = "higher" if b["revenue"] > a["revenue"] else "not higher"
        trend = f"Revenue is {way} in {b['fy']} than in {a['fy']}." if a is not b else "Only one year has usable accounts, so no trend can be judged."
        summary = [
            ("What happened?", f"{raw.get('company') or 'The company'} has {len(filings)} unique filings in this data" + (f", starting with incorporation filed on {inc['filed']}." if inc else ".")),
            ("How did performance change?", f"Revenue went from {money(a['revenue'])} in {a['fy']} to {money(b['revenue'])} in {b['fy']}. Profit went from {money(a['profit'])} to {money(b['profit'])}."),
            ("Achievements and setbacks", f"Highest profit: {money(best['profit'])} in {best['fy']}. " + (f"Losses in {', '.join(losses)}." if losses else "No loss years in usable data.")),
            ("What should you check?", "; ".join(dict.fromkeys(high)) + "." if high else "No high-priority findings."),
            ("Overall direction", trend + " Gaps or doubtful values may affect the picture, and it does not predict the future."),
        ]
    name = raw.get("company") if isinstance(raw.get("company"), str) else None
    out = dict(name=name, note=raw.get("note"), incorporated=inc["filed"] if inc else None, directors=list(people.values()), years=years, timeline=timeline, filings=filings, missingReturns=missing, findings=findings, summary=[dict(q=q, a=a) for q, a in summary])
    return out

def main():
    try: raw = json.loads((ROOT/"data/raw/filings.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e: sys.exit(f"Could not read data/raw/filings.json: {e}")
    out = build(raw)
    (ROOT/"web/public/story.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(len(out["filings"]), "filings,", len(out["findings"]), "findings")

if __name__ == "__main__": main()
