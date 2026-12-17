# Prompt 02 — Invoice Extraction

## Objective
Extract invoice information in a structured, machine-readable format.

## Experiment Details
- AI tool: ChatGPT
- Date: 17 December 2026
- Method: Two separate prompt tests using identical synthetic input.

## Input

Invoice INV-1042; billed to Demo Buyer; invoice date 2026-12-01; amount INR 1500; category Office supplies.

## Weak Prompt

Extract invoice details.

## Actual Output — Before

- Invoice Number: INV-1042
- Billed To: Demo Buyer
- Invoice Date: December 1, 2026
- Amount: INR 1,500
- Category: Office supplies

## Improved Prompt

Return only a JSON object with name, date (YYYY-MM-DD), amount (numeric), category. Use only supplied data.

## Actual Output — After

`{"name":"Demo Buyer","date":"2026-12-01","amount":1500,"category":"Office supplies"}`

## Measured Results

| Criterion | Before | After |
|---|---:|---:|
| Name present | 1 | 1 |
| Date present | 1 | 1 |
| Amount present | 1 | 1 |
| Category present | 1 | 1 |
| Valid JSON object | 0 | 1 |
| Total score | 4/5 | 5/5 |
| Percentage | 80% | 100% |

## Improvement

The improved prompt increased checklist compliance from 80% to 100%, an improvement of 20 percentage points.

## Failure Observation

The weak prompt extracted the information correctly but did not return a structured JSON object.

## Conclusion

Specifying the required fields, date format, numeric data type and JSON output makes the response suitable for automated processing.

## Student Verification

Both prompts were executed separately in ChatGPT using the same input. The actual outputs were reviewed and scored against the five evaluation criteria. Screenshots were captured as experimental evidence.
