# Test report (24 Dec 2026, Linux sandbox)
| Check | Result |
|---|---|
| 7 pipeline tests: record IDs, amounts and margins against raw JSON, key flags, event order, directors, bad input, gaps, input unchanged | Pass |
| Chromium at 1280, 768 and 360 px: no page overflow, timeline, priority filter, filing filter, section links | Pass |
| Invalid JSON and wrong-shaped story.json show the error screen | Pass |
| Empty data with a very long name at 360 px | Pass |
| Production build; npm audit | Pass, 0 vulnerabilities |
| Console | One ERR_NAME_NOT_RESOLVED per load (likely Google Fonts, blocked in the sandbox); recheck on the live site |

Not tested: chart pixel values and tooltips, Safari, Firefox, real phones, screen readers, contrast audit, the GitHub workflow, the live deployment.
