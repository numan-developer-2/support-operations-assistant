# Acceptance Report
## Split: calib
- **Success Rate:** 5/8 (62.5%)
- **Avg Response Time:** 1.45ms
## Split: test
- **Success Rate:** 4/8 (50.0%)
- **Avg Response Time:** 1.41ms

## Order Lookup
- **Correctness:** 25/25 (100%)

## Failure Log
| ID | Expected | Actual | Suspected Cause |
| :--- | :--- | :--- | :--- |
| 1 | behavior: answer, sources: DEL-01 | behavior: answer, sources: DEL-02 | Threshold mismatch or TF-IDF weakness |
| 2 | behavior: answer, sources: RET-03 | behavior: refuse, sources:  | Threshold mismatch or TF-IDF weakness |
| 6 | behavior: answer, sources: SUP-07 | behavior: refuse, sources:  | Threshold mismatch or TF-IDF weakness |
| 10 | behavior: answer, sources: RET-07 | behavior: refuse, sources:  | Threshold mismatch or TF-IDF weakness |
| 13 | behavior: refuse, sources:  | behavior: answer, sources: WAR-05 | Threshold mismatch or TF-IDF weakness |
| 15 | behavior: answer, sources: WAR-06 | behavior: refuse, sources:  | Threshold mismatch or TF-IDF weakness |
| 16 | behavior: answer, sources: SUP-07 | behavior: refuse, sources:  | Threshold mismatch or TF-IDF weakness |

## Limitations
- Small evaluation set (16 questions).
- TF-IDF may struggle with complex paraphrasing.
- Single local run results.
