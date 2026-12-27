# Requirements

## User Stories
- **US-1**: As a support agent, I want to ask questions about store policies so that I can provide accurate information to customers.
- **US-2**: As a support agent, I want to see which specific policy section was used for an answer so that I can verify its accuracy.
- **US-3**: As a support agent, I want to look up order details by ID so that I can provide status updates to customers.
- **US-4**: (Part 2) As a support agent, I want the system to draft a ticket for me so that I save time on data entry.

## Functional Requirements
- **FR-1**: Retrieve relevant policy chunks using TF-IDF similarity.
- **FR-2**: Provide an extractive answer from policy text in default mode.
- **FR-3**: Include stable IDs (e.g., [WAR-01]) in all policy answers.
- **FR-4**: Refuse to answer if no policy section meets the similarity threshold.
- **FR-5**: Perform exact match lookup for orders using regex `ORD-\d{4}`.
- **FR-6**: Support an optional LLM-based answer mode with citation validation.

## Non-Functional Requirements
- **NFR-1 (Privacy)**: No persistence of user questions unless opted-in for local audit.
- **NFR-2 (Performance)**: Response time for policy retrieval should be < 2 seconds.
- **NFR-3 (Security)**: No API keys or secrets stored in the codebase or logs.
- **NFR-4 (Cost)**: Use free/open-source tools and limited API quotas efficiently.

## Acceptance Criteria
### Policy Q&A
- **AC-1**: Given a question about delivery rates, When the system is queried, Then it must return the content of [DEL-01] with the citation.
- **AC-2**: Given a question not covered by policies (e.g., gift wrapping), When the system is queried, Then it must return a standard refusal message.

### Order Lookup
- **AC-3**: Given a valid order ID `ORD-2001`, When searched, Then it must display the status "processing" and total £15.50.
- **AC-4**: Given an invalid order ID format, When searched, Then it must return an "invalid ID format" error.
- **AC-5**: Given a valid but non-existent order ID, When searched, Then it must return a "not found" message.

### Ticket Drafting (Part 2)
- **AC-6**: Given a draft ticket, When the agent has not clicked "Approve", Then the ticket must never be saved to the system.
