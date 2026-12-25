# Create Three Project Prompts

**User:** Anonymous  
**Created:** 12/24/2026 10:16:00  
**Updated:** 12/25/2026 21:26:09  
**Exported:** 12/25/2026 21:34:30  
**Link:** [https://chatgpt.com/c/6b2ca388-5688-83e8-b492-56de8a976b10](https://chatgpt.com/c/6b2ca388-5688-83e8-b492-56de8a976b10)  

## Prompt:
12/24/2026, 10:17:26 AM

![image(20261224-044602).webp](https://chatgpt.com/backend-api/estuary/content?id=file_00000000bb78920a87b2499f9f3ddfc6&fn=image%2820261224-044602%29.webp&cd=attachment&ts=499504&p=fs&cid=1&sig=0062d3aedeb798744e50c8160bd22bb78cebdb028c5cc536af1e6f9ae8ab257b&v=0)

![image(20261224-044605).webp](https://chatgpt.com/backend-api/estuary/content?id=file_000000000c18920ab5e7ef328ca10d75&fn=image%2820261224-044605%29.webp&cd=attachment&ts=499504&p=fs&cid=1&sig=3eaed4ba7add542a7710da868eeca3896e1d09081f2a6ae71b0bcb5e649effb2&v=0)

this is the project i want to make for the internship give me the prompt (3 prompts dividing the whole work in 3 parts )

## Response:
12/24/2026, 10:17:29 AM · gpt-6

Prateek, this is a really good opportunity to showcase your AI-assisted development skills. The company isn't simply asking you to build a website. They're evaluating **your ability to understand data, use AI effectively, build a working product, and explain your engineering decisions.**

I recommend building this as a polished, production-quality web application rather than a basic dashboard.

We'll divide the entire project into **3 phases, with 3 detailed prompts**\. Use them sequentially in ChatGPT, Cursor, or another AI coding tool.

# Project: A Company's Story - FileSure

**Development roadmap** (3 phases)

1. **Phase 1 - Data analysis &amp; architecture**
   
   Understand JSON filings, identify anomalies, calculate financial metrics, and plan the application.
   
   (Foundation)
2. **Phase 2 - Complete application development**
   
   Build the frontend, backend, data visualization, company timeline, and financial storytelling.
   
   (Core development)
3. **Phase 3 - Testing, UI polish &amp; deployment**
   
   Fix bugs, improve responsiveness, test edge cases, deploy, and prepare GitHub and video submission.
   
   (Final delivery)

---

# Prompt 1 - Data analysis, understanding &amp; project architecture

**Objective\:** Before writing code, understand the entire dataset. This is extremely important because FileSure explicitly says they know the problems hidden in the data and will check whether you found them.

**standard: **

I am building a take-home internship project for FileSure called "A Company's Story".

The objective is to transform raw Indian company MCA filing data (provided in JSON format) into a visually appealing, interactive web application that tells a company's business story in a way that business owners, CAs and lawyers can understand within one minute.

PHASE 1: DATA ANALYSIS AND PROJECT ARCHITECTURE

First, thoroughly inspect all the JSON files provided in the project directory.

1. DATA UNDERSTANDING
- Identify every JSON file and understand its structure.
- Identify company master data, directors, financial statements, annual filings and other available records.
- Understand relationships between different records.
- Identify missing fields, null values, duplicate records, inconsistent dates and incorrect data types.
- Never assume a field exists without checking the actual JSON.
- Create a clear data dictionary documenting the available fields.

2. FINANCIAL ANALYSIS
Extract and calculate relevant metrics wherever the source data supports them:
- Year-wise revenue.
- Year-wise profit or loss.
- Revenue growth percentage.
- Profit growth or decline.
- Profit margins, where possible.
- Changes in company financial performance.
- Director and management changes.
- Filing history and filing gaps.

3. DATA ANOMALY DETECTION

Carefully inspect the dataset and identify unusual patterns, such as:
- Missing financial years.
- Sudden revenue increases or decreases.
- Significant losses.
- Inconsistent financial figures.
- Duplicate or conflicting records.
- Missing annual filings.
- Unusual director changes.
- Other suspicious or noteworthy patterns supported by the data.

For each anomaly, document:
- What happened.
- Which record or financial year is involved.
- Why it matters.
- How the application should explain it to a non-technical user.

Distinguish verified data issues from potential business risks. Do not make unsupported legal or financial allegations.

4. DATA PROCESSING ARCHITECTURE
Design a clean data processing pipeline that:
- Reads the original JSON files.
- Validates and normalizes the data.
- Handles missing and inconsistent values.
- Calculates financial metrics.
- Detects anomalies.
- Produces structured data for the frontend.

Keep the original JSON unchanged.

5. PROJECT ARCHITECTURE

Recommend an appropriate technology stack for a lightweight, reliable and free-to-deploy application.

Prefer:
- React with Vite for the frontend.
- Python with FastAPI for the backend if a backend is necessary.
- Recharts for visualizations.
- Tailwind CSS for styling.
- Lucide icons.
- JSON-based data processing.

You may recommend a simpler architecture if it provides better reliability and deployment simplicity.

6. FINAL OUTPUT

Before implementing anything, provide:
- Dataset structure analysis.
- Data dictionary.
- List of identified anomalies.
- Financial calculations and methodology.
- Proposed application architecture.
- Folder structure.
- Development roadmap.

IMPORTANT:
Do not fabricate company information, financial values or anomalies.
Every conclusion must be traceable to the supplied JSON data.
If something cannot be calculated because information is missing, explicitly mention it.

Do not begin full application development yet. Complete the analysis and architecture first.

**Expected result\:** You'll know exactly what the data contains, which anomalies exist, and how to explain them.

---

# Prompt 2 - Build the complete application

**Objective\:** Turn the analyzed dataset into a beautiful, interactive company storytelling platform.

**standard: **

Continue working on the FileSure "A Company's Story" project using the dataset analysis and architecture established in Phase 1.

PHASE 2: COMPLETE APPLICATION DEVELOPMENT

Build a complete, functional, responsive web application that transforms raw company filings into an understandable business story.

DESIGN DIRECTION:

Create a premium SaaS-style financial intelligence dashboard.

The design should feel trustworthy, professional, modern and elegant.

Target audience:
- Business owners.
- Chartered Accountants.
- Lawyers.
- Financial professionals.

Visual direction:
- Clean and spacious interface.
- Professional typography.
- Carefully selected colors.
- Excellent visual hierarchy.
- Subtle animations and transitions.
- Consistent spacing and rounded components.
- Avoid unnecessary gradients, excessive shadows and visual clutter.
- Include a light, professional financial dashboard aesthetic.

APPLICATION STRUCTURE:

1. COMPANY OVERVIEW

Create a landing dashboard containing:
- Company name.
- CIN and registration details, if available.
- Incorporation date.
- Company status.
- Registered office.
- Business category.
- Current directors.

Display important information through clear summary cards.

2. COMPANY STORY / TIMELINE

Create an interactive chronological timeline showing the company's journey year by year.

For every available year, explain:
- Important company events.
- Financial developments.
- Changes in directors.
- Filing activity.
- Significant business milestones.

Use simple language rather than raw MCA terminology.

3. FINANCIAL PERFORMANCE

Create a dedicated financial analysis section.

Include:
- Revenue over time.
- Profit and loss over time.
- Revenue growth.
- Profit margins where calculable.
- Year-wise financial comparisons.

Use interactive charts with tooltips, legends and appropriate formatting.

Allow users to understand the company's financial direction quickly.

4. ANOMALY DETECTION / IMPORTANT FINDINGS

Create a dedicated section titled "Things Worth Noticing".

Display the actual problems and unusual patterns identified in Phase 1.

For every finding, show:
- Finding title.
- Severity or importance.
- Relevant financial year.
- What happened.
- Why it matters.
- How the application interpreted or handled it.

Use appropriate visual indicators without exaggerating risks.

5. DIRECTORS AND MANAGEMENT

Display:
- Director names.
- Available identification details.
- Appointment dates.
- Resignation dates.
- Changes in management.
- Director history.

Use a timeline or structured cards where appropriate.

6. FILING HISTORY

Create a section showing available filing records:
- Filing type.
- Financial year.
- Filing date.
- Document details.
- Missing or unavailable records.

7. EXECUTIVE SUMMARY

Create a concise company story that answers:

- What happened to this company?
- How did its financial performance change?
- What are its biggest achievements or setbacks?
- What unusual things should a business owner notice?
- What is the overall business trajectory based on available records?

The summary must be generated from the actual dataset and must not invent information.

TECHNICAL REQUIREMENTS:

- Implement the complete frontend and backend, if required.
- Integrate the actual JSON data.
- Make every chart and interactive component functional.
- Use reusable components.
- Maintain clean and readable code.
- Handle missing and null values gracefully.
- Add loading, empty and error states.
- Do not use hardcoded financial figures.
- Ensure all financial calculations are consistent.
- Keep the application fast and lightweight.

RESPONSIVENESS:

The application must work properly on:
- Desktop.
- Laptop.
- Tablet.
- Mobile phones.

Make mobile layouts intentionally designed rather than simply shrinking the desktop layout.

IMPORTANT:
Do not stop after generating a UI mockup.
Build the actual working application.
Do not use placeholder charts or fabricated company data.
Use the supplied JSON throughout.

At the end, run the application and provide instructions for running it locally.

Do not deploy yet. We will handle testing and deployment in Phase 3.

**Expected result\:** A working company intelligence dashboard with a proper financial story, timeline, anomaly detection and interactive visualizations.

---

# Prompt 3 - Testing, refinement, deployment &amp; submission

**Objective\:** Make the application internship-submission ready. This phase is particularly important because FileSure explicitly evaluates design, functionality, empty states, incorrect inputs and your AI workflow.

**standard: **

Continue the FileSure "A Company's Story" project from Phase 2.

PHASE 3: QUALITY ASSURANCE, UI POLISH, DEPLOYMENT AND FINAL SUBMISSION

Your task is to transform the existing application into a polished, production-ready internship submission.

1. FUNCTIONAL TESTING

Test the entire application systematically.

Verify:
- All JSON records are loaded correctly.
- Financial calculations are accurate.
- Revenue and profit charts display the correct values.
- Timeline events are correctly ordered.
- Director information is accurate.
- Anomalies are detected correctly.
- Navigation and interactive elements work.
- No broken links or buttons exist.
- No console errors occur.
- No backend errors occur.

Compare the displayed information against the original JSON data.

2. EDGE CASE TESTING

Explicitly test:
- Empty input.
- Missing JSON fields.
- Null values.
- Invalid JSON.
- Very long company names.
- Missing financial years.
- Incomplete financial records.
- Duplicate records.
- No available financial information.

The application must not crash.

Display meaningful messages whenever information is unavailable.

3. UI/UX REFINEMENT

Review the entire application as if you were a first-time FileSure customer.

Improve:
- Visual hierarchy.
- Typography.
- Spacing.
- Chart readability.
- Mobile navigation.
- Responsive layouts.
- Empty states.
- Error messages.
- Loading states.
- Accessibility.
- Overall consistency.

Make the experience intuitive enough that someone can understand the company story without instructions.

Pay special attention to mobile usability.

4. PERFORMANCE AND CODE QUALITY

- Remove unused code and dependencies.
- Optimize rendering.
- Check for unnecessary API requests.
- Ensure proper error handling.
- Verify environment variables.
- Ensure there are no exposed API keys or secrets.
- Add basic security and input validation.
- Keep the code modular and maintainable.

5. DEPLOYMENT

Deploy the application using a free hosting platform.

Suggested options:
- Vercel.
- Netlify.
- GitHub Pages.

Choose the platform that best supports the architecture.

Requirements:
- The live website must open publicly.
- No login should be required.
- The application must work after deployment.
- All required assets and data must load.
- No local development dependencies should be required by visitors.

6. GITHUB REPOSITORY

Prepare a clean public GitHub repository containing:
- Complete source code.
- Organized folder structure.
- README.md.
- Installation instructions.
- Technology stack.
- Project architecture.
- Data processing methodology.
- Anomaly detection methodology.
- Screenshots.
- Live deployment link.

Never commit API keys, credentials or unnecessary sensitive information.

7. AI WORKFLOW DOCUMENTATION

The company explicitly wants to evaluate how AI was used.

Prepare an organized record of the actual AI-assisted development process.

Include:
- Prompts used during data analysis.
- Prompts used during implementation.
- Prompts used during debugging.
- Important AI-generated suggestions.
- Changes made after reviewing AI outputs.
- Examples where AI initially produced an incorrect result and how it was corrected, if applicable.

Do not invent AI conversations or claim work that was not performed.

8. FINAL VIDEO PREPARATION

Prepare a presentation script for a video of no more than 10 minutes.

Suggested structure:

0:00-1:00 - Introduction and project objective.

1:00-3:00 - Live application walkthrough.

3:00-5:00 - Financial charts, company timeline and anomaly detection.

5:00-7:00 - Technical architecture and data processing.

7:00-8:30 - Code walkthrough and important design decisions.

8:30-10:00 - Explain one AI-assisted development challenge, how you identified an incorrect output, and how you fixed it.

9. FINAL DELIVERY CHECKLIST

Provide:
- Live website URL.
- Public GitHub repository URL.
- AI conversation share links or exported chat history.
- Video recording checklist.
- README file.
- Final testing report.
- Known limitations, if any.

IMPORTANT:
Do not claim deployment or testing succeeded unless it has actually been verified.

Do not fabricate test results, AI conversations or project functionality.

The final result should look and feel like a real financial intelligence product that FileSure could confidently show to its customers.

---

# My recommended execution strategy

Don't rush all three prompts into one conversation without reviewing the results.

| Phase | Priority | Approx. time |
|--------|--------|--------|
| 1\. Data analysis | Find every hidden issue | 30 min |
| 2\. Development | Build the complete application | 1 hr 45 min |
| 3\. Testing &amp; deployment | Polish and submit | 45 min |
| **Total** |  | **3 hours** |

These are target allocations, not guaranteed development times.

## Four things that will make your submission stand out

[![Vestalize | O sistema que organiza sua confecção do pedido à entrega](https://images.openai.com/static-rsc-4/PwM4AmABuB2IX-W98jZPjzkmY-zn3K7sEWMvRZ6JKPgj6FBtNezNPBwCvIexMuYW7uku5Iw-Gpazh17QfqYtJT167aCI_kq5BVXD1BsoQjSNVAYvUotyGlA1hKTFZ_KKiWMeX_FN5549mwU1fhzQKLmcF-TQZpdUOyGq79a8Nb2GCWxZ_KiuCEq979Kh2tW_?purpose=fullsize)](https://vestalize.com/)

**1\. Executive-level storytelling**

Don't just display revenue figures. Explain what changed and why it matters.

---

[![SaaS Fraud Detection Dashboard by Yuliya Lebedeva on Dribbble](https://images.openai.com/static-rsc-4/kVH8HEoZ8lTVB_67FMmPnXKiDKkrSEhE2jNrOPH44JnhQ7RlpaprtlcRiJfTihfc9yRGfhEGtayek12xPRE3ywuRUG00XbGo6-rMBYJxktty78Eg6w7MxUTZkR_tdlo6S_1oHFQFq3_CohuIHgzG8uafFwN873S946zEFCgLgo7N8DoyLKm4JZHRgYMD5QU7?purpose=fullsize)](https://dribbble.com/shots/27001312-SaaS-Fraud-Detection-Dashboard)

**2\. Genuine anomaly detection**

Finding actual inconsistencies in their JSON will be one of your strongest differentiators.

---

[![\[Responsive\] - FinEase - Finance Management Dashboard by Lalu Husni Hawari for ItWorks Agency on Dribbble](https://images.openai.com/static-rsc-4/xwz_TjuhmGXU-MgsZhW-tYLGbxr-RaqEixCLPI1umTl9FZGVZd6fL7w8SfvAUkYbsI01uXIvAb8CcYsCBAW9uMXpNPCAoLbAzrVo2jWYBq3yKQULqU1E6pvrziN9UzGlgEffA-j263tlC5TcM9tZDl5DUnu3MEU8WHKa01QSjLElqogIzZ4N1vM6ceHNCNDl?purpose=fullsize)](https://dribbble.com/shots/23199548--Responsive-FinEase-Finance-Management-Dashboard)

**3\. Excellent mobile experience**

Their evaluation explicitly mentions mobile and desktop. Test both.

---

[![AI-Powered Development: Building Smarter with Prompt Engineering - DEV Community](https://images.openai.com/static-rsc-4/Aydh6X9BxXRLCJmxmE4H64e-BQeQCxp0UkIrNLuSDryXiOeJ1xrtUy4bwZ3ixtgTdzKmrYHScij7TozVGCisVSNSx7vMCOeg7mysItlO57hhj9WeCRrJ7wkUE4ObtxLBRGFuG7q59Yc0axEH0S3AqKqNvFGNgHPjR94THW5mkcLEh6iM0K16m6Kf7PtjEu6s?purpose=fullsize)](https://dev.to/avsecdongol/ai-powered-development-building-smarter-with-prompt-engineering-42eg)

**4\. Demonstrate your AI workflow**

Save your actual prompts, corrections and debugging conversations. They are part of the deliverables, not optional documentation.

## One important recommendation

**Don't start Phase 2 until Phase 1 has actually inspected the downloaded JSON files.** The hidden data problems are potentially the most important part of this assignment.

My suggestion is to use Cursor with these three prompts in the same project workspace. Keep the AI chat history intact because FileSure explicitly requires it.

Let's aim for something beyond a college project: a small, polished financial intelligence product that looks ready for real customers.

## Prompt:
12/24/2026, 10:52:37 AM

go through this and check if all the requirements are done or not and is there any space for any extra improvement suggest only to be oriented by the task

[Attachment: company-story-final.zip]

## Response:
12/24/2026, 10:52:40 AM · gpt-6

> **Inspecting ZIP archive contents**
>
>
> ****
>
> 
>
> **Reviewing accounting logic**
>
> I’m identifying several issues: negative values lose their sign during formatting, duplicate director records may overwrite dates, date validation is strict, and the missing-year calculation may exclude the latest fiscal year.
>
> **Reviewed accounting logic**
>
> 
>
> **Evaluating financial data validation and formatting bugs**
>
>
> **Prioritizing final checks**
>
> I’m distinguishing confirmed functionality from incomplete submission requirements. The main code fix is preserving negative signs in UI formatting; I’m also flagging missing live links, repository details, recorded demo, and finished documentation.
>
> **Prioritized final checks**
>
> 
>
> **Inspected project archives, files, tests, pipelines, builds, data validation, and screenshots**
>
> 
>
> Worked for 1m 39s

I've reviewed the uploaded `company-story-final.zip`, including the React application, Python data-processing pipeline, original JSON dataset, automated tests, screenshots, README, deployment workflow, AI workflow documentation and video script.

**My overall assessment: The project is substantially complete and well aligned with FileSure's assignment.** It is not just a UI mockup; it has a genuine data-processing pipeline, anomaly detection, financial calculations, interactive sections and testing infrastructure.

However, there are a few important corrections and submission gaps I would address before sending it.

# 1\. Requirement-by-requirement assessment

(Strong implementation) (Some work remaining)

| FileSure requirement | Status | Assessment |
|--------|--------|--------|
| Company story year by year | (Done) | Interactive chronological timeline |
| Revenue and profit changes | (Done) | Financial charts and comparison table |
| Find hidden data problems | (Done) | Multiple actual anomalies detected |
| Explain how problems were handled | (Done) | Finding cards explain handling |
| Responsive desktop and mobile | (Done) | Responsive layouts and screenshots |
| First-time visitor usability | (Done) | Clear sections and navigation |
| Layout, typography and spacing | (Done) | Clean, professional financial dashboard |
| Empty input handling | (Done) | Empty states implemented and tested |
| Invalid input handling | (Done) | Invalid JSON and malformed data handling |
| Very long input handling | (Done) | Long company name tested |
| Public live website | (Pending) | No deployed URL supplied |
| Public GitHub repository | (Pending) | Repository URL not supplied |
| Complete AI chat history | (Pending) | Summary exists, actual exported chats not included |
| Video under 10 minutes | (Pending) | Script exists, actual recording not included |

**Important\:** The project files demonstrate implementation of most requirements. They do not establish that the website has been publicly deployed or that the final submission has been completed.

# 2\. What you've implemented particularly well

## A. Data analysis and anomaly detection

This is probably the strongest part of your project.

Your Python pipeline (`pipeline/build.py`\) identifies\:

Particularly good decisions\:

- The original JSON is not modified.
- Money is normalized into lakh rupees.
- Revised accounts use the latest filing.
- Missing accounts are not converted into zero.
- The suspected unit mismatch is flagged rather than silently corrected.
- Missing annual returns are described as missing from the supplied data, not necessarily unfiled.

These decisions demonstrate good data engineering judgement.

## B. Application design

[images]

**Desktop**

1280 × 800 screenshot supplied

[images]

**Mobile**

360 × 740 screenshot supplied

I also inspected the actual screenshots in the ZIP.

The design is appropriate for FileSure's audience\:

- Restrained financial dashboard colour palette.
- Good spacing and readable typography.
- Financial KPIs are immediately visible.
- Separate sections for story, financials, directors and filings.
- Mobile cards reorganize into a two-column layout.

I would retain this overall visual direction. A complete redesign is unnecessary.

# 3\. Important improvements before submission

These are the improvements I recommend, ordered by importance. They are all directly related to FileSure's evaluation criteria.

## Priority 1 - Correct negative profit display

(Fix before submission)

I found a financial presentation bug in `web/src/ui.jsx`\.

Current implementation\:

```javascript
export const money = v =>
  v == null ? 'Not available' :
  Math.abs(v) >= 100
    ? `₹${(v / 100).toFixed(2)} Cr`
    : `₹${v.toFixed(2)} L`
```

The use of `Math.abs()` for selecting the unit is fine, but the small-value branch does not consistently display the negative sign.

For example\:

| Actual value | Current display | Correct display |
|--------|--------|--------|
| \-22.6 lakh | ₹22.60 L | \-₹22.60 L |
| \-3.1 lakh | ₹3.10 L | \-₹3.10 L |
| 102.3 lakh | ₹1.02 Cr | ₹1.02 Cr |

This affects the financial table, charts and timeline.

**Recommended fix\:**

```javascript
export const money = v => {
  if (v == null) return 'Not available';

  const sign = v < 0 ? '-₹' : '₹';
  const amount = Math.abs(v);

  return amount >= 100
    ? `${sign}${(amount / 100).toFixed(2)} Cr`
    : `${sign}${amount.toFixed(2)} L`;
};
```

This is an important accuracy issue because financial storytelling must never misrepresent a loss as a positive profit.

## Priority 2 - Improve the financial story

(Recommended)

Currently you show\:

- Revenue.
- Profit.
- Revenue growth.
- Profit margin.
- Profit change.

I recommend adding two small improvements\:

1. **Profit growth/change percentage\:** Show percentage change where mathematically meaningful, alongside the existing absolute profit change. Handle transitions between profit and loss separately.
2. **Financial trend explanation\:** Add a short sentence below the charts, explaining the overall direction.

For example\:

- Revenue increased over the available period.
- The company recorded losses in two financial years.
- FY2023-24 contains a potentially inconsistent revenue figure.
- FY2024-25 shows the latest usable financial performance.

All sentences should be generated from the actual dataset.

## Priority 3 - Improve anomaly transparency

Your anomaly detection is already good.

One additional feature would make it more useful\:

**Add a source-record reference to every finding.**

You already have source IDs in the pipeline. Make them more prominent and allow users to see the associated filing details.

For example\:

**Possible unit mismatch** (High priority)

FY2023-24

Revenue is significantly lower than the neighbouring financial years.

**Why it matters\:** The figures may reflect an incorrect reporting unit.

**How handled\:** Original value retained, excluded from trend calculations.

---

Source filing: S1239

This makes the findings traceable, which is valuable for CAs and lawyers.

## Priority 4 - Improve director history

Currently, the director section displays joining and exit information.

A small improvement would be to show a chronological management-change timeline.

For example\:

- 2016 - Meera Joshi and Arvind Rao recorded at incorporation.
- 2020 - Arvind Rao's exit filing.
- 2020 - Farah Khan's appointment filing.

Also, ensure repeated director records do not overwrite their original appointment dates and handle reappointments correctly.

Only use dates and identities supported by the JSON.

## Priority 5 - Improve error and accessibility handling

The existing testing is good, but a few areas remain\:

- Add an explicit message when accounts exist but their financial values are unavailable.
- Add clear labels to charts for screen-reader users.
- Check text/background contrast.
- Test keyboard navigation.
- Test on Safari and Firefox.
- Verify chart tooltips on mobile.
- Ensure the error screen provides an actionable recovery instruction.

The existing test report correctly identifies several of these as not yet tested.

---

# 4\. What I would NOT add

This is important. FileSure is evaluating a focused three-hour assignment, not an enterprise financial platform.

I would avoid\:

| Feature | Recommendation |
|--------|--------|
| Login and authentication | Don't add |
| User registration | Don't add |
| Database integration | Unnecessary |
| Payment gateway | Don't add |
| AI chatbot | Unnecessary |
| Complex admin panel | Don't add |
| Live MCA API integration | Not required |
| Excessive animations | Avoid |
| Multiple dashboards | Avoid |

Your existing Python + React + JSON architecture is appropriate.

Do not introduce unnecessary complexity that could create bugs before submission.

# 5\. Final submission gaps

These are not code improvements. They are mandatory deliverables from the assignment.

**FileSure submission checklist**

of  completed (%)

# 6\. My final verdict

# Strong foundation

My qualitative assessment, not an official FileSure score.

| Area | Assessment |
|--------|--------|
| Data processing | Excellent foundation |
| Anomaly detection | Strong |
| Financial storytelling | Good, needs minor corrections |
| UI/UX | Strong |
| Responsiveness | Good |
| Testing | Good foundation |
| Deployment | Pending verification |
| Submission readiness | Not yet complete |

---

**My recommendation\:** Fix the financial formatting, make the small data-transparency improvements, and focus the remaining effort on deployment and the required deliverables.

**One final point\:** Your strongest interview talking point is not that you used React, Python or AI. It is that you identified a potential financial-unit inconsistency, preserved the original source value, prevented it from distorting financial trends, and explained the uncertainty to the reader.

That is exactly the kind of engineering judgement FileSure says it wants to evaluate.

I would keep the project focused on that objective rather than adding more features.



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)