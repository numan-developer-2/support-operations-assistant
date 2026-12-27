# Architecture

## System Architecture
```mermaid
graph TB
    subgraph UI
        A[Streamlit App]
        B[CLI Tool]
    end

    subgraph Core_Services
        A --> C[PolicyQA Service]
        A --> D[Order Service]
        B --> C
        B --> D
    end

    subgraph Data_Layer
        C --> E[Policy Store]
        C --> F[Retriever - TF-IDF]
        D --> G[Order Store - JSON]
    end

    subgraph LLM_Integration_Optional
        C -.-> H[Gemini API]
        H -.-> I[Citation Validator]
    end

    subgraph Part_2_Additions
        A -.-> J[Ticket Service]
        J -.-> K[Approval Gate]
        K -.-> L[Ticket Persistence - JSON]
    end

    E -- Load --> M[Markdown Policies]
    G -- Load --> N[orders.json]
```

## Module List
- `src/config.py`: Global settings and paths.
- `src/policy_store.py`: Loads and chunks policy documents.
- `src/retriever.py`: TF-IDF vectorization and similarity search.
- `src/policy_qa.py`: Orchestrates retrieval and answer generation.
- `src/orders.py`: Read-only order lookup logic.
- `src/app.py`: Streamlit frontend.
- `src/cli.py`: Command-line interface.

## Data Flow
1. **Policy Q&A**: Question -> Preprocessing -> Vector Search -> Similarity Check -> Threshold Gate -> Verbatim Extraction + Citations -> UI.
2. **Order Lookup**: Order ID -> Normalization -> Regex Validation -> JSON Lookup -> Field Selection -> UI.
