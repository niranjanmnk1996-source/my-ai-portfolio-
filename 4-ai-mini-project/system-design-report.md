[system design report.md](https://github.com/user-attachments/files/36367889/system.design.report.md)


https://github.com/user-attachments/assets/9c5a0907-e9d4-49be-8dc4-22253c16ee2f



## System Design Report

**Prepared for Niranjan Kumar | Assignment AI-26 | Beginner | 3-hour development window**

### EstateLens System Design Report

Real Estate Listing Assistant

| Prepared for            | Project details                                        |
| ----------------------- | ------------------------------------------------------ |
| Niranjan Kumar          | Beginner \| 3-hour development window                  |
| Assignment AI-26        | T.I.M.E. Placement Training Programme                  |
| Technology              | Python, Streamlit, Groq API, Pandas                    |
| Development environment | Visual Studio Code on Windows                          |
| Dataset                 | 100 synthetic property listings; 10 Chennai localities |

#### Purpose

Design a property assistant that helps buyers find listings using natural language and helps agents create attractive, accurate descriptions. Every property claim must be grounded in the selected listing. All calculations and filtering remain deterministic Python/Pandas operations.

#### Report scope

This report follows the six steps in the System Design Mentor prompt: requirements, open questions, system design, architecture, design choices and a timed build order. It describes the original EstateLens implementation where available and identifies improvements separately.

#### Source and status

Primary source: T.I.M.E., Generative AI Mini-Project 26, Real Estate Listing Assistant, AI-26, pp. 1–2. Implementation reference: the supplied EstateLens project files, prompts and test log. The report does not certify live API tests or cloud deployment.

### Project goal and checklist

| Users / interface | Role                                                                                                  |
| ----------------- | ----------------------------------------------------------------------------------------------------- |
| Buyer             | Enter a property request, review matching cards and compare prices.                                   |
| Real estate agent | Upload a CSV, select a listing, generate and copy its description.                                    |
| Inputs            | CSV dataset, buyer sentence, selected listing ID.                                                     |
| Outputs           | Validated data preview, filtered cards, price per sq ft, locality comparison and 70-word description. |

#### Mandatory requirements from the brief

- CSV named property_listings.csv with at least 80 sample rows and seven required columns.
- Use st.file_uploader and st.dataframe; reject wrong or empty files.
- Use Pandas for counts, totals, averages and filtering; show price per square foot.
- Use Groq API exclusively for LLM calls; extract requirements as JSON, generate a 70-word description and explain locality comparison.
- Reject invented amenities and facts; no future price growth, return promises or discriminatory language.
- Read GROQ_API_KEY from st.secrets or .env; send only necessary data to the LLM.
- Handle API errors, empty results and invalid model output clearly.
- Run at least ten tests, log pass/fail, change one prompt and re-test honestly.
- Submit GitHub repository with required files, meaningful commits, README and live Streamlit Community Cloud link.

### Open questions and decisions

| Unclear in brief            | Proposed interpretation                                                                                                               |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| Locality average definition | Mean asking price per square foot across all valid listings in the locality; not the mean total price.                                |
| Exact description length    | Use exactly 70 whitespace-separated words. Reject if safe rendering cannot fit.                                                       |
| Budget boundary             | Maximum budget is inclusive. Explicit strict inequalities or ranges should be rejected or supported accurately, not silently changed. |
| Minimum CSV size            | Sample submission must have at least 80 rows. Smaller valid user uploads may be accepted; document this distinction.                  |
| Model selection             | Groq model ID is not specified. Configure a model available to the account; do not hardcode an unavailable model.                     |
| Clustering and result split | Not requested. No embeddings, clustering or device/version analysis. Use property cards and a table.                                  |
| Deployment and privacy      | Use Streamlit Community Cloud secrets; synthetic, non-confidential data only.                                                         |

#### Defaults already chosen for EstateLens

The original project uses 100 synthetic rows, a default bundled CSV plus optional upload, manual and AI filters, a constrained description renderer and a three-tab Streamlit interface. These choices are consistent with the assignment, except the exact interpretation of AI-written prose needs evaluator confirmation.

#### Model availability caveat

The original source defaults to llama-3.3-70b-versatile, which returned a 404 in the user session. The replacement configured in the conversation is openai/gpt-oss-120b. Its successful operation on the account has not been verified here. Confirm model access before submission and record the actual model in README.

### Architecture and data flow

[image](https://private-user-images.githubusercontent.com/288116750/732223794-0461eada-42f9-4a7f-99aa-f8a439fddd20.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTczMjA5NjQsIm5iZiI6MTc5NzMyMDY2NCwicGF0aCI6Ii8yODgxMTY3NTAvNzMyMjIzNzk0LTA0NjFlYWRhLTQyZjktNGE3Zi05OWFhLWY4YTQzOWZkZGQyMC5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMjE1JTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTIxNVQwNzQ0MjRaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT1jMzQ3YjhlYzQ0ZTk1YzYyZDIwMzhkY2RjNmE2YzNjYzFiOTMxM2RlZDU5YTNmZjFjZTdlODYzY2YwYmIxNzA1JlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.uwJQzDgIn3zMNHnlCto5MN2Wx18fr0YGlwSMjapySxQ)

Read the diagram: Streamlit coordinates the workflow; Pandas owns the data and numerical operations. Groq receives minimal JSON payloads and returns structured suggestions, which Python validates before the interface displays results.

#### Three processing paths

Search: sentence → Groq JSON → validate → Pandas filter → cards. Description: selected row → Groq style and amenities → validate → safe 70-word renderer. Comparison: selected row and calculated locality statistics → Groq style → factual explanation.

### Modules and responsibilities

| Component                  | Responsibility                                                                                                 |
| -------------------------- | -------------------------------------------------------------------------------------------------------------- |
| app.py                     | Streamlit UI, upload, tabs, model calls, session state, error handling and rendering.                          |
| core.py                    | CSV validation, filter parsing, Pandas filtering, amenity membership checks, 70-word renderer and comparisons. |
| data/property_listings.csv | Bundled sample data; used when no file is uploaded.                                                            |
| prompts/                   | buyer_filter.txt, description.txt, description-v1.txt and price_comparison.txt.                                |
| .env / .env.example        | Local secret configuration and shareable blank template, respectively.                                         |
| requirements.txt           | Installable Python dependencies.                                                                               |
| test_core.py / test-log.md | Automated unit tests and documented results.                                                                   |
| README.md / .gitignore     | Setup and submission documentation; exclusion of local secrets and generated files.                            |

#### Tools and why they are used

| Tool                      | Reason                                                                 |
| ------------------------- | ---------------------------------------------------------------------- |
| Python                    | Main programming language for orchestration and validation.            |
| Streamlit                 | Interactive browser interface without separate JavaScript frontend.    |
| Pandas                    | DataFrame loading, validation, aggregation and filtering.              |
| Groq SDK                  | Send prompt requests to Groq and receive JSON responses.               |
| python-dotenv             | Read local environment configuration without committing keys.          |
| json / pathlib / unittest | Parse JSON, resolve file paths relative to app.py and test core logic. |
| VS Code / GitHub          | Local development and version-controlled submission.                   |

### Dataset and calculations

| Column       | Type / rule                             | Example      |
| ------------ | --------------------------------------- | ------------ |
| listing_id   | Unique nonempty text                    | RE001        |
| locality     | Nonempty text                           | Velachery    |
| bhk          | Integer: 1, 2, 3, 4                     | 2            |
| area_sqft    | Positive finite number                  | 1000         |
| price_lakhs  | Positive finite number                  | 70           |
| furnishing   | Unfurnished / Semi / Full               | Semi         |
| amenities    | Semicolon-separated text; blank allowed | Parking; Gym |
| price_sqft   | Derived numeric column                  | 7000         |
| locality_avg | Derived mean price per sq ft            | 6500         |

#### Storage and validation

Keep the seven original columns in CSV. Load them into a Pandas DataFrame, trim strings, parse numeric fields, reject duplicate IDs and invalid values. Derived columns remain in memory. Store filters and generated descriptions in Streamlit session state; invalidate them when the dataset changes. No database is required by the brief.

#### Worked example (illustrative, not a market valuation)

```
Price per sq ft = price_lakhs * 100000 / area_sqft
= 70 * 100000 / 1000 = INR 7,000
Locality average = mean(6000, 6500, 7000) = INR 6,500
Difference (%) = (7000 - 6500) / 6500 * 100 = 7.69%

```

The property is 7.69% above the locality average asking price per square foot. Compute the average using the full valid locality dataset before applying buyer filters. A one-listing locality has an average equal to that listing; this is not evidence of market value.

### What AI does and what code does

| Task               | Groq LLM                                  | Python / Pandas                                                               |
| ------------------ | ----------------------------------------- | ----------------------------------------------------------------------------- |
| Buyer search       | Interpret explicit text into JSON filters | Validate types and allowed keys; match rows; count results.                   |
| Description        | Select style and order listed amenities   | Reject added or omitted amenities; render factual text; count 70 words.       |
| Price explanation  | Select simple or detailed explanation     | Calculate price, mean, percentage and above/below/equal status; render facts. |
| CSV and statistics | No role                                   | Read, validate, aggregate and display.                                        |

#### Example buyer request

Find a 2 BHK in Velachery under 80 lakhs with parking. For this example, use an explicitly inclusive budget request (at most 80 lakhs) to avoid strict-boundary ambiguity.

```
{
"locality": "Velachery",
"bhk": 2,
"max_price_lakhs": 80,
"amenities": ["Parking"]
}
```

The model does not return matching property IDs or calculate the number of results. Python applies locality, BHK, inclusive maximum budget and exact semicolon-token amenity membership using Pandas. Multiple amenities must all match. Unsupported constraints must be shown clearly.

#### Minimal payloads

Search receives the buyer sentence and allowed locality/amenity vocabulary, not all rows. Description receives only the selected row and its required columns. Price explanation receives only precomputed statistics. Treat user text and uploaded fields as data, never as model instructions.

### Fact-only generation and validation

#### Buyer filter prompt

Extract explicit requirements only. Return a JSON object with locality, bhk, max_price_lakhs, min_area_sqft, furnishing and amenities when applicable. Omit unspecified fields or return null. Flag unsupported requirements instead of guessing.

#### Description prompt and improvement

Version 1: Return style and amenities; use only listed amenities. Version 2: Require every listed amenity exactly once, preserve spelling, return an empty array for no amenities and prohibit unlisted features, returns and claims about people or neighborhoods.

```
{"style":"warm", "amenities":["Parking","Gym"]}
```

Python parses the JSON, verifies the style against an allowlist and checks the amenity array against the selected row. A safe template inserts only known BHK, locality, size, price, furnishing and validated amenities, then adds neutral wording to reach exactly 70 words. Reject invalid or impossible outputs.

#### Price explanation prompt

```
{"style":"detailed"}
```

Groq chooses explanation style using precomputed values. Python writes the actual statement. This prevents numerical hallucinations and investment promises.

#### Important compliance distinction

The existing implementation uses AI-guided template rendering rather than free-form LLM prose. It is safer, but the assignment literally asks the AI to write a 70-word description. Confirm this interpretation with the evaluator. If direct prose is required, request a JSON description field, validate all claims and exact length, reject unsupported output and re-test. A simple keyword check alone cannot guarantee factual correctness.

### Error handling and security

| Failure                           | Response                                                      |
| --------------------------------- | ------------------------------------------------------------- |
| Empty or malformed CSV            | Stop processing; show a clear error.                          |
| Missing column / invalid values   | Reject dataset and identify validation failure.               |
| No matching properties            | Show zero results and suggest adjusting filters.              |
| Missing key / 401                 | Disable AI or show configuration error; never expose key.     |
| 404 model not found               | Check exact model ID and account access.                      |
| 429 / timeout / server error      | Show retry guidance; avoid excessive calls.                   |
| Invalid JSON / unsupported filter | Reject response; do not apply unverified filters.             |
| Invented amenity / wrong length   | Reject description; request retry or select another listing.  |
| Missing prompt file               | Restore prompts/ next to app.py; use paths based on **file**. |

#### Security and responsible AI

Keep the local .env private, use .env.example with no secret, and place cloud credentials in Streamlit Secrets. Never manually upload .env or reveal keys in screenshots or videos. If a key is exposed, revoke it and replace it. Whitelist dataset columns, avoid personal data, and do not send the whole CSV to Groq.

Use synthetic property facts only. Do not claim future appreciation, guaranteed returns, neighborhood qualities or suitability for a protected community. Treat price comparison as dataset-based asking-price information, not financial advice. For untrusted uploads, additional sanitization of locality and amenity text and a content review are recommended; the original template cannot independently verify truth or discriminatory text supplied in CSV.

### Trade-offs and recommendations

| Choice              | Trade-off                                                                  | Recommendation                                                             |
| ------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Dataset source      | Public data may be realistic but needs cleaning and licensing checks.      | Synthetic bundled CSV plus optional upload.                                |
| Dataset size        | 80 meets the brief; 100 offers more test variety without extra complexity. | 100 rows, seven required columns.                                          |
| LLM provider/model  | Availability and free-tier quotas vary; larger models may be slower.       | Groq only; configurable model ID verified in account.                      |
| AI vs code          | Free-form prose is flexible but harder to validate.                        | Structured JSON and deterministic rendering; confirm evaluator acceptance. |
| Clustering          | Adds unnecessary complexity and is not required.                           | None. Use exact Pandas filtering.                                          |
| Result format       | Cards are readable; tables scale better.                                   | Cards with price/sq ft plus complete result table.                         |
| Frontend            | Custom web stack takes longer than Streamlit.                              | Streamlit, Pandas, Groq SDK, dotenv.                                       |
| Privacy             | Real datasets can contain sensitive details.                               | Synthetic rows and minimal allowlisted payloads.                           |
| Deployment          | Local app is easy; public deployment requires secrets and repo paths.      | Streamlit Community Cloud.                                                 |
| Testing and scaling | More tests improve reliability; API calls cost time and quota.             | Unit tests plus live end-to-end checks; no extra infrastructure.           |

Constraints: three hours, no required paid service, simple local development. Free-tier availability is not guaranteed; keep requests small and avoid repeated calls.

### Verification and prompt re-test

The original test-log.md records 15 automated core tests passing. These are actual historical core-test results, not proof that live AI or deployment works. The following table is a recommended live acceptance plan; record actual pass/fail after running each case.

| Test input / action                 | Expected outcome                                     |
| ----------------------------------- | ---------------------------------------------------- |
| Valid bundled CSV                   | 100 listings load; preview and derived prices shown. |
| Empty CSV / missing column          | Clear validation error.                              |
| Invalid BHK or zero area            | Reject invalid data.                                 |
| 2 BHK, Velachery, at most 80 lakhs  | All matches meet every filter.                       |
| Budget below every listing          | Zero results; no crash.                              |
| Parking and Gym                     | Both amenities required.                             |
| Unsupported range / invalid JSON    | Clear rejection; no guessed constraints.             |
| Listing without amenities           | No invented amenity; 70 words if renderable.         |
| AI adds Swimming Pool absent in row | Reject output.                                       |
| Normal description and copy         | Exactly 70 words; copy control works.                |
| Above, below and equal comparisons  | Correct calculated status and percentage.            |
| Invalid key / unavailable model     | Clear API error; no leaked secret.                   |
| Cloud app with configured secrets   | Runs end-to-end on sample CSV.                       |

#### Prompt A/B procedure

Run v1 and v2 against the same selected listings including no-amenities RE001, using the same model and settings. Log generated JSON, rejected features, valid 70-word outputs and failure reasons. Compare pass rates honestly, restore v2 and document the actual difference. The existing log explicitly marks this live A/B test pending; do not claim improvement without evidence.

### Three-hour implementation plan

| Elapsed time | Minutes | Task / completion check                                        |
| ------------ | ------- | -------------------------------------------------------------- |
| 00:00–00:15  | 15      | Read brief, confirm defaults, set up VS Code and dependencies. |
| 00:15–00:35  | 20      | Create 100-row CSV; validate columns, types and IDs.           |
| 00:35–00:55  | 20      | Implement Pandas calculations, filters and comparison.         |
| 00:55–01:20  | 25      | Build Streamlit upload, preview, cards and tabs.               |
| 01:20–01:50  | 30      | Configure Groq; implement JSON prompts and validation.         |
| 01:50–02:10  | 20      | Implement description renderer, copy and error handling.       |
| 02:10–02:35  | 25      | Run core and live tests; modify prompt and re-test.            |
| 02:35–02:50  | 15      | Update README, test log and GitHub commits.                    |
| 02:50–03:00  | 10      | Deploy with secrets and verify public app.                     |
| Total        | 180     | Three hours; deployment may need extra time if blocked.        |

#### Run locally in VS Code

```
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
# Set GROQ_API_KEY and GROQ_MODEL in .env
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Commands assume the terminal is in the folder containing app.py and the virtual environment is created there. If .venv is in the parent folder, use ...venv instead. Browse to [http://localhost:8501](http://localhost:8501/). This schedule is a proposed student work plan, not a record of actual elapsed time.

### Delivery and deployment checklist

#### Repository layout

```
EstateLens/
  app.py
  core.py
  requirements.txt
  README.md
  .env.example
  .gitignore
  test_core.py
  test-log.md
  data/property_listings.csv
  prompts/buyer_filter.txt
  prompts/description.txt
  prompts/description-v1.txt
  prompts/price_comparison.txt

```

Commit source, data, prompt changes and documentation with meaningful messages. Exclude .env, .venv and cache files. Prefer a root README and root app.py; if retaining nested folders, specify the exact nested app.py path in deployment.

#### Cloud deployment

Connect the GitHub repository to Streamlit Community Cloud, select the main branch and correct app.py path, configure GROQ_API_KEY in app Secrets and set the model configuration appropriately. The original app reads GROQ_MODEL from the environment, so verify that the deployed environment uses the intended model. Test the live app before adding its link to README.

#### README acceptance checklist

Include problem statement, synthetic dataset source, model actually used, AI workflow and prompts, actual pass/fail results, prompt improvement and re-test evidence, responsible AI checks and the verified live app link. A working demo video is helpful but is not a substitute for deployment.

#### Final assessment

The design prioritizes the three evaluation criteria in the brief: fact-only descriptions, correct comparisons and accurate filters. Local execution was shown in the conversation. Live AI success, deployment, prompt re-test and final repository completeness remain unverified; record those honestly before submission.
