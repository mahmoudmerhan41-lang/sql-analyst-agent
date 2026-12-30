# SQL Analyst Agent

Answers business questions over a SQLite database by planning a safe, parameterised SQL query, executing it, and explaining the result.

Built by **Merhan Mahmoud** — Agentic AI Engineer (Python, LangChain, RAG, n8n, OpenAI API), based in 6th of October, Egypt.

## Features
- Intent planning: revenue by region/product, top customers, order counts
- Read-only guardrails: writes and DDL are rejected before execution
- Parameterised queries only — no string-built SQL from user input
- Result explanation in plain English
- Self-contained demo database, zero setup

## Run the demo
```bash
python3 app.py
```

## Run the tests
```bash
python3 -m pytest tests/ -q
```

## Design notes
- **Offline-first:** the demo runs with the Python standard library only, so anyone can clone and run it in seconds. Production swaps (LLM, APIs, databases) are isolated behind small functions.
- **Explainable:** outputs carry scores, reasons, or citations instead of opaque answers.
- **Human in the loop:** risky or low-confidence cases are flagged for a person rather than silently automated.

## Tech
Python 3.10+ · standard library · pytest-compatible tests
