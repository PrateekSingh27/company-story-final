# Video script (under 10 minutes)
**0:00 Intro.** "This is A Company's Story, my FileSure take-home. MCA filings are hard to read; this explains them in about a minute. The sample company is fictional."

**1:00 Walkthrough.** Overview cards, then the one-minute summary. Point out fields shown as not in the data. Show directors and filing filter.

**3:00 Story and findings.** Click 2019-20 (loss of ₹22.60 lakh). Show charts and the 2020-21 gap. Filter findings to High. "FY2023-24 looks like a unit mistake. That is an inference, so I flag it and do not change it."

**5:00 Architecture.** Raw JSON, Python pipeline, story.json, static React. "No backend means fewer things to fail." Explain units, duplicates and revisions.

**7:00 Code.** `clean` and `build` in build.py, the unit rule, `App.jsx`, `Charts.jsx` (loaded on demand), tests.

**8:30 AI challenge.** "The AI's first version opened the timeline on 2025-26, so the first thing a user saw there was 'no accounts'. A later AI code review caught it, and the default became the latest year with usable accounts." Show the line in App.jsx. State your own part only if you checked it.

## Recording checklist
- Live site open in a private window; editor zoomed in
- Notifications off, microphone tested, no personal tabs
- Length under 10:00; link viewable without login
