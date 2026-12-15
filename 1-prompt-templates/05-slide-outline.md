# Presentation planning

**Evidence status:** New ChatGPT-assisted paired demonstration prepared for student review, not a claim of earlier independent experiments. Both sample answers were generated for this document; they were not separate API calls. Scores are checklist counts on the displayed text, not model benchmarks.

## Same input for both prompts
EstateLens: property discovery, 100 synthetic listings, Python/Streamlit/Groq/pandas, validated JSON, 15 core tests passed, live checks pending.

## Weak prompt
```text
Make slides for my project.
```
## Sample output (before)
```text
1. Introduction
2. Features
3. Conclusion
```
## Improved prompt
```text
Give six numbered slide titles with one key point each: problem, data, architecture, demo, testing and responsible AI. State pending live checks, do not invent outcomes.
```
## Sample output (after)
```text
1. Problem — manual property filtering takes effort.
2. Data — 100 synthetic listings (as documented in the project).
3. Architecture — Streamlit, Groq, Python and pandas.
4. Demo — buyer query, validated filters and results.
5. Testing — 15 core tests passed; live checks pending.
6. Responsible AI — reject unsupported claims and protect credentials.
```
## Measured result (1 = criterion met)
| Criterion | Before | After |
|---|---:|---:|
| Six numbered slides | 0 | 1 |
| Data and architecture | 0 | 1 |
| Demo workflow | 0 | 1 |
| Accurate test status | 0 | 1 |
| Responsible AI | 0 | 1 |

Total: **0/5 → 5/5**. These scores apply only to the sample answers above.

## Student verification
Run both prompts independently on the same input, save the actual outputs, and revise the scores if different. Confirm that you understand the improvement.
