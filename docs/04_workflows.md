# Workflows

## Current Manual Workflow
```mermaid
graph TD
    A[Customer Question] --> B{Agent Receives}
    B --> C[Search Policies Folder]
    B --> D[Open Admin Dashboard]
    C --> E[Extract Policy Text]
    D --> F[Search Order ID]
    E --> G[Draft Response]
    F --> G
    G --> H[Send to Customer]
```

## Proposed Automated Workflow
```mermaid
graph TD
    A[Customer Question] --> B[Assistant Interface]
    subgraph Assistant
        B --> C{Query Type}
        C -- Policy --> D[Policy QA Service]
        C -- Order --> E[Order Lookup Service]
        D --> F[Retrieve & Citations]
        E --> G[Data Retrieval]
    end
    F --> H[Agent Review]
    G --> H
    H --> I{Approved?}
    I -- Yes --> J[Agent Drafts Final Response]
    I -- No --> K[Manual Correction]
    J --> L[Send to Customer]
    
    subgraph Part 2 Only
        H -.-> M[Draft Ticket Agent]
        M -.-> N{Human Approval Gate}
        N -- Yes --> O[Save Ticket Draft]
    end
```
