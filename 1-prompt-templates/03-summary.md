# Document summarization

**Evidence status:** New ChatGPT-assisted paired demonstration prepared for student review, not a claim of earlier independent experiments. Both sample answers were generated for this document; they were not separate API calls. Scores are checklist counts on the displayed text, not model benchmarks.

## Same input for both prompts
EstateLens uses 100 synthetic listings. Python validates and filters data; Groq interprets requests. 15 automated core tests passed. Live API re-testing is pending.

## Weak prompt
```text
Summarize this.
```
## Sample output (before)
```text
EstateLens helps users find properties using AI and Python.
```
## Improved prompt
```text
Summarize in three bullets covering dataset, workflow, and testing. Explicitly distinguish core testing from pending live API checks.
```
## Sample output (after)
```text
- Dataset: 100 synthetic listings.
- Workflow: Groq interprets requests; Python validates and filters data.
- Testing: 15 core tests passed; live API re-testing is pending.
```
## Measured result (1 = criterion met)
| Criterion | Before | After |
|---|---:|---:|
| Synthetic dataset identified | 0 | 1 |
| Dataset size | 0 | 1 |
| Workflow roles | 0 | 1 |
| Core test count | 0 | 1 |
| Pending live checks | 0 | 1 |

Total: **0/5 → 5/5**. These scores apply only to the sample answers above.

## Student verification
Run both prompts independently on the same input, save the actual outputs, and revise the scores if different. Confirm that you understand the improvement.
