import json, subprocess, time
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent.parent
srv = subprocess.Popen([str(ROOT/"web/node_modules/.bin/vite"), "preview", "--port", "4173", "--strictPort"], cwd=ROOT/"web", stdout=subprocess.DEVNULL)
time.sleep(3); URL = "http://localhost:4173/"
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, w, h in (("desktop", 1280, 800), ("tablet", 768, 1024), ("mobile", 360, 740)):
            pg = b.new_page(viewport={"width": w, "height": h}); errs = []
            pg.on("console", lambda m: m.type in ("error", "warning") and errs.append(m.text)); pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto(URL, wait_until="networkidle"); pg.wait_for_selector(".recharts-surface")
            over = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
            pg.get_by_role("button", name="2019-20").click(); ok1 = "Loss ₹22.60 L" in pg.inner_text("#story")
            pg.get_by_role("button", name="High", exact=True).click(); n = pg.locator("#notice article").count()
            pg.select_option("#filings select", "Accounts"); rows = pg.locator("#filings li").count()
            broken = pg.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].filter(a=>!document.querySelector(a.getAttribute('href'))).length")
            print(name, dict(overflow=over, timeline=ok1, high=n, account_rows=rows, broken=broken, errors=errs))
            if name != "tablet":
                pg.goto(URL, wait_until="networkidle"); pg.wait_for_selector(".recharts-surface"); pg.screenshot(path=str(ROOT/f"docs/screenshots/{name}.png"))
        for label, body in (("invalid JSON", "{oops"), ("wrong shape", "{}")):
            pg = b.new_page(); pg.route("**/story.json", lambda r: r.fulfill(body=body)); pg.goto(URL); pg.wait_for_selector("text=could not be loaded"); print(label, "-> error screen shown")
        story = json.loads((ROOT/"web/public/story.json").read_text())
        story.update(name="Verylongcompanyname"*15, years=[], timeline=[], filings=[], findings=[], summary=[], directors=[], missingReturns=[])
        pg = b.new_page(viewport={"width": 360, "height": 740}); pg.route("**/story.json", lambda r: r.fulfill(body=json.dumps(story))); pg.goto(URL, wait_until="networkidle")
        print("empty + long name overflow:", pg.evaluate("document.documentElement.scrollWidth - innerWidth"), "| empty message:", "No accounts filed" in pg.inner_text("body"))
        b.close()
finally: srv.terminate()
