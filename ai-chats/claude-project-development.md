# Company story data analysis plan

> **Summary:** **Conversation overview**

---

## 👤 Human

I am building a take-home internship project for FileSure called "A Company's Story".
The objective is to transform raw Indian company MCA filing data (provided in JSON format) into a visually appealing, interactive web application that tells a company's business story in a way that business owners, CAs and lawyers can understand within one minute.
PHASE 1: DATA ANALYSIS AND PROJECT ARCHITECTURE
First, thoroughly inspect all the JSON files provided in the project directory.

1. DATA UNDERSTANDING

* Identify every JSON file and understand its structure.
* Identify company master data, directors, financial statements, annual filings and other available records.
* Understand relationships between different records.
* Identify missing fields, null values, duplicate records, inconsistent dates and incorrect data types.
* Never assume a field exists without checking the actual JSON.
* Create a clear data dictionary documenting the available fields.

2. FINANCIAL ANALYSIS
Extract and calculate relevant metrics wherever the source data supports them:

* Year-wise revenue.
* Year-wise profit or loss.
* Revenue growth percentage.
* Profit growth or decline.
* Profit margins, where possible.
* Changes in company financial performance.
* Director and management changes.
* Filing history and filing gaps.

3. DATA ANOMALY DETECTION

Carefully inspect the dataset and identify unusual patterns, such as:

* Missing financial years.
* Sudden revenue increases or decreases.
* Significant losses.
* Inconsistent financial figures.
* Duplicate or conflicting records.
* Missing annual filings.
* Unusual director changes.
* Other suspicious or noteworthy patterns supported by the data.

For each anomaly, document:

* What happened.
* Which record or financial year is involved.
* Why it matters.
* How the application should explain it to a non-technical user.

Distinguish verified data issues from potential business risks. Do not make unsupported legal or financial allegations.

4. DATA PROCESSING ARCHITECTURE
Design a clean data processing pipeline that:

* Reads the original JSON files.
* Validates and normalizes the data.
* Handles missing and inconsistent values.
* Calculates financial metrics.
* Detects anomalies.
* Produces structured data for the frontend.

Keep the original JSON unchanged.

5. PROJECT ARCHITECTURE

Recommend an appropriate technology stack for a lightweight, reliable and free-to-deploy application.
Prefer:

* React with Vite for the frontend.
* Python with FastAPI for the backend if a backend is necessary.
* Recharts for visualizations.
* Tailwind CSS for styling.
* Lucide icons.
* JSON-based data processing.

You may recommend a simpler architecture if it provides better reliability and deployment simplicity.

6. FINAL OUTPUT

Before implementing anything, provide:

* Dataset structure analysis.
* Data dictionary.
* List of identified anomalies.
* Financial calculations and methodology.
* Proposed application architecture.
* Folder structure.
* Development roadmap.

IMPORTANT:
Do not fabricate company information, financial values or anomalies.
Every conclusion must be traceable to the supplied JSON data.
If something cannot be calculated because information is missing, explicitly mention it.
Do not begin full application development yet. Complete the analysis and architecture first.

---

## 🤖 Claude

<details>
<summary>💭 Thinking</summary>



</details>

I'll start by checking which JSON files are in the project directory, so the analysis rests only on your actual data.

<details>
<summary>💭 Thinking</summary>



</details>

**No JSON files came through**: the upload folder is empty. So I can't yet give you the dataset analysis, data dictionary, anomalies or figures. Please attach all the JSON files (a ZIP is fine).

Here is the provisional plan, which I'll adjust once I see the data.

## Architecture
I recommend **no backend**. The data is supplied as files, so Python can process it once and the app can ship as a static site.

`raw JSON → validate → normalise → metrics → anomaly rules → company_story.json → React app`

The stack is Python for processing, then React, Vite, Tailwind, Recharts and Lucide, hosted on Vercel, Netlify or Cloudflare Pages. Add FastAPI only if users must upload their own JSON and you want processing on a server.

## Folder structure
```
company-story/
├── data/raw/            # originals, never edited
├── pipeline/            # load, validate, normalise, metrics, anomalies, build
│   └── tests/
├── web/
│   ├── public/data/company_story.json
│   └── src/{components,sections,lib}/
└── docs/                # data dictionary, anomalies, methodology
```

## Calculation rules
| Metric | Method | If not possible |
|---|---|---|
| Revenue growth | (current − previous) / previous × 100 | "N/A" if a year is missing or the base is 0 |
| Profit change | Absolute change, plus % if the base is positive | Label "turned profitable", "turned loss-making" or "loss widened/narrowed" |
| Profit margin | Net profit / revenue × 100 | "N/A" if revenue is missing or 0 |

Missing values stay `null`, never 0. Standalone and consolidated figures stay separate, and units are confirmed before anything is formatted as lakh or crore.

## Anomaly checks to run (not findings)
- **Data issues:** duplicate or conflicting records, missing years, bad dates or types, totals that don't reconcile.
- **Business signals:** sharp revenue swings, significant losses, frequent director changes.
- **Filing gaps:** absent AOC-4 (financial statements) or MGT-7/7A (annual return) records. "Not in this dataset" will be worded differently from "not filed".

Each finding will carry its source file, record, financial year and a plain-English explanation.

## Roadmap
1. Inspect the JSON and write the data dictionary.
2. Build and test the pipeline.
3. Review the anomalies and thresholds.
4. Design the one-minute story: snapshot, performance, people, filings, things to check.
5. Build the UI, then test and deploy.

If FileSure sent a brief with evaluation criteria or a deadline, include that with the files.

---

## 👤 Human

---

## 🤖 Claude

<details>
<summary>💭 Thinking</summary>



</details>

Got the file. I'll run a quick check over it so the counts and calculations are exact.

<details>
<summary>💭 Thinking</summary>



</details>

I analysed `filings.json`. It has one company, **Tarangini Packaging Private Limited**, with 19 records and 18 unique IDs. The file says the company and figures are made up, so the app should label them as sample data.

## 1. Dataset structure
The top level has `note`, `company` (a name string only) and `filings[]`.

| Form | Records | Extra fields |
|---|---|---|
| Accounts | 10 (9 unique) | `unit`, `revenue`, `profit`, `note` (one record) |
| Annual return | 3 | `shareholders` |
| Incorporation | 1 | `directors[]`, `capital_inr` |
| Share allotment | 1 | `shares`, `raised_inr` |
| Loan registered / repaid | 1 each | `lender`, `amount_inr` |
| Director left / joined | 1 each | `name` |

The only links between records are `financial_year`, director name and lender name. There are no director or loan IDs.

## 2. Data dictionary
| Field | Type | Meaning and handling |
|---|---|---|
| `id` | string | Filing ID, duplicated once |
| `form` | string | Record type |
| `filed` | string | Filing date; ISO except one `DD/MM/YYYY` |
| `financial_year` | string/null | Set only for Accounts and Annual return |
| `unit` | string | `rupees`, `lakhs` or `crores` |
| `revenue`, `profit` | number | In `unit`; negative profit is a loss |
| `directors`, `name` | array, string | Director names |
| `capital_inr`, `raised_inr`, `amount_inr` | integer | Rupees |
| `shares`, `shareholders` | integer | Counts |
| `lender` | string | Lender name |
| `note` | string | "Revised" |

**Not in the data:** CIN, address, company status, DINs, balance sheet, auditor, AGM dates and due dates.

## 3. Financials (₹ lakh, as reported)
| FY | Revenue | Profit | Margin | Revenue growth | Profit change |
|---|---|---|---|---|---|
| 2016-17 | 18.40 | -3.10 | -16.8% | N/A | N/A |
| 2017-18 | 96.40 | 4.10 | 4.3% | +423.9% | Turned profitable |
| 2018-19 | 214.70 | 18.20 | 8.5% | +122.7% | +343.9% |
| 2019-20 | 198.30 | -22.60 | -11.4% | -7.6% | Turned loss-making |
| 2020-21 | Missing | Missing | N/A | N/A | N/A |
| 2021-22 (revised) | 412.90 | 29.80 | 7.2% | N/A | N/A |
| 2022-23 | 638.00 | 54.00 | 8.5% | +54.5% | +81.2% |
| 2023-24 ⚠️ | 8.91 | 0.77 | 8.6% | -98.6% | -98.6% |
| 2024-25 | 1,124.60 | 102.30 | 9.1% | Unreliable | Unreliable |

**Method:** rupees ÷ 100,000 and crores × 100 give lakh. Growth is calculated only between consecutive years, and the revised filing replaces the original.

**FY2023-24 looks like a unit error.** If the figures were crores (₹891 lakh revenue), growth would be +39.7% in 2023-24 and +26.2% in 2024-25. This is my inference, so the app shouldn't correct it silently.

## 4. Anomalies
**Data issues**

| What and where | Why it matters | What the user sees |
|---|---|---|
| S1239: likely wrong unit | Shows a false collapse | "This year's figure looks mislabelled. Please verify." |
| Loan repaid (S1190, 2019-06-30) before it was registered (S1102, 2020-01-20) | The loan's status is unclear | "Loan dates conflict." |
| S1081 appears twice | Could double count | Count once; note in data quality |
| S1081 date format differs | Could break sorting | Normalise; note in data quality |
| FY2021-22 revised: revenue +₹10 lakh, profit -₹1.7 lakh (S1166, S1171) | Two versions exist | "Accounts were revised." |

**Gaps and business signals**

| What and where | Why it matters | What the user sees |
|---|---|---|
| No FY2020-21 accounts | Break in the trend | "No accounts found for this year." |
| Annual returns missing for FY19–FY22, FY24 and FY25 | Possible compliance gap | "Not in this data. Check the MCA record." |
| No FY2025-26 filings | Latest picture may be old | "Latest accounts here are for FY2024-25." |
| Loss in FY2019-20 | Profit fell by ₹40.8 lakh | "The company made a loss this year." |
| Fast early growth | Scale changed sharply | "Revenue grew quickly from a small base." |

**Other events (not anomalies)**
- Arvind Rao left and Farah Khan joined, both filed 2020-12-02. Meera Joshi appears as a director from incorporation.
- 15,000 shares raised ₹45 lakh (₹300 per share) in February 2019.
- Shareholders were 2 in FY2017-18 and 5 in FY2022-23.

Lateness can't be judged without AGM or due dates.

## 5. Architecture
The static design stands: **Python pipeline → `company_story.json` → React, Vite, Tailwind, Recharts, Lucide**, with no backend.

```
company-story/
├── data/raw/filings.json
├── pipeline/{validate,normalise,metrics,anomalies,build}.py, tests/
├── web/public/data/company_story.json
├── web/src/{components,sections,lib}/
└── docs/{data-dictionary,anomalies,methodology}.md
```

## 6. Roadmap
1. Build the pipeline, with tests for units, dates, duplicates and revisions.
2. Generate `company_story.json`, keeping source IDs on every value.
3. Build the headline, chart, timeline and "Things to check" sections.
4. Test on mobile, deploy and write the README.

**One decision before Phase 2:** for FY2023-24, I recommend showing the reported value with a warning, leaving a gap in the chart and hiding both affected growth figures. Should I go with that?

---

## 👤 Human

---

## 🤖 Claude

<details>
<summary>💭 Thinking</summary>



</details>

I'll build this as a compact React app fed by a Python pipeline, then run it to confirm it works.

<details>
<summary>💭 Thinking</summary>



</details>

<details>
<summary>💭 Thinking</summary>



</details>

The first run failed because the folders weren't created, so most files were never written. I'll recreate them properly and run it again.

<details>
<summary>💭 Thinking</summary>



</details>

I've built the app and packaged it as `company-story.zip`. The pipeline processed 18 unique filings and produced 12 findings, the production build succeeded, and the page and data both loaded from a local preview server. I haven't checked the layout or clicked through it in a browser.

**Run it locally** (Python 3.9+, Node 20.19+)
```bash
unzip company-story.zip
cd company-story/web
npm install
npm run data
npm run dev      # open http://localhost:5173
```

**What's in it**
- Overview, a one-minute summary and a year-by-year timeline.
- Four charts and a comparison table.
- "Things Worth Noticing" with a priority filter, director cards, and filing history with a type filter.
- No backend. Figures, findings and summary text are generated from `filings.json`.

**Choices to know about**
- **FY2023-24:** I applied my earlier recommendation. The table keeps the reported values with a warning, while charts and growth figures leave them out.
- **Missing details:** CIN, status, registered office, business category and DINs show as not in the data.
- **Dates:** director and incorporation dates are filing dates, not confirmed effective dates.

**For Phase 3**
- Check desktop and mobile layouts.
- Add pipeline tests, which aren't included yet.
- Split the JavaScript bundle, which is 589 kB (167 kB compressed) and triggers Vite's size warning.

---

## 👤 Human

---

## 🤖 Claude

<details>
<summary>💭 Thinking</summary>



</details>

I'll check the Phase 2 code is still here, then harden it and test it.

The project is intact and a browser testing library is available. I'll fix the weak spots I can see in the code, add tests, then run it in a real browser.

One test failed because of a mistake in the test itself, not the app. The browser run also hung, most likely because the preview server didn't shut down. Fixing both.

Everything passes. The one console error is a failed address lookup, probably Google Fonts, which this sandbox can't reach. I'll check the screenshots by eye.

<details>
<summary>💭 Thinking</summary>



</details>

The submission is tested and packaged in `company-story-final.zip`, but **it isn't deployed and there's no GitHub repository yet**. Both need your GitHub account, which I can't access from here.

**Test results**
- All 7 pipeline tests pass, including amounts and margins checked against the raw JSON.
- Chromium at desktop, tablet and mobile widths showed no page overflow, and the tested controls worked.
- Bad data shows an error screen. The build succeeds and `npm audit` found no vulnerabilities.
- One console error remains, probably Google Fonts being blocked here. Check it on the live site.

**Fixed in this phase:** the timeline opened on a year with no accounts, and malformed values could crash the pipeline.

**Publish it**
1. Create an empty public repository named `company-story` on GitHub.
2. In the unzipped folder, run:
```bash
git init -b main
git add .
git commit -m "A Company's Story"
git remote add origin https://github.com/<username>/company-story.git
git push -u origin main
```
3. Go to Settings → Pages → Source → **GitHub Actions**, then re-run the workflow from the Actions tab if it failed.

**Delivery checklist**
| Item | Status |
|---|---|
| Live URL | Pending: `https://<username>.github.io/company-story/` after step 3 |
| Repository URL | Pending: step 1 |
| AI chat link or export | Pending: share or export this conversation |
| README and screenshots | Included; add the live link |
| Testing report | `docs/TEST_REPORT.md` |
| AI workflow | `docs/AI_WORKFLOW.md`; fill in your own review |
| Video script and recording checklist | `docs/VIDEO_SCRIPT.md` |

**Known limitations**
- It handles one company, with data built in at deploy time and no upload.
- The wrong-unit rule is an inference and needs a usable year on both sides.
- Director and incorporation dates are filing dates.
- Not tested on Safari, Firefox, real phones or screen readers.
- On narrow phones, the top menu has to be swiped to reach the later sections.

Before you record, read through `build.py` and `App.jsx` so you can explain them in your own words.

---

## 👤 Human

how to run

---

## 🤖 Claude

Unzip `company-story-final.zip`, open a terminal in the `company-story` folder, and run these. You need Python 3.11+ and Node 20.19+.

**Windows**
```bash
cd web
npm install
python ../pipeline/build.py
npm run dev
```

**Mac or Linux**
```bash
cd web
npm install
npm run data
npm run dev
```

Then open **http://localhost:5173**. Keep the terminal open while using the app, and press `Ctrl+C` to stop it.

**If something fails**
- **`npm` not recognised:** install Node.js from nodejs.org, then reopen the terminal.
- **`python` not found on Windows:** try `py ../pipeline/build.py`.
- **"Company data could not be loaded":** run the data command again, then refresh.
- **`package.json` not found:** you're in the wrong folder, so `cd` into `company-story/web`.

If you get a different error, paste it here.

---

## 👤 Human

---

## 🤖 Claude

<details>
<summary>💭 Thinking</summary>



</details>

PowerShell is blocking the `npm` script. The Python step worked (18 filings, 12 findings), so run these in the same window (delete the stray `7` first):

```powershell
npm.cmd install
npm.cmd run dev
```

Then open **http://localhost:5173**. `npm.cmd` avoids the blocked script without changing any Windows settings.

If you'd rather type plain `npm`, run this once, confirm with `Y`, and then use the normal commands:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

This lets locally created scripts run for your user account, so skip it on a college or work machine with restrictions. You can also use **Command Prompt** instead of PowerShell, where this error doesn't occur.

---

## 👤 Human

make a bash file to run the project and that opens it automatically in browser 

---

## 🤖 Claude

<details>
<summary>💭 Thinking</summary>



</details>

I'll add a `run.sh` to the project and test that it starts the server.

`run.sh` builds the data, installs packages on the first run, starts the app and opens it in your browser.

It's already inside `company-story-final.zip`. From the unzipped `company-story` folder, run:

```bash
bash run.sh
```

- **Stop the app:** press `Ctrl+C`.
- **Windows:** use Git Bash, not PowerShell or Command Prompt.
- **If you download `run.sh` separately:** put it in the `company-story` folder, next to `web` and `pipeline`.

I tested it here on Linux with browser opening switched off, and the server started and the page loaded. The automatic browser opening still needs a check on your machine.

---

## 👤 Human

make a requirement file start app file  and  to run the project and that opens it automatically in browser 

---

## 🤖 Claude

<details>
<summary>💭 Thinking</summary>



</details>

I'll add a requirements file and a one-step launcher that opens the app in your browser, then test it.

I've added the launcher to `company-story-final.zip`. It started the app and served the page and data here on Linux. I couldn't test the browser opening automatically or `start.bat` on Windows.

**To run**
1. Install [Python](https://www.python.org/downloads/) and [Node.js LTS](https://nodejs.org) (20.19 or newer).
2. Unzip the folder.
3. Start it:
   - **Windows:** double-click `start.bat`.
   - **macOS/Linux:** run `./start.sh` in the folder (or `python3 start.py`).

The first run needs internet to install packages. The app then opens in your browser, usually at `http://localhost:5173`. Press Ctrl+C to stop it.

**Files added**
| File | Purpose |
|---|---|
| `start.py` | Builds the data, installs packages if missing, starts the app and opens the browser |
| `start.bat`, `start.sh` | Launchers for Windows and macOS/Linux |
| `requirements.txt` | Notes what to install; the app needs no Python packages |
| `requirements-dev.txt` | Playwright, only for the browser test |

---

## 👤 Human

change the template of the website as the website is about the story of the founders it should represent a Biography style with minimal color pallete that looks appealing  and mature at the same time the website should look innviting with minimal empty spaces

---

## 🤖 Claude

<details>
<summary>💭 Thinking</summary>



</details>

I'll redesign it as a company biography with the founding directors up front, using only what the filings say about them.

The design is working. One small flaw shows: the loss reads "₹-3.10", so I'll fix that and repackage.

I've restyled the site as a company biography in the updated `company-story-final.zip`. All 7 pipeline tests and the browser checks at three screen widths pass, apart from the same single resource-loading console error.

**What changed**
- **Opening cover:** company name, a short introduction and profile cards for the two founding directors, with initials in place of photos.
- **Chapters:** The founders, In brief, The years, The numbers, Worth noticing, The people and The record.
- **Colours:** ink navy, soft stone grey and muted bronze, with dark red only for losses and high-priority items.
- **Layout:** tighter spacing, a two-column summary on wider screens and a compact key-figures strip.
- **Fix:** losses now read "-₹3.10" instead of "₹-3.10".

**About "founders":** the data has no biographies, photos or founder field. The site treats Meera Joshi and Arvind Rao as founding directors because the incorporation filing names them. It shows nothing invented about their lives.

If you have real founder details (background, why they started, milestones, photos), send them and I'll add them, marked as separate from the MCA data. Also update the video script and screenshots before recording if the wording or look no longer matches.

---

