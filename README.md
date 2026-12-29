# 🌿 EcoHome Haven Support Assistant

[![CI](https://github.com/numan-developer-2/support-operations-assistant/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/numan-developer-2/support-operations-assistant/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Empowering Customer Operations for Fictional UK Retailer "EcoHome Haven"**

This repository contains **Part 1** of a three-part Capstone project for the Devatrix AI/FDE Fellowship. It delivers a high-performance, security-first prototype designed to assist support agents with policy grounding and secure order lookups.

---

## 🚀 Key Features

### 1. Grounded Policy Q&A
*   **Context-Aware Retrieval**: Uses optimized TF-IDF vectorization to map natural language queries to specific policy sections.
*   **Verbatim Extractive Answers**: Reduces halluciation by quoting store policies directly from source Markdown.
*   **Automatic Citations**: Every answer includes a unique Section ID (e.g., `[DEL-01]`) for full traceability.
*   **Threshold Gating**: Smart refusal logic prevents the assistant from answering off-topic or unsupported queries.

### 2. Secure Order Lookup
*   **Read-Only access**: Safe, non-mutating retrieval of order status, tracking numbers, and itemized lists.
*   **Strict Validation**: Input sanitization and regex-based ID checking (`ORD-\d{4}`).
*   **Data Integrity**: Maps directly to the fictional orders database with 100% lookup accuracy.

### 3. Developer & Security Experience
*   **Security Baseline**: Automated secret scanning in the test suite to prevent API key leaks.
*   **Evaluation Framework**: Built-in `evaluate.py` script to measure accuracy, response time, and retrieval precision.
*   **Modern UI**: A professional Streamlit workspace designed for agent productivity.

---

## 🛠️ Tech Stack

*   **UI/UX**: Streamlit
*   **ML/Retrieval**: Scikit-learn (TfidfVectorizer, Cosine Similarity)
*   **Logic & Validation**: Pydantic, Python 3.11+
*   **Testing**: Pytest
*   **Documentation**: Mermaid.js, Markdown

---

## 📖 Quick Start

### Prerequisites
*   Python 3.11 or higher
*   Git

### Installation
```bash
# Clone the repository
git clone https://github.com/numan-developer-2/support-operations-assistant.git
cd support-operations-assistant

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # Mac/Linux
# .\.venv\Scripts\activate # Windows

# Install dependencies
pip install -r requirements.txt
```

### Usage
| Command | Description |
| :--- | :--- |
| `streamlit run src/app.py` | Launch the professional support workspace |
| `python -m src.cli ask "..."` | Query the policy engine via command line |
| `python -m src.cli lookup ORD-2001` | Fetch order details via command line |
| `python -m pytest` | Execute the full security and logic test suite |

---

## 📊 Measured Performance (Part 1 Results)

| Metric | Measured Result | Benchmark |
| :--- | :--- | :--- |
| **Retrieval Accuracy (Calib)** | 62.5% | Improved Baseline |
| **Retrieval Accuracy (Test)** | 50.0% | Baseline TF-IDF |
| **Order Lookup Correctness** | 100% | Target 100% |
| **Average Response Time** | ~2.0ms | < 500ms Target |
| **Secret Leaks** | 0 | Hard Constraint |

---

## 🏗️ Architecture & Workflow

```mermaid
graph LR
    Agent[Support Agent] --> UI[Streamlit UI]
    UI --> QA[PolicyQA Engine]
    UI --> Orders[Order Service]
    QA --> Retriever[TF-IDF Retriever]
    Retriever --> Store[Policy Store]
    Store --> Docs[Markdown Policies]
    Orders --> DB[Orders JSON]
```

---

## 🛡️ Privacy & Security
*   **No PII Mutation**: The assistant cannot change order data or customer details.
*   **Local Processing**: In extractive mode, no data leaves your local environment.
*   **Fake Client Testing**: LLM integration (Part 1 optional) is tested only with mocked clients to ensure zero-cost development.

---

## 🛤️ Roadmap
*   **Part 2**: Implementation of agent tools, ticket drafting, and a human-in-the-loop approval gate.
*   **Part 3**: Full LLM integration with RAG and final production deployment.

---

## 📜 Credits & Attribution
Developed for the **Devatrix AI Fellowship**. Special thanks to MBN Solutions and the Streamlit/Scikit-learn communities.

---
*This repo represents Part 1 of the Capstone project. Tagged as `part-1`.*
