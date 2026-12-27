# Discovery Notes

## Stakeholders
- Support Team (Primary users)
- Operations Team (Secondary users)
- Mentor (Evaluator)

## Interview Questions & Answers
1. **Who uses the system and what is the daily volume?**
   - Mentor answer: PENDING
   - Working assumption: Small team of 3-5 support agents handling ~50-100 queries per day.
2. **What are the top 5 most frequent questions?**
   - Mentor answer: PENDING
   - Working assumption: Delivery status, return eligibility, faulty item claims, shipping rates, and support hours.
3. **What is the current manual process and average resolution time?**
   - Mentor answer: PENDING
   - Working assumption: Agents manually search PDFs/emails; avg resolution time is 15-20 minutes.
4. **What parts of the process MUST stay human-controlled?**
   - Mentor answer: PENDING
   - Working assumption: Refund approvals, order cancellations, and final customer responses.
5. **Are there any sensitive data types we should be aware of?**
   - Mentor answer: PENDING
   - Working assumption: No real PII or payment data in the system; only pseudonymous references.
6. **What is the cost of a wrong answer?**
   - Mentor answer: PENDING
   - Working assumption: Moderate; could lead to customer frustration or incorrect return shipping costs being charged.
7. **What does success look like in numbers?**
   - Mentor answer: PENDING
   - Working assumption: >80% accuracy in policy retrieval and 50% reduction in resolution time for basic queries.
8. **Which channels are currently used and which are out-of-scope?**
   - Mentor answer: PENDING
   - Working assumption: Email and Live Chat are in scope; Phone support and social media are out-of-scope.

## Assumption Log
| ID | Assumption | Why | Status | How to confirm |
| :--- | :--- | :--- | :--- | :--- |
| A-01 | Volume is ~100/day | Typical for small retailers | Unconfirmed | Mentor Interview |
| A-02 | Pseudonymization is sufficient | Privacy requirement | Unconfirmed | Mentor Interview |
| A-03 | Read-only is acceptable for Part 1 | Project constraint | Unconfirmed | Mentor Interview |
| A-04 | TF-IDF is sufficient for retrieval | Small document count | Unconfirmed | Prototype Testing |
