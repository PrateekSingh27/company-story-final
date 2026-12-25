# AI workflow (assistant: Claude)
This is a summary. The exported chat is the authoritative record.

## Prompts
1. Phase 1: inspect the JSON, document fields, find anomalies, propose architecture; no code yet.
2. Phase 2: build the complete responsive app from the real JSON, with no hardcoded figures.
3. Phase 3: test, polish, prepare deployment, repository, AI log and video script.

No separate debugging prompts were sent up to this point; fixes happened inside the phases.

## Key AI suggestions
- Static site with a Python pipeline instead of a backend.
- Flag the FY2023-24 figures as a likely unit error without correcting them.
- Say "not in this data" rather than "not filed".

## Mistakes found and corrected
| Problem | How it surfaced | Fix |
|---|---|---|
| Setup script used shell syntax the sandbox did not support, so most files were not written | Phase 2 run errors | Explicit folder paths, files recreated |
| Timeline opened on 2025-26, which has no accounts | AI code review, Phase 3 | Opens on latest year with usable accounts |
| Single-year data would be described as "not higher" | AI code review | Says no trend can be judged |
| Malformed values such as text revenue could crash the pipeline | AI code review | Input cleaning and tests |
| A test helper passed `unit` twice | Test run failed | Test corrected |

## My own review
_Add changes you made or checked yourself._
