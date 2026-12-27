# Demo Script: EcoHome Haven Support Assistant

## Introduction (1 min)
"Hi! Today I'll demo the EcoHome Haven Support Assistant, a tool designed to help our customer support team handle policy queries and order lookups efficiently using verified store data."

## Part 1: Policy Q&A (2 mins)
1. **Direct Question**: 
   - Ask: "What is the delivery fee for Zone 1?"
   - Show: The answer £4.95 and citation [DEL-01].
2. **Refusal/Out-of-Scope**:
   - Ask: "Do you offer gift wrapping?"
   - Show: The refusal message ("I couldn't find a specific policy..."). Explain that this topic is absent from our policies.
3. **Restricted Item**:
   - Ask: "Can I return a used bamboo toothbrush?"
   - Show: The answer explaining exclusions for hygiene items with citation [RET-03].

## Part 2: Order Lookup (1.5 mins)
1. **Valid Order**:
   - Input: `ORD-2001`
   - Show: Status "Processing", items, and estimated delivery.
2. **Unknown Order**:
   - Input: `ORD-9999`
   - Show: "Order ORD-9999 not found" message.
3. **Invalid ID**:
   - Input: `ABC-123`
   - Show: Validation error for format.

## Conclusion (0.5 min)
"The prototype demonstrates grounded retrieval and secure, read-only data access. In Part 2, we will add ticket drafting and a human approval gate."

---
*Action: Take 3 screenshots in docs/screenshots/ after running:*
1. Policy answer with citation.
2. Refusal message for out-of-scope query.
3. Order lookup result.
