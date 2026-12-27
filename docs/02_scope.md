# Project Scope

## Problem
Support agents spend significant time searching through disperse policy documents and order records to answer basic customer queries. This leads to slow response times and potential inconsistencies.

## Users
Customer Support Agents at EcoHome Haven.

## Features
1. **Policy Q&A with Citations**: Retrieve relevant policy sections based on agent questions and provide grounded answers with ID-based citations (e.g., [DEL-01]).
2. **Read-only Order Lookup**: Quick retrieval of order status, items, and tracking information using a strict order ID format.
3. **Ticket Drafting**: (Planned for Part 2) Automated generation of support ticket drafts based on the conversation, requiring explicit human approval.

## Non-Goals
- No processing of refunds or payments.
- No ability to change, cancel, or create orders.
- No storage of real customer PII or sensitive financial data.
- No autonomous actions taken on behalf of the customer.

## Human Control
- All AI-generated answers are for agent review.
- Ticket saving requires explicit agent confirmation.
- Only orders can be looked up; no modifications are possible.

## Phase Plan
- **Part 1 (Current)**: Discovery, scope, and read-only prototype (Policy Q&A and Order Lookup).
- **Part 2**: Tool layer and ticket drafting with approval gate.
- **Part 3**: Final integration and deployment.

## Approval Status
**Scope approval: PENDING MENTOR**
