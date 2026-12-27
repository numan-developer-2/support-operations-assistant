# Privacy and Trade-offs

## Privacy Approach
- **Synthetic Data**: No real customer data is used. All names, orders, and policies are fictional.
- **Pseudonymization**: Customers are referenced by IDs (e.g., CUST-1001) rather than names.
- **No Persistence**: By default, the application does not save any user queries or session data.
- **Local Audit**: An optional, opt-in feature allows local logging of queries for improvement, but this file is git-ignored and never shared.
- **Secret Hygiene**: `.env` and API keys are strictly excluded from version control.

## Trade-off Table
| Decision | Choice | Alternative | Reason |
| :--- | :--- | :--- | :--- |
| **Retrieval** | TF-IDF | Embeddings | Simple, fast, and no API cost. Sufficient for small, keyword-heavy policies. |
| **Answer Mode** | Extractive | LLM Generative | Higher grounding and zero hallucinations. Verbatim text with citations is safer for support. |
| **UI Framework** | Streamlit | FastAPI + React | Rapid prototyping and easy Python integration. |
| **Data Storage** | Flat JSON Files | Database (SQLite) | Simplified deployment and versioning for a small dataset (25 orders). |
| **Chunking** | Section-based | Fixed-size | Better context preservation as chunks follow the logical policy structure. |
