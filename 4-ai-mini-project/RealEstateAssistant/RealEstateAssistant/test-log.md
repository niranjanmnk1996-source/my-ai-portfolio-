# Test log

Local automated core tests (actual execution; no API calls):
```
test_amenity (test_core.Tests.test_amenity) ... ok
test_average (test_core.Tests.test_average) ... ok
test_bad_filter (test_core.Tests.test_bad_filter) ... ok
test_bad_json (test_core.Tests.test_bad_json) ... ok
test_bhk (test_core.Tests.test_bhk) ... ok
test_budget (test_core.Tests.test_budget) ... ok
test_columns (test_core.Tests.test_columns) ... ok
test_comparison (test_core.Tests.test_comparison) ... ok
test_count (test_core.Tests.test_count) ... ok
test_empty (test_core.Tests.test_empty) ... ok
test_hallucination (test_core.Tests.test_hallucination) ... ok
test_locality (test_core.Tests.test_locality) ... ok
test_no_amenities (test_core.Tests.test_no_amenities) ... ok
test_price (test_core.Tests.test_price) ... ok
test_word_count (test_core.Tests.test_word_count) ... ok

----------------------------------------------------------------------
Ran 15 tests in 0.028s

OK
```

Prompt improvement: description-v1.txt -> description.txt adds exact amenity membership, completeness and empty-list handling. Validator tests pass, but this is not evidence of improved model behavior. Live A/B test pending.

Live checks still required: run both prompt versions on the no-amenities listing RE001 and several furnished listings; record actual model output, rejection rate and pass/fail; restore v2. Also verify AI buyer filters, comparison, invalid key error, upload, copy button and deployment. No live results are fabricated.
