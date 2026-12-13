# Book-Recommendation-Agent

An AI agent that answers questions about ~10,000 Goodreads books.
The LLM decides when to call a search tool (function calling),
then answers only from the results.

## How it works
1. `02_clean.py` cleans the dataset (duplicates, dates, zero values, author names).
2. `tools.py` exposes `search_books()` (filters by author, rating, pages, year).
3. `agent.py` lets the LLM call the tool and build the answer.
4. `app.py` is a Streamlit chat interface.

## Run locally
    pip install -r requirements.txt
    copy .env.example .env      # then fill in your key
    streamlit run app.py

## Data
Goodreads Books dataset from Kaggle (`jealousleopard/goodreadsbooks`).
Check the dataset's license before reuse.

## Limitations
- No genre column, so "scary novel" style questions are not supported.
- Table of metadata only (no book descriptions).

## Tech
Python, pandas, Streamlit, OpenAI-compatible API (Gemini).
