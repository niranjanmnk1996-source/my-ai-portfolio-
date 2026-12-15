# AI coding bug and fix

## Bug found during AI-assisted source review
The original code used `json.loads` and a truthiness check. A response such as `{"name":"Demo"}` is valid JSON and truthy, so it could be displayed despite missing three required fields. This is a schema validation bug, not proof of an actual incorrect live response.

## Fix
`invoice_validation.py` checks the exact four keys, nonempty text fields and numeric finite nonnegative amount. The app retries invalid structured responses. API credentials now come from an environment variable, and raw invoice text is no longer appended to the log.

## Re-test
Four local validator tests passed, covering valid data, missing fields, wrong amount type and invalid JSON. No API calls were made. Date format and semantic invoice accuracy still require manual checks.

## Student contribution
This fix was identified and tested during AI-assisted review. Run the tests yourself and explain why syntactically valid JSON can still be incomplete before claiming this as your own debugging evidence.

## Original extraction log
The existing day3.md records five valid JSON runs but leaves field correctness unknown. Compare each original output against its invoice and record actual correct fields out of four. Do not fill with guessed scores.
