# Invoice extraction

**Evidence status:** New ChatGPT-assisted paired demonstration prepared for student review, not a claim of earlier independent experiments. Both sample answers were generated for this document; they were not separate API calls. Scores are checklist counts on the displayed text, not model benchmarks.

## Same input for both prompts
Invoice INV-1042; billed to Demo Buyer; invoice date 2026-12-01; amount INR 1500; category Office supplies. Synthetic example.

## Weak prompt
```text
Extract invoice details.
```
## Sample output (before)
```text
Demo Buyer owes INR 1500 for office supplies.
```
## Improved prompt
```text
Return only a JSON object with name, date (YYYY-MM-DD), amount (numeric), category. Use only supplied data.
```
## Sample output (after)
```text
{"name":"Demo Buyer","date":"2026-12-01","amount":1500,"category":"Office supplies"}
```
## Measured result (1 = criterion met)
| Criterion | Before | After |
|---|---:|---:|
| Name present | 1 | 1 |
| Date present | 0 | 1 |
| Amount present | 1 | 1 |
| Category present | 1 | 1 |
| Valid JSON object | 0 | 1 |

Total: **3/5 → 5/5**. These scores apply only to the sample answers above.

## Student verification
Run both prompts independently on the same input, save the actual outputs, and revise the scores if different. Confirm that you understand the improvement.
