import csv
import pandas as pd
from src.config import POLICIES_DIR, REPORTS_DIR
from src.policy_store import load_policies
from src.retriever import Retriever
from src.policy_qa import PolicyQA

def calibrate():
    chunks = load_policies(POLICIES_DIR)
    retriever = Retriever(chunks)
    qa = PolicyQA(retriever)
    
    calib_questions = []
    with open("data/acceptance_questions.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["split"] == "calib":
                calib_questions.append(row)
    
    results = []
    # Test different thresholds
    thresholds = [0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4]
    
    report_lines = ["# Threshold Calibration Report\n"]
    report_lines.append("| Question | Top Score | Expected Behavior | Status at T=0.2 |\n| :--- | :--- | :--- | :--- |\n")
    
    scores = []
    for q in calib_questions:
        res = retriever.retrieve(q["question"], top_k=1)
        score = res[0][1] if res else 0.0
        scores.append(score)
        status_at_default = "answer" if score >= 0.2 else "refuse"
        report_lines.append(f"| {q['question']} | {score:.4f} | {q['expected_behavior']} | {status_at_default} |\n")

    # Recommendation
    # We want answerable to be > T and unsupported/ambiguous to be < T
    report_lines.append("\n## Analysis\n")
    report_lines.append(f"Max score for unsupported/ambiguous: {max([s for i, s in enumerate(scores) if calib_questions[i]['expected_behavior'] != 'answer']):.4f}\n")
    report_lines.append(f"Min score for answerable: {min([s for i, s in enumerate(scores) if calib_questions[i]['expected_behavior'] == 'answer']):.4f}\n")
    
    with open(REPORTS_DIR / "threshold_calibration.md", "w", encoding="utf-8") as f:
        f.writelines(report_lines)
    
    print("Calibration complete. Report saved to reports/threshold_calibration.md")

if __name__ == "__main__":
    calibrate()
