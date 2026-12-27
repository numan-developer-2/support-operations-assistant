# Success Measures

## Proposed Targets
These targets are subject to confirmation with the mentor.

| Measure | Metric | Target | Method |
| :--- | :--- | :--- | :--- |
| **Grounded Answers** | Retrieval Hit@3 | > 90% | Evaluated on the 16 acceptance questions. |
| **Citation Correctness** | Citation Accuracy | 100% | Every answer must cite the correct section ID. |
| **Lookup Accuracy** | Correct Record Retrieval | 25/25 | Automated test against all 25 JSON orders. |
| **Refusal Accuracy** | Correct Refusal | 100% | Out-of-scope questions must be refused. |
| **Response Time** | p95 Latency | < 1.0s | Measured during local evaluation. |
| **Privacy Compliance** | Secret Scan Count | 0 | Automated scan for API keys in the repo. |

## Measurement Definitions
- **Hit@3**: The correct policy section is among the top 3 results returned by the retriever.
- **Citation Accuracy**: The ID in the answer matches the `expected_source_ids` for that question.
- **Refusal Accuracy**: Questions labeled as `unsupported` or `ambiguous` in the test set result in a `refuse` or `clarify` status.
