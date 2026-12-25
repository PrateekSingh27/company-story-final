# A Company's Story
Turns raw MCA-style filing JSON into a one-minute business story. The supplied company and figures are made up.

**Live site:** _add after deploying_

![Desktop](docs/screenshots/desktop.png)
![Mobile](docs/screenshots/mobile.png)

## Quick start
Install Python and Node.js, then double-click `start.bat` (Windows) or run `./start.sh` (macOS/Linux). The app opens in your browser.

## Manual run
Quick start (macOS, Linux or Git Bash): `bash run.sh`

Or step by step:

Python 3.11+, Node 20.19+.

    cd web
    npm install
    npm run data      # use `python ../pipeline/build.py` if python3 is missing
    npm run dev

## Stack and architecture
Python (standard library), React, Vite, Tailwind, Recharts, Lucide. No backend, keys or environment variables.

`data/raw/filings.json` → `pipeline/build.py` → `web/public/story.json` → static React app

## Data processing
- Raw file is never edited. Unreadable values become unavailable and are reported.
- Dates are normalised; exact duplicates are counted once; the latest filing for a year wins.
- Money is in lakh: rupees ÷ 100,000, crores × 100.
- Margin = profit / revenue. Revenue growth needs two consecutive usable years and a positive base.
- Missing years stay empty, never zero.

## Anomaly rules
- Data: duplicates, date formats, unreadable fields, revisions, loan repaid before registration.
- Possible unit error: revenue under 10% of both neighbouring years, and ×100 falls between them. This is an inference.
- Gaps: missing accounts, annual returns, latest year (expected from November).
- Signals: losses, revenue change of 100% or more.

## Test
    python3 -m unittest discover -s tests -p 'test_*.py'
    pip install playwright && playwright install chromium
    cd web && npm run build && cd .. && python3 tests/browser.py

## Deploy (GitHub Pages)
1. Create a public repository and push this folder to `main`.
2. In Settings → Pages, set Source to **GitHub Actions**.
3. Re-run the workflow if the first run failed, then add the site link above.
