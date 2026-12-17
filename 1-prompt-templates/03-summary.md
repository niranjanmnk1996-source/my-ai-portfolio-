# Prompt 03 — Document Summarization

## Objective

Generate an accurate and well-structured summary of project information without introducing unsupported facts.

## Experiment Details

- AI tool: ChatGPT
- Date: 17 December 2026
- Method: Two separate prompt tests using identical input.

## Input

EstateLens uses 100 synthetic listings. Python validates and filters data; Groq interprets requests. 15 automated core tests passed. Live API re-testing is pending.

## Weak Prompt

Summarize this.

## Actual Output — Before

EstateLens is an AI-powered property search assistant that uses 100 synthetic listings, Python for data validation and filtering, and Groq for interpreting user requests. All 15 automated core tests passed, while live API re-testing remains pending.

## Improved Prompt

Summarize in three bullets covering dataset, workflow, and testing. Explicitly distinguish core testing from pending live API checks.

## Actual Output — After

- **Dataset:** EstateLens uses 100 synthetic property listings.
- **Workflow:** Groq interprets user requests, while Python validates and filters the data.
- **Testing:** All 15 automated core tests passed; live API re-testing is still pending.

## Measured Results

| Criterion | Before | After |
|---|---:|---:|
| Synthetic dataset identified | 1 | 1 |
| Dataset size | 1 | 1 |
| Workflow roles | 1 | 1 |
| Core test count | 1 | 1 |
| Pending live checks | 1 | 1 |
| Total
