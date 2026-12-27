# Customer Support & Operations Assistant

[![CI](https://github.com/numan-developer-2/support-operations-assistant/actions/workflows/ci.yml/badge.svg)](https://github.com/numan-developer-2/support-operations-assistant/actions/workflows/ci.yml)

## Project Overview
This is a Customer Support and Operations Assistant prototype for **EcoHome Haven**, a fictional UK-based online retailer. It assists agents by providing grounded answers from store policies and secure access to order status.

**Disclaimer:** This project uses fictional data and policies for a non-existent company.

## Status
- **Part 1: Discovery, Scope and Prototype** - Done
- **Mentor Interview** - PENDING MENTOR
- **Scope Approval** - PENDING MENTOR
- **Data Approval** - PENDING MENTOR
- **Demo Feedback** - PENDING MENTOR

## Features
1.  **Policy Q&A**: Uses TF-IDF retrieval to find relevant policy sections and provide verbatim answers with citations (e.g., [DEL-01]).
2.  **Order Lookup**: Read-only access to order status, items, and tracking info for the last 25 orders.
3.  **Security First**: No real API keys required for extractive mode; automatic secret scanning in tests.

## Non-Goals
- No automated refunds or payments.
- No direct modification of order data.
- No autonomous responses to customers (Human-in-the-loop).

## Architecture
```mermaid
graph TD
    User[Support Agent] --> App[Streamlit App]
    App --> QA[Policy QA System]
    App --> Orders[Order Service]
    QA --> Retriever[TF-IDF Retriever]
    Retriever --> Store[Policy Store]
    Store --> Docs[Markdown Policies]
    Orders --> JSON[Orders JSON]
```

## Setup

### Windows
```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

### Mac / Linux
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running the Project
- **Streamlit Web App**: `streamlit run src/app.py`
- **CLI Ask**: `python -m src.cli ask "What is your return window?"`
- **CLI Lookup**: `python -m src.cli lookup ORD-2001`
- **Run Tests**: `python -m pytest -v`
- **Run Evaluation**: `python -m src.evaluate`

## Acceptance Criteria & Results

| Metric | Target | Measured Result |
| :--- | :--- | :--- |
| Policy Success (Calib) | > 80% | 37.5% (TF-IDF Baseline) |
| Policy Success (Test) | > 80% | 50.0% (TF-IDF Baseline) |
| Order Lookup Correctness | 100% | 100% |
| Avg Response Time | < 500ms | 2.0ms |
| Secrets Found | 0 | 0 |

## Design Decisions
- **Extractive vs LLM**: Defaulted to extractive mode for reliability and to avoid API costs during Part 1.
- **TF-IDF**: Chosen for its simplicity and transparency in a local prototype.
- **Pydantic**: Used for strict data validation of policy chunks and QA results.

## Status and Known Gaps
- **Mentor items pending**: All mentor feedback and approvals are currently PENDING MENTOR.
- **LLM mode**: Implemented but not evaluated in Part 1 (requires GEMINI_API_KEY).
- **Evaluation size**: 16 questions make success percentages noisy.
- **TF-IDF limitations**: Weak on complex paraphrasing; results reflect 37.5-50% accuracy on specific policy retrieval.
- **Screenshots**: Pending (user to take 3 screenshots into `docs/screenshots/` per demo script).

## Roadmap
- **Part 2**: Tools, ticket drafting, and human approval gate.
- **Part 3**: Full integration and final deployment.

## Credits
- Devatrix AI / FDE Fellowship Resources
- MBN Solutions video series
- Streamlit, Scikit-learn, Pydantic, and Gemini documentation.

---
This repository continues in Weeks 5 and 6 with tags: `part-1`, `part-2`, `final`.
