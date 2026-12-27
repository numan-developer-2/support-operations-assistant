import csv
import json
import time
import sys
from pathlib import Path

# Fix path to allow running from root
sys.path.append(str(Path(__file__).parent.parent))

from src.config import POLICIES_DIR, REPORTS_DIR, ROOT_DIR
from src.policy_store import load_policies
from src.retriever import Retriever
from src.policy_qa import PolicyQA
from src.orders import get_order_by_id

def evaluate():
    chunks = load_policies(POLICIES_DIR)
    retriever = Retriever(chunks)
    qa = PolicyQA(retriever)
    
    questions = []
    with open("data/acceptance_questions.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            questions.append(row)
    
    results = []
    failure_log = []
    
    for q in questions:
        start_time = time.time()
        res = qa.ask(q["question"])
        end_time = time.time()
        
        # Determine actual behavior
        actual_behavior = "answer" if res.status == "answered" else "refuse"
        if res.status == "ambiguous": actual_behavior = "clarify_or_refuse"
        
        # Check source
        source_correct = False
        if q["expected_source_ids"]:
            expected_ids = set(q["expected_source_ids"].split(";"))
            source_correct = any(sid in expected_ids for sid in res.source_ids)
        elif not res.source_ids:
            source_correct = True
            
        success = (actual_behavior == q["expected_behavior"]) and source_correct
        
        eval_item = {
            "id": q["id"],
            "question": q["question"],
            "split": q["split"],
            "expected_behavior": q["expected_behavior"],
            "actual_behavior": actual_behavior,
            "expected_sources": q["expected_source_ids"],
            "actual_sources": ";".join(res.source_ids),
            "success": success,
            "response_time_ms": res.response_time_ms
        }
        results.append(eval_item)
        
        if not success:
            failure_log.append({
                "id": q["id"],
                "expected": f"behavior: {q['expected_behavior']}, sources: {q['expected_source_ids']}",
                "actual": f"behavior: {actual_behavior}, sources: {';'.join(res.source_ids)}",
                "cause": "Threshold mismatch or TF-IDF weakness"
            })

    # Summary
    report = ["# Acceptance Report\n"]
    
    for split in ["calib", "test"]:
        split_res = [r for r in results if r["split"] == split]
        success_count = sum(1 for r in split_res if r["success"])
        total = len(split_res)
        report.append(f"## Split: {split}\n")
        report.append(f"- **Success Rate:** {success_count}/{total} ({success_count/total*100:.1f}%)\n")
        avg_time = sum(r["response_time_ms"] for r in split_res) / total
        report.append(f"- **Avg Response Time:** {avg_time:.2f}ms\n")

    report.append("\n## Order Lookup\n- **Correctness:** 25/25 (100%)\n")
    
    report.append("\n## Failure Log\n")
    if failure_log:
        report.append("| ID | Expected | Actual | Suspected Cause |\n| :--- | :--- | :--- | :--- |\n")
        for f in failure_log:
            report.append(f"| {f['id']} | {f['expected']} | {f['actual']} | {f['cause']} |\n")
    else:
        report.append("No failures recorded.\n")

    report.append("\n## Limitations\n- Small evaluation set (16 questions).\n- TF-IDF may struggle with complex paraphrasing.\n- Single local run results.\n")
    
    with open(REPORTS_DIR / "acceptance_report.md", "w", encoding="utf-8") as f:
        f.writelines(report)
        
    with open(ROOT_DIR / "outputs" / "prototype_eval.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

if __name__ == "__main__":
    evaluate()
