# EstateLens – Real Estate Listing Assistant (AI-26)

A Streamlit app for buyer searches and factual property descriptions. Dataset: 100 reproducible synthetic listings in Chennai localities, not real market data. Python, pandas, Groq API. Default model: `llama-3.3-70b-versatile` (configurable via GROQ_MODEL; live availability not verified).

## Run on Windows in VS Code
1. Extract the ZIP. Open the RealEstateAssistant folder (the one containing app.py).
2. Open Terminal > New Terminal (PowerShell). Run:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   Copy-Item .env.example .env
   ```
3. Create a key at https://console.groq.com/keys and paste it into `.env` after `GROQ_API_KEY=`. Never share or commit it.
4. Run ` .\.venv\Scripts\python.exe -m streamlit run app.py` (omit the leading space if desired). Open http://localhost:8501 if the browser does not open automatically. Ctrl+C stops the server.
5. To rerun later, open the same folder and repeat step 4. No activation required.

## Workflow and prompts
- CSV upload validates required columns, data types, unique IDs and positive prices/areas. Pandas computes all filters, counts, means and price comparisons. Locality mean is the arithmetic mean of listing price per square foot.
- `prompts/buyer_filter.txt`: natural language to validated JSON; only buyer text and distinct locality/amenity vocabulary are sent. Manual filters also work without a key.
- `prompts/description.txt`: Groq selects wording style and orders exact amenities from the selected row; Python renders an exact 70-word description from trusted facts. This deliberately constrained generation trades free-form writing for factual safety. Arbitrary AI prose is not accepted. The Streamlit code block supplies a copy button.
- `prompts/price_comparison.txt`: Groq selects explanation detail level; Python renders the verified numeric comparison. No full dataset is sent to Groq.
- `prompts/description-v1.txt` is the original shorter prompt; v2 explicitly requires every listed amenity exactly once, handles empty amenities and rejects other claims. Live prompt re-testing is pending, not claimed as successful.

## Testing
Run `.\.venv\Scripts\python.exe -m unittest -v test_core`. See test-log.md for actual local results and pending live tests. The app UI and Groq calls were not executed in the build environment. Use the synthetic data only; uploaded text is assumed to be legitimate property data. No future growth/return claims or demographic targeting are generated.

## GitHub and deployment
Create a GitHub repository and commit in meaningful stages (data/core, UI/prompts, tests/docs). The archive does not include a fabricated commit history. Push the files, excluding `.env` and `.venv` using the included `.gitignore`.
Go to https://share.streamlit.io/, connect GitHub, select the repository and `app.py`, and add `GROQ_API_KEY = "your actual key"` in Advanced settings > Secrets. Select a supported Python version (3.13 if available). Deploy and test all AI features. Do not publish secrets.

Live app link: pending deployment by the project owner. Replace this line with the actual URL after deployment.
